from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_closure15_wspr_lift_search_1 import (
    exact_lift_from_float_try,
    exact_lift_try,
    min_row,
    project,
    support_rows_lift,
)


def main() -> None:
    slabs = [(F(i, 16), F(i + 1, 16)) for i in range(16)]
    rows = support_rows_lift(slabs)
    print("lift_rows", len(rows), flush=True)

    starts = [
        ("norm_b7299", [1 / 7520, 10010 / 7520, 10010 / 7520, 7299 / 7520, 0.09 / 7520]),
        ("norm_b001", [1 / 7520, 10010 / 7520, 10010 / 7520, 7299 / 7520, 0.01 / 7520]),
        ("norm_search1", [1 / 2187, 9867 / 2187, 11846 / 2187, 3091 / 2187, 2200 / 2187]),
        ("norm_search3", [1 / 2606, 9566 / 2606, 12113 / 2606, 2676 / 2606, 1905 / 2606]),
        ("pilot_1e4", [1e-4, 125 / 34, 229 / 51, 67 / 76, 5 / 12]),
        ("pilot_1e5", [1e-5, 125 / 34, 229 / 51, 67 / 76, 5 / 12]),
        ("mid_1e4", [1e-4, 3.4, 4.6, 1.0, 0.6]),
        ("wide_1e4", [1e-4, 4.0, 6.0, 1.5, 0.8]),
        ("small_x", [1e-4, 2.2, 3.3, 0.55, 0.45]),
    ]

    bounds_sets = [
        (
            "small_eps",
            [(1e-10, 0.001), (0.05, 15.0), (0.05, 30.0), (0.001, 15.0), (1e-9, 15.0)],
            240,
        ),
        (
            "wide_eps",
            [(1e-10, 0.02), (0.05, 40.0), (0.05, 80.0), (0.001, 40.0), (1e-9, 40.0)],
            180,
        ),
    ]

    for bounds_name, bounds, epochs in bounds_sets:
        for offset, (name, start) in enumerate(starts):
            clipped = [min(hi, max(lo, value)) for value, (lo, hi) in zip(start, bounds)]
            print("LIFT_START", bounds_name, name, "initial", min_row(rows, clipped), clipped, flush=True)
            best_value, best_x, best_meta = project(
                rows,
                clipped,
                bounds,
                epochs=epochs,
                target=1e-8,
                seed=20260800 + 100 * len(bounds_name) + offset,
            )
            print("LIFT_BEST", bounds_name, name, best_value, best_meta, best_x, flush=True)
            for den in [1000000, 1000000000, 1000000000000]:
                if exact_lift_from_float_try(f"{bounds_name}_{name}_den{den}", best_x, den):
                    print("R2_CLOSURE15_LIFT_ONLY_SEARCH_1_DONE", flush=True)
                    return
            for eps in [F(1, 10000), F(1, 100000), F(1, 1000000), F(1, 10000000), F(1, 100000000)]:
                xr = tuple(F(v).limit_denominator(1000000) for v in best_x[1:])
                if exact_lift_try(f"{bounds_name}_{name}_fixed_eps_{eps.denominator}", eps, xr):
                    print("R2_CLOSURE15_LIFT_ONLY_SEARCH_1_DONE", flush=True)
                    return

    print("NO_LIFT_FOUND", flush=True)
    print("R2_CLOSURE15_LIFT_ONLY_SEARCH_1_DONE", flush=True)


if __name__ == "__main__":
    main()
