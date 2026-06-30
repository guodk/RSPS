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
    "computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_17.md"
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


def result_cell(prefix: str, i: int, j: int) -> str:
    return f"{prefix}_Q5_{i:02d}_{i+1:02d}_H4_{j:02d}_{j+1:02d}"


def main() -> None:
    ctx = RSPRContext()
    alpha = (F(4817457, 102400000), F(12043643, 256000000))
    q1 = (F(1356, 262144), F(85, 16384))
    q2 = (F(12509, 8388608), F(49, 32768))
    q3 = (F(67269, 67108864), F(269111, 268435456))
    q5_parent = (F(513, 524288), F(257, 262144))
    h4_parent = (F(50141, 8000000), F(501749, 80000000))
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

    new_residual_count = len(residuals) + len(freq_failures)
    before_mixed = 119
    before_positives = 144
    after_mixed = before_mixed - 1 + new_residual_count
    after_positives = before_positives + len(positives)

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `local-partial-computation-progress`.",
        "",
        "This packet processes one previously carried split-7 `100x` mixed",
        "residual for the local `BND_(2,4)` first-SD14 transition-band ledger.",
        "It is local evidence only: not a global proof, not a counterexample,",
        "not a no-common-`P^5` obstruction, and not branch exhaustion.",
        "",
        "## Inputs",
        "",
        "- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`",
        "- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md`",
        "- `tools/rspr_bernstein.py`",
        "",
        "The target parent is the unprocessed split-7 row:",
        "",
        "```text",
        "RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_01_02_H4_02_03",
        "```",
        "",
        "Fixed coordinates:",
        "",
        "```text",
        f"alpha={iv(alpha)},",
        f"q1={iv(q1)},",
        f"q2={iv(q2)},",
        f"q3={iv(q3)},",
        f"q5={iv(q5_parent)},",
        f"h4={iv(h4_parent)}.",
        "```",
        "",
        "The child maps are:",
        "",
        "```text",
    ]
    for i, interval in enumerate(q5s):
        lines.append(f"Q5_{i:02d}_{i+1:02d}={iv(interval)}")
    lines.append("")
    for j, interval in enumerate(h4s):
        lines.append(f"H4_{j:02d}_{j+1:02d}={iv(interval)}")
    lines.extend(
        [
            "```",
            "",
            "## Checker",
            "",
            "Full Hurwitz checks use `a5, Delta1, Delta2, Delta3, Delta4` at",
            "all four accepted vertices with exact tensor-Bernstein lower bounds.",
            "Hurwitz-empty checks use exact `k2,Delta4` upper bounds. Frequency",
            "checks use exact compactified numerator positivity with selectors",
            "`b_7299`, `b_001`, and `b_0001`, max depth 20.",
            "",
            "## Counts",
            "",
            "```text",
            "parent: RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_01_02_H4_02_03",
            "children checked: 16",
            f"certified positives: {len(positives)}",
            f"Hurwitz-empty: {len(empties)}",
            f"mixed residuals: {len(residuals)}",
            f"frequency residuals: {len(freq_failures)}",
            "```",
            "",
            "## Selector Worst Rows",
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
                f"{name}: {result_cell('S17', i, j)}, {result.vertex}, slab {iv(result.slab)}, depth {result.depth},",
                f"  idx {result.index}, lower {f(result.value)}, stats {result.stats}.",
            ]
        )
    lines.extend(
        [
            "```",
            "",
            "## Certified Positive Boxes",
            "",
            "| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |",
            "|---|---|---|---|---|",
        ]
    )
    for i, j, hurwitz, frequency in positives:
        freq = frequency["b_7299"]
        lines.append(
            f"| `{result_cell('S17', i, j)}` | `{iv(q5s[i])}` | `{iv(h4s[j])}` | "
            f"`{hurwitz.vertex},{hurwitz.row}`, idx `{hurwitz.index}`, lower `{f(hurwitz.value)}` | "
            f"`{freq.vertex}`, slab `{iv(freq.slab)}`, depth `{freq.depth}`, idx `{freq.index}`, lower `{f(freq.value)}`, stats `{freq.stats}` |"
        )
    if not positives:
        lines.append("| `NONE` |  |  |  |  |")

    lines.extend(
        [
            "",
            "## Certified Hurwitz-Empty Boxes",
            "",
        ]
    )
    if not empties:
        lines.extend(["```text", "NONE", "```", ""])
    else:
        lines.extend(["| child suffix | q5 interval | h4 interval | exact upper witness |", "|---|---|---|---|"])
        for i, j, _hurwitz, empty in empties:
            lines.append(
                f"| `{result_cell('S17', i, j)}` | `{iv(q5s[i])}` | `{iv(h4s[j])}` | "
                f"`{empty.vertex},{empty.row}`, idx `{empty.index}`, upper `{f(empty.value)}` |"
            )

    lines.extend(
        [
            "## Residual Ledger",
            "",
            "| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |",
            "|---|---|---|---|---|",
        ]
    )
    if residuals:
        for i, j, hurwitz, empty in residuals:
            lines.append(
                f"| `{result_cell('S17', i, j)}` | `{iv(q5s[i])}` | `{iv(h4s[j])}` | "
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
                f"| `{result_cell('S17', i, j)}` | `{failed_name}` | `{f(result.value)}` |"
            )

    lines.extend(
        [
            "",
            "## Ledger Update",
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
            "Local `100x` high-side mixed ledger:",
            "",
            "```text",
            f"before split 17: {before_mixed}",
            f"after split 17:  {after_mixed} = {before_mixed} - 1 processed parent + {new_residual_count} new residuals",
            "```",
            "",
            "Local `100x` certified-positive count:",
            "",
            "```text",
            f"{after_positives} = {before_positives} prior local positives + {len(positives)} split-17 positives.",
            "```",
            "",
            "Remaining large carried blocks include the split-9 all-high ledger,",
            "split-10 through split-16 residuals, five carried split-8 residuals,",
            "five other carried split-7 residuals, and 37 carried split-6 residuals.",
            "",
            "COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_17.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
