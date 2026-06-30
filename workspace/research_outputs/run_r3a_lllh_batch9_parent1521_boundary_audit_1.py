from __future__ import annotations

from collections import Counter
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
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1521_boundary_audit_1.md"
)
COMMON_DEGREE = (4, 2, 2, 2, 2, 2, 5)
PARENT_START = 15
PARENT_STOP = 21
SEL_R2_PERTURB = (
    F(1),
    F(37599629, 5000),
    F(200199547, 20000),
    F(100100999, 10000),
    F(729900183, 100000),
    F(89999101, 1000000000),
)
SELECTORS = (("b_7299", SEL), ("r2_perturb", SEL_R2_PERTURB))


@dataclass(frozen=True)
class LambdaAudit:
    feasible: bool
    lower: F
    upper: F | None
    chosen: F | None
    min_residual: F | None
    min_index: tuple[int, ...] | None
    f_negative: int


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
    return LambdaAudit(feasible, lower, upper, chosen, min_residual, min_index, f_negative)


def mixed_children(ctx: RSPRContext) -> list[tuple[str, list[tuple[F, F]], object, object]]:
    rows = []
    parents = residual_inputs_from_batch9()[PARENT_START - 1 : PARENT_STOP]
    for parent in parents:
        for child_label in ["".join(bits) for bits in product("LH", repeat=4)]:
            box6 = child_box(parent, child_label)
            empty = ctx.hurwitz_empty_delta4(box6, "k2")
            if empty.ok:
                continue
            hurwitz = ctx.hurwitz_positive_delta4(box6)
            if not hurwitz.ok:
                rows.append((f"{parent.label}/{child_label}", box6, hurwitz, empty))
    if len(rows) != 70:
        raise RuntimeError(f"expected 70 parents15-21 mixed children, found {len(rows)}")
    return rows


def classify_frequency(ctx: RSPRContext, box6: list[tuple[F, F]]) -> tuple[str, str, object, LambdaAudit | None]:
    for selector_name, selector_value in SELECTORS:
        frequency = ctx.frequency_positive(box6, selector_value, max_depth=18)
        if frequency.ok:
            return f"{selector_name}_frequency_positive", selector_name, frequency, None
        audit = lambda_audit(ctx, box6, selector_value, frequency.slab)
        if audit.feasible:
            return f"{selector_name}_constrained_positive", selector_name, frequency, audit
    return "blocked", SELECTORS[-1][0], frequency, audit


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
    rows = []
    counts: Counter[str] = Counter()
    for label, box6, hurwitz, empty in mixed_children(ctx):
        kind, selector_name, frequency, audit = classify_frequency(ctx, box6)
        counts[kind] += 1
        rows.append((label, kind, selector_name, box6, hurwitz, empty, frequency, audit))
        print("AUDIT", label, kind, flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-parent1521-boundary-carry-audit`.",
        "",
        "This packet audits the 70 `k2,Delta4` mixed children from batch9",
        "parents 15-21. Each child is tested first with fixed `b_7299`; if ordinary",
        "frequency replay fails, the active `k2` slab is tested by",
        "`hatF - lambda*Delta4(k2)>0`.  If that fails, the same constrained",
        "test is tried with the R2-boundary perturbation selector.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_parent1521_boundary_audit_1.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
    ]
    for key in sorted(counts):
        lines.append(f"{key}: {counts[key]}")
    lines.extend(["```", "", "## Ledger", "", "```text"])
    for label, kind, selector_name, box6, hurwitz, empty, frequency, audit in rows:
        extra = ""
        if audit is not None:
            extra = (
                f"; lambda=[{audit.lower},{audit.upper}], chosen={audit.chosen}, "
                f"min_residual={audit.min_residual}, min_index={audit.min_index}, f_negative={audit.f_negative}"
            )
        lines.append(
            f"- {label}: {kind}; selector={selector_name}; {box_text(box6)}; "
            f"H={hurwitz}; F={frequency}{extra}"
        )
    lines.extend(
        [
            "```",
            "",
            "R3A_LLLH_BATCH9_PARENT1521_BOUNDARY_AUDIT_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1521_boundary_audit_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(counts), flush=True)


if __name__ == "__main__":
    main()
