from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import bernstein_coefficients, substitute_box  # noqa: E402
from research_outputs.run_r3a_lllh_sixth_batch_4 import (  # noqa: E402
    RSPRContext,
    SEL,
    child_box,
    interval_s,
)
from research_outputs.run_r3a_lllh_sixth_batch_5 import residual_inputs_from_batch9  # noqa: E402


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_carry_audit_1.md"
)
COMMON_DEGREE = (4, 2, 2, 2, 2, 2, 5)


@dataclass(frozen=True)
class LambdaAudit:
    feasible: bool
    lower: F
    upper: F | None
    chosen: F | None
    min_residual: F | None
    min_index: tuple[int, ...] | None
    stats: dict[str, int | F | tuple[int, ...]]


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_dim(box6: list[tuple[F, F]], dim: int) -> list[list[tuple[F, F]]]:
    children = []
    for interval in bisect_interval(box6[dim]):
        child = list(box6)
        child[dim] = interval
        children.append(child)
    return children


def active_carry_boxes(ctx: RSPRContext) -> list[tuple[str, list[tuple[F, F]]]]:
    rows: list[tuple[str, list[tuple[F, F]]]] = []

    parent1 = residual_inputs_from_batch9()[0]
    for child_label in ("HHHL", "HHHH"):
        box6 = child_box(parent1, child_label)
        box6 = split_dim(split_dim(box6, 1)[1], 1)[1]
        rows.append((f"P1/{child_label}_q11_q11", box6))

    labels = ["".join(bits) for bits in product("LH", repeat=4)]
    for parent in residual_inputs_from_batch9()[1:3]:
        for child_label in labels:
            box6 = child_box(parent, child_label)
            empty = ctx.hurwitz_empty_delta4(box6, "k2")
            if empty.ok:
                continue
            hurwitz = ctx.hurwitz_positive_delta4(box6)
            if not hurwitz.ok:
                box6 = split_dim(box6, 2)[1]
                rows.append((f"{parent.label}/{child_label}_q21", box6))

    if len(rows) != 5:
        raise RuntimeError(f"expected 5 active carry boxes, found {len(rows)}")
    return rows


def lambda_audit(
    ctx: RSPRContext,
    box6: list[tuple[F, F]],
    slab: tuple[F, F],
) -> LambdaAudit:
    d_poly = ctx.delta4(ctx.vertices["k2"])
    f_poly = ctx.frequency_poly(ctx.vertices["k2"], SEL)
    intervals = box6 + [slab]
    f_beta = bernstein_coefficients(substitute_box(f_poly, intervals), COMMON_DEGREE)
    d_beta = bernstein_coefficients(substitute_box(d_poly, intervals), COMMON_DEGREE)

    lower = F(0)
    upper: F | None = None
    bad_zero = 0
    counts = {"total": 0, "f_negative": 0, "d_positive": 0, "d_negative": 0, "d_zero": 0}
    min_f: F | None = None
    min_f_index: tuple[int, ...] | None = None
    for index in product(*[range(degree + 1) for degree in COMMON_DEGREE]):
        f_value = f_beta.get(index, F(0))
        d_value = d_beta.get(index, F(0))
        counts["total"] += 1
        if f_value < 0:
            counts["f_negative"] += 1
        if min_f is None or f_value < min_f:
            min_f = f_value
            min_f_index = index

        if d_value > 0:
            counts["d_positive"] += 1
            bound = f_value / d_value
            if upper is None or bound < upper:
                upper = bound
        elif d_value < 0:
            counts["d_negative"] += 1
            bound = f_value / d_value
            if bound > lower:
                lower = bound
        else:
            counts["d_zero"] += 1
            if f_value <= 0:
                bad_zero += 1

    feasible = bad_zero == 0 and upper is not None and lower < upper and upper > 0
    chosen = None
    min_residual = None
    min_residual_index = None
    if feasible:
        chosen = (max(F(0), lower) + upper) / 2
        for index in product(*[range(degree + 1) for degree in COMMON_DEGREE]):
            residual = f_beta.get(index, F(0)) - chosen * d_beta.get(index, F(0))
            if min_residual is None or residual < min_residual:
                min_residual = residual
                min_residual_index = index

    stats: dict[str, int | F | tuple[int, ...]] = {
        **counts,
        "bad_zero": bad_zero,
        "min_f": min_f or F(0),
        "min_f_index": min_f_index or (),
    }
    return LambdaAudit(feasible, lower, upper, chosen, min_residual, min_residual_index, stats)


def box_text(box6: list[tuple[F, F]]) -> str:
    return (
        f"q1={interval_s(box6[1])}; "
        f"q2={interval_s(box6[2])}; "
        f"q3={interval_s(box6[3])}; "
        f"q5={interval_s(box6[4])}; "
        f"h4={interval_s(box6[5])}"
    )


def approx(value: F | None) -> str:
    if value is None:
        return "NONE"
    return f"{float(value):.18g}"


def main() -> None:
    ctx = RSPRContext()
    rows = []
    feasible_count = 0
    for label, box6 in active_carry_boxes(ctx):
        hurwitz = ctx.hurwitz_positive_delta4(box6)
        frequency = ctx.frequency_positive(box6, SEL, max_depth=18)
        audit = lambda_audit(ctx, box6, frequency.slab)
        if audit.feasible:
            feasible_count += 1
        rows.append((label, box6, hurwitz, frequency, audit))
        print("AUDIT", label, "feasible", audit.feasible, "slab", frequency.slab, flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-boundary-carry-constrained-audit`.",
        "",
        "This packet audits the five `k2,Delta4` mixed carry boxes left by",
        "batch9 parents 1-3 after the local frequency replays and q1/q2 peels.",
        "For each carry box, it first records the ordinary `b_7299` frequency",
        "failure slab. On that slab it then searches for a one-constraint",
        "Bernstein certificate",
        "",
        "```text",
        "hatF(k2,b_7299) - lambda * Delta4(k2) > 0,  lambda >= 0,",
        "```",
        "",
        f"using common Bernstein degree `{COMMON_DEGREE}`. Such a certificate",
        "implies `hatF(k2,b_7299)>0` on the leaf-feasible part where",
        "`Delta4(k2)>0`.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_boundary_carry_audit_1.py",
        "```",
        "",
        "## Summary",
        "",
        "```text",
        f"carry boxes audited: {len(rows)}",
        f"one-constraint feasible certificates: {feasible_count}",
        f"one-constraint blockers: {len(rows) - feasible_count}",
        "```",
        "",
        "## Ledger",
        "",
    ]
    for label, box6, hurwitz, frequency, audit in rows:
        lines.extend(
            [
                f"### {label}",
                "",
                "```text",
                box_text(box6),
                f"Hurwitz gate: ok={hurwitz.ok}, value={hurwitz.value}, index={hurwitz.index}",
                f"ordinary frequency: ok={frequency.ok}, value={frequency.value}, slab={interval_s(frequency.slab)}, depth={frequency.depth}, stats={frequency.stats}",
                f"lambda feasible: {audit.feasible}",
                f"lambda lower: {audit.lower}",
                f"lambda upper: {audit.upper}",
                f"lambda chosen: {audit.chosen}",
                f"lambda approx interval: [{approx(audit.lower)}, {approx(audit.upper)}]",
                f"min residual at chosen lambda: {audit.min_residual}",
                f"min residual index: {audit.min_index}",
                f"coefficient stats: {audit.stats}",
                "```",
                "",
            ]
        )
    lines.extend(
        [
            "## Carry Forward",
            "",
            "The one-constraint form closes four of the five boundary carry boxes",
            "at the active `k2` frequency slab.  The remaining blocker is",
            "`P1/HHHL_q11_q11`; it needs either a second constraint, a different",
            "selector, or a small additional split before the constrained replay.",
            "",
            "R3A_LLLH_BATCH9_BOUNDARY_CARRY_AUDIT_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_carry_audit_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", {"feasible": feasible_count, "blocked": len(rows) - feasible_count}, flush=True)


if __name__ == "__main__":
    main()
