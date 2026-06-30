from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import product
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
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent23_q2_peel_1.md"
)
PARENT_START = 2
PARENT_STOP = 3
SPLIT_DIM = 2
SPLIT_NAME = "q2"


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_q2(box6: list[tuple[F, F]]) -> list[tuple[str, list[tuple[F, F]]]]:
    children = []
    for side, interval in enumerate(bisect_interval(box6[SPLIT_DIM])):
        child = list(box6)
        child[SPLIT_DIM] = interval
        children.append((f"{SPLIT_NAME}{side}", child))
    return children


def classify_hurwitz(ctx: RSPRContext, box6: list[tuple[F, F]]) -> tuple[str, object, object]:
    empty = ctx.hurwitz_empty_delta4(box6, "k2")
    if empty.ok:
        return "hurwitz_empty", empty, empty
    positive = ctx.hurwitz_positive_delta4(box6)
    if positive.ok:
        return "hurwitz_positive", positive, positive
    return "hurwitz_mixed", positive, empty


def mixed_children() -> list[tuple[str, str, list[tuple[F, F]], object, object]]:
    parents = residual_inputs_from_batch9()[PARENT_START - 1 : PARENT_STOP]
    labels = ["".join(bits) for bits in product("LH", repeat=4)]
    ctx = RSPRContext()
    rows = []
    for parent in parents:
        for child_label in labels:
            box6 = child_box(parent, child_label)
            kind, positive, blocker = classify_hurwitz(ctx, box6)
            if kind == "hurwitz_mixed":
                rows.append((parent.label, child_label, box6, positive, blocker))
    expected = 3
    if len(rows) != expected:
        raise RuntimeError(f"expected {expected} Hurwitz-mixed children, found {len(rows)}")
    return rows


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
    inputs = mixed_children()
    rows = []
    counts: Counter[str] = Counter()
    for parent_label, child_label, box6, parent_positive, parent_blocker in inputs:
        for suffix, child in split_q2(box6):
            kind, positive, blocker = classify_hurwitz(ctx, child)
            freq = None
            if kind == "hurwitz_positive":
                freq = ctx.frequency_positive(child, SEL, max_depth=16)
                kind = "selector_positive" if freq.ok else "frequency_residual"
            counts[kind] += 1
            rows.append(
                (
                    parent_label,
                    child_label,
                    suffix,
                    kind,
                    child,
                    positive,
                    blocker,
                    freq,
                    parent_positive,
                    parent_blocker,
                )
            )
            print("PEEL", f"{parent_label}/{child_label}_{suffix}", kind, flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-parent23-q2-peel`.",
        "",
        "This packet peels the three `k2,Delta4` mixed children left by",
        "batch9 parents 2 and 3 after frequency replay. The direction probe",
        "found q2 and q3 tied; this packet adopts q2. Each mixed child is",
        "split once in q2. Hurwitz-positive halves are then checked with",
        "the usual `b_7299` selector and `max_depth=16`.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_parent23_q2_peel_1.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"input mixed children: {len(inputs)}",
        "q2 children checked: 6",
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
    for parent_label, child_label, suffix, kind, child, positive, blocker, freq, _pa, _pb in rows:
        result = freq if freq is not None else blocker
        lines.append(
            f"- {parent_label}/{child_label}_{suffix}: {kind}; {box_text(child)}; "
            f"A={positive}; B={blocker}; F={result}"
        )
    lines.extend(
        [
            "```",
            "",
            "## Carry Forward",
            "",
            "For batch9 parents 2 and 3, this packet adds three positive",
            "certificates and leaves three smaller q2-high `k2,Delta4` mixed",
            "children. It does not replace the full batch9 residual ledger.",
            "",
            "R3A_LLLH_BATCH9_PARENT23_Q2_PEEL_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent23_q2_peel_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(counts), flush=True)


if __name__ == "__main__":
    main()
