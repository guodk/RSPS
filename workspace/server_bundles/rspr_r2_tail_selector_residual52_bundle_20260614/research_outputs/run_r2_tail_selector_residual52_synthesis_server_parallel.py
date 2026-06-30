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
import re
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import CheckResult, Poly, RSPRContext  # noqa: E402


DEFAULT_ROWS_JSONL = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl"
)
DEFAULT_SUMMARY_JSON = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json"
)
DEFAULT_REPLAY_REPORT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42.md"
)

BOX_ORDER = ("alpha", "q1", "q2", "q3", "q5", "h4")
TOP_DEGREE = (1, 1, 1, 1, 1, 1, 5)
TOP_INDEX = (1, 1, 1, 1, 1, 1, 5)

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


@dataclass(frozen=True)
class ActiveFailure:
    serial: int
    selected: str
    value: F
    index: tuple[int, ...]
    vertex: str
    row: str
    slab: tuple[F, F]
    depth: int
    stats: tuple[int, int, int, int]


@dataclass(frozen=True)
class ActiveConstraint:
    serial: int
    selected: str
    coeffs: tuple[F, F, F, F, F, F]
    failure: ActiveFailure


@dataclass(frozen=True)
class Candidate:
    name: str
    selector: tuple[F, F, F, F, F, F]
    source: str
    active_min: F


_WORKER_CTX: RSPRContext | None = None
_WORKER_CANDIDATES: list[Candidate] | None = None


def worker_count_default() -> int:
    return max(1, min(120, os.cpu_count() or 1))


def get_ctx() -> RSPRContext:
    global _WORKER_CTX
    if _WORKER_CTX is None:
        _WORKER_CTX = RSPRContext()
    return _WORKER_CTX


def init_worker(candidates: list[Candidate]) -> None:
    global _WORKER_CANDIDATES
    _WORKER_CANDIDATES = candidates


def resolve_path(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_fraction(text: str) -> F:
    return F(str(text).strip())


def parse_box(raw: dict[str, dict[str, str]]) -> list[tuple[F, F]]:
    return [(parse_fraction(raw[name]["lo"]), parse_fraction(raw[name]["hi"])) for name in BOX_ORDER]


def load_rows(path: Path, serial_min: int, serial_max: int, limit: int | None) -> list[ReplayInput]:
    rows: list[ReplayInput] = []
    with resolve_path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            raw = json.loads(line)
            serial = int(raw["serial"])
            if serial < serial_min or serial > serial_max:
                continue
            rows.append(
                ReplayInput(
                    serial=serial,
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
            if limit is not None and len(rows) >= limit:
                break
    return rows


def fraction_repr_pattern() -> str:
    return r"Fraction\((-?\d+),\s*(\d+)\)"


def parse_fraction_repr(match: tuple[str, str]) -> F:
    return F(int(match[0]), int(match[1]))


def parse_residual_failures(report_path: Path, serials: set[int]) -> dict[int, ActiveFailure]:
    row_re = re.compile(r"- `row(\d+):.*`: `frequency_residual`;")
    selected_re = re.compile(r"selected=([^;]+);")
    frac = fraction_repr_pattern()
    b_re = re.compile(
        r"B=CheckResult\(ok=False, value="
        + frac
        + r", index=\(([^)]*)\), vertex='([^']+)', row='([^']+)', slab=\("
        + frac
        + r", "
        + frac
        + r"\), depth=(\d+), stats=\(([^)]*)\)\)"
    )
    failures: dict[int, ActiveFailure] = {}
    with resolve_path(report_path).open("r", encoding="utf-8") as handle:
        for line in handle:
            if "`frequency_residual`" not in line:
                continue
            row_match = row_re.search(line)
            if not row_match:
                continue
            serial = int(row_match.group(1))
            if serial not in serials:
                continue
            selected_match = selected_re.search(line)
            b_match = b_re.search(line)
            if not selected_match or not b_match:
                raise ValueError(f"could not parse residual line for serial {serial}: {line[:200]}")
            groups = b_match.groups()
            value = F(int(groups[0]), int(groups[1]))
            index = tuple(int(x.strip()) for x in groups[2].split(",") if x.strip())
            vertex = groups[3]
            row_name = groups[4]
            slab_left = F(int(groups[5]), int(groups[6]))
            slab_right = F(int(groups[7]), int(groups[8]))
            depth = int(groups[9])
            stats = tuple(int(x.strip()) for x in groups[10].split(",") if x.strip())
            if len(stats) != 4:
                raise ValueError(f"bad stats for serial {serial}: {stats}")
            failures[serial] = ActiveFailure(
                serial=serial,
                selected=selected_match.group(1),
                value=value,
                index=index,
                vertex=vertex,
                row=row_name,
                slab=(slab_left, slab_right),
                depth=depth,
                stats=stats,
            )
    return failures


def eval_poly(poly: Poly, point: tuple[F, ...]) -> F:
    total = F(0)
    for monom, coeff in poly.t.items():
        term = coeff
        for value, exponent in zip(point, monom):
            if exponent:
                term *= value**exponent
        total += term
    return total


def top_endpoint_coefficients(ctx: RSPRContext, item: ReplayInput, failure: ActiveFailure) -> tuple[F, F, F, F, F, F]:
    if failure.vertex != "k2" or failure.row != "hatF" or failure.index != TOP_INDEX:
        raise ValueError(
            f"serial {item.serial} is not the expected k2/hatF top-index failure: "
            f"{failure.vertex}/{failure.row}/{failure.index}"
        )
    point = tuple(interval[1] for interval in item.box) + (failure.slab[1],)
    coeffs: list[F] = []
    for index in range(6):
        basis = [F(0)] * 6
        basis[index] = F(1)
        row_poly = ctx.frequency_poly(ctx.vertices[failure.vertex], tuple(basis))
        coeffs.append(eval_poly(row_poly, point))
    return tuple(coeffs)  # type: ignore[return-value]


def dot(coeffs: tuple[F, F, F, F, F, F], selector: tuple[F, F, F, F, F, F]) -> F:
    return sum(c * p for c, p in zip(coeffs, selector))


def active_min(constraints: list[ActiveConstraint], selector: tuple[F, F, F, F, F, F]) -> F:
    values = [dot(constraint.coeffs, selector) for constraint in constraints]
    if not values:
        return F(0)
    return min(values)


def update_lower_bound(current: F, proposed: F) -> F:
    return proposed if proposed > current else current


def update_upper_bound(current: F | None, proposed: F) -> F:
    if current is None or proposed < current:
        return proposed
    return current


def strict_interval_candidate(left: F, right: F | None, ratio: F) -> F | None:
    if right is None:
        return left + F(1)
    if not left < right:
        return None
    return left + (right - left) * ratio


def p5_interval_for_base(
    constraints: list[ActiveConstraint],
    base: tuple[F, F, F, F, F, F],
) -> tuple[bool, F, F | None]:
    lower = F(0)
    upper: F | None = None
    for constraint in constraints:
        coeffs = constraint.coeffs
        fixed = sum(coeffs[i] * base[i] for i in range(5))
        c5 = coeffs[5]
        if c5 > 0:
            lower = update_lower_bound(lower, -fixed / c5)
        elif c5 < 0:
            upper = update_upper_bound(upper, -fixed / c5)
        elif fixed <= 0:
            return False, lower, upper
    if lower < 0:
        lower = F(0)
    return upper is None or lower < upper, lower, upper


def blend_interval(
    constraints: list[ActiveConstraint],
    left_selector: tuple[F, F, F, F, F, F],
    right_selector: tuple[F, F, F, F, F, F],
) -> tuple[bool, F, F]:
    lower = F(0)
    upper = F(1)
    for constraint in constraints:
        left_value = dot(constraint.coeffs, left_selector)
        right_value = dot(constraint.coeffs, right_selector)
        delta = right_value - left_value
        if delta > 0:
            lower = update_lower_bound(lower, -left_value / delta)
        elif delta < 0:
            upper = update_upper_bound(upper, -left_value / delta)
        elif left_value <= 0:
            return False, lower, upper
    return lower < upper, lower, upper


def candidate_ratios(mode: str) -> list[F]:
    if mode == "base-only":
        return []
    if mode == "focused":
        return [F(1, 2)]
    return [F(1, 5), F(1, 3), F(1, 2), F(2, 3), F(4, 5)]


def add_candidate(
    candidates: list[Candidate],
    seen: set[tuple[F, F, F, F, F, F]],
    constraints: list[ActiveConstraint],
    name: str,
    selector: tuple[F, F, F, F, F, F],
    source: str,
) -> None:
    if selector in seen:
        return
    if any(value <= 0 for value in selector):
        return
    seen.add(selector)
    candidates.append(Candidate(name=name, selector=selector, source=source, active_min=active_min(constraints, selector)))


def synthesize_candidates(constraints: list[ActiveConstraint], mode: str) -> list[Candidate]:
    candidates: list[Candidate] = []
    seen: set[tuple[F, F, F, F, F, F]] = set()
    bases = CURRENT_SELECTORS + MIDPOINT_SELECTORS
    blend_counter = 0

    for name, selector in bases:
        add_candidate(candidates, seen, constraints, name, selector, "base")

    ratios = candidate_ratios(mode)
    if mode == "base-only":
        return candidates

    for base_name, base in bases:
        feasible, lower, upper = p5_interval_for_base(constraints, base)
        if not feasible:
            continue
        for ratio in ratios:
            p5 = strict_interval_candidate(lower, upper, ratio)
            if p5 is None:
                continue
            selector = (base[0], base[1], base[2], base[3], base[4], p5)
            upper_text = "inf" if upper is None else str(upper)
            add_candidate(
                candidates,
                seen,
                constraints,
                f"{base_name}_res52_p5_q{ratio.numerator}_{ratio.denominator}",
                selector,
                f"residual52 p5 interval lower={lower} upper={upper_text}",
            )

    pair_bases = list(candidates)
    max_pairs = len(pair_bases)
    for i in range(max_pairs):
        for j in range(i + 1, max_pairs):
            left = pair_bases[i]
            right = pair_bases[j]
            feasible, lower, upper = blend_interval(constraints, left.selector, right.selector)
            if not feasible:
                continue
            for ratio in ratios:
                t = lower + (upper - lower) * ratio
                selector = tuple((F(1) - t) * a + t * b for a, b in zip(left.selector, right.selector))
                blend_counter += 1
                add_candidate(
                    candidates,
                    seen,
                    constraints,
                    f"blend_res52_{blend_counter:04d}",
                    selector,  # type: ignore[arg-type]
                    (
                        f"active blend left={left.name} right={right.name} "
                        f"t={t} lower={lower} upper={upper}"
                    ),
                )

    candidates.sort(key=lambda item: (item.active_min <= 0, -item.active_min, item.name))
    return candidates


def check_result_payload(result: CheckResult | None) -> dict[str, Any] | None:
    if result is None:
        return None
    return {
        "ok": result.ok,
        "value": str(result.value),
        "index": list(result.index),
        "vertex": result.vertex,
        "row": result.row,
        "slab": [str(result.slab[0]), str(result.slab[1])] if result.slab is not None else None,
        "depth": result.depth,
        "stats": list(result.stats) if result.stats is not None else None,
    }


def replay_task(task: tuple[int, ReplayInput, int, bool]) -> dict[str, Any]:
    task_index, item, max_depth, check_hurwitz = task
    ctx = get_ctx()
    candidates = _WORKER_CANDIDATES
    if candidates is None:
        raise RuntimeError("worker candidates were not initialized")

    hurwitz = ctx.hurwitz_positive_delta4(item.box) if check_hurwitz else None
    passing: list[tuple[str, CheckResult]] = []
    best_failure_name: str | None = None
    best_failure: CheckResult | None = None
    candidate_status: dict[str, bool] = {}

    for candidate in candidates:
        result = ctx.frequency_positive(item.box, candidate.selector, max_depth=max_depth)
        candidate_status[candidate.name] = result.ok
        if result.ok:
            passing.append((candidate.name, result))
        elif best_failure is None or result.value > best_failure.value:
            best_failure = result
            best_failure_name = candidate.name

    selected_name = passing[0][0] if passing else best_failure_name
    selected_result = passing[0][1] if passing else best_failure
    return {
        "task_index": task_index,
        "serial": item.serial,
        "stable_base_label": item.stable_base_label,
        "source_base_family": item.source_base_family,
        "prior_selector": item.prior_selector,
        "prior_B_stats": list(item.prior_B_stats),
        "kind": "selector_positive" if passing else "frequency_residual",
        "selected": selected_name,
        "passing": [name for name, _result in passing],
        "candidate_status": candidate_status,
        "hurwitz": check_result_payload(hurwitz),
        "selected_result": check_result_payload(selected_result),
    }


def run_pool(
    items: list[ReplayInput],
    candidates: list[Candidate],
    workers: int,
    max_depth: int,
    check_hurwitz: bool,
    progress_every: int,
) -> list[dict[str, Any]]:
    method = "fork" if "fork" in mp.get_all_start_methods() else "spawn"
    tasks = [(index, item, max_depth, check_hurwitz) for index, item in enumerate(items, start=1)]
    results: list[dict[str, Any]] = []
    with ProcessPoolExecutor(
        max_workers=workers,
        mp_context=mp.get_context(method),
        initializer=init_worker,
        initargs=(candidates,),
    ) as pool:
        futures = [pool.submit(replay_task, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if progress_every and (completed % progress_every == 0 or completed == len(tasks)):
                print("PROGRESS", completed, "of", len(tasks), flush=True)
    results.sort(key=lambda row: int(row["task_index"]))
    return results


def greedy_atlas(results: list[dict[str, Any]], candidates: list[Candidate]) -> list[tuple[str, int]]:
    uncovered = {int(row["serial"]) for row in results if row["kind"] == "selector_positive"}
    coverage: dict[str, set[int]] = defaultdict(set)
    for row in results:
        serial = int(row["serial"])
        for name in row["passing"]:
            coverage[name].add(serial)

    atlas: list[tuple[str, int]] = []
    while uncovered:
        best_name = None
        best_hits: set[int] = set()
        for candidate in candidates:
            hits = coverage[candidate.name] & uncovered
            if len(hits) > len(best_hits):
                best_name = candidate.name
                best_hits = hits
        if best_name is None or not best_hits:
            break
        atlas.append((best_name, len(best_hits)))
        uncovered -= best_hits
    return atlas


def output_path(args: argparse.Namespace) -> Path:
    if args.output is not None:
        return resolve_path(args.output)
    return ROOT / "research_outputs" / (
        "computation_first_sd14_transition_qbits_000x_r2_tail_selector_residual52_synthesis_"
        f"{args.candidate_mode}_depth{args.max_depth}.md"
    )


def write_jsonl_sidecar(out: Path, results: list[dict[str, Any]]) -> Path:
    sidecar = out.with_suffix(".rows.jsonl")
    with sidecar.open("w", encoding="utf-8") as handle:
        for row in results:
            handle.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
    return sidecar


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return "(" + ",".join(str(value) for value in selector) + ")"


def result_line(row: dict[str, Any]) -> str:
    selected_result = row["selected_result"]
    result_text = "None"
    if selected_result is not None:
        result_text = (
            f"ok={selected_result['ok']}, value={selected_result['value']}, "
            f"index={tuple(selected_result['index'])}, vertex={selected_result['vertex']}, "
            f"row={selected_result['row']}, slab={selected_result['slab']}, "
            f"depth={selected_result['depth']}, stats={selected_result['stats']}"
        )
    return (
        f"- `row{int(row['serial']):04d}:{row['stable_base_label']}`: `{row['kind']}`; "
        f"selected={row['selected']}; passing_count={len(row['passing'])}; "
        f"source_base_family={row['source_base_family']}; prior_selector={row['prior_selector']}; "
        f"prior_B_stats={tuple(row['prior_B_stats'])}; result=({result_text})"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    rows_path: Path,
    summary_path: Path,
    replay_report: Path,
    items: list[ReplayInput],
    failures: dict[int, ActiveFailure],
    constraints: list[ActiveConstraint],
    candidates: list[Candidate],
    results: list[dict[str, Any]],
) -> None:
    counts = Counter(row["kind"] for row in results)
    source_counts = Counter(item.source_base_family for item in items)
    selected_failure_counts = Counter(failure.selected for failure in failures.values())
    failure_stats_counts = Counter(failure.stats for failure in failures.values())
    candidate_ok_counts: Counter[str] = Counter()
    for row in results:
        for name in row["passing"]:
            candidate_ok_counts[name] += 1

    closed_rows = [row for row in results if row["kind"] == "selector_positive"]
    residual_rows = [row for row in results if row["kind"] == "frequency_residual"]
    hurwitz_failures = [row for row in results if row["hurwitz"] is not None and not row["hurwitz"]["ok"]]
    single_cover = [candidate.name for candidate in candidates if candidate_ok_counts[candidate.name] == len(results)]
    atlas = greedy_atlas(results, candidates)
    rows_sidecar = write_jsonl_sidecar(out, results)

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `server-r2-tail-selector-residual52-synthesis`.",
        "",
        "This is a focused non-bisection replay/synthesis runner for the 52",
        "residual rows left by the midpoint selector replay. It uses the",
        "returned midpoint replay's active top-endpoint failures to synthesize",
        "new rational selector candidates, then runs full exact",
        "`frequency_positive` replay on only those 52 parent boxes.",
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
            "research_outputs/run_r2_tail_selector_residual52_synthesis_server_parallel.py "
            f"--candidate-mode {args.candidate_mode} --workers {args.workers} "
            f"--max-depth {args.max_depth} "
            f"{'--check-hurwitz' if args.check_hurwitz else '--no-check-hurwitz'} "
            f"--progress-every {args.progress_every} "
            f"--serial-min {args.serial_min} --serial-max {args.serial_max} "
            f"--rows {display_path(rows_path)} --summary {display_path(summary_path)} "
            f"--replay-report {display_path(replay_report)} --output {display_path(out)}"
        ),
        "```",
        "",
        "## Inputs",
        "",
        f"- rows JSONL: `{display_path(rows_path)}`",
        f"  - sha256: `{sha256_file(resolve_path(rows_path))}`",
        f"- summary JSON: `{display_path(summary_path)}`",
        f"  - sha256: `{sha256_file(resolve_path(summary_path))}`",
        f"- midpoint replay report: `{display_path(replay_report)}`",
        f"  - sha256: `{sha256_file(resolve_path(replay_report))}`",
        f"- row result JSONL sidecar: `{display_path(rows_sidecar)}`",
        f"  - sha256: `{sha256_file(rows_sidecar)}`",
        "",
        "## Finite Universe",
        "",
        "```text",
        f"rows loaded: {len(items)}",
        f"serial filter: {args.serial_min}..{args.serial_max}",
        f"midpoint residual failures parsed: {len(failures)}",
        f"active constraints extracted: {len(constraints)}",
        f"candidate mode: {args.candidate_mode}",
        f"candidate selectors synthesized/tested: {len(candidates)}",
        f"max frequency depth: {args.max_depth}",
        f"recomputed Hurwitz Delta4: {int(args.check_hurwitz)}",
        f"workers: {args.workers}",
        "```",
        "",
        "Source family counts:",
        "",
        "```text",
    ]
    for name in sorted(source_counts):
        lines.append(f"{name}: {source_counts[name]}")
    lines.extend(["```", ""])

    lines.extend(["## Active Failure Strata", "", "Selected midpoint failure selectors:", "", "```text"])
    for name in sorted(selected_failure_counts):
        lines.append(f"{name}: {selected_failure_counts[name]}")
    lines.extend(["```", "", "Midpoint failure B.stats buckets:", "", "```text"])
    for key, count in sorted(failure_stats_counts.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"{key}: {count}")
    lines.extend(["```", ""])

    lines.extend(["## Replay Counts", "", "```text"])
    lines.append(f"selector_positive_rows: {counts['selector_positive']}")
    lines.append(f"frequency_residual_rows: {counts['frequency_residual']}")
    lines.append(f"hurwitz_recompute_failures: {len(hurwitz_failures)}")
    lines.append(f"single_selector_full_cover_count: {len(single_cover)}")
    lines.extend(["```", ""])

    lines.extend(["## Top Candidate Coverage", "", "```text"])
    if candidate_ok_counts:
        for name, count in candidate_ok_counts.most_common(30):
            candidate = next(candidate for candidate in candidates if candidate.name == name)
            lines.append(f"{name}: ok={count} active_min={candidate.active_min} source={candidate.source}")
    else:
        lines.append("No candidate closed any row.")
    lines.extend(["```", ""])

    lines.extend(["## Single Selector Full Covers", "", "```text"])
    if single_cover:
        for name in single_cover:
            candidate = next(candidate for candidate in candidates if candidate.name == name)
            lines.append(f"{name}: selector={selector_text(candidate.selector)} active_min={candidate.active_min}")
    else:
        lines.append("NONE")
    lines.extend(["```", ""])

    lines.extend(["## Greedy Atlas", "", "```text"])
    if atlas and sum(count for _name, count in atlas) == len(results):
        lines.append("atlas_status: covers_all_rows")
    else:
        lines.append("atlas_status: incomplete")
    for name, count in atlas:
        lines.append(f"{name}: newly_covered={count}")
    lines.extend(["```", ""])

    lines.extend(["## Candidate Selector List", "", "```text"])
    for candidate in candidates[:120]:
        lines.append(
            f"{candidate.name}: selector={selector_text(candidate.selector)} "
            f"active_min={candidate.active_min} source={candidate.source}"
        )
    if len(candidates) > 120:
        lines.append(f"... {len(candidates) - 120} additional candidates omitted from markdown list")
    lines.extend(["```", ""])

    lines.extend(["## Selector Positive Ledger", ""])
    if closed_rows:
        lines.append("```text")
        for row in closed_rows:
            lines.append(result_line(row))
        lines.append("```")
    else:
        lines.append("No row closed under the tested candidate selector set.")
    lines.append("")

    lines.extend(["## Frequency Residual Ledger", ""])
    if residual_rows:
        lines.append("```text")
        for row in residual_rows:
            lines.append(result_line(row))
        lines.append("```")
    else:
        lines.append("No frequency residual row remains under the tested candidate selector set.")
    lines.append("")

    if hurwitz_failures:
        lines.extend(["## Hurwitz Recompute Failure Ledger", "", "```text"])
        for row in hurwitz_failures:
            lines.append(result_line(row))
        lines.append("```")
        lines.append("")

    lines.extend(
        [
            "## Conclusion Mapping",
            "",
            "- Computation result: local finite replay/synthesis packet only.",
            f"- Closed rows under the tested candidate set: `{counts['selector_positive']}/{len(results)}`.",
            f"- Residual rows under the tested candidate set: `{counts['frequency_residual']}/{len(results)}`.",
            "- Proof-use limit: even a complete 52-row closure here would still need fresh Computation Auditor review and integration with the upstream audited R2 ledgers.",
            "",
            "SERVER_R2_TAIL_SELECTOR_RESIDUAL52_SYNTHESIS_DONE output=" + display_path(out),
            "",
        ]
    )
    out.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Synthesize/replay selectors on the 52 residual midpoint replay rows.")
    parser.add_argument("--rows", type=Path, default=DEFAULT_ROWS_JSONL)
    parser.add_argument("--summary", type=Path, default=DEFAULT_SUMMARY_JSON)
    parser.add_argument("--replay-report", type=Path, default=DEFAULT_REPLAY_REPORT)
    parser.add_argument("--serial-min", type=int, default=4045)
    parser.add_argument("--serial-max", type=int, default=4096)
    parser.add_argument("--candidate-mode", choices=("base-only", "focused", "wide"), default="focused")
    parser.add_argument("--workers", type=int, default=worker_count_default())
    parser.add_argument("--max-depth", type=int, default=46)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--progress-every", type=int, default=10)
    parser.add_argument("--limit", type=int, help="debug only: process the first N selected residual rows")
    parser.add_argument("--check-hurwitz", dest="check_hurwitz", action="store_true")
    parser.add_argument("--no-check-hurwitz", dest="check_hurwitz", action="store_false")
    parser.set_defaults(check_hurwitz=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve_path(args.rows)
    summary_path = resolve_path(args.summary)
    replay_report = resolve_path(args.replay_report)
    if not rows_path.exists():
        raise FileNotFoundError(rows_path)
    if not summary_path.exists():
        raise FileNotFoundError(summary_path)
    if not replay_report.exists():
        raise FileNotFoundError(replay_report)

    items = load_rows(args.rows, args.serial_min, args.serial_max, args.limit)
    serials = {item.serial for item in items}
    failures = parse_residual_failures(args.replay_report, serials)
    missing = sorted(serials - set(failures))
    if missing:
        raise RuntimeError(f"missing midpoint residual failures for serials: {missing[:10]}")

    ctx = RSPRContext()
    constraints = [
        ActiveConstraint(
            serial=item.serial,
            selected=failures[item.serial].selected,
            coeffs=top_endpoint_coefficients(ctx, item, failures[item.serial]),
            failure=failures[item.serial],
        )
        for item in items
    ]
    candidates = synthesize_candidates(constraints, args.candidate_mode)
    if not candidates:
        raise RuntimeError("candidate synthesis produced no selectors")
    out = output_path(args)
    out.parent.mkdir(parents=True, exist_ok=True)

    print(
        "SERVER_R2_TAIL_SELECTOR_RESIDUAL52_SYNTHESIS_TASKS",
        len(items),
        "candidate_mode",
        args.candidate_mode,
        "candidates",
        len(candidates),
        "workers",
        args.workers,
        "max_depth",
        args.max_depth,
        "check_hurwitz",
        int(args.check_hurwitz),
        flush=True,
    )
    results = run_pool(items, candidates, args.workers, args.max_depth, args.check_hurwitz, args.progress_every)
    write_report(out, args, args.rows, args.summary, args.replay_report, items, failures, constraints, candidates, results)
    print("SERVER_R2_TAIL_SELECTOR_RESIDUAL52_SYNTHESIS_DONE", f"output={out}", flush=True)


if __name__ == "__main__":
    main()
