from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_mixed_split_direction_probe_1 import closure13_mixed_residuals  # noqa: E402
from research_outputs.run_r2_monotone_boundary_closure_13 import (  # noqa: E402
    bisect,
    first_frequency_certificate,
)
from tools.rspr_bernstein import CheckResult, RSPRContext  # noqa: E402


ctx = RSPRContext()

OUTPUT = Path("research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_16.md")


def classify(box: list[tuple[F, F]]) -> tuple[str, CheckResult, CheckResult, str | None]:
    hurwitz = ctx.hurwitz_positive_delta4(box)
    if hurwitz.ok:
        selector_name, frequency = first_frequency_certificate(box)
        if selector_name is not None:
            return "selector_positive", hurwitz, frequency, selector_name
        return "frequency_residual", hurwitz, frequency, None
    empty = ctx.hurwitz_empty_delta4(box)
    if empty.ok:
        return "hurwitz_empty", hurwitz, empty, None
    return "hurwitz_mixed", hurwitz, empty, None


def closure14_mixed_residuals() -> list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult]]:
    residuals: list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult]] = []
    for label, box, _lower, _upper in closure13_mixed_residuals():
        for side, q5_child in enumerate(bisect(box[4])):
            child = list(box)
            child[4] = q5_child
            kind, hurwitz, blocker, _selector_name = classify(child)
            if kind == "hurwitz_mixed":
                residuals.append((f"{label}_q5{side}", child, hurwitz, blocker))
    return residuals


def split_q5_q2(box: list[tuple[F, F]]) -> list[tuple[str, list[tuple[F, F]]]]:
    children: list[tuple[str, list[tuple[F, F]]]] = []
    for q5_side, q5_child in enumerate(bisect(box[4])):
        q5_box = list(box)
        q5_box[4] = q5_child
        for q2_side, q2_child in enumerate(bisect(q5_box[2])):
            child = list(q5_box)
            child[2] = q2_child
            children.append((f"q5{q5_side}_q2{q2_side}", child))
    return children


def split_dim(box: list[tuple[F, F]], dim: int) -> list[list[tuple[F, F]]]:
    children = []
    for child_interval in bisect(box[dim]):
        child = list(box)
        child[dim] = child_interval
        children.append(child)
    return children


def interval_text(interval: tuple[F, F]) -> str:
    return f"[{interval[0]},{interval[1]}]"


def box_text(box: list[tuple[F, F]]) -> str:
    return (
        f"q1={interval_text(box[1])}; "
        f"q2={interval_text(box[2])}; "
        f"q3={interval_text(box[3])}; "
        f"q5={interval_text(box[4])}; "
        f"h4={interval_text(box[5])}"
    )


def result_line(
    prefix: str,
    label: str,
    kind: str,
    box: list[tuple[F, F]],
    hurwitz: CheckResult,
    blocker: CheckResult,
    selector_name: str | None,
) -> str:
    selector_part = f"; selector={selector_name}" if selector_name is not None else ""
    return (
        f"- {prefix} `{label}`: `{kind}`{selector_part}; "
        f"{box_text(box)}; H={hurwitz}; B={blocker}"
    )


def direction_probe(
    residuals: list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult]]
) -> dict[str, Counter[str]]:
    dim_names = {
        1: "q1",
        2: "q2",
        3: "q3",
        4: "q5",
        5: "h4",
    }
    summary: dict[str, Counter[str]] = {}
    for dim, name in dim_names.items():
        counts: Counter[str] = Counter()
        for _label, box, _hurwitz, _blocker in residuals:
            for child in split_dim(box, dim):
                kind, _h, _b, _selector_name = classify(child)
                counts[kind] += 1
        summary[name] = counts
    return summary


def format_counts(counts: Counter[str]) -> str:
    return (
        f"selector_positive={counts['selector_positive']}, "
        f"frequency_residual={counts['frequency_residual']}, "
        f"hurwitz_empty={counts['hurwitz_empty']}, "
        f"hurwitz_mixed={counts['hurwitz_mixed']}"
    )


def main() -> None:
    closure14_residuals = closure14_mixed_residuals()
    print("closure14_mixed_residuals", len(closure14_residuals), flush=True)

    counts: Counter[str] = Counter()
    selector_counts: Counter[str] = Counter()
    selector_positives = []
    frequency_residuals = []
    hurwitz_empties = []
    hurwitz_mixed = []

    for index, (label, box, _lower, _upper) in enumerate(closure14_residuals, start=1):
        for suffix, child in split_q5_q2(box):
            child_label = f"{label}_{suffix}"
            kind, hurwitz, blocker, selector_name = classify(child)
            counts[kind] += 1
            if kind == "selector_positive":
                assert selector_name is not None
                selector_counts[selector_name] += 1
                selector_positives.append((child_label, child, hurwitz, blocker, selector_name))
                print("POS", child_label, "selector", selector_name, "H", hurwitz, "F", blocker, flush=True)
            elif kind == "frequency_residual":
                frequency_residuals.append((child_label, child, hurwitz, blocker, selector_name))
                print("FREQ", child_label, "H", hurwitz, "B", blocker, flush=True)
            elif kind == "hurwitz_empty":
                hurwitz_empties.append((child_label, child, hurwitz, blocker, selector_name))
                print("EMPTY", child_label, "H", hurwitz, "E", blocker, flush=True)
            else:
                hurwitz_mixed.append((child_label, child, hurwitz, blocker))
                print("MIXED", child_label, "H", hurwitz, "B", blocker, flush=True)
        if index % 5 == 0:
            print("PROGRESS", index, "parents", dict(counts), flush=True)

    print("Q5_Q2_SUMMARY", format_counts(counts), "residual_count", len(frequency_residuals) + len(hurwitz_mixed), flush=True)

    probe_summary: dict[str, Counter[str]] = {}
    if hurwitz_mixed:
        print("DIRECTION_PROBE_INPUT", len(hurwitz_mixed), flush=True)
        probe_summary = direction_probe(hurwitz_mixed)
        for name, probe_counts in probe_summary.items():
            print("PROBE", name, format_counts(probe_counts), flush=True)

    hurwitz_positive = counts["selector_positive"] + counts["frequency_residual"]
    hurwitz_empty = counts["hurwitz_empty"]
    hurwitz_mixed_count = counts["hurwitz_mixed"]
    closed = (counts["frequency_residual"] == 0 and counts["hurwitz_mixed"] == 0)

    lines: list[str] = []
    lines.append("# Computation / Sketch Diagnostic")
    lines.append("")
    lines.append("Classification: `partial-r2-mixed-q5-q2-closure`.")
    lines.append("")
    lines.append(
        "This packet continues the `000x` R2 mixed ledger from "
        "`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md`."
    )
    lines.append("It does not use or modify the separate `closure_15` frequency-residual branch.")
    lines.append("")
    lines.append("## Input")
    lines.append("")
    lines.append("Closure 14 left the q5-split R2 mixed ledger at:")
    lines.append("")
    lines.append("```text")
    lines.append("65 k2,Delta4 mixed residuals")
    lines.append("```")
    lines.append("")
    lines.append(
        "This replay reconstructs those 65 boxes from the closure-13 source residuals, "
        "retains exactly the children that remain `hurwitz_mixed` after the closure-14 q5 split, "
        "and then bisects each such box once in `q5` and once in `q2`."
    )
    lines.append("")
    lines.append("## Reproducer")
    lines.append("")
    lines.append("```text")
    lines.append("research_outputs/run_r2_monotone_boundary_closure_16.py")
    lines.append("```")
    lines.append("")
    lines.append("Run from the RSPR workspace as:")
    lines.append("")
    lines.append("```text")
    lines.append("env UV_CACHE_DIR=.uv-cache XDG_CACHE_HOME=.cache PYTHONDONTWRITEBYTECODE=1 \\")
    lines.append("  PYTHONUNBUFFERED=1 uv run --no-project --python-preference only-system \\")
    lines.append("  python research_outputs/run_r2_monotone_boundary_closure_16.py")
    lines.append("```")
    lines.append("")
    lines.append("## q5/q2 Result")
    lines.append("")
    lines.append(f"The 65 residual parents produce `{65 * 4}` q5/q2 children.")
    lines.append("")
    lines.append("Exact Hurwitz-level counts:")
    lines.append("")
    lines.append("```text")
    lines.append(f"Hurwitz-positive children: {hurwitz_positive}")
    lines.append(f"Hurwitz-empty children:    {hurwitz_empty}")
    lines.append(f"Hurwitz-mixed children:    {hurwitz_mixed_count}")
    lines.append("```")
    lines.append("")
    lines.append("Refined by selector/frequency status:")
    lines.append("")
    lines.append("```text")
    lines.append(f"selector-positive children: {counts['selector_positive']}")
    lines.append(f"frequency residual children: {counts['frequency_residual']}")
    lines.append(f"Hurwitz-empty children:      {counts['hurwitz_empty']}")
    lines.append(f"k2,Delta4 mixed children:    {counts['hurwitz_mixed']}")
    lines.append("```")
    lines.append("")
    lines.append("Selector use among positives:")
    lines.append("")
    lines.append("```text")
    for selector_name in sorted(selector_counts):
        lines.append(f"{selector_name}: {selector_counts[selector_name]}")
    if not selector_counts:
        lines.append("(none)")
    lines.append("```")
    lines.append("")
    if closed:
        lines.append("The q5/q2 closure closes this mixed ledger at the tested granularity.")
    else:
        lines.append("The q5/q2 closure does not close this mixed ledger at the tested granularity.")
    lines.append("")
    lines.append("## Selector-Positive Children")
    lines.append("")
    if selector_positives:
        for child_label, child, hurwitz, blocker, selector_name in selector_positives:
            lines.append(result_line("POSITIVE", child_label, "selector_positive", child, hurwitz, blocker, selector_name))
    else:
        lines.append("(none)")
    lines.append("")
    lines.append("## Frequency Residual Children")
    lines.append("")
    if frequency_residuals:
        for child_label, child, hurwitz, blocker, selector_name in frequency_residuals:
            lines.append(result_line("FREQUENCY", child_label, "frequency_residual", child, hurwitz, blocker, selector_name))
    else:
        lines.append("(none)")
    lines.append("")
    lines.append("## Hurwitz-Empty Children")
    lines.append("")
    if hurwitz_empties:
        for child_label, child, hurwitz, blocker, selector_name in hurwitz_empties:
            lines.append(result_line("EMPTY", child_label, "hurwitz_empty", child, hurwitz, blocker, selector_name))
    else:
        lines.append("(none)")
    lines.append("")
    lines.append("## Mixed Residual Ledger")
    lines.append("")
    if hurwitz_mixed:
        lines.append(f"The remaining mixed ledger has `{len(hurwitz_mixed)}` children:")
        lines.append("")
        for child_label, child, hurwitz, blocker in hurwitz_mixed:
            lines.append(result_line("MIXED", child_label, "hurwitz_mixed", child, hurwitz, blocker, None))
    else:
        lines.append("(none)")
    lines.append("")
    if probe_summary:
        lines.append("## Next Direction Probe")
        lines.append("")
        lines.append(
            "Because q5/q2 did not close the mixed ledger, each remaining mixed child was bisected once "
            "in a single coordinate to estimate the next most informative split."
        )
        lines.append("")
        lines.append("```text")
        for name in ["q1", "q2", "q3", "q5", "h4"]:
            probe_counts = probe_summary[name]
            promoted = probe_counts["selector_positive"] + probe_counts["frequency_residual"] + probe_counts["hurwitz_empty"]
            lines.append(f"{name}: {format_counts(probe_counts)}, promoted_or_empty={promoted}")
        lines.append("```")
        best_name = max(
            probe_summary,
            key=lambda name: (
                probe_summary[name]["selector_positive"]
                + probe_summary[name]["frequency_residual"]
                + probe_summary[name]["hurwitz_empty"],
                probe_summary[name]["selector_positive"],
                -probe_summary[name]["frequency_residual"],
            ),
        )
        lines.append("")
        lines.append(
            f"Most informative next probe: split the remaining mixed ledger in `{best_name}`. "
            "This has the largest one-step promoted-or-empty count under the same exact gates."
        )
        lines.append("")
    lines.append("## Ledger Update")
    lines.append("")
    lines.append("Before this packet:")
    lines.append("")
    lines.append("```text")
    lines.append("adopted R2 mixed positives: 88")
    lines.append("frequency residuals: 1")
    lines.append("k2,Delta4 mixed residuals: 65")
    lines.append("```")
    lines.append("")
    lines.append("After this packet, for the 65-box mixed ledger only:")
    lines.append("")
    lines.append("```text")
    lines.append(f"new selector positives: {counts['selector_positive']}")
    lines.append(f"new frequency residuals: {counts['frequency_residual']}")
    lines.append(f"new Hurwitz-empty children: {counts['hurwitz_empty']}")
    lines.append(f"carried k2,Delta4 mixed residuals: {counts['hurwitz_mixed']}")
    lines.append("```")
    lines.append("")
    lines.append("The pre-existing unique closure-14 frequency residual is unchanged by this packet.")
    lines.append("")
    lines.append(
        "R2_MONOTONE_BOUNDARY_CLOSURE_16_DONE "
        "output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_16.md"
    )
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("WROTE", OUTPUT, flush=True)
    print(
        "R2_MONOTONE_BOUNDARY_CLOSURE_16_DONE "
        "output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_16.md",
        flush=True,
    )


if __name__ == "__main__":
    main()
