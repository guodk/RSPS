from __future__ import annotations

from collections import Counter
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_outputs.run_r2_monotone_boundary_closure_16 import (  # noqa: E402
    box_text,
    classify,
    closure14_mixed_residuals,
    format_counts,
    result_line,
    split_q5_q2,
)


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md"
)


def main() -> None:
    parents = closure14_mixed_residuals()
    counts: Counter[str] = Counter()
    selector_counts: Counter[str] = Counter()
    selector_positives = []
    frequency_residuals = []
    hurwitz_empties = []
    hurwitz_mixed = []

    for index, (label, box) in enumerate(parents, start=1):
        for suffix, child in split_q5_q2(box):
            child_label = f"{label}_{suffix}"
            kind, hurwitz, blocker, selector_name = classify(child)
            counts[kind] += 1
            if kind == "selector_positive":
                assert selector_name is not None
                selector_counts[selector_name] += 1
                selector_positives.append((child_label, child, hurwitz, blocker, selector_name))
            elif kind == "frequency_residual":
                frequency_residuals.append((child_label, child, hurwitz, blocker, selector_name))
            elif kind == "hurwitz_empty":
                hurwitz_empties.append((child_label, child, hurwitz, blocker, selector_name))
            else:
                hurwitz_mixed.append((child_label, child, hurwitz, blocker, selector_name))
        if index % 5 == 0:
            print("PROGRESS", index, "parents", dict(counts), flush=True)

    total_children = len(parents) * 4
    residual_count = counts["frequency_residual"] + counts["hurwitz_mixed"]
    closed = residual_count == 0

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `partial-r2-mixed-q5-q2-ledger`.",
        "",
        "This packet is a bounded replacement for the stopped `closure_16` run.",
        "It replays only the q5/q2 split of the 65 `000x` R2 `k2,Delta4`",
        "mixed residual parents left by closure 14. It deliberately does not run",
        "the expensive direction probe and does not use a process pool.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global proof,",
        "not a counterexample, not a no-common-`P^5` obstruction, and not branch",
        "exhaustion.",
        "",
        "## Inputs",
        "",
        "- `research_outputs/run_r2_monotone_boundary_closure_14.out`",
        "- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md`",
        "- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_16.md`",
        "- `tools/rspr_bernstein.py`",
        "",
        "The 65 input parents are exactly the `RESIDUAL mixed` lines in the",
        "closure-14 console ledger. Each parent is split once in `q5` and once",
        "in `q2`, giving four children per parent.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_monotone_boundary_closure_17_q5q2_ledger_1.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"input parents: {len(parents)}",
        f"q5/q2 children checked: {total_children}",
        f"selector-positive children: {counts['selector_positive']}",
        f"frequency residual children: {counts['frequency_residual']}",
        f"Hurwitz-empty children: {counts['hurwitz_empty']}",
        f"k2,Delta4 mixed children: {counts['hurwitz_mixed']}",
        f"residual children carried: {residual_count}",
        f"closed: {int(closed)}",
        "```",
        "",
        "Selector use among positives:",
        "",
        "```text",
    ]
    for name in sorted(selector_counts):
        lines.append(f"{name}: {selector_counts[name]}")
    if not selector_counts:
        lines.append("NONE")
    lines.extend(
        [
            "```",
            "",
            "The count string from the exact replay is:",
            "",
            "```text",
            format_counts(counts),
            "```",
            "",
            "## Positive Ledger",
            "",
            "The following q5/q2 children are certified positive by all-vertex",
            "`k2,Delta4` Hurwitz positivity plus the listed fixed selector.",
            "",
        ]
    )
    if selector_positives:
        lines.append("```text")
        for label, box, hurwitz, blocker, selector_name in selector_positives:
            lines.append(result_line("POS", label, "selector_positive", box, hurwitz, blocker, selector_name))
        lines.append("```")
    else:
        lines.append("No selector-positive child was certified.")

    lines.extend(["", "## Hurwitz-Empty Ledger", ""])
    if hurwitz_empties:
        lines.append("```text")
        for label, box, hurwitz, blocker, selector_name in hurwitz_empties:
            lines.append(result_line("EMPTY", label, "hurwitz_empty", box, hurwitz, blocker, selector_name))
        lines.append("```")
    else:
        lines.append("No Hurwitz-empty child was certified in this q5/q2 replay.")

    lines.extend(["", "## Frequency Residual Ledger", ""])
    if frequency_residuals:
        lines.append("```text")
        for label, box, hurwitz, blocker, selector_name in frequency_residuals:
            lines.append(result_line("FREQ", label, "frequency_residual", box, hurwitz, blocker, selector_name))
        lines.append("```")
    else:
        lines.append("No frequency residual child remains after this q5/q2 replay.")

    lines.extend(["", "## Mixed Residual Ledger", ""])
    if hurwitz_mixed:
        lines.append("```text")
        for label, box, hurwitz, blocker, selector_name in hurwitz_mixed:
            lines.append(result_line("MIXED", label, "hurwitz_mixed", box, hurwitz, blocker, selector_name))
        lines.append("```")
    else:
        lines.append("No k2,Delta4 mixed child remains after this q5/q2 replay.")

    lines.extend(
        [
            "",
            "## Carry Forward",
            "",
            "Closure 14 left 65 mixed residual parents. This packet replaces them by:",
            "",
            "```text",
            f"{counts['selector_positive']} selector-positive children,",
            f"{counts['frequency_residual']} frequency residual children,",
            f"{counts['hurwitz_empty']} Hurwitz-empty children,",
            f"{counts['hurwitz_mixed']} k2,Delta4 mixed children.",
            "```",
            "",
            "This is not a full R2 closure. The remaining R2 obligations after this",
            "bounded replay are the 5 q5/q2 frequency residual children and the",
            "140 q5/q2 `k2,Delta4` mixed children, plus the separate closure-15",
            "three-vertex bridge issue if one wants to adopt that conditional result.",
            "",
            "R2_MONOTONE_BOUNDARY_CLOSURE_17_Q5Q2_LEDGER_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md",
            "",
        ]
    )

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", format_counts(counts), "residual_count", residual_count, flush=True)


if __name__ == "__main__":
    main()
