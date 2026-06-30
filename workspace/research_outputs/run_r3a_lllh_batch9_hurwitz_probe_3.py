from __future__ import annotations

from collections import Counter
from itertools import product
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_outputs.run_r3a_lllh_sixth_batch_4 import (  # noqa: E402
    RSPRContext,
    child_box,
    interval_s,
)
from research_outputs.run_r3a_lllh_sixth_batch_5 import (  # noqa: E402
    H4,
    ALPHA,
    residual_inputs_from_batch9,
)


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_3.md"
)
PARENT_START = 15
PARENT_STOP = 21


def box_text(box6: list[tuple]) -> str:
    return (
        f"q1={interval_s(box6[1])}; "
        f"q2={interval_s(box6[2])}; "
        f"q3={interval_s(box6[3])}; "
        f"q5={interval_s(box6[4])}; "
        f"h4={interval_s(box6[5])}"
    )


def main() -> None:
    all_inputs = residual_inputs_from_batch9()
    inputs = all_inputs[PARENT_START - 1 : PARENT_STOP]
    ctx = RSPRContext()
    labels = ["".join(bits) for bits in product("LH", repeat=4)]

    group_rows = []
    residual_rows = []
    positive_rows = []
    totals: Counter[str] = Counter()
    for parent_index, parent in enumerate(inputs, start=PARENT_START):
        counts: Counter[str] = Counter()
        for child_label in labels:
            box6 = child_box(parent, child_label)
            empty = ctx.hurwitz_empty_delta4(box6, "k2")
            if empty.ok:
                kind = "hurwitz_empty"
                witness = empty
            else:
                positive = ctx.hurwitz_positive_delta4(box6)
                if positive.ok:
                    kind = "hurwitz_positive"
                    witness = positive
                    positive_rows.append((parent.label, child_label, box6, positive))
                else:
                    kind = "hurwitz_mixed"
                    witness = positive
                    residual_rows.append((parent.label, child_label, box6, positive, empty))
            counts[kind] += 1
            totals[kind] += 1
            print("CHILD_DONE", parent_index, parent.label, child_label, kind, witness, flush=True)
        group_rows.append((parent_index, parent.label, counts))
        print("PARENT_DONE", parent_index, parent.label, dict(counts), flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-hurwitz-only-probe`.",
        "",
        "This packet probes batch9 parents 15-21 using only the exact",
        "`k2,Delta4` Hurwitz gates. It does not call compactified frequency",
        "positivity. The output is intended to split the next shard into the",
        "ordinary-frequency lane and the selected-leaf boundary lane.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global",
        "proof, not a counterexample, not a no-common-`P^5` obstruction,",
        "and not branch exhaustion.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_hurwitz_probe_3.py",
        "```",
        "",
        "## Inputs",
        "",
        "```text",
        f"alpha={interval_s(ALPHA)}",
        f"h4={interval_s(H4)}",
        f"batch-9 residuals parsed: {len(all_inputs)}",
        f"parents probed: {PARENT_START}-{PARENT_STOP}",
        f"shard residuals probed: {len(inputs)}",
        f"children checked: {len(inputs) * len(labels)}",
        "```",
        "",
        "## Hurwitz Counts",
        "",
        "```text",
    ]
    for parent_index, label, counts in group_rows:
        lines.append(
            f"parent{parent_index} {label}: "
            f"positive={counts['hurwitz_positive']}, "
            f"empty={counts['hurwitz_empty']}, mixed={counts['hurwitz_mixed']}"
        )
    lines.extend(
        [
            "",
            "subtotal:",
            f"  hurwitz_positive={totals['hurwitz_positive']}",
            f"  hurwitz_empty={totals['hurwitz_empty']}",
            f"  hurwitz_mixed={totals['hurwitz_mixed']}",
            "```",
            "",
            "## Hurwitz-Positive Lane",
            "",
        ]
    )
    if positive_rows:
        lines.append("```text")
        for parent_label, child_label, box6, positive in positive_rows:
            lines.append(
                f"- {parent_label}/{child_label}: {box_text(box6)}; H={positive}"
            )
        lines.append("```")
    else:
        lines.append("No Hurwitz-positive child appears in this shard.")

    lines.extend(["", "## Mixed Boundary Lane", ""])
    if residual_rows:
        lines.append("```text")
        for parent_label, child_label, box6, positive, empty in residual_rows:
            lines.extend(
                [
                    f"{parent_label}/{child_label}:",
                    f"  {box_text(box6)}",
                    f"  lower blocker: {positive}",
                    f"  empty upper: {empty}",
                    "",
                ]
            )
        if lines[-1] == "":
            lines.pop()
        lines.append("```")
    else:
        lines.append("No Hurwitz-mixed child appears in this shard.")

    lines.extend(
        [
            "",
            "## Carry Forward",
            "",
            "Send the Hurwitz-positive lane to fixed `b_7299` frequency replay.",
            "Send the mixed boundary lane directly to the selected-leaf constrained",
            "`hatF-lambda*Delta4(k2)` audit.",
            "",
            "R3A_LLLH_BATCH9_HURWITZ_PROBE_3_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_3.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(totals), flush=True)


if __name__ == "__main__":
    main()
