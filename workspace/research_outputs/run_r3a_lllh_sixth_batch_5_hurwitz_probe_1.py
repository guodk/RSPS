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
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5_hurwitz_probe_1.md"
)
SHARD_SIZE = 7


def main() -> None:
    all_inputs = residual_inputs_from_batch9()
    inputs = all_inputs[:SHARD_SIZE]
    ctx = RSPRContext()
    labels = ["".join(bits) for bits in product("LH", repeat=4)]

    group_rows = []
    residual_rows = []
    totals: Counter[str] = Counter()
    for parent_index, parent in enumerate(inputs, start=1):
        counts: Counter[str] = Counter()
        for child_label in labels:
            box6 = child_box(parent, child_label)
            empty = ctx.hurwitz_empty_delta4(box6, "k2")
            if empty.ok:
                kind = "hurwitz_empty"
            else:
                positive = ctx.hurwitz_positive_delta4(box6)
                if positive.ok:
                    kind = "hurwitz_positive"
                else:
                    kind = "hurwitz_mixed"
                    residual_rows.append((parent.label, child_label, box6, positive, empty))
            counts[kind] += 1
            totals[kind] += 1
        group_rows.append((parent.label, counts))
        print("PARENT_DONE", parent_index, parent.label, dict(counts), flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-hurwitz-only-probe`.",
        "",
        "This packet probes the first seven of the 28 batch-9 sixth-level",
        "`LLLH` residual boxes using only the Hurwitz gates. It deliberately",
        "does not call compactified frequency positivity, because the full",
        "selector replay for this shard stalled before completing one parent.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global",
        "proof, not a counterexample, not a no-common-`P^5` obstruction,",
        "and not branch exhaustion.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_sixth_batch_5_hurwitz_probe_1.py",
        "```",
        "",
        "## Inputs",
        "",
        "```text",
        f"alpha={interval_s(ALPHA)}",
        f"h4={interval_s(H4)}",
        f"batch-9 residuals parsed: {len(all_inputs)}",
        f"shard residuals probed: {len(inputs)}",
        f"children checked: {len(inputs) * len(labels)}",
        "```",
        "",
        "## Hurwitz Counts",
        "",
        "```text",
    ]
    for label, counts in group_rows:
        lines.append(
            f"{label}: positive={counts['hurwitz_positive']}, "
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
            "## Mixed Ledger",
            "",
        ]
    )
    if residual_rows:
        lines.append("```text")
        for parent_label, child_label, box6, positive, empty in residual_rows:
            lines.extend(
                [
                    f"{parent_label}/{child_label}:",
                    f"  q1={interval_s(box6[1])}",
                    f"  q2={interval_s(box6[2])}",
                    f"  q3={interval_s(box6[3])}",
                    f"  q5={interval_s(box6[4])}",
                    f"  blocker lower: {positive}",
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
            "This probe does not replace the batch-9 residual ledger. It shows how",
            "many children are ready for a separate frequency replay and how many",
            "remain at the `k2,Delta4` Hurwitz gate.",
            "",
            "R3A_LLLH_SIXTH_BATCH_5_HURWITZ_PROBE_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5_hurwitz_probe_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(totals), flush=True)


if __name__ == "__main__":
    main()
