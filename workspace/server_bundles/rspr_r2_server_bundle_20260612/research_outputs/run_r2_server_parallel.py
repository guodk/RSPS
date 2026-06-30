from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import multiprocessing as mp
import os
from pathlib import Path
import re
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import (  # noqa: E402
    CheckResult,
    RSPRContext,
    bernstein_coefficients,
    selector,
    substitute_box,
)


LEDGER = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md"
)
ALPHA = (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000))
COMMON_DEGREE = (4, 2, 2, 2, 2, 2, 5)
DIMENSIONS = {
    "q1": 1,
    "q2": 2,
    "q3": 3,
    "q5": 4,
    "h4": 5,
}
SELECTORS = [
    ("b_7299", selector(7520, 10010, 10010, 7299, F(9, 100))),
    ("b_001", selector(7520, 10010, 10010, 7299, F(1, 100))),
    ("b_0001", selector(7520, 10010, 10010, 7299, F(1, 10000))),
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

_WORKER_CTX: RSPRContext | None = None


@dataclass(frozen=True)
class LambdaAudit:
    feasible: bool
    lower: F
    upper: F | None
    chosen: F | None
    min_residual: F | None
    min_index: tuple[int, ...] | None
    f_negative: int
    reason: str = ""


def worker_count_default() -> int:
    return max(1, min(120, os.cpu_count() or 1))


def get_ctx() -> RSPRContext:
    global _WORKER_CTX
    if _WORKER_CTX is None:
        _WORKER_CTX = RSPRContext()
    return _WORKER_CTX


def parse_fraction(text: str) -> F:
    return F(text.strip())


def parse_interval(line: str, name: str) -> tuple[F, F]:
    match = re.search(rf"{name}=\[([^,\]]+),([^\]]+)\]", line)
    if match is None:
        raise ValueError(f"missing {name} interval in line: {line}")
    return parse_fraction(match.group(1)), parse_fraction(match.group(2))


def parse_mixed_line(line: str) -> tuple[str, list[tuple[F, F]]]:
    label_match = re.match(r"- MIXED `([^`]+)`", line)
    if label_match is None:
        raise ValueError(f"not a mixed ledger line: {line}")
    label = label_match.group(1)
    return (
        label,
        [
            ALPHA,
            parse_interval(line, "q1"),
            parse_interval(line, "q2"),
            parse_interval(line, "q3"),
            parse_interval(line, "q5"),
            parse_interval(line, "h4"),
        ],
    )


def closure17_mixed_residuals(ledger: Path = LEDGER) -> list[tuple[str, list[tuple[F, F]]]]:
    ledger_path = resolve_workspace_path(ledger)
    residuals = [
        parse_mixed_line(line)
        for line in ledger_path.read_text(encoding="utf-8").splitlines()
        if line.startswith("- MIXED `")
    ]
    if len(residuals) != 140:
        raise RuntimeError(f"expected 140 closure-17 mixed residuals, found {len(residuals)}")
    return residuals


def resolve_workspace_path(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_dim(box: list[tuple[F, F]], dim: int) -> list[tuple[int, list[tuple[F, F]]]]:
    children: list[tuple[int, list[tuple[F, F]]]] = []
    for side, child_interval in enumerate(bisect_interval(box[dim])):
        child = list(box)
        child[dim] = child_interval
        children.append((side, child))
    return children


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


def classify_hurwitz(ctx: RSPRContext, box: list[tuple[F, F]]) -> tuple[str, CheckResult, CheckResult]:
    hurwitz = ctx.hurwitz_positive_delta4(box)
    if hurwitz.ok:
        return "hurwitz_positive", hurwitz, hurwitz
    empty = ctx.hurwitz_empty_delta4(box)
    if empty.ok:
        return "hurwitz_empty", hurwitz, empty
    return "hurwitz_mixed", hurwitz, empty


def first_frequency_certificate(
    ctx: RSPRContext, box: list[tuple[F, F]], max_depth: int
) -> tuple[str | None, CheckResult]:
    failures: list[tuple[str, CheckResult]] = []
    for name, sel in SELECTORS:
        result = ctx.frequency_positive(box, sel, max_depth=max_depth)
        if result.ok:
            return name, result
        failures.append((name, result))
    return None, max(failures, key=lambda item: item[1].value)[1]


def lambda_audit(
    ctx: RSPRContext,
    box: list[tuple[F, F]],
    sel: tuple[F, F, F, F, F, F],
    slab: tuple[F, F] | None,
) -> LambdaAudit:
    if slab is None:
        return LambdaAudit(False, F(0), None, None, None, None, 0, "missing slab")

    d_poly = ctx.delta4(ctx.vertices["k2"])
    f_poly = ctx.frequency_poly(ctx.vertices["k2"], sel)
    intervals = box + [slab]
    f_beta = bernstein_coefficients(substitute_box(f_poly, intervals), COMMON_DEGREE)
    d_beta = bernstein_coefficients(substitute_box(d_poly, intervals), COMMON_DEGREE)

    lower = F(0)
    upper: F | None = None
    bad_zero = 0
    f_negative = 0
    for index in product(*[range(degree + 1) for degree in COMMON_DEGREE]):
        f_value = f_beta.get(index, F(0))
        d_value = d_beta.get(index, F(0))
        if f_value < 0:
            f_negative += 1
        if d_value > 0:
            bound = f_value / d_value
            if upper is None or bound < upper:
                upper = bound
        elif d_value < 0:
            bound = f_value / d_value
            if bound > lower:
                lower = bound
        elif f_value <= 0:
            bad_zero += 1

    feasible = bad_zero == 0 and upper is not None and lower < upper and upper > 0
    chosen = None
    min_residual = None
    min_index = None
    if feasible:
        chosen = (max(F(0), lower) + upper) / 2
        for index in product(*[range(degree + 1) for degree in COMMON_DEGREE]):
            residual = f_beta.get(index, F(0)) - chosen * d_beta.get(index, F(0))
            if min_residual is None or residual < min_residual:
                min_residual = residual
                min_index = index
    reason = "" if feasible else f"bad_zero={bad_zero}, upper={upper}"
    return LambdaAudit(feasible, lower, upper, chosen, min_residual, min_index, f_negative, reason)


def classify_closure_child(
    box: list[tuple[F, F]],
    max_depth: int,
    use_constrained: bool,
) -> tuple[str, CheckResult, CheckResult, str | None, LambdaAudit | None]:
    ctx = get_ctx()
    hurwitz = ctx.hurwitz_positive_delta4(box)
    if hurwitz.ok:
        selector_name, frequency = first_frequency_certificate(ctx, box, max_depth=max_depth)
        if selector_name is not None:
            return "selector_positive", hurwitz, frequency, selector_name, None
        return "frequency_residual", hurwitz, frequency, None, None

    empty = ctx.hurwitz_empty_delta4(box)
    if empty.ok:
        return "hurwitz_empty", hurwitz, empty, None, None
    if not use_constrained:
        return "hurwitz_mixed", hurwitz, empty, None, None

    last_frequency = empty
    last_audit: LambdaAudit | None = None
    for selector_name, sel in SELECTORS:
        frequency = ctx.frequency_positive(box, sel, max_depth=max_depth)
        if frequency.ok:
            return "selected_leaf_frequency_positive", hurwitz, frequency, selector_name, None
        audit = lambda_audit(ctx, box, sel, frequency.slab)
        if audit.feasible:
            return "selected_leaf_constrained_positive", hurwitz, frequency, selector_name, audit
        last_frequency = frequency
        last_audit = audit
    return "hurwitz_mixed", hurwitz, last_frequency, None, last_audit


def direction_task(task: tuple[int, int, str, str, int, list[tuple[F, F]]]) -> tuple[
    int,
    int,
    str,
    str,
    int,
    list[tuple[F, F]],
    str,
    CheckResult,
    CheckResult,
]:
    task_index, source_row, source_label, direction, side, child = task
    kind, hurwitz, blocker = classify_hurwitz(get_ctx(), child)
    return task_index, source_row, source_label, direction, side, child, kind, hurwitz, blocker


def closure_task(task: tuple[int, int, str, str, int, list[tuple[F, F]], int, bool]) -> tuple[
    int,
    int,
    str,
    str,
    int,
    list[tuple[F, F]],
    str,
    CheckResult,
    CheckResult,
    str | None,
    LambdaAudit | None,
]:
    task_index, source_row, source_label, direction, side, child, max_depth, use_constrained = task
    kind, hurwitz, blocker, selector_name, audit = classify_closure_child(
        child, max_depth=max_depth, use_constrained=use_constrained
    )
    return (
        task_index,
        source_row,
        source_label,
        direction,
        side,
        child,
        kind,
        hurwitz,
        blocker,
        selector_name,
        audit,
    )


def choose_rows(
    residuals: list[tuple[str, list[tuple[F, F]]]], start_row: int, count: int | None, all_rows: bool
) -> tuple[int, list[tuple[str, list[tuple[F, F]]]]]:
    if all_rows:
        return 1, residuals
    if start_row < 1:
        raise ValueError("--start-row is 1-based and must be positive")
    start_index = start_row - 1
    if start_index >= len(residuals):
        raise ValueError(f"--start-row {start_row} is beyond {len(residuals)} residuals")
    if count is None:
        selected = residuals[start_index:]
    else:
        selected = residuals[start_index : start_index + count]
    if not selected:
        raise ValueError("empty row selection")
    return start_row, selected


def output_path(args: argparse.Namespace, start_row: int, selected_count: int) -> Path:
    if args.output is not None:
        return resolve_workspace_path(Path(args.output))
    end_row = start_row + selected_count - 1
    suffix = f"{args.mode}_{args.direction}_rows{start_row}_{end_row}"
    return ROOT / "research_outputs" / f"computation_first_sd14_transition_qbits_000x_r2_server_{suffix}.md"


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def run_pool(
    tasks: list[tuple[Any, ...]],
    fn: Any,
    workers: int,
    progress_every: int,
) -> list[Any]:
    method = "fork" if "fork" in mp.get_all_start_methods() else "spawn"
    results: list[Any] = []
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context(method)) as pool:
        futures = [pool.submit(fn, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if progress_every and (completed % progress_every == 0 or completed == len(tasks)):
                print("PROGRESS", completed, "of", len(tasks), flush=True)
    results.sort(key=lambda item: item[0])
    return results


def audit_text(audit: LambdaAudit | None) -> str:
    if audit is None:
        return ""
    return (
        f"; lambda_feasible={int(audit.feasible)}, lambda=[{audit.lower},{audit.upper}], "
        f"chosen={audit.chosen}, min_residual={audit.min_residual}, "
        f"min_index={audit.min_index}, f_negative={audit.f_negative}, reason={audit.reason!r}"
    )


def result_line(
    label: str,
    kind: str,
    box: list[tuple[F, F]],
    hurwitz: CheckResult,
    blocker: CheckResult,
    selector_name: str | None,
    audit: LambdaAudit | None,
) -> str:
    selector_part = f"; selector={selector_name}" if selector_name is not None else ""
    return (
        f"- `{label}`: `{kind}`{selector_part}; {box_text(box)}; "
        f"H={hurwitz}; B={blocker}{audit_text(audit)}"
    )


def write_direction_report(
    out: Path,
    args: argparse.Namespace,
    start_row: int,
    selected: list[tuple[str, list[tuple[F, F]]]],
    results: list[Any],
) -> None:
    counts_by_direction: dict[str, Counter[str]] = {name: Counter() for name in DIMENSIONS}
    examples: dict[str, list[tuple[int, str, int, str]]] = {name: [] for name in DIMENSIONS}
    for _i, source_row, source_label, direction, side, _child, kind, _h, _b in results:
        counts_by_direction[direction][kind] += 1
        if kind != "hurwitz_mixed" and len(examples[direction]) < 8:
            examples[direction].append((source_row, source_label, side, kind))

    def score(name: str) -> tuple[int, int, int]:
        counts = counts_by_direction[name]
        promoted = counts["hurwitz_positive"] + counts["hurwitz_empty"]
        return promoted, counts["hurwitz_positive"], -counts["hurwitz_mixed"]

    best = max(DIMENSIONS, key=score)
    end_row = start_row + len(selected) - 1
    lines = [
        "# Computation Audit",
        "",
        "Classification: `server-r2-mixed-direction-probe`.",
        "",
        "This is a high-core server runner output for R2 closure-17 mixed residuals.",
        "It is local computation evidence only and should be audited before proof use.",
        "",
        "## Reproducer",
        "",
        "```text",
        (
            f"PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_server_parallel.py "
            f"--mode direction --start-row {start_row} --count {len(selected)} "
            f"--workers {args.workers} --output {display_path(out)}"
        ),
        "```",
        "",
        "## Finite Universe",
        "",
        "```text",
        "closure-17 mixed residuals parsed: 140",
        f"source row range: {start_row}..{end_row}",
        f"source rows selected: {len(selected)}",
        f"directions probed: {len(DIMENSIONS)}",
        f"children per direction: {2 * len(selected)}",
        f"total Hurwitz child classifications: {len(results)}",
        f"workers: {args.workers}",
        "```",
        "",
        "## Direction Counts",
        "",
        "```text",
        "direction positive empty mixed promoted_or_empty",
    ]
    for name in DIMENSIONS:
        counts = counts_by_direction[name]
        promoted = counts["hurwitz_positive"] + counts["hurwitz_empty"]
        lines.append(
            f"{name:>9} {counts['hurwitz_positive']:>8} {counts['hurwitz_empty']:>5} "
            f"{counts['hurwitz_mixed']:>5} {promoted:>17}"
        )
    lines.extend(
        [
            "```",
            "",
            "## Recommendation",
            "",
            f"Best one-step Hurwitz direction by promoted-or-empty count: `{best}`.",
            "",
            "## First Non-Mixed Examples",
            "",
        ]
    )
    for name in DIMENSIONS:
        lines.extend([f"### {name}", ""])
        if examples[name]:
            lines.append("```text")
            for source_row, source_label, side, kind in examples[name]:
                lines.append(f"row={source_row} side={side} kind={kind} label={source_label}")
            lines.append("```")
        else:
            lines.append("No non-mixed child appeared in the first stored examples.")
        lines.append("")

    lines.extend(
        [
            "## Input Rows",
            "",
            "```text",
        ]
    )
    for offset, (label, box) in enumerate(selected, start=start_row):
        lines.append(f"row {offset}: {label}: {box_text(box)}")
    lines.extend(
        [
            "```",
            "",
            "SERVER_R2_MIXED_DIRECTION_DONE output=" + display_path(out),
            "",
        ]
    )
    out.write_text("\n".join(lines), encoding="utf-8")


def write_closure_report(
    out: Path,
    args: argparse.Namespace,
    start_row: int,
    selected: list[tuple[str, list[tuple[F, F]]]],
    results: list[Any],
) -> None:
    counts: Counter[str] = Counter()
    selector_counts: Counter[str] = Counter()
    ledgers: dict[str, list[Any]] = {}
    for row in results:
        kind = row[6]
        selector_name = row[9]
        counts[kind] += 1
        if selector_name is not None:
            selector_counts[selector_name] += 1
        ledgers.setdefault(kind, []).append(row)

    residual_count = counts["frequency_residual"] + counts["hurwitz_mixed"]
    closed_count = len(results) - residual_count
    end_row = start_row + len(selected) - 1
    constrained_text = "enabled" if args.constrained else "disabled"
    lines = [
        "# Computation Audit",
        "",
        "Classification: `server-r2-mixed-closure-runner`.",
        "",
        "This is a high-core server runner output for R2 closure-17 mixed residuals.",
        "It applies one split direction, selector replay, and optionally the",
        "selected-leaf certificate `hatF - lambda*Delta4(k2)>0`.",
        "",
        "It is local computation evidence only: not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.",
        "Have a Computation Auditor review this packet before proof use.",
        "",
        "## Reproducer",
        "",
        "```text",
        (
            f"PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_server_parallel.py "
            f"--mode closure --direction {args.direction} --start-row {start_row} "
            f"--count {len(selected)} --workers {args.workers} --max-depth {args.max_depth} "
            f"{'--constrained' if args.constrained else '--no-constrained'} "
            f"--output {display_path(out)}"
        ),
        "```",
        "",
        "## Finite Universe",
        "",
        "```text",
        "closure-17 mixed residuals parsed: 140",
        f"source row range: {start_row}..{end_row}",
        f"source rows selected: {len(selected)}",
        f"split direction: {args.direction}",
        f"children checked: {len(results)}",
        f"max frequency depth: {args.max_depth}",
        f"selected-leaf constrained audit: {constrained_text}",
        f"workers: {args.workers}",
        "```",
        "",
        "## Counts",
        "",
        "```text",
    ]
    for key in [
        "selector_positive",
        "selected_leaf_frequency_positive",
        "selected_leaf_constrained_positive",
        "frequency_residual",
        "hurwitz_empty",
        "hurwitz_mixed",
    ]:
        lines.append(f"{key}: {counts[key]}")
    lines.extend(
        [
            f"closed_or_empty_children: {closed_count}",
            f"residual_children: {residual_count}",
            "```",
            "",
            "## Selector Counts",
            "",
            "```text",
        ]
    )
    if selector_counts:
        for name in sorted(selector_counts):
            lines.append(f"{name}: {selector_counts[name]}")
    else:
        lines.append("NONE")
    lines.extend(["```", ""])

    ledger_order = [
        "selector_positive",
        "selected_leaf_frequency_positive",
        "selected_leaf_constrained_positive",
        "frequency_residual",
        "hurwitz_empty",
        "hurwitz_mixed",
    ]
    for kind in ledger_order:
        rows = ledgers.get(kind, [])
        title = kind.replace("_", " ").title()
        lines.extend([f"## {title} Ledger", ""])
        if rows:
            lines.append("```text")
            for (
                _index,
                source_row,
                source_label,
                direction,
                side,
                box,
                row_kind,
                hurwitz,
                blocker,
                selector_name,
                audit,
            ) in rows:
                label = f"row{source_row}:{source_label}_{direction}{side}"
                lines.append(result_line(label, row_kind, box, hurwitz, blocker, selector_name, audit))
            lines.append("```")
        else:
            lines.append(f"No `{kind}` child appears in this run.")
        lines.append("")

    lines.extend(
        [
            "SERVER_R2_MIXED_CLOSURE_DONE output=" + display_path(out),
            "",
        ]
    )
    out.write_text("\n".join(lines), encoding="utf-8")


def build_direction_tasks(
    selected: list[tuple[str, list[tuple[F, F]]]], start_row: int
) -> list[tuple[int, int, str, str, int, list[tuple[F, F]]]]:
    tasks = []
    task_index = 0
    for source_row, (label, box) in enumerate(selected, start=start_row):
        for direction, dim in DIMENSIONS.items():
            for side, child in split_dim(box, dim):
                task_index += 1
                tasks.append((task_index, source_row, label, direction, side, child))
    return tasks


def build_closure_tasks(
    selected: list[tuple[str, list[tuple[F, F]]]], start_row: int, args: argparse.Namespace
) -> list[tuple[int, int, str, str, int, list[tuple[F, F]], int, bool]]:
    dim = DIMENSIONS[args.direction]
    tasks = []
    task_index = 0
    for source_row, (label, box) in enumerate(selected, start=start_row):
        for side, child in split_dim(box, dim):
            task_index += 1
            tasks.append(
                (task_index, source_row, label, args.direction, side, child, args.max_depth, args.constrained)
            )
    return tasks


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "High-core R2 closure-17 mixed residual runner. Run from the RSPR "
            "workspace root, e.g. python3 research_outputs/run_r2_server_parallel.py --all --workers 120"
        )
    )
    parser.add_argument("--mode", choices=["direction", "closure"], default="closure")
    parser.add_argument("--direction", choices=list(DIMENSIONS), default="q1")
    parser.add_argument("--start-row", type=int, default=41, help="1-based closure-17 residual row")
    parser.add_argument("--count", type=int, default=100, help="number of source rows to process")
    parser.add_argument("--all", action="store_true", help="process all 140 closure-17 mixed residual rows")
    parser.add_argument("--workers", type=int, default=worker_count_default())
    parser.add_argument("--max-depth", type=int, default=24)
    parser.add_argument("--ledger", type=Path, default=LEDGER)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--progress-every", type=int, default=10)
    parser.add_argument(
        "--constrained",
        dest="constrained",
        action="store_true",
        help="try selected-leaf hatF-lambda*Delta4(k2) certificates on Hurwitz-mixed children",
    )
    parser.add_argument(
        "--no-constrained",
        dest="constrained",
        action="store_false",
        help="skip selected-leaf constrained certificates",
    )
    parser.set_defaults(constrained=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    residuals = closure17_mixed_residuals(args.ledger)
    start_row, selected = choose_rows(residuals, args.start_row, args.count, args.all)
    out = output_path(args, start_row, len(selected))
    out.parent.mkdir(parents=True, exist_ok=True)

    if args.mode == "direction":
        tasks = build_direction_tasks(selected, start_row)
        print(
            "SERVER_R2_DIRECTION_TASKS",
            len(tasks),
            "rows",
            f"{start_row}-{start_row + len(selected) - 1}",
            "workers",
            args.workers,
            flush=True,
        )
        results = run_pool(tasks, direction_task, args.workers, args.progress_every)
        write_direction_report(out, args, start_row, selected, results)
        print("SERVER_R2_MIXED_DIRECTION_DONE", f"output={out}", flush=True)
    else:
        tasks = build_closure_tasks(selected, start_row, args)
        print(
            "SERVER_R2_CLOSURE_TASKS",
            len(tasks),
            "rows",
            f"{start_row}-{start_row + len(selected) - 1}",
            "direction",
            args.direction,
            "workers",
            args.workers,
            "constrained",
            int(args.constrained),
            flush=True,
        )
        results = run_pool(tasks, closure_task, args.workers, args.progress_every)
        write_closure_report(out, args, start_row, selected, results)
        print("SERVER_R2_MIXED_CLOSURE_DONE", f"output={out}", flush=True)


if __name__ == "__main__":
    main()
