from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_closure14_frequency_residual_probe_1 import box  # noqa: E402
from research_outputs.run_r2_monotone_boundary_closure_13 import selector_hurwitz_side  # noqa: E402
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


def vertex_selector(vertex: str, point: list[F]):
    coeffs = ctx.vertices[vertex]
    values = [eval_poly(poly, point + [F(0)]) for poly in coeffs]
    return (F(1), *values)


def main() -> None:
    points = {
        "lower": [interval[0] for interval in box],
        "mid": [(interval[0] + interval[1]) / 2 for interval in box],
        "upper": [interval[1] for interval in box],
    }
    for point_name, point in points.items():
        for vertex in ["k1", "k2", "k3", "k4"]:
            sel = vertex_selector(vertex, point)
            hside = selector_hurwitz_side(sel)
            print("SEL", point_name, vertex, sel, flush=True)
            print("H_SIDE", hside, all(v > 0 for v in hside), flush=True)
            if all(v > 0 for v in hside):
                for depth in [20, 24, 28]:
                    result = ctx.frequency_positive(box, sel, max_depth=depth)
                    print("FREQ", point_name, vertex, "depth", depth, result, flush=True)
                    if result.ok:
                        print("FOUND", point_name, vertex, "depth", depth, flush=True)
                        print("R2_CLOSURE15_VERTEX_SELECTOR_PROBE_1_DONE", flush=True)
                        return
    print("NO_VERTEX_SELECTOR_FOUND", flush=True)
    print("R2_CLOSURE15_VERTEX_SELECTOR_PROBE_1_DONE", flush=True)


if __name__ == "__main__":
    main()
