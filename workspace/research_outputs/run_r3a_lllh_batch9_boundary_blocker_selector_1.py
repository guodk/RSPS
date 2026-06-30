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
    child_box,
    interval_s,
)
from research_outputs.run_r3a_lllh_sixth_batch_5 import residual_inputs_from_batch9  # noqa: E402


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_blocker_selector_1.md"
)
COMMON_DEGREE = (4, 2, 2, 2, 2, 2, 5)
SEL_R2_PERTURB = (
    F(1),
    F(37599629, 5000),
    F(200199547, 20000),
    F(100100999, 10000),
    F(729900183, 100000),
    F(89999101, 1000000000),
)


@dataclass(frozen=True)
class LambdaAudit:
    feasible: bool
    lower: F
    upper: F | None
    chosen: F | None
    min_residual: F | None
    min_index: tuple[int, ...] | None
    f_negative: int
    d_positive: int
    d_negative: int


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


def blocker_box() -> list[tuple[F, F]]:
    parent1 = residual_inputs_from_batch9()[0]
    box6 = child_box(parent1, "HHHL")
    return split_dim(split_dim(box6, 1)[1], 1)[1]


def lambda_audit(
    ctx: RSPRContext,
    box6: list[tuple[F, F]],
    selector: tuple[F, F, F, F, F, F],
    slab: tuple[F, F],
) -> LambdaAudit:
    d_poly = ctx.delta4(ctx.vertices["k2"])
    f_poly = ctx.frequency_poly(ctx.vertices["k2"], selector)
    intervals = box6 + [slab]
    f_beta = bernstein_coefficients(substitute_box(f_poly, intervals), COMMON_DEGREE)
    d_beta = bernstein_coefficients(substitute_box(d_poly, intervals), COMMON_DEGREE)

    lower = F(0)
    upper: F | None = None
    bad_zero = 0
    f_negative = d_positive = d_negative = 0
    for index in product(*[range(degree + 1) for degree in COMMON_DEGREE]):
        f_value = f_beta.get(index, F(0))
        d_value = d_beta.get(index, F(0))
        if f_value < 0:
            f_negative += 1
        if d_value > 0:
            d_positive += 1
            bound = f_value / d_value
            if upper is None or bound < upper:
                upper = bound
        elif d_value < 0:
            d_negative += 1
            bound = f_value / d_value
            if bound > lower:
                lower = bound
        else:
            if f_value <= 0:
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
    return LambdaAudit(feasible, lower, upper, chosen, min_residual, min_index, f_negative, d_positive, d_negative)


def selector_hurwitz(selector: tuple[F, F, F, F, F, F]) -> tuple[F, F, F, F, F]:
    _lead, a1, a2, a3, a4, a5 = selector
    delta1 = a1
    delta2 = a1 * a2 - a3
    delta3 = a1 * a2 * a3 - a1 * a1 * a4 - a3 * a3 + a1 * a5
    delta4 = (
        a1 * a2 * a3 * a4
        - a1 * a2 * a2 * a5
        + a2 * a3 * a5
        - a1 * a1 * a4 * a4
        - a3 * a3 * a4
        + 2 * a1 * a4 * a5
        - a5 * a5
    )
    delta5 = a5 * delta4
    return delta1, delta2, delta3, delta4, delta5


def box_text(box6: list[tuple[F, F]]) -> str:
    return (
        f"q1={interval_s(box6[1])}; "
        f"q2={interval_s(box6[2])}; "
        f"q3={interval_s(box6[3])}; "
        f"q5={interval_s(box6[4])}; "
        f"h4={interval_s(box6[5])}"
    )


def main() -> None:
    ctx = RSPRContext()
    box6 = blocker_box()
    hurwitz = ctx.hurwitz_positive_delta4(box6)
    frequency = ctx.frequency_positive(box6, SEL_R2_PERTURB, max_depth=18)
    audit = lambda_audit(ctx, box6, SEL_R2_PERTURB, frequency.slab)
    if not audit.feasible:
        raise RuntimeError("expected the R2 perturbation selector to give a constrained certificate")

    delta1, delta2, delta3, delta4, delta5 = selector_hurwitz(SEL_R2_PERTURB)
    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-boundary-blocker-selector-certificate`.",
        "",
        "This packet closes the only carry box not handled by the `b_7299`",
        "one-constraint boundary audit, namely `P1/HHHL_q11_q11`.  It reuses",
        "the small R2-boundary perturbation selector and verifies the active",
        "`k2` frequency slab by the constrained Bernstein certificate",
        "",
        "```text",
        "hatF(k2, selector) - lambda * Delta4(k2) > 0,  lambda >= 0.",
        "```",
        "",
        "On the leaf-feasible part where `Delta4(k2)>0`, this implies",
        "`hatF(k2, selector)>0` on the active slab.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_boundary_blocker_selector_1.py",
        "```",
        "",
        "## Selector",
        "",
        "```text",
        "q(s) = s^5",
        "     + 37599629/5000 s^4",
        "     + 200199547/20000 s^3",
        "     + 100100999/10000 s^2",
        "     + 729900183/100000 s",
        "     + 89999101/1000000000.",
        "",
        f"Delta1(q)={delta1}",
        f"Delta2(q)={delta2}",
        f"Delta3(q)={delta3}",
        f"Delta4(q)={delta4}",
        f"Delta5(q)={delta5}",
        "```",
        "",
        "## Blocker Box",
        "",
        "```text",
        box_text(box6),
        f"Hurwitz rectangular gate: ok={hurwitz.ok}, value={hurwitz.value}, index={hurwitz.index}",
        f"ordinary frequency replay: ok={frequency.ok}, value={frequency.value}, slab={interval_s(frequency.slab)}, depth={frequency.depth}, stats={frequency.stats}",
        "```",
        "",
        "## Constrained Certificate",
        "",
        "```text",
        f"common Bernstein degree: {COMMON_DEGREE}",
        f"lambda feasible: {audit.feasible}",
        f"lambda lower: {audit.lower}",
        f"lambda upper: {audit.upper}",
        f"lambda chosen: {audit.chosen}",
        f"min residual at chosen lambda: {audit.min_residual}",
        f"min residual index: {audit.min_index}",
        f"negative hatF coefficients before constraint: {audit.f_negative}",
        f"positive Delta4 coefficients: {audit.d_positive}",
        f"negative Delta4 coefficients: {audit.d_negative}",
        "```",
        "",
        "## Carry Forward",
        "",
        "Together with",
        "`computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_carry_audit_1.md`,",
        "this closes all five boundary carry boxes left by batch9 parents 1-3",
        "at the active frequency slab level.  The result is conditional on the",
        "leaf Hurwitz constraint `Delta4(k2)>0`; it is not a rectangular",
        "Hurwitz-positive certificate.",
        "",
        "R3A_LLLH_BATCH9_BOUNDARY_BLOCKER_SELECTOR_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_blocker_selector_1.md",
        "",
    ]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", {"lambda_feasible": audit.feasible, "min_residual": audit.min_residual}, flush=True)


if __name__ == "__main__":
    main()
