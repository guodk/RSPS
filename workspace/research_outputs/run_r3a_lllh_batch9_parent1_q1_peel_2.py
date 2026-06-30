from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_outputs.run_r3a_lllh_sixth_batch_4 import (  # noqa: E402
    RSPRContext,
    SEL,
    child_box,
    interval_s,
)
from research_outputs.run_r3a_lllh_sixth_batch_5 import residual_inputs_from_batch9  # noqa: E402


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_2.md"
)
MIXED_LABELS = ("HHHL", "HHHH")


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_q1(box6: list[tuple[F, F]]) -> list[tuple[str, list[tuple[F, F]]]]:
    children = []
    for side, interval in enumerate(bisect_interval(box6[1])):
        child = list(box6)
        child[1] = interval
        children.append((f"q1{side}", child))
    return children


def classify(ctx: RSPRContext, box6: list[tuple[F, F]]) -> tuple[str, object, object, object | None]:
    empty = ctx.hurwitz_empty_delta4(box6, "k2")
    if empty.ok:
        return "hurwitz_empty", empty, empty, None
    hurwitz = ctx.hurwitz_positive_delta4(box6)
    if hurwitz.ok:
        frequency = ctx.frequency_positive(box6, SEL, max_depth=16)
        if frequency.ok:
            return "selector_positive", hurwitz, hurwitz, frequency
        return "frequency_residual", hurwitz, hurwitz, frequency
    return "hurwitz_mixed", hurwitz, empty, None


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
    parent = residual_inputs_from_batch9()[0]
    inputs = []
    for label in MIXED_LABELS:
        box6 = child_box(parent, label)
        high = split_q1(box6)[1][1]
        inputs.append((f"{label}_q11", high))

    rows = []
    counts: Counter[str] = Counter()
    for input_label, input_box in inputs:
        for suffix, child in split_q1(input_box):
            kind, positive, blocker, frequency = classify(ctx, child)
            counts[kind] += 1
            rows.append((f"{input_label}_{suffix}", kind, child, positive, blocker, frequency))
            print("PEEL", input_label, suffix, kind, flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-parent1-q1-peel-second`.",
        "",
        "This packet continues the q1 staircase for the first batch9 parent.",
        "It starts from the two q1-high mixed children left by",
        "`parent1_q1_peel_1`, splits each once more in q1, and checks any",
        "Hurwitz-positive child with the usual `b_7299` selector.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_parent1_q1_peel_2.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"input q1-high mixed children: {len(inputs)}",
        f"second q1 children checked: {len(rows)}",
        f"selector-positive children: {counts['selector_positive']}",
        f"frequency residual children: {counts['frequency_residual']}",
        f"Hurwitz-empty children: {counts['hurwitz_empty']}",
        f"k2,Delta4 mixed children: {counts['hurwitz_mixed']}",
        "```",
        "",
        "## Ledger",
        "",
        "```text",
    ]
    for label, kind, child, positive, blocker, frequency in rows:
        result = frequency if frequency is not None else blocker
        lines.append(f"- {label}: {kind}; {box_text(child)}; A={positive}; B={blocker}; F={result}")
    lines.extend(
        [
            "```",
            "",
            "## Carry Forward",
            "",
            "This packet adds the second q1-peel layer for parent1 only.",
            "It does not replace the full batch9 residual ledger.",
            "",
            "R3A_LLLH_BATCH9_PARENT1_Q1_PEEL_2_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_2.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(counts), flush=True)


if __name__ == "__main__":
    main()
