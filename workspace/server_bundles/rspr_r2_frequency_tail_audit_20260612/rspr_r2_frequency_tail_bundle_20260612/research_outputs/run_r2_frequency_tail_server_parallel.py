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
DEFAULT_INPUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md"
)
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
class TailInput:
    serial: int
    label: str
    box: list[tuple[F, F]]
    source: str
    source_line: int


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


def parse_tail_line(line: str) -> tuple[str, list[tuple[F, F]]] | None:
    match = re.match(r"- `([^`]+)`: `frequency_residual`; direction=q1; side=1;", line)
    if match is None:
        return None
    label = match.group(1)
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


def load_tail_inputs(path: Path, limit: int | None) -> list[TailInput]:
    full = resolve_workspace_path(path)
    rows: list[TailInput] = []
    for line_no, line in enumerate(full.read_text(encoding="utf-8").splitlines(), start=1):
        parsed = parse_tail_line(line)
        if parsed is None:
            continue
        label, box = parsed
        rows.append(TailInput(len(rows) + 1, label, box, str(path), line_no))
        if limit is not None and len(rows) >= limit:
            break
    if not rows:
        raise RuntimeError(f"no q1 side-1 frequency residual inputs found in {full}")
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


def q1_subbox(box: list[tuple[F, F]], index: int, total: int) -> list[tuple[F, F]]:
    left, right = box[1]
    width = (right - left) / total
    child = list(box)
    child[1] = (left + index * width, left + (index + 1) * width)
    return child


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
    for coeff_index in product(*[range(degree + 1) for degree in COMMON_DEGREE]):
        f_value = f_beta.get(coeff_index, F(0))
        d_value = d_beta.get(coeff_index, F(0))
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
        for coeff_index in product(*[range(degree + 1) for degree in COMMON_DEGREE]):
            residual = f_beta.get(coeff_index, F(0)) - chosen * d_beta.get(coeff_index, F(0))
            if min_residual is None or residual < min_residual:
                min_residual = residual
                min_index = coeff_index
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


def task_fn(task: tuple[int, TailInput, int, int, int, bool]) -> tuple[Any, ...]:
    task_index, item, child_index, total, max_depth, use_constrained = task
    box = q1_subbox(item.box, child_index, total)
    kind, hurwitz, blocker, selector_name, audit = classify_box(box, max_depth, use_constrained)
    return task_index, item, child_index, total, box, kind, hurwitz, blocker, selector_name, audit


def run_pool(
    tasks: list[tuple[Any, ...]],
    workers: int,
    progress_every: int,
) -> list[Any]:
    method = "fork" if "fork" in mp.get_all_start_methods() else "spawn"
    results: list[Any] = []
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context(method)) as pool:
        futures = [pool.submit(task_fn, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if progress_every and (completed % progress_every == 0 or completed == len(tasks)):
                print("PROGRESS", completed, "of", len(tasks), flush=True)
    results.sort(key=lambda row: row[0])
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
    _task_index, item, child_index, total, box, kind, hurwitz, blocker, selector_name, audit = row
    selector_part = f"; selector={selector_name}" if selector_name is not None else ""
    return (
        f"- `tail{item.serial:02d}:{item.label}:q1leaf{child_index}_of_{total}`: `{kind}`"
        f"{selector_part}; source={item.source}:{item.source_line}; {box_text(box)}; "
        f"H={hurwitz}; B={blocker}{audit_text(audit)}"
    )


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def output_path(args: argparse.Namespace) -> Path:
    if args.output is not None:
        return resolve_workspace_path(args.output)
    return ROOT / "research_outputs" / (
        f"computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels{args.levels}_depth{args.max_depth}.md"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    inputs: list[TailInput],
    results: list[Any],
) -> None:
    counts = Counter(row[5] for row in results)
    selector_counts = Counter(row[8] for row in results if row[8] is not None)
    residual_count = counts["frequency_residual"] + counts["hurwitz_mixed"]
    closed_count = len(results) - residual_count
    total = 2**args.levels
    constrained_text = "enabled" if args.constrained else "disabled"
    lines = [
        "# Computation Audit",
        "",
        "Classification: `server-r2-frequency-tail-q1-runner`.",
        "",
        "This is a high-core server runner output for the four audited q1 side-1",
        "frequency residual children. It uniformly subdivides only q1 and replays",
        "the exact Bernstein selector tests.",
        "",
        "It is local computation evidence only: not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.",
        "Have a Computation Auditor review this packet before proof use.",
        "",
        "## Reproducer",
        "",
        "```text",
        (
            f"PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_frequency_tail_server_parallel.py "
            f"--input {args.input} --levels {args.levels} --workers {args.workers} "
            f"--max-depth {args.max_depth} "
            f"{'--constrained' if args.constrained else '--no-constrained'} "
            f"--output {display_path(out)}"
        ),
        "```",
        "",
        "## Finite Universe",
        "",
        "```text",
        f"input file: {args.input}",
        f"q1 side-1 frequency residual parents parsed: {len(inputs)}",
        f"q1 subdivision levels: {args.levels}",
        f"q1 leaves per parent: {total}",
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

    for item in inputs:
        parent_rows = [row for row in results if row[1].serial == item.serial]
        c = Counter(row[5] for row in parent_rows)
        residual = c["frequency_residual"] + c["hurwitz_mixed"]
        closed = len(parent_rows) - residual
        lines.extend(
            [
                f"## Parent {item.serial}",
                "",
                "```text",
                f"label: {item.label}",
                f"source: {item.source}:{item.source_line}",
                f"closed_or_empty_children: {closed}",
                f"residual_children: {residual}",
                f"selector_positive: {c['selector_positive']}",
                f"selected_leaf_constrained_positive: {c['selected_leaf_constrained_positive']}",
                f"frequency_residual: {c['frequency_residual']}",
                f"hurwitz_mixed: {c['hurwitz_mixed']}",
                "```",
                "",
            ]
        )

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

    lines.extend(["SERVER_R2_FREQUENCY_TAIL_DONE output=" + display_path(out), ""])
    out.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="High-core q1 subdivision runner for the remaining R2 frequency tail.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--levels", type=int, default=10, help="uniform q1 subdivision depth; tasks = parents * 2^levels")
    parser.add_argument("--workers", type=int, default=worker_count_default())
    parser.add_argument("--max-depth", type=int, default=32)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--progress-every", type=int, default=100)
    parser.add_argument("--limit", type=int, help="debug only: process first N q1 side-1 parents")
    parser.add_argument("--constrained", dest="constrained", action="store_true")
    parser.add_argument("--no-constrained", dest="constrained", action="store_false")
    parser.set_defaults(constrained=True)
    args = parser.parse_args()
    if args.levels < 0:
        raise ValueError("--levels must be nonnegative")
    return args


def main() -> None:
    args = parse_args()
    inputs = load_tail_inputs(args.input, args.limit)
    total = 2**args.levels
    tasks: list[tuple[Any, ...]] = []
    task_index = 0
    for item in inputs:
        for child_index in range(total):
            task_index += 1
            tasks.append((task_index, item, child_index, total, args.max_depth, args.constrained))

    out = output_path(args)
    out.parent.mkdir(parents=True, exist_ok=True)
    print(
        "SERVER_R2_FREQUENCY_TAIL_TASKS",
        len(tasks),
        "parents",
        len(inputs),
        "levels",
        args.levels,
        "workers",
        args.workers,
        "max_depth",
        args.max_depth,
        flush=True,
    )
    results = run_pool(tasks, args.workers, args.progress_every)
    write_report(out, args, inputs, results)
    print("SERVER_R2_FREQUENCY_TAIL_DONE", f"output={out}", flush=True)


if __name__ == "__main__":
    main()
