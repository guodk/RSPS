from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_monotone_boundary_closure_13 import (  # noqa: E402
    alpha,
    bisect,
    mixed_parents,
)
from tools.rspr_bernstein import RSPRContext, bernstein_bounds, substitute_box  # noqa: E402


ctx = RSPRContext()
k2_delta4 = ctx.delta4(ctx.vertices["k2"])
delta4_degree = (4, 2, 2, 2, 2, 2, 0)


def k2_delta4_bounds(box: list[tuple[F, F]]) -> tuple[F, tuple[int, ...], F, tuple[int, ...]]:
    power = substitute_box(k2_delta4, box + [(F(0), F(1))])
    return bernstein_bounds(power, delta4_degree)


def classify_k2_gate(box: list[tuple[F, F]]) -> tuple[str, tuple[F, tuple[int, ...]], tuple[F, tuple[int, ...]]]:
    lower, lower_index, upper, upper_index = k2_delta4_bounds(box)
    if lower > 0:
        return "k2_positive", (lower, lower_index), (upper, upper_index)
    if upper < 0:
        return "k2_empty", (lower, lower_index), (upper, upper_index)
    return "mixed", (lower, lower_index), (upper, upper_index)


def closure13_mixed_residuals() -> list[tuple[str, list[tuple[F, F]], object, object]]:
    residuals = []
    for label, q1, q2, q3, q5, h4 in mixed_parents():
        for qi, q3_child in enumerate(bisect(q3)):
            for hi, h4_child in enumerate(bisect(h4)):
                child = f"{label}_q3{qi}_h4{hi}"
                box = [alpha, q1, q2, q3_child, q5, h4_child]
                kind, a, b = classify_k2_gate(box)
                if kind == "mixed":
                    residuals.append((child, box, a, b))
    return residuals


def split_box(box: list[tuple[F, F]], dim: int) -> list[list[tuple[F, F]]]:
    out = []
    for child_interval in bisect(box[dim]):
        child = list(box)
        child[dim] = child_interval
        out.append(child)
    return out


def main() -> None:
    residuals = closure13_mixed_residuals()
    print("closure13_mixed_residuals", len(residuals), flush=True)

    dim_names = {
        1: "q1",
        2: "q2",
        3: "q3",
        4: "q5",
        5: "h4",
    }
    summary: dict[str, dict[str, int]] = {}
    examples: dict[str, list[tuple[str, int, str, object, object, str | None]]] = {}

    for dim, name in dim_names.items():
        counts = {"k2_positive": 0, "k2_empty": 0, "mixed": 0}
        examples[name] = []
        for label, box, _h, _e in residuals:
            for side, child in enumerate(split_box(box, dim)):
                kind, a, b = classify_k2_gate(child)
                counts[kind] += 1
                if kind != "mixed" and len(examples[name]) < 12:
                    examples[name].append((label, side, kind, a, b, None))
        summary[name] = counts
        print("DIM", name, counts, flush=True)

    best_name = max(
        summary,
        key=lambda name: (
            summary[name]["k2_positive"] + summary[name]["k2_empty"],
            summary[name]["k2_positive"],
        ),
    )
    best_dim = {value: key for key, value in dim_names.items()}[best_name]
    print("BEST_DIM", best_name, "dim", best_dim, summary[best_name], flush=True)

    print("EXAMPLES")
    for name in dim_names.values():
        print("DIM_EXAMPLES", name)
        for item in examples[name]:
            label, side, kind, a, b, selector_name = item
            print(" ", label, "side", side, kind, "selector", selector_name, "A", a, "B", b)

    print("R2_MIXED_SPLIT_DIRECTION_PROBE_1_DONE")


if __name__ == "__main__":
    main()
