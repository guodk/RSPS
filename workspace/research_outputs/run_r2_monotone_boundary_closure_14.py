from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_mixed_split_direction_probe_1 import closure13_mixed_residuals  # noqa: E402
from research_outputs.run_r2_monotone_boundary_closure_13 import (  # noqa: E402
    bisect,
    first_frequency_certificate,
)
from tools.rspr_bernstein import RSPRContext  # noqa: E402


ctx = RSPRContext()


def classify(box: list[tuple[F, F]]):
    hurwitz = ctx.hurwitz_positive_delta4(box)
    if hurwitz.ok:
        selector_name, frequency = first_frequency_certificate(box)
        if selector_name is not None:
            return "positive", hurwitz, frequency, selector_name
        return "frequency", hurwitz, frequency, None
    empty = ctx.hurwitz_empty_delta4(box)
    if empty.ok:
        return "empty", hurwitz, empty, None
    return "mixed", hurwitz, empty, None


def main() -> None:
    residuals = closure13_mixed_residuals()
    counts = {"positive": 0, "empty": 0, "frequency": 0, "mixed": 0}
    positives = []
    empties = []
    carried = []

    print("closure13_input_mixed_residuals", len(residuals), flush=True)
    for index, (label, box, _lower, _upper) in enumerate(residuals, start=1):
        q5_children = bisect(box[4])
        for side, q5_child in enumerate(q5_children):
            child = list(box)
            child[4] = q5_child
            child_label = f"{label}_q5{side}"
            kind, a, b, selector_name = classify(child)
            counts[kind] += 1
            if kind == "positive":
                positives.append((child_label, child, selector_name, a, b))
                print("POS", child_label, "selector", selector_name, "H", a, "F", b, flush=True)
            elif kind == "empty":
                empties.append((child_label, child, a, b))
                print("EMPTY", child_label, "H", a, "E", b, flush=True)
            else:
                carried.append((child_label, kind, child, a, b))
                print(kind.upper(), child_label, "H", a, "B", b, flush=True)
        if index % 5 == 0:
            print("PROGRESS", index, "parents", counts, flush=True)

    print("SUMMARY", counts, "residual_count", len(carried), flush=True)
    print("POSITIVE_LABELS")
    for child_label, child, selector_name, hurwitz, frequency in positives:
        print(
            "POSITIVE",
            child_label,
            "q1", child[1],
            "q2", child[2],
            "q3", child[3],
            "q5", child[4],
            "h4", child[5],
            "selector", selector_name,
            "H", hurwitz,
            "F", frequency,
            flush=True,
        )
    print("EMPTY_LABELS")
    for child_label, child, hurwitz, empty in empties:
        print(
            "EMPTY",
            child_label,
            "q1", child[1],
            "q2", child[2],
            "q3", child[3],
            "q5", child[4],
            "h4", child[5],
            "H", hurwitz,
            "E", empty,
            flush=True,
        )
    print("RESIDUAL_LABELS")
    for child_label, kind, child, hurwitz, blocker in carried:
        print(
            "RESIDUAL",
            kind,
            child_label,
            "q1", child[1],
            "q2", child[2],
            "q3", child[3],
            "q5", child[4],
            "h4", child[5],
            "H", hurwitz,
            "B", blocker,
            flush=True,
        )

    print(
        "R2_MONOTONE_BOUNDARY_CLOSURE_14_DONE "
        "output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md",
        flush=True,
    )


if __name__ == "__main__":
    main()
