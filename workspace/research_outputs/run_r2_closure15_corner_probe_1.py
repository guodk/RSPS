from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_closure14_frequency_residual_probe_1 import box  # noqa: E402
from research_outputs.run_r2_monotone_boundary_closure_13 import selectors  # noqa: E402
from tools.rspr_bernstein import RSPRContext  # noqa: E402


ctx = RSPRContext()


def eval_poly(poly, point):
    total = F(0)
    for monom, coeff in poly.t.items():
        term = coeff
        for exponent, value in zip(monom, point):
            term *= value ** exponent
        total += term
    return total


def main() -> None:
    upper_point = [interval[1] for interval in box]
    lower_point = [interval[0] for interval in box]
    u_values = [
        F(31, 64),
        F(8244049, 16777216),
        F(4122025, 8388608),
        F(1, 2),
    ]
    print("upper_point", upper_point, flush=True)
    print("lower_point", lower_point, flush=True)
    for selector_name, selector in selectors:
        print("SELECTOR", selector_name, selector, flush=True)
        for vertex, coeffs in ctx.vertices.items():
            row = ctx.frequency_poly(coeffs, selector)
            vals = []
            for u in u_values:
                vals.append((u, eval_poly(row, upper_point + [u])))
            print("upper", vertex, vals, flush=True)
        print("lower-upper-mix", flush=True)
        for vertex, coeffs in ctx.vertices.items():
            row = ctx.frequency_poly(coeffs, selector)
            print(" lower", vertex, eval_poly(row, lower_point + [F(1, 2)]), flush=True)
    print("R2_CLOSURE15_CORNER_PROBE_1_DONE", flush=True)


if __name__ == "__main__":
    main()
