from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import (
    CheckResult,
    Poly,
    RSPRContext,
    bernstein_bounds,
    selector,
    substitute_box,
)


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md"
)


def f(x: F) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def iv(interval: tuple[F, F]) -> str:
    return f"[{f(interval[0])},{f(interval[1])}]"


def split4(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    return [
        (left + (right - left) * F(i, 4), left + (right - left) * F(i + 1, 4))
        for i in range(4)
    ]


def hurwitz_rows(ctx: RSPRContext, coeffs: list[Poly]) -> list[tuple[str, Poly, tuple[int, ...]]]:
    a1, a2, a3, a4, a5 = coeffs
    delta2 = a1 * a2 - a3
    delta3 = a1 * a2 * a3 - (a1 ** 2) * a4 - (a3 ** 2) + a1 * a5
    return [
        ("a5", a5, (1, 0, 0, 0, 1, 0, 0)),
        ("Delta1", a1, (1, 1, 0, 0, 0, 0, 0)),
        ("Delta2", delta2, (2, 1, 1, 1, 0, 0, 0)),
        ("Delta3", delta3, (3, 2, 1, 2, 1, 1, 0)),
        ("Delta4", ctx.delta4(coeffs), (4, 2, 2, 2, 2, 2, 0)),
    ]


def full_hurwitz_positive(ctx: RSPRContext, box6: list[tuple[F, F]]) -> CheckResult:
    intervals = box6 + [(F(0), F(1))]
    worst: CheckResult | None = None
    for vertex, coeffs in ctx.vertices.items():
        for row_name, row, degree in hurwitz_rows(ctx, coeffs):
            power = substitute_box(row, intervals)
            lower, lower_index, _upper, _upper_index = bernstein_bounds(power, degree)
            current = CheckResult(lower > 0, lower, lower_index, vertex, row_name)
            if worst is None or current.value < worst.value:
                worst = current
            if lower <= 0:
                return current
    assert worst is not None
    return worst


def main() -> None:
    ctx = RSPRContext()
    alpha = (F(4817457, 102400000), F(12043643, 256000000))
    q1 = (F(1356, 262144), F(85, 16384))
    q2 = (F(12509, 8388608), F(49, 32768))
    q3 = (F(67269, 67108864), F(269111, 268435456))
    q5_parent = (F(1, 1024), F(513, 524288))
    h4_parent = (F(501749, 80000000), F(62761, 10000000))
    q5s = split4(q5_parent)
    h4s = split4(h4_parent)

    selectors = {
        "b_7299": selector(7520, 10010, 10010, 7299, F(9, 100)),
        "b_001": selector(7520, 10010, 10010, 7299, F(1, 100)),
        "b_0001": selector(7520, 10010, 10010, 7299, F(1, 10000)),
    }

    positives: list[tuple[int, int, CheckResult, dict[str, CheckResult]]] = []
    empties: list[tuple[int, int, CheckResult, CheckResult]] = []
    residuals: list[tuple[int, int, CheckResult, CheckResult]] = []
    freq_failures: list[tuple[int, int, CheckResult, dict[str, CheckResult]]] = []
    selector_worst: dict[str, tuple[int, int, CheckResult] | None] = {
        name: None for name in selectors
    }

    for i, j in product(range(4), range(4)):
        box = [alpha, q1, q2, q3, q5s[i], h4s[j]]
        hurwitz = full_hurwitz_positive(ctx, box)
        if hurwitz.ok:
            frequency: dict[str, CheckResult] = {}
            all_frequency_ok = True
            for name, sel in selectors.items():
                result = ctx.frequency_positive(box, sel, max_depth=20)
                frequency[name] = result
                if not result.ok:
                    all_frequency_ok = False
                    break
                current = selector_worst[name]
                if current is None or result.value < current[2].value:
                    selector_worst[name] = (i, j, result)
            if all_frequency_ok:
                positives.append((i, j, hurwitz, frequency))
            else:
                freq_failures.append((i, j, hurwitz, frequency))
        else:
            empty = ctx.hurwitz_empty_delta4(box)
            if empty.ok:
                empties.append((i, j, hurwitz, empty))
            else:
                residuals.append((i, j, hurwitz, empty))

    total_residuals = len(residuals) + len(freq_failures)
    after_mixed_ledger = 103 + total_residuals
    after_positives = 144 + len(positives)

    lines: list[str] = []
    lines.extend(
        [
            "# Computation Audit",
            "",
            "Classification: `local-partial-computation-progress`.",
            "",
            "This packet records a reproducible lower-side split-7 `q5/h4`",
            "continuation for another carried `100x` mixed residual left by split 7.",
            "It is local to `/home/gdk/guodk/RSPR/workspace`. It is not a global",
            "proof, not a counterexample, not a no-common-`P^5` obstruction, and",
            "not branch exhaustion.",
            "",
            "## Inputs Used",
            "",
            "- `research_outputs/synthesis_first_sd14_transition_branch_queue_37.md`",
            "- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`",
            "- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md`",
            "- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_15.md`",
            "- `tools/rspr_bernstein.py`",
            "",
            "Selector definitions were checked as the accepted local selectors",
            "`b_7299`, `b_001`, and `b_0001`. No file outside",
            "`/home/gdk/guodk/RSPR/workspace` was intentionally read or written.",
            "The only intended report artifact from this packet is:",
            "",
            "```text",
            "/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md",
            "```",
            "",
            "## Reproducible Setup",
            "",
            "The alpha interval, local chart, accepted vertices, and direct compactified",
            "frequency numerator are the same as in splits 7 through 15.",
            "",
            "```text",
            "alpha in [4817457/102400000,12043643/256000000],",
            "",
            "h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},",
            "U=(15/4,15/2,15/2,15/4,3/4),",
            "",
            "l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),",
            "u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),",
            "",
            "k1=(l1,u2,u3,l4,l5),",
            "k2=(u1,l2,l3,u4,u5),",
            "k3=(u1,u2,l3,l4,u5),",
            "k4=(l1,l2,u3,u4,l5).",
            "```",
            "",
            "Full Hurwitz checks used rows `a5,Delta1,Delta2,Delta3,Delta4` at all",
            "four accepted vertices. Hurwitz Bernstein checks used variable order",
            "`(alpha,q1,q2,q3,q5,h4)` and degree vectors",
            "",
            "```text",
            "a5      (1,0,0,0,1,0)",
            "Delta1  (1,1,0,0,0,0)",
            "Delta2  (2,1,1,1,0,0)",
            "Delta3  (3,2,1,2,1,1)",
            "Delta4  (4,2,2,2,2,2)",
            "```",
            "",
            "Frequency checks used variable order `(alpha,q1,q2,q3,q5,h4,u)` and",
            "degree vector `(1,1,1,1,1,1,5)` with adaptive exact dyadic subdivision",
            "in `u`.",
            "",
            "## Selectors Checked",
            "",
            "The accepted selectors were:",
            "",
            "```text",
            "b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100,",
            "b_001(s) =s^5+7520s^4+10010s^3+10010s^2+7299s+1/100,",
            "b_0001(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000.",
            "```",
            "",
            "Their exact selector Hurwitz rows are:",
            "",
            "| selector | Delta1 | Delta2 | Delta3 | Delta4 | a5 |",
            "|---|---:|---:|---:|---:|---:|",
            "| `b_7299` | `7520` | `75265190` | `1703215914884/5` | `24862867910779553919/10000` | `9/100` |",
            "| `b_001` | `7520` | `75265190` | `1703215911876/5` | `24863470546599505999/10000` | `1/100` |",
            "| `b_0001` | `7520` | `75265190` | `42580397787594/125` | `248635451227822250599999/100000000` | `1/10000` |",
            "",
            f"All {len(positives)} Hurwitz-positive children below passed exact compactified-frequency",
            "checks with all three accepted selectors. The selected ledger witness is",
            "`b_7299`, following the earlier `100x` split convention.",
            "",
            "The worst frequency lower bounds across these children were:",
            "",
            "```text",
        ]
    )
    for name, entry in selector_worst.items():
        if entry is None:
            lines.append(f"{name}: NONE")
            continue
        i, j, result = entry
        lines.extend(
            [
                f"{name}: S16_Q5_{i:02d}_{i+1:02d}_H4_{j:02d}_{j+1:02d}, {result.vertex}, slab {iv(result.slab)}, depth {result.depth},",
                f"  idx {result.index},",
                f"  {f(result.value)}.",
            ]
        )
    lines.extend(
        [
            "```",
            "",
            "No constant/vertex-average selector was used because the accepted selectors",
            "certified every Hurwitz-positive child.",
            "",
            "## Target Residual",
            "",
            "The processed residual is the remaining carried split-7 child",
            "",
            "```text",
            "RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_03_04.",
            "```",
            "",
            "It is not the split-9 all-high block, not the split-14 parent",
            "`S7_Q5_02_03_H4_01_02`, and not the split-15 parent",
            "`S7_Q5_00_01_H4_02_03`.",
            "",
            "Its fixed coordinates are:",
            "",
            "```text",
            f"q1={iv(q1)},",
            f"q2={iv(q2)},",
            f"q3={iv(q3)},",
            f"q5={iv(q5_parent)},",
            f"h4={iv(h4_parent)}.",
            "```",
            "",
            "The split-16 child segment maps are:",
            "",
            "```text",
        ]
    )
    for i, interval in enumerate(q5s):
        lines.append(f"Q5_{i:02d}_{i+1:02d}={iv(interval)}")
    lines.append("")
    for j, interval in enumerate(h4s):
        lines.append(f"H4_{j:02d}_{j+1:02d}={iv(interval)}")
    lines.extend(
        [
            "```",
            "",
            "## Classification Counts",
            "",
            "```text",
            "parent: RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_03_04",
            "children checked: 16",
            f"certified positives: {len(positives)}",
            f"Hurwitz-empty: {len(empties)}",
            f"mixed residuals: {len(residuals)}",
            f"frequency residuals: {len(freq_failures)}",
            "```",
            "",
            "## Certified Positive Boxes",
            "",
            "Each row below passed all 20 Hurwitz rows over the four accepted vertices",
            "and then exact compactified-frequency positivity with all three accepted",
            "selectors. The displayed frequency witness is `b_7299`.",
            "",
            "| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |",
            "|---|---|---|---|---|",
        ]
    )
    for i, j, hurwitz, frequency in positives:
        freq = frequency["b_7299"]
        lines.append(
            f"| `S16_Q5_{i:02d}_{i+1:02d}_H4_{j:02d}_{j+1:02d}` | "
            f"`{iv(q5s[i])}` | `{iv(h4s[j])}` | "
            f"`{hurwitz.vertex},{hurwitz.row}`, idx `{hurwitz.index}`, lower `{f(hurwitz.value)}` | "
            f"`{freq.vertex}`, slab `{iv(freq.slab)}`, depth `{freq.depth}`, idx `{freq.index}`, lower `{f(freq.value)}`, stats `{freq.stats}` |"
        )
    lines.extend(
        [
            "",
            "## Certified Hurwitz-Empty Boxes",
            "",
        ]
    )
    if not empties:
        lines.extend(
            [
                "```text",
                "NONE",
                "```",
                "",
                "No split-16 child had an exact Hurwitz-row Bernstein upper bound below",
                "zero.",
            ]
        )
    else:
        lines.extend(
            [
                "| child suffix | q5 interval | h4 interval | exact upper witness |",
                "|---|---|---|---|",
            ]
        )
        for i, j, _hurwitz, empty in empties:
            lines.append(
                f"| `S16_Q5_{i:02d}_{i+1:02d}_H4_{j:02d}_{j+1:02d}` | "
                f"`{iv(q5s[i])}` | `{iv(h4s[j])}` | "
                f"`{empty.vertex},{empty.row}`, idx `{empty.index}`, upper `{f(empty.value)}` |"
            )
    lines.extend(
        [
            "",
            "## Residual Ledger",
            "",
            "The rows below are the exact residual children whose Hurwitz gate did not",
            "close. Frequency selectors were not applied to mixed-Hurwitz children.",
            "",
            "| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |",
            "|---|---|---|---|---|",
        ]
    )
    if residuals:
        for i, j, hurwitz, empty in residuals:
            lines.append(
                f"| `S16_Q5_{i:02d}_{i+1:02d}_H4_{j:02d}_{j+1:02d}` | "
                f"`{iv(q5s[i])}` | `{iv(h4s[j])}` | "
                f"idx `{hurwitz.index}`, `{f(hurwitz.value)}` | "
                f"idx `{empty.index}`, `{f(empty.value)}` |"
            )
    else:
        lines.append("| `NONE` |  |  |  |  |")
    if freq_failures:
        lines.extend(
            [
                "",
                "## Frequency Residual Ledger",
                "",
                "| residual suffix | first failed selector | exact lower |",
                "|---|---|---|",
            ]
        )
        for i, j, _hurwitz, frequency in freq_failures:
            failed_name = next(name for name, result in frequency.items() if not result.ok)
            result = frequency[failed_name]
            lines.append(
                f"| `S16_Q5_{i:02d}_{i+1:02d}_H4_{j:02d}_{j+1:02d}` | "
                f"`{failed_name}` | `{f(result.value)}` |"
            )
    lines.extend(
        [
            "",
            "## Remaining Ledger After Split 16",
            "",
            "The processed carried split-7 residual is replaced by:",
            "",
            "```text",
            f"{len(positives)} certified positive boxes,",
            f"{len(empties)} certified Hurwitz-empty boxes,",
            f"{len(residuals)} mixed residual boxes,",
            f"{len(freq_failures)} frequency residual boxes.",
            "```",
            "",
            "The split-9 all-high residuals are carried unchanged. The split-10,",
            "split-11, split-12, split-13, split-14, and split-15 residuals are",
            "carried unchanged. The five carried split-8 residuals, the other six carried",
            "split-7 residuals, and the 37 carried split-6 residuals are also carried",
            "unchanged and were not processed in this packet.",
            "",
            "The local high-side mixed ledger count changes as follows:",
            "",
            "```text",
            "before split 16: 104 = 16 split-9 residuals + 2 split-10 residuals",
            "                     + 7 split-11 residuals + 6 split-12 residuals",
            "                     + 12 split-13 residuals + 5 carried split-8 residuals",
            "                     + 4 split-14 residuals + 8 split-15 residuals",
            "                     + 7 carried split-7 residuals",
            "                     + 37 carried split-6 residuals",
            f"after split 16:  {after_mixed_ledger} = 16 split-9 residuals + 2 split-10 residuals",
            "                     + 7 split-11 residuals + 6 split-12 residuals",
            "                     + 12 split-13 residuals + 5 carried split-8 residuals",
            "                     + 4 split-14 residuals + 8 split-15 residuals",
            f"                     + {total_residuals} new split-16 residuals",
            "                     + 6 carried split-7 residuals + 37 carried split-6 residuals",
            "```",
            "",
            "The certified-positive count in this local `100x` area updates as:",
            "",
            "```text",
            f"{after_positives} = 144 prior local positives + {len(positives)} split-16 positives.",
            "```",
            "",
            "## Restartable Next Steps",
            "",
            "```text",
            "1. Continue another remaining lower-side split-7 residual before returning",
            "   to the split-9 all-high block.",
            "2. The split-16 residuals, if any, remain k2,Delta4 mixed children; a",
            "   local h4 split or Delta4-threshold certificate is the natural",
            "   continuation there.",
            "3. This packet does not reprocess or replace the split-8 through split-14",
            "   parents.",
            "```",
            "",
            "## Conclusion Mapping",
            "",
            "```text",
            "OUTPUT_STATUS =",
            "  PARTIAL_PASS_AUDIT_WITH_SPLIT_16_SELECTOR_POSITIVE_BOXES",
            "",
            "CERTIFIED_POSITIVE_BOXES =",
            f"  {len(positives)} boxes listed in the certified-positive table",
            "",
            "POSITIVE_SELECTORS_CHECKED =",
            "  b_7299, b_001, b_0001",
            "",
            "SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =",
            "  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100",
            "",
            "NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =",
            f"  {len(empties)} boxes",
            "",
            "NEW_MIXED_RESIDUALS =",
            f"  {len(residuals)} rows listed in the residual ledger",
            "",
            "NEW_FREQUENCY_RESIDUALS =",
            f"  {len(freq_failures)} rows listed in the frequency residual ledger",
            "",
            "TARGET_COUNTEREXAMPLE_CLAIM = 0",
            "GLOBAL_PROOF_CLAIM = 0",
            "BRANCH_EXHAUSTION_CLAIM = 0",
            "LOCAL_ONLY = 1",
            "```",
            "",
            "COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md",
            "",
        ]
    )

    OUT.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
