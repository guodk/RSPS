from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from tools.rspr_bernstein import CheckResult, RSPRContext, selector


TARGET = Path(
    "research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3.md"
)
SOURCE = "research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_7.md"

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
    base = f"vertex {result.vertex}, {result.row}, idx {tuple_s(result.index)}"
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


def render_positive_group(parent: InputBox, children: list[ClassifiedChild]) -> list[str]:
    positives = [child for child in children if child.classification == "positive"]
    lines = [f"{parent.label}:", "  positive seventh-level labels:"]
    lines.extend(wrapped_labels([child.label for child in positives]))
    if positives:
        hur_child, hur = least_result(positives, "hurwitz")
        freq_child, freq = least_result(positives, "frequency")
        lines.extend(
            [
                "  least Hurwitz row over positive labels:",
                f"    child {hur_child.label}, {result_row(hur)},",
                f"    {fs(hur.value)}",
                "  least frequency row over positive labels:",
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
        return ["No Hurwitz-empty seventh-level child was classified in this batch."]
    lines = [
        "The following seventh-level children have a negative upper Bernstein row",
        "for `k2,Delta4`.",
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
        if child.classification in {"mixed-residual", "frequency-residual"}
    ]
    if not residuals:
        return ["No seventh-level residual child remains in this batch."]
    lines = [
        "Every residual below remains mixed at the exact `k2,Delta4` gate unless",
        "explicitly marked as a frequency residual.",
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
            "LLLH/HHHH/HHHL/HHHH/LHHH/HHHL",
            (F(10781, 2097152), F(5391, 1048576)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(1051, 1048576), F(2103, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/LHHH/HHHH",
            (F(10781, 2097152), F(5391, 1048576)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(2103, 2097152), F(263, 262144)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/LHHL",
            (F(5391, 1048576), F(10783, 2097152)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(525, 524288), F(2101, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/LHHH",
            (F(5391, 1048576), F(10783, 2097152)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(2101, 2097152), F(1051, 1048576)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/HLHL",
            (F(10783, 2097152), F(337, 65536)),
            (F(1551, 1048576), F(3103, 2097152)),
            (F(2079, 2097152), F(65, 65536)),
            (F(525, 524288), F(2101, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/HLHH",
            (F(10783, 2097152), F(337, 65536)),
            (F(1551, 1048576), F(3103, 2097152)),
            (F(2079, 2097152), F(65, 65536)),
            (F(2101, 2097152), F(1051, 1048576)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/HHLL",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(1039, 1048576), F(2079, 2097152)),
            (F(525, 524288), F(2101, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/HHLH",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(1039, 1048576), F(2079, 2097152)),
            (F(2101, 2097152), F(1051, 1048576)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/HHHL",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(525, 524288), F(2101, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/HHHH",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(2101, 2097152), F(1051, 1048576)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/LHHL",
            (F(5391, 1048576), F(10783, 2097152)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(1051, 1048576), F(2103, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/LHHH",
            (F(5391, 1048576), F(10783, 2097152)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(2103, 2097152), F(263, 262144)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/HLHL",
            (F(10783, 2097152), F(337, 65536)),
            (F(1551, 1048576), F(3103, 2097152)),
            (F(2079, 2097152), F(65, 65536)),
            (F(1051, 1048576), F(2103, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/HLHH",
            (F(10783, 2097152), F(337, 65536)),
            (F(1551, 1048576), F(3103, 2097152)),
            (F(2079, 2097152), F(65, 65536)),
            (F(2103, 2097152), F(263, 262144)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/HHLL",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(1039, 1048576), F(2079, 2097152)),
            (F(1051, 1048576), F(2103, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/HHLH",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(1039, 1048576), F(2079, 2097152)),
            (F(2103, 2097152), F(263, 262144)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/HHHL",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(1051, 1048576), F(2103, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/HHHH",
            (F(10783, 2097152), F(337, 65536)),
            (F(3103, 2097152), F(97, 65536)),
            (F(2079, 2097152), F(65, 65536)),
            (F(2103, 2097152), F(263, 262144)),
        ),
    ]

    ctx = RSPRContext()
    child_labels = ["".join(bits) for bits in product("LH", repeat=4)]
    children_by_parent = [
        (parent, [classify(ctx, parent, label) for label in child_labels])
        for parent in inputs
    ]

    group_counts = []
    total_positive = total_empty = total_mixed = total_frequency = 0
    for parent, children in children_by_parent:
        positive = len(labels_for(children, "positive"))
        empty = len(labels_for(children, "empty"))
        mixed = len(labels_for(children, "mixed-residual"))
        frequency = len(labels_for(children, "frequency-residual"))
        total_positive += positive
        total_empty += empty
        total_mixed += mixed
        total_frequency += frequency
        group_counts.append((parent.label, positive, empty, mixed, frequency))

    total_residual = total_mixed + total_frequency

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `restartable-local-computation-packet`.",
        "",
        "This packet processes the eighteen carried `000x` `R3_A` `LLLH`",
        "sixth-level residual boxes left by batch 7.  It uses the same endpoint",
        "convention and selector as the earlier R3_A residual batches.  It does",
        "not process the twenty-one seventh-level residuals left by",
        "sixth-batch 1, the fifty-seven seventh-level mixed residuals left by",
        "sixth-batch 2, the nine sixth-level residuals left by batch 8,",
        "the twenty-eight sixth-level residuals left by batch 9, the twelve",
        "sixth-level residuals left by batch 10, the twenty-eight sixth-level",
        "residuals left by batch 11, `HLLL`, `HLLH`, unprocessed second-level",
        "`R3_A` boxes, `R2`, `R2_mid_*`, `R2_top_*`, `R3_B*`, `R3_C*`,",
        "`100x`, or tail residuals.",
        "",
        "This is a local computation packet.  It is not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, and not branch",
        "exhaustion.",
        "",
        "## Input Residual Source",
        "",
        f"Input residuals come from `{SOURCE}`.  They are exactly the eighteen",
        "sixth-level residuals recorded in that packet's residual ledger.",
        "",
        "## Checker",
        "",
        "Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.",
        "The one-off replay helper is",
        "`research_outputs/run_r3a_lllh_sixth_batch_3.py`; it only imports the",
        "existing checker API and writes this report.",
        "",
        "```text",
        "b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.",
        "```",
        "",
        "For each seventh-level child, the replay first checked `k2,Delta4`",
        "emptiness, then all-vertex `Delta4` positivity with degree",
        "`(4,2,2,2,2,2,0)`, and finally compactified frequency positivity with",
        "degree `(1,1,1,1,1,1,5)` and `max_depth=16`.",
        "",
        "## Selected Sixth-Level Residuals",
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
            "## Split Strategy",
            "",
            "Each selected sixth-level residual was split once in each q coordinate.",
            "A seventh-level label `F in {L,H}^4` means that `q1,q2,q3,q5` use the",
            "lower or upper half of the displayed sixth-level intervals according",
            "to the four bits of `F`; `alpha` and `h4` remain unchanged.",
            "",
            "## Classification Counts",
            "",
            "```text",
        ]
    )
    for label, positive, empty, mixed, frequency in group_counts:
        lines.extend(
            [
                f"{label}: 16 seventh-level children:",
                f"      {positive} positive, {empty} Hurwitz-empty, {frequency} frequency residual, {mixed} mixed residual.",
                "",
            ]
        )
    lines.extend(
        [
            "Sixth-batch-3 subtotal: 18 sixth-level boxes -> 288 seventh-level children:",
            f"      {total_positive} positive, {total_empty} Hurwitz-empty, {total_frequency} frequency residual, {total_mixed} mixed residual.",
            "```",
            "",
            "## Positive Children",
            "",
            "For each group below, all listed seventh-level labels passed all-vertex",
            "`Delta4>0` and compactified frequency positivity with `b_7299`.  The",
            "displayed rows are the exact minimum rows over the positive labels in",
            "that group.",
            "",
            "```text",
        ]
    )
    for index, (parent, children) in enumerate(children_by_parent):
        if index:
            lines.append("")
        lines.extend(render_positive_group(parent, children))
    lines.extend(["```", "", "## Empty Ledger", ""])
    lines.extend(render_empty_ledger(children_by_parent))
    lines.extend(["", "## Residual Ledger", ""])
    lines.extend(render_residual_ledger(children_by_parent))
    lines.extend(
        [
            "",
            "All residuals keep the common `alpha` and `h4` intervals displayed in",
            "the input section.",
            "",
            "## Carry Forward",
            "",
            "The eighteen batch-7 `LLLH` sixth-level residual boxes are now replaced",
            f"by the {total_residual} seventh-level residual boxes listed above.",
            "The remaining carried sixth-level residual groups are unchanged.",
            "",
            "```text",
            "LLLH:",
            "  0 fifth-level residual boxes remain unprocessed.",
            "  77 sixth-level residual boxes are still carried unchanged:",
            "    9 from batch 8,",
            "    28 from batch 9,",
            "    12 from batch 10,",
            "    28 from batch 11.",
            "  21 seventh-level residual boxes from sixth-batch 1 are carried unchanged:",
            "    0 frequency residual,",
            "    21 mixed residual.",
            "  57 seventh-level mixed residual boxes from sixth-batch 2 are carried unchanged.",
            f"  {total_residual} seventh-level residual boxes are newly carried from this packet:",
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
            "COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3.md",
        ]
    )
    TARGET.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
