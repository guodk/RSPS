from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_closure14_frequency_residual_probe_1 import box  # noqa: E402
from research_outputs.run_r2_monotone_boundary_closure_13 import selectors  # noqa: E402
from tools.rspr_bernstein import RSPRContext, bernstein_bounds, substitute_box  # noqa: E402


ctx = RSPRContext()
degree = (1, 1, 1, 1, 1, 1, 5)


def frequency_positive_subset(selector, vertices: set[str], max_depth: int = 24):
    total = accepted = splits = max_seen_depth = 0
    terminal_worst = None
    for vertex, coeffs in ctx.vertices.items():
        if vertex not in vertices:
            continue
        row = ctx.frequency_poly(coeffs, selector)
        stack = [(F(0), F(1), 0)]
        while stack:
            left, right, depth = stack.pop()
            total += 1
            max_seen_depth = max(max_seen_depth, depth)
            intervals = box + [(left, right)]
            power = substitute_box(row, intervals)
            lower, lower_index, _upper, _upper_index = bernstein_bounds(power, degree)
            current = (lower, lower_index, vertex, (left, right), depth)
            if lower > 0:
                accepted += 1
                if terminal_worst is None or lower < terminal_worst[0]:
                    terminal_worst = current
                continue
            if depth >= max_depth:
                return False, current, (total, accepted, splits, max_seen_depth)
            mid = (left + right) / 2
            splits += 1
            stack.append((mid, right, depth + 1))
            stack.append((left, mid, depth + 1))
    return True, terminal_worst, (total, accepted, splits, max_seen_depth)


def main() -> None:
    subsets = [
        ("omit_k1", {"k2", "k3", "k4"}),
        ("omit_k2", {"k1", "k3", "k4"}),
        ("omit_k3", {"k1", "k2", "k4"}),
        ("omit_k4", {"k1", "k2", "k3"}),
    ]
    print("box", box, flush=True)
    for subset_name, vertices in subsets:
        print("SUBSET", subset_name, sorted(vertices), flush=True)
        for selector_name, selector in selectors:
            ok, witness, stats = frequency_positive_subset(selector, vertices, max_depth=28)
            print(" ", selector_name, ok, "witness", witness, "stats", stats, flush=True)
    print("R2_CLOSURE15_THREE_VERTEX_REPLAY_1_DONE", flush=True)


if __name__ == "__main__":
    main()
