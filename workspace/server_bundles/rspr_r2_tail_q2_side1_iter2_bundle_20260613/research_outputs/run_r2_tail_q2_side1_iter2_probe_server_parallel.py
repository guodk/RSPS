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

DEFAULT_INPUTS = [
    Path(
        "research_outputs/"
        "computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md"
    ),
]

_WORKER_CTX: RSPRContext | None = None


@dataclass(frozen=True)
class ResidualInput:
    serial: int
    residual_kind: str
    label: str
    box: list[tuple[F, F]]
    source: str
    source_line: int
    upstream_direction: str | None = None
    upstream_side: int | None = None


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


def resolve_workspace_path(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_fraction(text: str) -> F:
    return F(text.strip())


def parse_interval(line: str, name: str) -> tuple[F, F]:
    match = re.search(rf"{name}=\[([^,\]]+),([^\]]+)\]", line)
    if match is None:
        raise ValueError(f"missing {name} interval in line: {line}")
    return parse_fraction(match.group(1)), parse_fraction(match.group(2))


def parse_residual_line(line: str) -> tuple[str, str, list[tuple[F, F]], str | None, int | None] | None:
    match = re.match(r"- (?:(MIXED|FREQ) )?`([^`]+)`: `([^`]+)`", line)
    if match is None:
        return None
    ledger_prefix, label, row_kind = match.groups()
    if row_kind not in {"hurwitz_mixed", "frequency_residual"}:
        return None
    residual_kind = "mixed" if row_kind == "hurwitz_mixed" else "frequency"
    if ledger_prefix == "MIXED":
        residual_kind = "mixed"
    elif ledger_prefix == "FREQ":
        residual_kind = "frequency"
    direction_match = re.search(r"; direction=([^;]+); side=([01])", line)
    upstream_direction = direction_match.group(1) if direction_match is not None else None
    upstream_side = int(direction_match.group(2)) if direction_match is not None else None
    return (
        residual_kind,
        label,
        [
            ALPHA,
            parse_interval(line, "q1"),
            parse_interval(line, "q2"),
            parse_interval(line, "q3"),
            parse_interval(line, "q5"),
            parse_interval(line, "h4"),
        ],
        upstream_direction,
        upstream_side,
    )


def load_residual_inputs(
    paths: list[Path], source_direction: str | None, source_side: int | None
) -> list[ResidualInput]:
    rows: list[ResidualInput] = []
    serial = 0
    for path in paths:
        full = resolve_workspace_path(path)
        text = full.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), start=1):
            parsed = parse_residual_line(line)
            if parsed is None:
                continue
            residual_kind, label, box, upstream_direction, upstream_side = parsed
            if source_direction is not None and upstream_direction != source_direction:
                continue
            if source_side is not None and upstream_side != source_side:
                continue
            serial += 1
            rows.append(
                ResidualInput(
                    serial=serial,
                    residual_kind=residual_kind,
                    label=label,
                    box=box,
                    source=str(path),
                    source_line=line_no,
                    upstream_direction=upstream_direction,
                    upstream_side=upstream_side,
                )
            )
    return rows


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


def classify_box(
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


def depth_task(task: tuple[int, ResidualInput, int, bool]) -> tuple[Any, ...]:
    task_index, item, max_depth, use_constrained = task
    kind, hurwitz, blocker, selector_name, audit = classify_box(item.box, max_depth, use_constrained)
    return task_index, item, "none", -1, item.box, kind, hurwitz, blocker, selector_name, audit


def split_task(task: tuple[int, ResidualInput, str, int, list[tuple[F, F]], int, bool]) -> tuple[Any, ...]:
    task_index, item, direction, side, child, max_depth, use_constrained = task
    kind, hurwitz, blocker, selector_name, audit = classify_box(child, max_depth, use_constrained)
    return task_index, item, direction, side, child, kind, hurwitz, blocker, selector_name, audit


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


def result_line(row: tuple[Any, ...]) -> str:
    _index, item, direction, side, box, kind, hurwitz, blocker, selector_name, audit = row
    selector_part = f"; selector={selector_name}" if selector_name is not None else ""
    side_part = "" if side == -1 else f"; direction={direction}; side={side}"
    upstream_part = ""
    if item.upstream_direction is not None and item.upstream_side is not None:
        upstream_part = f"; upstream_direction={item.upstream_direction}; upstream_side={item.upstream_side}"
    label = f"{item.residual_kind}{item.serial:03d}:{item.label}"
    return (
        f"- `{label}`: `{kind}`{side_part}{selector_part}{upstream_part}; source={item.source}:{item.source_line}; "
        f"{box_text(box)}; H={hurwitz}; B={blocker}{audit_text(audit)}"
    )


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def selected_inputs(all_inputs: list[ResidualInput], mode: str, limit: int | None) -> list[ResidualInput]:
    if mode.startswith("mixed"):
        items = [row for row in all_inputs if row.residual_kind == "mixed"]
    elif mode.startswith("frequency"):
        items = [row for row in all_inputs if row.residual_kind == "frequency"]
    else:
        raise ValueError(f"unknown mode {mode}")
    return items if limit is None else items[:limit]


def selected_directions(direction: str) -> list[str]:
    return list(DIMENSIONS) if direction == "all" else [direction]


def build_split_tasks(
    items: list[ResidualInput], directions: list[str], args: argparse.Namespace
) -> list[tuple[int, ResidualInput, str, int, list[tuple[F, F]], int, bool]]:
    tasks = []
    task_index = 0
    for item in items:
        for direction in directions:
            dim = DIMENSIONS[direction]
            for side, child in split_dim(item.box, dim):
                task_index += 1
                tasks.append((task_index, item, direction, side, child, args.max_depth, args.constrained))
    return tasks


def build_depth_tasks(
    items: list[ResidualInput], args: argparse.Namespace
) -> list[tuple[int, ResidualInput, int, bool]]:
    return [(index, item, args.max_depth, args.constrained) for index, item in enumerate(items, start=1)]


def output_path(args: argparse.Namespace) -> Path:
    if args.output is not None:
        return resolve_workspace_path(args.output)
    mode = args.mode.replace("-", "_")
    direction = args.direction.replace("-", "_")
    return ROOT / "research_outputs" / (
        f"computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_{mode}_{direction}.md"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    input_paths: list[Path],
    all_inputs: list[ResidualInput],
    items: list[ResidualInput],
    directions: list[str],
    results: list[Any],
) -> None:
    counts = Counter(row[5] for row in results)
    selector_counts = Counter(row[8] for row in results if row[8] is not None)
    input_counts = Counter(row.residual_kind for row in all_inputs)
    selected_counts = Counter(row.residual_kind for row in items)
    direction_counts: dict[str, Counter[str]] = {name: Counter() for name in directions}
    for row in results:
        direction = row[2]
        if direction != "none":
            direction_counts[direction][row[5]] += 1

    residual_count = counts["frequency_residual"] + counts["hurwitz_mixed"]
    closed_count = len(results) - residual_count
    constrained_text = "enabled" if args.constrained else "disabled"
    lines = [
        "# Computation Audit",
        "",
        "Classification: `server-r2-frequency-tail-q2-side1-iter2-probe`.",
        "",
        "This is a high-core server runner output for the audited closure-17",
        "R2 q1-shard frequency-tail residual children left by the audited",
        "q2 side-1 branch of the depth40 q2-side1 packet. It is local",
        "computation evidence only and needs a fresh Computation Auditor",
        "review before proof use.",
        "",
        "It is not a global proof, not a counterexample, not a no-common-`P^5`",
        "obstruction, and not branch exhaustion.",
        "",
        "## Reproducer",
        "",
        "```text",
        (
            f"PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py "
            f"--mode {args.mode} --direction {args.direction} --workers {args.workers} "
            f"--max-depth {args.max_depth} "
            f"--source-direction {args.source_direction} --source-side {args.source_side} "
            f"{'--constrained' if args.constrained else '--no-constrained'} "
            f"--output {display_path(out)}"
        ),
        "```",
        "",
        "## Inputs",
        "",
    ]
    for path in input_paths:
        lines.append(f"- `{path}`")
    lines.extend(
        [
            "",
            "## Finite Universe",
            "",
            "```text",
            f"source direction filter: {args.source_direction}",
            f"source side filter: {args.source_side}",
            f"input residual children parsed: {len(all_inputs)}",
            f"input mixed residual children: {input_counts['mixed']}",
            f"input frequency residual children: {input_counts['frequency']}",
            f"mode: {args.mode}",
            f"selected mixed residual children: {selected_counts['mixed']}",
            f"selected frequency residual children: {selected_counts['frequency']}",
            f"directions: {','.join(directions)}",
            f"tasks checked: {len(results)}",
            f"max frequency depth: {args.max_depth}",
            f"selected-leaf constrained audit: {constrained_text}",
            f"workers: {args.workers}",
            "```",
            "",
            "## Counts",
            "",
            "```text",
        ]
    )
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
        ]
    )

    if direction_counts:
        lines.extend(["## Direction Counts", "", "```text"])
        lines.append("direction selector selected_leaf_freq selected_leaf_constrained freq_residual empty mixed closed residual")
        for direction in directions:
            c = direction_counts[direction]
            residual = c["frequency_residual"] + c["hurwitz_mixed"]
            closed = sum(c.values()) - residual
            lines.append(
                f"{direction:>9} {c['selector_positive']:>8} "
                f"{c['selected_leaf_frequency_positive']:>18} "
                f"{c['selected_leaf_constrained_positive']:>25} "
                f"{c['frequency_residual']:>13} {c['hurwitz_empty']:>5} "
                f"{c['hurwitz_mixed']:>5} {closed:>6} {residual:>8}"
            )
        best = max(directions, key=lambda d: (sum(direction_counts[d].values()) - direction_counts[d]["frequency_residual"] - direction_counts[d]["hurwitz_mixed"], -direction_counts[d]["hurwitz_mixed"]))
        lines.extend(["```", "", "## Recommendation", "", f"Best direction by closed-child count in this packet: `{best}`.", ""])

    lines.extend(["## Selector Counts", "", "```text"])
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
        rows = [row for row in results if row[5] == kind]
        title = kind.replace("_", " ").title()
        lines.extend([f"## {title} Ledger", ""])
        if rows:
            lines.append("```text")
            for row in rows:
                lines.append(result_line(row))
            lines.append("```")
        else:
            lines.append(f"No `{kind}` child appears in this run.")
        lines.append("")

    lines.extend(
        [
            "SERVER_R2_TAIL_Q2_SIDE1_ITER2_DONE output=" + display_path(out),
            "",
        ]
    )
    out.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="High-core probe for the R2 closure-17 q2 side-1 frequency tail.")
    parser.add_argument(
        "--mode",
        choices=["mixed-direction-closure", "mixed-closure", "frequency-depth", "frequency-split"],
        default="mixed-direction-closure",
    )
    parser.add_argument("--direction", choices=["all", *DIMENSIONS.keys()], default="all")
    parser.add_argument("--workers", type=int, default=worker_count_default())
    parser.add_argument("--max-depth", type=int, default=40)
    parser.add_argument("--source-direction", choices=[*DIMENSIONS.keys()], default="q2")
    parser.add_argument("--source-side", type=int, choices=[0, 1], default=1)
    parser.add_argument("--input", action="append", type=Path, default=[])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--progress-every", type=int, default=10)
    parser.add_argument("--limit", type=int, help="debug only: process the first N selected residual children")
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
    input_paths = args.input or DEFAULT_INPUTS
    all_inputs = load_residual_inputs(input_paths, args.source_direction, args.source_side)
    items = selected_inputs(all_inputs, args.mode, args.limit)
    directions = [] if args.mode == "frequency-depth" else selected_directions(args.direction)
    out = output_path(args)
    out.parent.mkdir(parents=True, exist_ok=True)

    if args.mode == "frequency-depth":
        tasks = build_depth_tasks(items, args)
        print(
            "SERVER_R2_TAIL_Q2_SIDE1_ITER2_FREQUENCY_DEPTH_TASKS",
            len(tasks),
            "workers",
            args.workers,
            "max_depth",
            args.max_depth,
            flush=True,
        )
        results = run_pool(tasks, depth_task, args.workers, args.progress_every)
    else:
        tasks = build_split_tasks(items, directions, args)
        print(
            "SERVER_R2_TAIL_Q2_SIDE1_ITER2_SPLIT_TASKS",
            len(tasks),
            "mode",
            args.mode,
            "directions",
            ",".join(directions),
            "workers",
            args.workers,
            "max_depth",
            args.max_depth,
            "constrained",
            int(args.constrained),
            flush=True,
        )
        results = run_pool(tasks, split_task, args.workers, args.progress_every)

    write_report(out, args, input_paths, all_inputs, items, directions, results)
    print("SERVER_R2_TAIL_Q2_SIDE1_ITER2_DONE", f"output={out}", flush=True)


if __name__ == "__main__":
    main()
