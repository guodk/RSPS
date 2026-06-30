from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path.cwd()))
from tools.rspr_bernstein import CheckResult, RSPRContext, selector


TARGET = Path(
    "research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5.md"
)
SOURCE = "research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_9.md"
HELPER = "research_outputs/run_r3a_lllh_sixth_batch_5.py"
EXPECTED_INPUTS = 28

ALPHA = (F(47045479961, 1000000000000), F(23522739981, 500000000000))
H4 = (
    F(69603195299230093, 10995116277760000000),
    F(71262362730359, 10737418240000000),
)
SEL = selector(7520, 10010, 10010, 7299, F(9, 100))

LABEL_RE = re.compile(r"^([LH]{4}(?:/[LH]{4}){5}):$")
Q_RE = re.compile(r"^  (q[1235])=\[([^,\]]+),([^\]]+)\]$")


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


def parse_fraction(value: str) -> F:
    return F(value.strip())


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


def add_current_input(
    inputs: list[InputBox],
    current_label: str | None,
    current_q: dict[str, tuple[F, F]],
) -> None:
    if current_label is None:
        return
    required = {"q1", "q2", "q3", "q5"}
    missing = required.difference(current_q)
    if missing:
        raise ValueError(f"incomplete residual box {current_label}: missing {sorted(missing)}")
    inputs.append(
        InputBox(
            current_label,
            current_q["q1"],
            current_q["q2"],
            current_q["q3"],
            current_q["q5"],
        )
    )


def extract_inputs() -> list[InputBox]:
    source_text = Path(SOURCE).read_text(encoding="utf-8")
    try:
        residual_text = source_text.split("## Residual Ledger", 1)[1]
        ledger_text = residual_text.split("```text", 1)[1].split("```", 1)[0]
    except IndexError as exc:
        raise ValueError("could not isolate source residual ledger") from exc

    inputs: list[InputBox] = []
    current_label: str | None = None
    current_q: dict[str, tuple[F, F]] = {}
    for line in ledger_text.splitlines():
        label_match = LABEL_RE.match(line)
        if label_match:
            add_current_input(inputs, current_label, current_q)
            current_label = label_match.group(1)
            current_q = {}
            continue

        q_match = Q_RE.match(line)
        if q_match and current_label is not None:
            name, left, right = q_match.groups()
            current_q[name] = (parse_fraction(left), parse_fraction(right))

    add_current_input(inputs, current_label, current_q)

    labels = [box.label for box in inputs]
    if len(inputs) != EXPECTED_INPUTS:
        raise ValueError(f"expected {EXPECTED_INPUTS} residual boxes, found {len(inputs)}")
    if len(set(labels)) != len(labels):
        raise ValueError("duplicate residual labels in source ledger")
    if any(not label.startswith("LLLH/") for label in labels):
        raise ValueError("source ledger contains a non-LLLH residual label")
    return inputs


def residual_inputs_from_batch9() -> list[InputBox]:
    return extract_inputs()


def count_classes(children: list[ClassifiedChild]) -> tuple[int, int, int, int]:
    positive = len(labels_for(children, "positive"))
    empty = len(labels_for(children, "empty"))
    mixed = len(labels_for(children, "mixed-residual"))
    frequency = len(labels_for(children, "frequency-residual"))
    return positive, empty, mixed, frequency


def total_counts(
    children_by_parent: list[tuple[InputBox, list[ClassifiedChild]]]
) -> tuple[int, int, int, int]:
    total_positive = total_empty = total_mixed = total_frequency = 0
    for _parent, children in children_by_parent:
        positive, empty, mixed, frequency = count_classes(children)
        total_positive += positive
        total_empty += empty
        total_mixed += mixed
        total_frequency += frequency
    return total_positive, total_empty, total_mixed, total_frequency


def render_report(
    inputs: list[InputBox],
    children_by_parent: list[tuple[InputBox, list[ClassifiedChild]]],
    complete: bool,
) -> str:
    completed = {parent.label: children for parent, children in children_by_parent}
    total_positive, total_empty, total_mixed, total_frequency = total_counts(children_by_parent)
    total_residual = total_mixed + total_frequency
    completed_count = len(children_by_parent)
    processed_children = completed_count * 16

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `restartable-local-computation-packet`.",
        "",
    ]
    if complete:
        lines.extend(
            [
                "This packet processes the twenty-eight carried `000x` `R3_A` `LLLH`",
                "sixth-level residual boxes left by batch 9.  It uses the same endpoint",
                "convention and selector as the earlier R3_A residual batches.  It does",
                "not process the twenty-one seventh-level mixed residuals left by",
                "sixth-batch 1, the fifty-seven seventh-level mixed residuals left by",
                "sixth-batch 2, the one hundred twenty-two seventh-level mixed residuals",
                "left by sixth-batch 3, the four eighth-level frequency residuals left by",
                "sixth-batch 3 frequency closure, the forty-one seventh-level mixed",
                "residuals left by sixth-batch 4, the twelve sixth-level residuals left",
                "by batch 10, the twenty-eight sixth-level residuals left by batch 11,",
                "`HLLL`, `HLLH`, unprocessed second-level `R3_A` boxes, `R2`,",
                "`R2_mid_*`, `R2_top_*`, `R3_B*`, `R3_C*`, `100x`, or tail residuals.",
            ]
        )
    else:
        lines.extend(
            [
                "This is a partial replay packet for the twenty-eight carried `000x`",
                "`R3_A` `LLLH` sixth-level residual boxes left by batch 9.  It has",
                f"classified {completed_count} of {len(inputs)} selected sixth-level",
                "boxes.  Re-running the helper resumes the same deterministic replay",
                "from the source ledger and rewrites this packet.",
            ]
        )
    lines.extend(
        [
            "",
            "This is a local computation packet.  It is not a global proof, not a",
            "counterexample, not a no-common-`P^5` obstruction, and not branch",
            "exhaustion.",
            "",
            "## Input Residual Source",
            "",
            f"Input residuals come from `{SOURCE}`.  The helper parses that packet's",
            f"residual ledger and asserts exactly {EXPECTED_INPUTS} sixth-level",
            "residual boxes before classification.",
            "",
            "## Checker",
            "",
            "Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.",
            "The one-off replay helper is",
            f"`{HELPER}`; it only imports the existing checker API, parses the",
            "source residual ledger, and writes this report.",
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
    )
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
    for parent in inputs:
        children = completed.get(parent.label)
        if children is None:
            lines.extend([f"{parent.label}: pending.", ""])
            continue
        positive, empty, mixed, frequency = count_classes(children)
        lines.extend(
            [
                f"{parent.label}: 16 seventh-level children:",
                f"      {positive} positive, {empty} Hurwitz-empty, {frequency} frequency residual, {mixed} mixed residual.",
                "",
            ]
        )
    if complete:
        lines.extend(
            [
                "Sixth-batch-5 subtotal: 28 sixth-level boxes -> 448 seventh-level children:",
                f"      {total_positive} positive, {total_empty} Hurwitz-empty, {total_frequency} frequency residual, {total_mixed} mixed residual.",
            ]
        )
    else:
        lines.extend(
            [
                f"Sixth-batch-5 partial subtotal: {completed_count} of 28 sixth-level boxes -> {processed_children} classified seventh-level children:",
                f"      {total_positive} positive, {total_empty} Hurwitz-empty, {total_frequency} frequency residual, {total_mixed} mixed residual.",
            ]
        )
    lines.extend(
        [
            "```",
            "",
            "## Positive Children",
            "",
            "For each completed group below, all listed seventh-level labels passed",
            "all-vertex `Delta4>0` and compactified frequency positivity with",
            "`b_7299`.  The displayed rows are the exact minimum rows over the",
            "positive labels in that group.",
            "",
            "```text",
        ]
    )
    if children_by_parent:
        for index, (parent, children) in enumerate(children_by_parent):
            if index:
                lines.append("")
            lines.extend(render_positive_group(parent, children))
    else:
        lines.append("No completed parent group yet.")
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
        ]
    )
    if complete:
        lines.extend(
            [
                "The twenty-eight batch-9 `LLLH` sixth-level residual boxes are now",
                f"replaced by the {total_residual} seventh-level residual boxes listed",
                "above.  The remaining carried sixth-level residual groups are",
                "unchanged.",
                "",
                "```text",
                "LLLH:",
                "  0 fifth-level residual boxes remain unprocessed.",
                "  40 sixth-level residual boxes are still carried unchanged:",
                "    12 from batch 10,",
                "    28 from batch 11.",
                "  21 seventh-level mixed residual boxes from sixth-batch 1 are carried unchanged.",
                "  57 seventh-level mixed residual boxes from sixth-batch 2 are carried unchanged.",
                "  122 seventh-level mixed residual boxes from sixth-batch 3 are carried unchanged.",
                "  4 eighth-level frequency residual boxes from sixth-batch 3 frequency closure are carried unchanged.",
                "  41 seventh-level mixed residual boxes from sixth-batch 4 are carried unchanged.",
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
                f"COMPUTATION_DONE output={TARGET.as_posix()}",
            ]
        )
    else:
        pending = len(inputs) - completed_count
        lines.extend(
            [
                "This partial packet does not replace the batch-9 sixth-level residual",
                "set.  Completed seventh-level residuals are listed above, and the",
                f"remaining {pending} sixth-level source boxes are still pending in this",
                "same replay.",
                "",
                "```text",
                f"completed sixth-level boxes: {completed_count}",
                f"pending sixth-level boxes: {pending}",
                f"classified seventh-level children: {processed_children}",
                f"current residual children: {total_residual}",
                "```",
                "",
                f"COMPUTATION_PARTIAL output={TARGET.as_posix()}",
            ]
        )
    return "\n".join(lines) + "\n"


def write_report(
    inputs: list[InputBox],
    children_by_parent: list[tuple[InputBox, list[ClassifiedChild]]],
    complete: bool,
) -> None:
    TARGET.write_text(render_report(inputs, children_by_parent, complete), encoding="utf-8")


def main() -> None:
    inputs = extract_inputs()
    ctx = RSPRContext()
    child_labels = ["".join(bits) for bits in product("LH", repeat=4)]
    children_by_parent: list[tuple[InputBox, list[ClassifiedChild]]] = []

    try:
        for index, parent in enumerate(inputs, start=1):
            children = [classify(ctx, parent, label) for label in child_labels]
            children_by_parent.append((parent, children))
            positive, empty, mixed, frequency = count_classes(children)
            print(
                f"{index}/{len(inputs)} {parent.label}: "
                f"{positive} positive, {empty} empty, "
                f"{frequency} frequency residual, {mixed} mixed residual",
                flush=True,
            )
            write_report(inputs, children_by_parent, complete=False)
    except Exception:
        write_report(inputs, children_by_parent, complete=False)
        raise

    write_report(inputs, children_by_parent, complete=True)


if __name__ == "__main__":
    main()
