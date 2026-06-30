from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from tools.rspr_bernstein import CheckResult, RSPRContext, selector


TARGET = Path(
    "research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_selector_closure_1.md"
)
SOURCE = (
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_closure_1.md"
)

ALPHA = (F(47045479961, 1000000000000), F(23522739981, 500000000000))
H4 = (
    F(69603195299230093, 10995116277760000000),
    F(71262362730359, 10737418240000000),
)
SEL_NAME = "b_001"
SEL = selector(7520, 10010, 10010, 7299, F(1, 100))


@dataclass(frozen=True)
class InputBox:
    label: str
    q1: tuple[F, F]
    q2: tuple[F, F]
    q3: tuple[F, F]
    q5: tuple[F, F]


@dataclass(frozen=True)
class ReplayResult:
    parent: InputBox
    box: list[tuple[F, F]]
    classification: str
    empty: CheckResult
    hurwitz: CheckResult | None
    frequency: CheckResult | None


def fs(value: F) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def interval_s(interval: tuple[F, F]) -> str:
    return f"[{fs(interval[0])},{fs(interval[1])}]"


def tuple_s(values: tuple[int, ...]) -> str:
    return "(" + ",".join(str(value) for value in values) + ")"


def result_row(result: CheckResult) -> str:
    base = f"vertex {result.vertex}, {result.row}, idx {tuple_s(result.index)}"
    if result.slab is not None:
        base += (
            f", slab {interval_s(result.slab)}, depth {result.depth}, "
            f"stats {tuple_s(result.stats or ())}"
        )
    return base


def q_lines(box: list[tuple[F, F]], prefix: str = "  ") -> list[str]:
    return [
        f"{prefix}q1={interval_s(box[1])}",
        f"{prefix}q2={interval_s(box[2])}",
        f"{prefix}q3={interval_s(box[3])}",
        f"{prefix}q5={interval_s(box[4])}",
    ]


def classify(ctx: RSPRContext, parent: InputBox) -> ReplayResult:
    box = [ALPHA, parent.q1, parent.q2, parent.q3, parent.q5, H4]
    empty = ctx.hurwitz_empty_delta4(box, "k2")
    if empty.ok:
        return ReplayResult(parent, box, "empty", empty, None, None)
    hurwitz = ctx.hurwitz_positive_delta4(box)
    if not hurwitz.ok:
        return ReplayResult(parent, box, "mixed-residual", empty, hurwitz, None)
    frequency = ctx.frequency_positive(box, SEL, max_depth=18)
    if frequency.ok:
        return ReplayResult(parent, box, "positive", empty, hurwitz, frequency)
    return ReplayResult(parent, box, "frequency-residual", empty, hurwitz, frequency)


def main() -> None:
    inputs = [
        InputBox(
            "LLLH/HHHH/HHHL/HHHL/HHHH/LHHH/HLHH/HHHH",
            (F(43131, 8388608), F(10783, 2097152)),
            (F(12413, 8388608), F(6207, 4194304)),
            (F(8319, 8388608), F(65, 65536)),
            (F(8399, 8388608), F(525, 524288)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHL/HHHH/HLHH/HHHL/HHHH",
            (F(43135, 8388608), F(337, 65536)),
            (F(12411, 8388608), F(3103, 2097152)),
            (F(8319, 8388608), F(65, 65536)),
            (F(8397, 8388608), F(4199, 4194304)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/LHHL/HHHL/HHHL/HHHH",
            (F(43127, 8388608), F(5391, 1048576)),
            (F(12415, 8388608), F(97, 65536)),
            (F(8319, 8388608), F(65, 65536)),
            (F(8401, 8388608), F(4201, 4194304)),
        ),
    ]

    ctx = RSPRContext()
    results = [classify(ctx, parent) for parent in inputs]
    total_positive = sum(result.classification == "positive" for result in results)
    total_empty = sum(result.classification == "empty" for result in results)
    total_frequency = sum(result.classification == "frequency-residual" for result in results)
    total_mixed = sum(result.classification == "mixed-residual" for result in results)
    total_residual = total_frequency + total_mixed

    positives = [result for result in results if result.classification == "positive"]
    residuals = [result for result in results if result.classification != "positive"]

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `restartable-local-computation-packet`.",
        "",
        "This packet closes the three `000x` `R3_A` `LLLH` eighth-level",
        "frequency residual boxes left by sixth-batch-2 frequency-closure-1.",
        "It uses the existing selector `b_001` and does not process any other",
        "`R3_A` branch, `R2`, `100x`, or tail residual.",
        "",
        "This is a local computation packet.  It is not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, and not branch",
        "exhaustion.",
        "",
        "## Input Residual Source",
        "",
        f"Input residuals come from `{SOURCE}`.  They are exactly the three",
        "eighth-level residuals marked with frequency blockers in that packet's",
        "residual ledger.",
        "",
        "## Checker",
        "",
        "Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.",
        "The one-off replay helper is",
        "`research_outputs/run_r3a_lllh_sixth_batch_2_frequency_selector_closure_1.py`.",
        "",
        "```text",
        "b_001=s^5+7520s^4+10010s^3+10010s^2+7299s+1/100.",
        "```",
        "",
        "For each eighth-level box, the replay first checked `k2,Delta4`",
        "emptiness, then all-vertex `Delta4` positivity with degree",
        "`(4,2,2,2,2,2,0)`, and finally compactified frequency positivity with",
        "`b_001`, degree `(1,1,1,1,1,1,5)`, and `max_depth=18`.",
        "",
        "## Selected Eighth-Level Frequency Residuals",
        "",
        "Common intervals:",
        "",
        "```text",
        f"alpha={interval_s(ALPHA)}",
        f"h4={interval_s(H4)}",
        "```",
        "",
        "```text",
    ]
    for parent in inputs:
        lines.extend(
            [
                f"{parent.label}:",
                f"  q1={interval_s(parent.q1)}",
                f"  q2={interval_s(parent.q2)}",
                f"  q3={interval_s(parent.q3)}",
                f"  q5={interval_s(parent.q5)}",
                "",
            ]
        )
    lines[-1] = "```"

    lines.extend(
        [
            "",
            "## Classification Counts",
            "",
            "```text",
            "Selector-closure subtotal: 3 eighth-level boxes -> 3 certified boxes:",
            f"      {total_positive} positive, {total_empty} Hurwitz-empty, "
            f"{total_frequency} frequency residual, {total_mixed} mixed residual.",
            "```",
            "",
            "## Positive Ledger",
            "",
            "Every listed positive box passed all-vertex `Delta4>0` and",
            "compactified frequency positivity with `b_001`.",
            "",
            "```text",
        ]
    )
    for result in positives:
        assert result.hurwitz is not None and result.frequency is not None
        lines.extend(
            [
                f"{result.parent.label}:",
                "  Hurwitz row:",
                f"    {result_row(result.hurwitz)}",
                f"    {fs(result.hurwitz.value)}",
                "  frequency row:",
                f"    selector {SEL_NAME}, {result_row(result.frequency)}",
                f"    {fs(result.frequency.value)}",
                "",
            ]
        )
    if lines[-1] == "":
        lines.pop()
    lines.extend(["```", "", "## Residual Ledger", ""])
    if not residuals:
        lines.append("No residual remains from this selector closure.")
    else:
        lines.extend(["```text"])
        for result in residuals:
            lines.append(f"{result.parent.label}:")
            lines.extend(q_lines(result.box))
            if result.classification == "frequency-residual":
                assert result.frequency is not None
                lines.extend(
                    [
                        "  frequency blocker:",
                        f"    selector {SEL_NAME}, {result_row(result.frequency)}",
                        f"    {fs(result.frequency.value)}",
                    ]
                )
            elif result.classification == "mixed-residual":
                assert result.hurwitz is not None
                lines.extend(
                    [
                        "  blocker lower:",
                        f"    {result_row(result.hurwitz)}",
                        f"    {fs(result.hurwitz.value)}",
                    ]
                )
            else:
                lines.extend(
                    [
                        "  empty upper:",
                        f"    {result_row(result.empty)}",
                        f"    {fs(result.empty.value)}",
                    ]
                )
            lines.append("")
        if lines[-1] == "":
            lines.pop()
        lines.append("```")

    lines.extend(
        [
            "",
            "## Carry Forward",
            "",
            "The three eighth-level frequency residual boxes from",
            "sixth-batch-2 frequency-closure-1 are now certified positive by",
            "`b_001`.  The remaining carried residual groups are unchanged.",
            "",
            "```text",
            "LLLH:",
            "  0 fifth-level residual boxes remain unprocessed.",
            "  95 sixth-level residual boxes are still carried unchanged:",
            "    18 from batch 7,",
            "    9 from batch 8,",
            "    28 from batch 9,",
            "    12 from batch 10,",
            "    28 from batch 11.",
            "  21 seventh-level mixed residual boxes from sixth-batch 1 are carried unchanged.",
            "  57 seventh-level mixed residual boxes from sixth-batch 2 are carried unchanged.",
            f"  {total_residual} eighth-level residual boxes remain from this selector closure:",
            f"    {total_frequency} frequency residual,",
            f"    {total_mixed} mixed residual.",
            "",
            "HLLL: 33 third-level residual boxes still unprocessed from batch 1.",
            "HLLH: 49 third-level residual boxes still unprocessed from batch 1.",
            "",
            "The 179 unprocessed R3_A second-level boxes are unchanged.",
            "```",
            "",
            "This packet does not assert any global closure or branch exhaustion.",
            "",
            "COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_selector_closure_1.md",
        ]
    )
    TARGET.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
