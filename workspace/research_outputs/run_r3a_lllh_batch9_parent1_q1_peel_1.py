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
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_1.md"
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
    rows = []
    counts: Counter[str] = Counter()
    for label in MIXED_LABELS:
        box6 = child_box(parent, label)
        for suffix, child in split_q1(box6):
            empty = ctx.hurwitz_empty_delta4(child, "k2")
            if empty.ok:
                kind = "hurwitz_empty"
                blocker = empty
            else:
                hurwitz = ctx.hurwitz_positive_delta4(child)
                if hurwitz.ok:
                    frequency = ctx.frequency_positive(child, SEL, max_depth=16)
                    if frequency.ok:
                        kind = "selector_positive"
                        blocker = frequency
                    else:
                        kind = "frequency_residual"
                        blocker = frequency
                else:
                    kind = "hurwitz_mixed"
                    blocker = empty
            counts[kind] += 1
            rows.append((f"{label}_{suffix}", kind, child, blocker))
            print("PEEL", label, suffix, kind, flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-parent1-q1-peel`.",
        "",
        "This packet peels the two `k2,Delta4` mixed children left by the first",
        "batch-9 parent after the frequency replay closed the other 14 children.",
        "Each mixed child is split once in q1 and classified with the usual",
        "`b_7299` selector when Hurwitz-positive.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_parent1_q1_peel_1.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"input mixed children: {len(MIXED_LABELS)}",
        f"q1 children checked: {len(rows)}",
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
    for label, kind, child, blocker in rows:
        lines.append(f"- {label}: {kind}; {box_text(child)}; B={blocker}")
    lines.extend(
        [
            "```",
            "",
            "## Carry Forward",
            "",
            "For the first batch-9 parent, the current local state is:",
            "",
            "```text",
            "14 original seventh-level children certified positive by frequency replay,",
            f"{counts['selector_positive']} q1-peel children certified positive,",
            f"{counts['frequency_residual']} q1-peel frequency residuals,",
            f"{counts['hurwitz_mixed']} q1-peel k2,Delta4 mixed residuals.",
            "```",
            "",
            "R3A_LLLH_BATCH9_PARENT1_Q1_PEEL_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(counts), flush=True)


if __name__ == "__main__":
    main()
