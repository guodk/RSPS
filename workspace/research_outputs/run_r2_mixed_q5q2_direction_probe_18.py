from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import CheckResult, RSPRContext  # noqa: E402


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_18.md"
)
CLOSURE14_OUT = Path("research_outputs/run_r2_monotone_boundary_closure_14.out")
ALPHA = (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000))
DIMENSIONS = ((1, "q1"), (2, "q2"), (3, "q3"), (4, "q5"), (5, "h4"))


ctx = RSPRContext()


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def parse_interval(line: str, name: str) -> tuple[F, F]:
    match = re.search(
        rf"{name} \(Fraction\((\d+), (\d+)\), Fraction\((\d+), (\d+)\)\)",
        line,
    )
    if match is None:
        raise ValueError(f"missing {name} interval in line: {line}")
    a_num, a_den, b_num, b_den = (int(value) for value in match.groups())
    return F(a_num, a_den), F(b_num, b_den)


def closure14_mixed_residuals() -> list[tuple[str, list[tuple[F, F]]]]:
    residuals: list[tuple[str, list[tuple[F, F]]]] = []
    for line in CLOSURE14_OUT.read_text(encoding="utf-8").splitlines():
        if not line.startswith("RESIDUAL mixed "):
            continue
        label_tail = line[len("RESIDUAL mixed ") :]
        label, _rest = label_tail.split(" q1 ", 1)
        box = [
            ALPHA,
            parse_interval(line, "q1"),
            parse_interval(line, "q2"),
            parse_interval(line, "q3"),
            parse_interval(line, "q5"),
            parse_interval(line, "h4"),
        ]
        residuals.append((label, box))
    if len(residuals) != 65:
        raise RuntimeError(f"expected 65 closure-14 mixed residuals, found {len(residuals)}")
    return residuals


def split_q5_q2(box: list[tuple[F, F]]) -> list[tuple[str, list[tuple[F, F]]]]:
    children: list[tuple[str, list[tuple[F, F]]]] = []
    for q5_side, q5_child in enumerate(bisect_interval(box[4])):
        q5_box = list(box)
        q5_box[4] = q5_child
        for q2_side, q2_child in enumerate(bisect_interval(q5_box[2])):
            child = list(q5_box)
            child[2] = q2_child
            children.append((f"q5{q5_side}_q2{q2_side}", child))
    return children


def split_dim(box: list[tuple[F, F]], dim: int) -> list[list[tuple[F, F]]]:
    children: list[list[tuple[F, F]]] = []
    for child_interval in bisect_interval(box[dim]):
        child = list(box)
        child[dim] = child_interval
        children.append(child)
    return children


def classify_hurwitz(box: list[tuple[F, F]]) -> tuple[str, CheckResult, CheckResult]:
    positive = ctx.hurwitz_positive_delta4(box)
    if positive.ok:
        return "positive", positive, positive
    empty = ctx.hurwitz_empty_delta4(box)
    if empty.ok:
        return "empty", positive, empty
    return "mixed", positive, empty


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


def count_text(counts: Counter[str]) -> str:
    return f"positive={counts['positive']}, empty={counts['empty']}, mixed={counts['mixed']}"


def extract_closure17_mixed_children() -> tuple[
    Counter[str],
    list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult]],
]:
    q5q2_counts: Counter[str] = Counter()
    mixed: list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult]] = []
    parents = closure14_mixed_residuals()

    for label, box in parents:
        for suffix, child in split_q5_q2(box):
            child_label = f"{label}_{suffix}"
            kind, positive, blocker = classify_hurwitz(child)
            q5q2_counts[kind] += 1
            if kind == "mixed":
                mixed.append((child_label, child, positive, blocker))

    total_children = sum(q5q2_counts.values())
    if total_children != 260:
        raise RuntimeError(f"expected 260 q5/q2 children, found {total_children}")
    if len(mixed) != 140:
        raise RuntimeError(f"expected 140 closure-17 Hurwitz-mixed children, found {len(mixed)}")
    return q5q2_counts, mixed


def probe_directions(
    residuals: list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult]],
) -> tuple[dict[str, Counter[str]], dict[str, list[tuple[str, int, str]]]]:
    summary: dict[str, Counter[str]] = {}
    examples: dict[str, list[tuple[str, int, str]]] = {}

    for dim, name in DIMENSIONS:
        counts: Counter[str] = Counter()
        examples[name] = []
        for label, box, _positive, _blocker in residuals:
            for side, child in enumerate(split_dim(box, dim)):
                kind, _child_positive, _child_blocker = classify_hurwitz(child)
                counts[kind] += 1
                if kind != "mixed" and len(examples[name]) < 8:
                    examples[name].append((label, side, kind))
        summary[name] = counts
        print("PROBE", name, count_text(counts), flush=True)

    return summary, examples


def recommended_direction(summary: dict[str, Counter[str]]) -> tuple[str, list[str]]:
    def score(name: str) -> tuple[int, int, int]:
        counts = summary[name]
        promoted = counts["positive"] + counts["empty"]
        return promoted, counts["positive"], -counts["mixed"]

    best_name = max(summary, key=score)
    best_score = score(best_name)
    tied = [name for _dim, name in DIMENSIONS if score(name) == best_score]
    return best_name, tied


def write_report(
    q5q2_counts: Counter[str],
    residuals: list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult]],
    summary: dict[str, Counter[str]],
    examples: dict[str, list[tuple[str, int, str]]],
) -> None:
    best_name, tied = recommended_direction(summary)
    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `partial-r2-mixed-q5q2-direction-probe-18`.",
        "",
        "This is a bounded Hurwitz-only direction probe for the current R2",
        "`BND_(2,4)` leaf. It extracts the closure-17 q5/q2 `k2,Delta4`",
        "mixed residual children by replaying the closure-14 mixed ledger and",
        "then bisecting q5 and q2 once. It uses only",
        "`ctx.hurwitz_positive_delta4` and `ctx.hurwitz_empty_delta4`.",
        "",
        "It is not a global closure, not a proof, not a counterexample, and",
        "does not update `STATUS.md`.",
        "",
        "## Inputs",
        "",
        "- `research_outputs/run_r2_monotone_boundary_closure_14.out`",
        "- `research_outputs/run_r2_monotone_boundary_closure_17_q5q2_ledger_1.py`",
        "- `research_outputs/run_r2_monotone_boundary_closure_16.py`",
        "- `tools/rspr_bernstein.py`",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_mixed_q5q2_direction_probe_18.py",
        "```",
        "",
        "## Closure-17 Extraction",
        "",
        "```text",
        "closure-14 mixed parents: 65",
        f"q5/q2 children replayed: {sum(q5q2_counts.values())}",
        f"q5/q2 Hurwitz-positive children: {q5q2_counts['positive']}",
        f"q5/q2 Hurwitz-empty children: {q5q2_counts['empty']}",
        f"q5/q2 Hurwitz-mixed children: {q5q2_counts['mixed']}",
        f"direction-probe input residuals: {len(residuals)}",
        "```",
        "",
        "## One-Step Direction Counts",
        "",
        "Each direction bisects every one of the 140 residual boxes once, so",
        "each row classifies 280 children at the Hurwitz gate.",
        "",
        "```text",
        "direction positive empty mixed promoted_or_empty",
    ]

    for _dim, name in DIMENSIONS:
        counts = summary[name]
        promoted = counts["positive"] + counts["empty"]
        lines.append(
            f"{name:>9} {counts['positive']:>8} {counts['empty']:>5} "
            f"{counts['mixed']:>5} {promoted:>17}"
        )
    lines.extend(
        [
            "```",
            "",
            "## Recommendation",
            "",
        ]
    )
    if len(tied) == 1:
        lines.append(
            f"Recommended next split direction: `{best_name}`, since it has the "
            "largest one-step positive-or-empty count at the Hurwitz gate."
        )
    else:
        tied_text = ", ".join(f"`{name}`" for name in tied)
        lines.append(
            f"Recommended next split direction: `{best_name}`. The same score is tied by "
            f"{tied_text}; use the displayed order as the deterministic tie-break."
        )

    lines.extend(["", "## First Non-Mixed Examples", ""])
    for _dim, name in DIMENSIONS:
        lines.append(f"### {name}")
        if examples[name]:
            lines.append("")
            lines.append("```text")
            for label, side, kind in examples[name]:
                lines.append(f"{kind} side={side} label={label}")
            lines.append("```")
        else:
            lines.append("")
            lines.append("No positive or empty child appeared in the first one-step split.")
        lines.append("")

    lines.extend(
        [
            "## Probed Residual Ledger",
            "",
            "The 140 input residuals are the following closure-17 q5/q2 Hurwitz-mixed children:",
            "",
            "```text",
        ]
    )
    for label, box, _positive, _blocker in residuals:
        lines.append(f"{label}: {box_text(box)}")
    lines.extend(
        [
            "```",
            "",
            "R2_MIXED_Q5Q2_DIRECTION_PROBE_18_DONE "
            "output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_18.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    print("EXTRACTING_CLOSURE17_Q5Q2_MIXED_CHILDREN", flush=True)
    q5q2_counts, residuals = extract_closure17_mixed_children()
    print("Q5Q2", count_text(q5q2_counts), "residuals", len(residuals), flush=True)
    summary, examples = probe_directions(residuals)
    best_name, tied = recommended_direction(summary)
    print("RECOMMENDED", best_name, "ties", ",".join(tied), flush=True)
    write_report(q5q2_counts, residuals, summary, examples)
    print(
        "R2_MIXED_Q5Q2_DIRECTION_PROBE_18_DONE",
        f"output={OUT}",
        flush=True,
    )


if __name__ == "__main__":
    main()
