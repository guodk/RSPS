from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.rspr_bernstein import CheckResult, RSPRContext, selector


TARGET = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_1.md"
)
SOURCE = (
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3.md"
)

ALPHA = (F(47045479961, 1000000000000), F(23522739981, 500000000000))
H4 = (
    F(69603195299230093, 10995116277760000000),
    F(71262362730359, 10737418240000000),
)
SELECTORS = [
    ("b_7299", selector(7520, 10010, 10010, 7299, F(9, 100)), 16),
    ("b_001", selector(7520, 10010, 10010, 7299, F(1, 100)), 18),
    ("b_0001", selector(7520, 10010, 10010, 7299, F(1, 10000)), 18),
]


@dataclass(frozen=True)
class InputBox:
    label: str
    q1: tuple[F, F]
    q2: tuple[F, F]
    q3: tuple[F, F]
    q5: tuple[F, F]


@dataclass(frozen=True)
class FrequencyAttempt:
    selector_name: str
    result: CheckResult


@dataclass(frozen=True)
class ClassifiedChild:
    parent: str
    label: str
    box6: list[tuple[F, F]]
    classification: str
    empty: CheckResult
    hurwitz: CheckResult | None = None
    frequency: CheckResult | None = None
    selector_name: str | None = None
    failed_attempts: tuple[FrequencyAttempt, ...] = ()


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


def best_failed(attempts: list[FrequencyAttempt]) -> FrequencyAttempt:
    return max(attempts, key=lambda attempt: attempt.result.value)


def classify(ctx: RSPRContext, parent: InputBox, bits: str) -> ClassifiedChild:
    box6 = child_box(parent, bits)
    empty = ctx.hurwitz_empty_delta4(box6, "k2")
    if empty.ok:
        return ClassifiedChild(parent.label, bits, box6, "empty", empty)

    hurwitz = ctx.hurwitz_positive_delta4(box6)
    if not hurwitz.ok:
        return ClassifiedChild(parent.label, bits, box6, "mixed-residual", empty, hurwitz)

    failed: list[FrequencyAttempt] = []
    for selector_name, selector_value, max_depth in SELECTORS:
        frequency = ctx.frequency_positive(box6, selector_value, max_depth=max_depth)
        if frequency.ok:
            return ClassifiedChild(
                parent.label,
                bits,
                box6,
                "positive",
                empty,
                hurwitz,
                frequency,
                selector_name,
            )
        failed.append(FrequencyAttempt(selector_name, frequency))

    best = best_failed(failed)
    return ClassifiedChild(
        parent.label,
        bits,
        box6,
        "frequency-residual",
        empty,
        hurwitz,
        best.result,
        best.selector_name,
        tuple(failed),
    )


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
    selector_counts: dict[str, int] = {}
    for child in positives:
        assert child.selector_name is not None
        selector_counts[child.selector_name] = selector_counts.get(child.selector_name, 0) + 1
    lines = [f"{parent.label}:", "  positive eighth-level labels:"]
    lines.extend(wrapped_labels([child.label for child in positives]))
    if selector_counts:
        counts = ", ".join(f"{name}: {count}" for name, count in sorted(selector_counts.items()))
        lines.append(f"  selector counts: {counts}.")
    if positives:
        hur_child, hur = least_result(positives, "hurwitz")
        freq_child, freq = least_result(positives, "frequency")
        lines.extend(
            [
                "  least Hurwitz row over positive labels:",
                f"    child {hur_child.label}, {result_row(hur)},",
                f"    {fs(hur.value)}",
                "  least frequency row over positive labels:",
                f"    child {freq_child.label}, selector {freq_child.selector_name}, {result_row(freq)},",
                f"    {fs(freq.value)}",
            ]
        )
    return lines


def render_residual_ledger(children_by_parent: list[tuple[InputBox, list[ClassifiedChild]]]) -> list[str]:
    residuals = [
        child
        for _parent, children in children_by_parent
        for child in children
        if child.classification in {"mixed-residual", "frequency-residual"}
    ]
    if not residuals:
        return ["No eighth-level residual child remains in this closure."]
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
            assert child.frequency is not None and child.selector_name is not None
            lines.extend(
                [
                    "  frequency blocker:",
                    f"    best tested selector {child.selector_name}, {result_row(child.frequency)}",
                    f"    {fs(child.frequency.value)}",
                ]
            )
            if child.failed_attempts:
                lines.append("  tested selectors:")
                for attempt in child.failed_attempts:
                    result = attempt.result
                    lines.append(
                        f"    {attempt.selector_name}: {fs(result.value)} at "
                        f"{result.vertex}, {interval_s(result.slab or (F(0), F(0)))}, depth {result.depth}"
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
            "LLLH/HHHH/HHHL/HHHH/LHHH/HHHL/LHHH",
            (F(10781, 2097152), F(21563, 4194304)),
            (F(6207, 4194304), F(97, 65536)),
            (F(4159, 4194304), F(65, 65536)),
            (F(4205, 4194304), F(2103, 2097152)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHL/HLHH/LHHH",
            (F(10783, 2097152), F(21567, 4194304)),
            (F(6205, 4194304), F(3103, 2097152)),
            (F(4159, 4194304), F(65, 65536)),
            (F(4203, 4194304), F(1051, 1048576)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/LHHL/LLHL",
            (F(5391, 1048576), F(21565, 4194304)),
            (F(3103, 2097152), F(6207, 4194304)),
            (F(4159, 4194304), F(65, 65536)),
            (F(1051, 1048576), F(4205, 4194304)),
        ),
        InputBox(
            "LLLH/HHHH/HHHL/HHHH/HHHH/HLHH/HLHH",
            (F(21567, 4194304), F(337, 65536)),
            (F(1551, 1048576), F(6205, 4194304)),
            (F(4159, 4194304), F(65, 65536)),
            (F(4207, 4194304), F(263, 262144)),
        ),
    ]

    ctx = RSPRContext()
    child_labels = ["".join(bits) for bits in product("LH", repeat=4)]
    children_by_parent = []
    for parent in inputs:
        children = [classify(ctx, parent, label) for label in child_labels]
        children_by_parent.append((parent, children))
        print(f"processed {parent.label}", flush=True)

    group_counts = []
    total_positive = total_empty = total_mixed = total_frequency = 0
    selector_totals: dict[str, int] = {}
    for parent, children in children_by_parent:
        positive = len(labels_for(children, "positive"))
        empty = len(labels_for(children, "empty"))
        mixed = len(labels_for(children, "mixed-residual"))
        frequency = len(labels_for(children, "frequency-residual"))
        total_positive += positive
        total_empty += empty
        total_mixed += mixed
        total_frequency += frequency
        for child in children:
            if child.classification == "positive":
                assert child.selector_name is not None
                selector_totals[child.selector_name] = selector_totals.get(child.selector_name, 0) + 1
        group_counts.append((parent.label, positive, empty, mixed, frequency))

    total_residual = total_mixed + total_frequency
    selector_summary = ", ".join(
        f"{name}: {count}" for name, count in sorted(selector_totals.items())
    ) or "none"

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `restartable-local-computation-packet`.",
        "",
        "This packet processes the four `000x` `R3_A` `LLLH` seventh-level",
        "frequency residual boxes left by sixth-batch 3.  It splits each box",
        "once in the four q coordinates and replays the existing selector set",
        "`b_7299`, `b_001`, and `b_0001`.  It does not process any other",
        "`R3_A` branch, `R2`, `100x`, or tail residual.",
        "",
        "This is a local computation packet.  It is not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, and not branch",
        "exhaustion.",
        "",
        "## Input Residual Source",
        "",
        f"Input residuals come from `{SOURCE}`.  They are exactly the four",
        "seventh-level residuals marked with frequency blockers in that packet's",
        "residual ledger.",
        "",
        "## Checker",
        "",
        "Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.",
        "The one-off replay helper is",
        "`research_outputs/run_r3a_lllh_sixth_batch_3_frequency_closure_1.py`.",
        "",
        "```text",
        "b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.",
        "b_001 =s^5+7520s^4+10010s^3+10010s^2+7299s+1/100.",
        "b_0001=s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000.",
        "```",
        "",
        "For each eighth-level child, the replay first checked `k2,Delta4`",
        "emptiness, then all-vertex `Delta4` positivity with degree",
        "`(4,2,2,2,2,2,0)`, and finally compactified frequency positivity with",
        "`b_7299` at `max_depth=16`, then `b_001` and `b_0001` at",
        "`max_depth=18` when needed.",
        "",
        "## Selected Seventh-Level Frequency Residuals",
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
            "Each selected seventh-level residual was split once in each q coordinate.",
            "An eighth-level label `F in {L,H}^4` means that `q1,q2,q3,q5` use",
            "the lower or upper half of the displayed seventh-level intervals",
            "according to the four bits of `F`; `alpha` and `h4` remain unchanged.",
            "",
            "## Classification Counts",
            "",
            "```text",
        ]
    )
    for label, positive, empty, mixed, frequency in group_counts:
        lines.extend(
            [
                f"{label}: 16 eighth-level children:",
                f"      {positive} positive, {empty} Hurwitz-empty, {frequency} frequency residual, {mixed} mixed residual.",
                "",
            ]
        )
    lines.extend(
        [
            "Sixth-batch-3 frequency-closure-1 subtotal: 4 seventh-level boxes -> 64 eighth-level children:",
            f"      {total_positive} positive, {total_empty} Hurwitz-empty, {total_frequency} frequency residual, {total_mixed} mixed residual.",
            f"Selector positives: {selector_summary}.",
            "```",
            "",
            "## Positive Children",
            "",
            "For each group below, all listed eighth-level labels passed all-vertex",
            "`Delta4>0` and compactified frequency positivity with the displayed",
            "selector.  The displayed rows are the exact minimum rows over the",
            "positive labels in that group.",
            "",
            "```text",
        ]
    )
    for index, (parent, children) in enumerate(children_by_parent):
        if index:
            lines.append("")
        lines.extend(render_positive_group(parent, children))
    lines.extend(["```", "", "## Empty Ledger", ""])
    if total_empty == 0:
        lines.append("No Hurwitz-empty eighth-level child was classified in this closure.")
    else:
        lines.append("Hurwitz-empty children are included in the classification count.")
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
            "The four batch-3 `LLLH` seventh-level frequency residual boxes are now",
            f"replaced by {total_residual} eighth-level residual boxes listed above.",
            "The 122 seventh-level mixed residual boxes from sixth-batch 3 are",
            "carried unchanged.",
            "",
            "```text",
            "LLLH:",
            "  0 fifth-level residual boxes remain unprocessed.",
            "  77 sixth-level residual boxes are still carried unchanged:",
            "    9 from batch 8,",
            "    28 from batch 9,",
            "    12 from batch 10,",
            "    28 from batch 11.",
            "  21 seventh-level mixed residual boxes from sixth-batch 1 are carried unchanged.",
            "  57 seventh-level mixed residual boxes from sixth-batch 2 are carried unchanged.",
            "  122 seventh-level mixed residual boxes from sixth-batch 3 are carried unchanged.",
            f"  {total_residual} eighth-level residual boxes are newly carried from this closure:",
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
            "COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_1.md",
        ]
    )
    TARGET.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
