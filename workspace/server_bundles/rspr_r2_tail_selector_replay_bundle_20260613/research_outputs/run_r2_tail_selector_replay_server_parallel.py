from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
import json
import multiprocessing as mp
import os
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import CheckResult, RSPRContext  # noqa: E402


DEFAULT_ROWS_JSONL = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl"
)
DEFAULT_SUMMARY_JSON = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json"
)

BOX_ORDER = ("alpha", "q1", "q2", "q3", "q5", "h4")

CURRENT_SELECTORS: list[tuple[str, tuple[F, F, F, F, F, F]]] = [
    ("b_7299", (F(1), F(7520), F(10010), F(10010), F(7299), F(9, 100))),
    ("b_001", (F(1), F(7520), F(10010), F(10010), F(7299), F(1, 100))),
    ("b_0001", (F(1), F(7520), F(10010), F(10010), F(7299), F(1, 10000))),
    (
        "r2_boundary_new",
        (
            F(1),
            F(37599629, 5000),
            F(200199547, 20000),
            F(100100999, 10000),
            F(729900183, 100000),
            F(89999101, 1000000000),
        ),
    ),
    (
        "r2_mixed_d_1_50000",
        (
            F(1),
            F(9399837, 1250),
            F(50049899, 5000),
            F(50050499, 5000),
            F(364948701, 50000),
            F(450991, 5000000),
        ),
    ),
]

MIDPOINT_SELECTORS: list[tuple[str, tuple[F, F, F, F, F, F]]] = [
    (
        "r2_boundary_new_p5_active_midpoint",
        (
            F(1),
            F(37599629, 5000),
            F(200199547, 20000),
            F(100100999, 10000),
            F(729900183, 100000),
            F(
                575622686015888366215240947952500040131464712898496333556500704834411706580774641687,
                16080720009728235959163350136058558216210440968984014897985873720641061864444515764000,
            ),
        ),
    ),
    (
        "r2_mixed_d_1_50000_p5_active_midpoint",
        (
            F(1),
            F(9399837, 1250),
            F(50049899, 5000),
            F(50050499, 5000),
            F(364948701, 50000),
            F(
                2276430932984849946862218924305568163067477941995107827982227252463152081440684731,
                50476200936281736411556444151125455352122958489517836942354367733747505040779230000,
            ),
        ),
    ),
]

SELECTOR_SETS = {
    "midpoint": MIDPOINT_SELECTORS,
    "current": CURRENT_SELECTORS,
    "all": CURRENT_SELECTORS + MIDPOINT_SELECTORS,
}

_WORKER_CTX: RSPRContext | None = None
_WORKER_SELECTORS: list[tuple[str, tuple[F, F, F, F, F, F]]] | None = None


@dataclass(frozen=True)
class ReplayInput:
    serial: int
    label: str
    stable_base_label: str
    source_base_family: str
    report_line: int
    source_line: int
    box: list[tuple[F, F]]
    prior_selector: str
    prior_B_value: str
    prior_B_stats: tuple[int, int, int, int]


def worker_count_default() -> int:
    return max(1, min(120, os.cpu_count() or 1))


def get_ctx() -> RSPRContext:
    global _WORKER_CTX
    if _WORKER_CTX is None:
        _WORKER_CTX = RSPRContext()
    return _WORKER_CTX


def init_worker(selectors: list[tuple[str, tuple[F, F, F, F, F, F]]]) -> None:
    global _WORKER_SELECTORS
    _WORKER_SELECTORS = selectors


def resolve_path(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_fraction(text: str) -> F:
    return F(text)


def parse_box(raw: dict[str, dict[str, str]]) -> list[tuple[F, F]]:
    return [(parse_fraction(raw[name]["lo"]), parse_fraction(raw[name]["hi"])) for name in BOX_ORDER]


def load_rows(path: Path, limit: int | None = None) -> list[ReplayInput]:
    rows: list[ReplayInput] = []
    with resolve_path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            if limit is not None and len(rows) >= limit:
                break
            raw = json.loads(line)
            rows.append(
                ReplayInput(
                    serial=int(raw["serial"]),
                    label=raw["label"],
                    stable_base_label=raw["stable_base_label"],
                    source_base_family=raw["source_base_family"],
                    report_line=int(raw["report_line"]),
                    source_line=int(raw["source"]["line"]),
                    box=parse_box(raw["box"]),
                    prior_selector=raw["recovered_best_current_selector"],
                    prior_B_value=raw["B_report"]["value"],
                    prior_B_stats=tuple(int(x) for x in raw["B_report"]["stats"]),
                )
            )
    return rows


def interval_text(interval: tuple[F, F]) -> str:
    return f"[{interval[0]},{interval[1]}]"


def box_text(box: list[tuple[F, F]]) -> str:
    return (
        f"q1={interval_text(box[1])}; "
        f"q2={interval_text(box[2])}; "
        f"q3={interval_text(box[3])}; "
        f"q5={interval_text(box[4])}; "
        f"h4={interval_text(box[5])}"
    )


def check_result_text(result: CheckResult) -> str:
    return repr(result)


def replay_task(task: tuple[int, ReplayInput, int, bool]) -> tuple[Any, ...]:
    task_index, item, max_depth, check_hurwitz = task
    ctx = get_ctx()
    selectors = _WORKER_SELECTORS
    if selectors is None:
        raise RuntimeError("worker selectors were not initialized")

    hurwitz: CheckResult | None = None
    if check_hurwitz:
        hurwitz = ctx.hurwitz_positive_delta4(item.box)

    selector_results: list[tuple[str, CheckResult]] = []
    for name, sel in selectors:
        selector_results.append((name, ctx.frequency_positive(item.box, sel, max_depth=max_depth)))

    passing = [(name, result) for name, result in selector_results if result.ok]
    if passing:
        selected_name, selected_result = passing[0]
        kind = "selector_positive"
    else:
        selected_name, selected_result = max(selector_results, key=lambda pair: pair[1].value)
        kind = "frequency_residual"

    selector_ok = {name: result.ok for name, result in selector_results}
    selector_values = {name: str(result.value) for name, result in selector_results}
    selector_stats = {name: result.stats for name, result in selector_results}
    return (
        task_index,
        item,
        kind,
        selected_name,
        selected_result,
        hurwitz,
        selector_ok,
        selector_values,
        selector_stats,
    )


def run_pool(
    tasks: list[tuple[int, ReplayInput, int, bool]],
    selectors: list[tuple[str, tuple[F, F, F, F, F, F]]],
    workers: int,
    progress_every: int,
) -> list[Any]:
    method = "fork" if "fork" in mp.get_all_start_methods() else "spawn"
    results: list[Any] = []
    with ProcessPoolExecutor(
        max_workers=workers,
        mp_context=mp.get_context(method),
        initializer=init_worker,
        initargs=(selectors,),
    ) as pool:
        futures = [pool.submit(replay_task, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if progress_every and (completed % progress_every == 0 or completed == len(tasks)):
                print("PROGRESS", completed, "of", len(tasks), flush=True)
    results.sort(key=lambda item: item[0])
    return results


def result_line(row: tuple[Any, ...]) -> str:
    _task_index, item, kind, selected_name, selected_result, hurwitz, selector_ok, _values, _stats = row
    ok_text = ",".join(f"{name}:{int(ok)}" for name, ok in selector_ok.items())
    hurwitz_part = f"; H={check_result_text(hurwitz)}" if hurwitz is not None else ""
    return (
        f"- `row{item.serial:04d}:{item.stable_base_label}`: `{kind}`; "
        f"selected={selected_name}; selector_ok={ok_text}; "
        f"source_line={item.source_line}; report_line={item.report_line}; "
        f"source_base_family={item.source_base_family}; prior_selector={item.prior_selector}; "
        f"prior_B_stats={item.prior_B_stats}; {box_text(item.box)}"
        f"{hurwitz_part}; B={check_result_text(selected_result)}"
    )


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def output_path(args: argparse.Namespace) -> Path:
    if args.output is not None:
        return resolve_path(args.output)
    return ROOT / "research_outputs" / (
        "computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_"
        f"{args.selector_set}_depth{args.max_depth}.md"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    rows_path: Path,
    summary_path: Path,
    items: list[ReplayInput],
    selectors: list[tuple[str, tuple[F, F, F, F, F, F]]],
    results: list[Any],
) -> None:
    counts = Counter(row[2] for row in results)
    selected_counts = Counter(row[3] for row in results)
    source_counts = Counter(row[1].source_base_family for row in results)
    prior_selector_counts = Counter(row[1].prior_selector for row in results)
    hurwitz_failures = [row for row in results if row[5] is not None and not row[5].ok]
    residual_rows = [row for row in results if row[2] == "frequency_residual"]
    closed_count = counts["selector_positive"]
    residual_count = counts["frequency_residual"]

    per_selector_ok: dict[str, Counter[str]] = defaultdict(Counter)
    first_failure_by_selector: dict[str, tuple[Any, ...]] = {}
    for row in results:
        selector_ok = row[6]
        for name, ok in selector_ok.items():
            per_selector_ok[name]["ok" if ok else "fail"] += 1
            if not ok and name not in first_failure_by_selector:
                first_failure_by_selector[name] = row

    lines = [
        "# Computation Audit",
        "",
        "Classification: `server-r2-tail-selector-replay`.",
        "",
        "This is a high-core replay runner output for the latest R2 q2-side1",
        "frequency-tail endpoint-witness universe. It tests rationalized",
        "candidate selectors from the endpoint sidecar by full local",
        "`frequency_positive` replay on the 4096 recorded parent boxes.",
        "",
        "It is local computation evidence only and needs a fresh Computation",
        "Auditor review before proof use. It is not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, not full R2 closure,",
        "and not branch exhaustion.",
        "",
        "## Reproducer",
        "",
        "```text",
        (
            "PYTHONDONTWRITEBYTECODE=1 python3 "
            "research_outputs/run_r2_tail_selector_replay_server_parallel.py "
            f"--selector-set {args.selector_set} --workers {args.workers} "
            f"--max-depth {args.max_depth} "
            f"{'--check-hurwitz' if args.check_hurwitz else '--no-check-hurwitz'} "
            f"--progress-every {args.progress_every} "
            f"--rows {display_path(rows_path)} --summary {display_path(summary_path)} "
            f"--output {display_path(out)}"
        ),
        "```",
        "",
        "## Inputs",
        "",
        f"- rows JSONL: `{display_path(rows_path)}`",
        f"  - sha256: `{sha256_file(resolve_path(rows_path))}`",
        f"- summary JSON: `{display_path(summary_path)}`",
        f"  - sha256: `{sha256_file(resolve_path(summary_path))}`",
        "",
        "## Finite Universe",
        "",
        "```text",
        f"rows loaded: {len(items)}",
        "declared universe: depth42 q2 side-1 frequency_residual rows from endpoint sidecar",
        f"selector set: {args.selector_set}",
        f"selectors tested: {','.join(name for name, _ in selectors)}",
        f"tasks checked: {len(results)}",
        f"max frequency depth: {args.max_depth}",
        f"recomputed Hurwitz Delta4: {int(args.check_hurwitz)}",
        f"workers: {args.workers}",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"selector_positive: {counts['selector_positive']}",
        f"frequency_residual: {counts['frequency_residual']}",
        f"hurwitz_recompute_failures: {len(hurwitz_failures)}",
        f"closed_children: {closed_count}",
        f"residual_children: {residual_count}",
        "```",
        "",
        "## Selected Selector Counts",
        "",
        "```text",
    ]
    if selected_counts:
        for name in sorted(selected_counts):
            lines.append(f"{name}: {selected_counts[name]}")
    else:
        lines.append("NONE")
    lines.extend(["```", ""])

    lines.extend(["## Per-Selector Replay Counts", "", "```text"])
    for name, _sel in selectors:
        c = per_selector_ok[name]
        lines.append(f"{name}: ok={c['ok']} fail={c['fail']}")
    lines.extend(["```", ""])

    lines.extend(["## Source Family Counts", "", "```text"])
    for name in sorted(source_counts):
        lines.append(f"{name}: {source_counts[name]}")
    lines.extend(["```", ""])

    lines.extend(["## Prior Selector Counts", "", "```text"])
    for name in sorted(prior_selector_counts):
        lines.append(f"{name}: {prior_selector_counts[name]}")
    lines.extend(["```", ""])

    if first_failure_by_selector:
        lines.extend(["## First Failure By Candidate Selector", ""])
        for name, row in first_failure_by_selector.items():
            _task_index, item, _kind, _selected_name, _selected_result, _hurwitz, _ok, _values, _stats = row
            lines.extend(
                [
                    f"### `{name}`",
                    "",
                    "```text",
                    f"serial={item.serial}",
                    f"report_line={item.report_line}",
                    f"source_base_family={item.source_base_family}",
                    f"value={_values[name]}",
                    f"stats={_stats[name]}",
                    "```",
                    "",
                ]
            )

    lines.extend(["## Selector Positive Ledger", ""])
    positive_rows = [row for row in results if row[2] == "selector_positive"]
    if positive_rows:
        lines.append("```text")
        for row in positive_rows:
            lines.append(result_line(row))
        lines.append("```")
    else:
        lines.append("No `selector_positive` row appears in this run.")
    lines.append("")

    lines.extend(["## Frequency Residual Ledger", ""])
    if residual_rows:
        lines.append("```text")
        for row in residual_rows:
            lines.append(result_line(row))
        lines.append("```")
    else:
        lines.append("No `frequency_residual` row appears in this run.")
    lines.append("")

    if hurwitz_failures:
        lines.extend(["## Hurwitz Recompute Failure Ledger", "", "```text"])
        for row in hurwitz_failures:
            lines.append(result_line(row))
        lines.append("```")
        lines.append("")

    lines.extend(["SERVER_R2_TAIL_SELECTOR_REPLAY_DONE output=" + display_path(out), ""])
    out.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Replay candidate selectors on the R2 q2 side-1 endpoint-witness tail.")
    parser.add_argument("--rows", type=Path, default=DEFAULT_ROWS_JSONL)
    parser.add_argument("--summary", type=Path, default=DEFAULT_SUMMARY_JSON)
    parser.add_argument("--selector-set", choices=sorted(SELECTOR_SETS), default="midpoint")
    parser.add_argument("--workers", type=int, default=worker_count_default())
    parser.add_argument("--max-depth", type=int, default=42)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--progress-every", type=int, default=100)
    parser.add_argument("--limit", type=int, help="debug only: process the first N rows")
    parser.add_argument("--check-hurwitz", dest="check_hurwitz", action="store_true")
    parser.add_argument("--no-check-hurwitz", dest="check_hurwitz", action="store_false")
    parser.set_defaults(check_hurwitz=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve_path(args.rows)
    summary_path = resolve_path(args.summary)
    if not rows_path.exists():
        raise FileNotFoundError(rows_path)
    if not summary_path.exists():
        raise FileNotFoundError(summary_path)

    items = load_rows(rows_path, args.limit)
    selectors = SELECTOR_SETS[args.selector_set]
    tasks = [(index, item, args.max_depth, args.check_hurwitz) for index, item in enumerate(items, start=1)]
    out = output_path(args)
    out.parent.mkdir(parents=True, exist_ok=True)

    print(
        "SERVER_R2_TAIL_SELECTOR_REPLAY_TASKS",
        len(tasks),
        "selector_set",
        args.selector_set,
        "selectors",
        ",".join(name for name, _ in selectors),
        "workers",
        args.workers,
        "max_depth",
        args.max_depth,
        "check_hurwitz",
        int(args.check_hurwitz),
        flush=True,
    )
    results = run_pool(tasks, selectors, args.workers, args.progress_every)
    write_report(out, args, args.rows, args.summary, items, selectors, results)
    print("SERVER_R2_TAIL_SELECTOR_REPLAY_DONE", f"output={out}", flush=True)


if __name__ == "__main__":
    main()
