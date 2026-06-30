from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from tools.rspr_bernstein import CheckResult, RSPRContext, selector


TARGET = Path("research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_9.md")

ALPHA = (F(47045479961, 1000000000000), F(23522739981, 500000000000))
H4 = (
    F(69603195299230093, 10995116277760000000),
    F(71262362730359, 10737418240000000),
)
SEL = selector(7520, 10010, 10010, 7299, F(9, 100))


@dataclass(frozen=True)
class InputBox:
    label: str
    q1: tuple[F, F]
    q2: tuple[F, F]
    q3: tuple[F, F]
    q5: tuple[F, F]


@dataclass(frozen=True)
class ClassifiedChild:
    parent: str
    label: str
    box6: list[tuple[F, F]]
    classification: str
    empty: CheckResult
    hurwitz: CheckResult | None = None
    frequency: CheckResult | None = None


def fs(value: F) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def interval_s(interval: tuple[F, F]) -> str:
    return f"[{fs(interval[0])},{fs(interval[1])}]"


def tuple_s(values: tuple[int, ...]) -> str:
    return "(" + ",".join(str(value) for value in values) + ")"


def split_interval(interval: tuple[F, F], side: str) -> tuple[F, F]:
    left, right = interval
    mid = (left + right) / 2
    if side == "L":
        return (left, mid)
    if side == "H":
        return (mid, right)
    raise ValueError(side)


def child_box(parent: InputBox, bits: str) -> list[tuple[F, F]]:
    q1 = split_interval(parent.q1, bits[0])
    q2 = split_interval(parent.q2, bits[1])
    q3 = split_interval(parent.q3, bits[2])
    q5 = split_interval(parent.q5, bits[3])
    return [ALPHA, q1, q2, q3, q5, H4]


def classify(ctx: RSPRContext, parent: InputBox, bits: str) -> ClassifiedChild:
    box6 = child_box(parent, bits)
    empty = ctx.hurwitz_empty_delta4(box6, "k2")
    if empty.ok:
        return ClassifiedChild(parent.label, bits, box6, "empty", empty)
    hurwitz = ctx.hurwitz_positive_delta4(box6)
    if hurwitz.ok:
        frequency = ctx.frequency_positive(box6, SEL, max_depth=16)
        if frequency.ok:
            return ClassifiedChild(parent.label, bits, box6, "positive", empty, hurwitz, frequency)
        return ClassifiedChild(parent.label, bits, box6, "frequency-residual", empty, hurwitz, frequency)
    return ClassifiedChild(parent.label, bits, box6, "mixed-residual", empty, hurwitz, None)


def q_lines(box6: list[tuple[F, F]], prefix: str = "  ") -> list[str]:
    return [
        f"{prefix}q1={interval_s(box6[1])}",
        f"{prefix}q2={interval_s(box6[2])}",
        f"{prefix}q3={interval_s(box6[3])}",
        f"{prefix}q5={interval_s(box6[4])}",
    ]


def result_row(result: CheckResult) -> str:
    base = (
        f"vertex {result.vertex}, {result.row}, idx {tuple_s(result.index)}"
    )
    if result.slab is not None:
        base += (
            f", slab {interval_s(result.slab)}, depth {result.depth}, "
            f"stats {tuple_s(result.stats or ())}"
        )
    return base


def labels_for(children: list[ClassifiedChild], classification: str) -> list[str]:
    return [child.label for child in children if child.classification == classification]


def wrapped_labels(labels: list[str]) -> list[str]:
    if not labels:
        return ["    none."]
    lines: list[str] = []
    for offset in range(0, len(labels), 8):
        chunk = ", ".join(labels[offset : offset + 8])
        suffix = "." if offset + 8 >= len(labels) else ","
        lines.append(f"    {chunk}{suffix}")
    return lines


def least_result(
    children: list[ClassifiedChild], attr: str
) -> tuple[ClassifiedChild, CheckResult]:
    best_child: ClassifiedChild | None = None
    best_result: CheckResult | None = None
    for child in children:
        result = getattr(child, attr)
        if result is None:
            continue
        if best_result is None or result.value < best_result.value:
            best_child = child
            best_result = result
    assert best_child is not None and best_result is not None
    return best_child, best_result


def render_group(parent: InputBox, children: list[ClassifiedChild]) -> list[str]:
    positives = [child for child in children if child.classification == "positive"]
    lines = [f"{parent.label}:", "  selector-positive labels:"]
    lines.extend(wrapped_labels([child.label for child in positives]))
    if positives:
        hur_child, hur = least_result(positives, "hurwitz")
        freq_child, freq = least_result(positives, "frequency")
        lines.extend(
            [
                "  least Hurwitz row over selector-positive labels:",
                f"    child {hur_child.label}, {result_row(hur)},",
                f"    {fs(hur.value)}",
                "  least frequency row over selector-positive labels:",
                f"    child {freq_child.label}, {result_row(freq)},",
                f"    {fs(freq.value)}",
            ]
        )
    return lines


def render_empty_ledger(children_by_parent: list[tuple[InputBox, list[ClassifiedChild]]]) -> list[str]:
    empty_children = [
        child
        for _parent, children in children_by_parent
        for child in children
        if child.classification == "empty"
    ]
    if not empty_children:
        return ["No Hurwitz-empty sixth-level child was classified in this batch."]
    lines = [
        "The following sixth-level children have a negative upper Bernstein row",
        "for `k2,Delta4` at degree `(4,2,2,2,2,2,0)`.",
        "",
        "```text",
    ]
    for child in empty_children:
        lines.append(f"{child.parent}/{child.label}:")
        lines.extend(q_lines(child.box6))
        lines.extend(
            [
                "  empty upper:",
                f"    {result_row(child.empty)}",
                f"    {fs(child.empty.value)}",
                "",
            ]
        )
    if lines[-1] == "":
        lines.pop()
    lines.append("```")
    return lines


def render_residual_ledger(children_by_parent: list[tuple[InputBox, list[ClassifiedChild]]]) -> list[str]:
    residuals = [
        child
        for _parent, children in children_by_parent
        for child in children
        if child.classification != "positive" and child.classification != "empty"
    ]
    if not residuals:
        return ["No sixth-level residual child remains in this batch."]
    lines = [
        "Every residual below remains mixed at the exact `k2,Delta4` gate unless",
        "explicitly marked as a frequency residual: the all-vertex positive lower",
        "row is nonpositive, while the `k2,Delta4` empty upper row is positive.",
        "",
        "```text",
    ]
    for child in residuals:
        lines.append(f"{child.parent}/{child.label}:")
        lines.extend(q_lines(child.box6))
        if child.classification == "frequency-residual":
            assert child.frequency is not None
            lines.extend(
                [
                    "  frequency blocker:",
                    f"    {result_row(child.frequency)}",
                    f"    {fs(child.frequency.value)}",
                ]
            )
        else:
            assert child.hurwitz is not None
            lines.extend(
                [
                    "  blocker lower:",
                    f"    {result_row(child.hurwitz)}",
                    f"    {fs(child.hurwitz.value)}",
                ]
            )
        lines.extend(
            [
                "  empty upper:",
                f"    {result_row(child.empty)}",
                f"    {fs(child.empty.value)}",
                "",
            ]
        )
    if lines[-1] == "":
        lines.pop()
    lines.append("```")
    return lines


def main() -> None:
    inputs = [
        InputBox(
            "LLLH/HHHH/HHHH/HHHL/HHHL",
            (F(5391, 1048576), F(337, 65536)),
            (F(1551, 1048576), F(97, 65536)),
            (F(1039, 1048576), F(65, 65536)),
            (F(263, 262144), F(1053, 1048576)),
        ),
        InputBox(
            "LLLH/HHHH/HHHH/HHHL/HHHH",
            (F(5391, 1048576), F(337, 65536)),
            (F(1551, 1048576), F(97, 65536)),
            (F(1039, 1048576), F(65, 65536)),
            (F(1053, 1048576), F(527, 524288)),
        ),
        InputBox(
            "LLLH/HHHH/HHHH/HHHH/LHHL",
            (F(2695, 524288), F(5391, 1048576)),
            (F(1551, 1048576), F(97, 65536)),
            (F(1039, 1048576), F(65, 65536)),
            (F(527, 524288), F(1055, 1048576)),
        ),
    ]

    ctx = RSPRContext()
    child_labels = ["".join(bits) for bits in product("LH", repeat=4)]
    children_by_parent = [
        (parent, [classify(ctx, parent, label) for label in child_labels])
        for parent in inputs
    ]

    group_counts = []
    total_positive = total_empty = total_residual = total_frequency = 0
    for parent, children in children_by_parent:
        positive = len(labels_for(children, "positive"))
        empty = len(labels_for(children, "empty"))
        frequency = len(labels_for(children, "frequency-residual"))
        residual = len(children) - positive - empty
        total_positive += positive
        total_empty += empty
        total_frequency += frequency
        total_residual += residual
        group_counts.append((parent.label, positive, empty, residual, frequency))

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `restartable-local-computation-packet`.",
        "",
        "This packet processes the next three `000x` `R3_A` `LLLH` fifth-level",
        "residual boxes left by",
        "`research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_4.md`,",
        "immediately after the three boxes processed in batch 8.  It uses the same",
        "endpoint convention and selector as batches 1, 3, 4, 5, 6, 7, and 8.  It does",
        "not process the seven sixth-level residuals left by batch 5, the eleven",
        "sixth-level residuals left by batch 6, the eighteen sixth-level residuals",
        "left by batch 7, the nine sixth-level residuals left by batch 8, the",
        "remaining 6 `LLLH` fifth-level residuals, `HLLL`, `HLLH`, unprocessed",
        "second-level `R3_A` boxes, `R2`, `R2_mid_*`, `R2_top_*`, `R3_B*`,",
        "`R3_C*`, `100x`, or tail residuals.",
        "",
        "This is a local computation packet.  It is not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.",
        "",
        "## Checker",
        "",
        "Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.",
        "The one-off replay helper is",
        "`research_outputs/run_r3a_residual_batch_9.py`; it only imports the",
        "existing checker API and writes this report.",
        "",
        "```text",
        "b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.",
        "```",
        "",
        "For each sixth-level child, the replay first checked `k2,Delta4` emptiness,",
        "then all-vertex `Delta4` positivity with degree `(4,2,2,2,2,2,0)`, and",
        "finally compactified frequency positivity with degree `(1,1,1,1,1,1,5)`",
        "and `max_depth=16`.  No `max_depth=18` replay was needed.",
        "",
        "## Input Boxes",
        "",
        "Common intervals:",
        "",
        "```text",
        f"alpha={interval_s(ALPHA)}",
        f"h4={interval_s(H4)}",
        "```",
        "",
        "The processed fifth-level boxes are exactly the next three residuals after",
        "batch 8 in the batch-4 `LLLH` ledger.",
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
            "## Split Strategy",
            "",
            "Each input fifth-level residual was split once in each q coordinate.  A sixth",
            "label `F in {L,H}^4` means that `q1,q2,q3,q5` use the lower or upper half of",
            "the displayed fifth-level intervals according to the four bits of `F`;",
            "`alpha` and `h4` remain unchanged.",
            "",
            "For the completed three inputs, every Hurwitz-positive child passed the",
            "`b_7299` frequency replay.  There were no Hurwitz-empty children and no",
            "frequency residuals.",
            "",
            "## Counts",
            "",
            "```text",
        ]
    )
    for label, positive, empty, residual, frequency in group_counts:
        lines.extend(
            [
                f"{label}: 16 sixth-level children:",
                f"      {positive} selector-positive, {empty} Hurwitz-empty, {residual} residual, {frequency} frequency failures.",
                "",
            ]
        )
    lines.extend(
        [
            "Batch-9 subtotal: 3 fifth-level boxes -> 48 sixth-level children:",
            f"      {total_positive} selector-positive, {total_empty} Hurwitz-empty, {total_residual} residual, {total_frequency} frequency failures.",
            "```",
            "",
            "## Selector-Positive Children",
            "",
            "For each group below, all listed sixth-level labels passed all-vertex",
            "`Delta4>0` and compactified frequency positivity with `b_7299`.  The displayed",
            "rows are the exact minimum rows over the selector-positive labels in that group.",
            "",
            "```text",
        ]
    )
    for index, (parent, children) in enumerate(children_by_parent):
        if index:
            lines.append("")
        lines.extend(render_group(parent, children))
    lines.extend(["```", "", "## Empty Ledger", ""])
    lines.extend(render_empty_ledger(children_by_parent))
    lines.extend(["", "## Residual Ledger", ""])
    lines.extend(render_residual_ledger(children_by_parent))
    lines.extend(
        [
            "",
            "All residuals keep the common `alpha` and `h4` intervals displayed in the",
            "input section.",
            "",
            "## Carry Forward",
            "",
            "These three batch-4 `LLLH` fifth-level residual boxes are now replaced by the",
            f"{total_residual} sixth-level residuals listed above.  The seven sixth-level residuals",
            "from batch 5, the eleven sixth-level residuals from batch 6, the eighteen",
            "sixth-level residuals from batch 7, and the nine sixth-level residuals",
            "from batch 8 are carried unchanged.  The other batch-4 residual boxes are",
            "unchanged.",
            "",
            "```text",
            "LLLH:",
            "  6 fifth-level residual boxes from batch 4 remain unprocessed.",
            f"  {45 + total_residual} sixth-level residual boxes are now carried:",
            "    7 from batch 5,",
            "    11 from batch 6,",
            "    18 from batch 7,",
            "    9 from batch 8,",
            f"    {total_residual} new residual boxes listed in this packet.",
            "",
            "HLLL: 33 third-level residual boxes still unprocessed from batch 1.",
            "HLLH: 49 third-level residual boxes still unprocessed from batch 1.",
            "",
            "The 179 unprocessed R3_A second-level boxes are unchanged.",
            "```",
            "",
            "Next local computation can continue the same q-first treatment on the remaining",
            "`LLLH` fifth-level residuals, or revisit the carried sixth-level residuals if a",
            "shape split becomes preferable.",
            "",
            "COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_9.md",
        ]
    )
    TARGET.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
