from __future__ import annotations

from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_monotone_boundary_closure_13 import selector_hurwitz_side  # noqa: E402
from tools.rspr_bernstein import (  # noqa: E402
    RSPRContext,
    bernstein_coefficients,
    substitute_box,
)


ctx = RSPRContext()

box = [
    (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000)),
    (F(5537791, 1073741824), F(169, 32768)),
    (F(1605631, 1073741824), F(49, 32768)),
    (F(2162687, 2147483648), F(4325375, 4294967296)),
    (F(34815, 33554432), F(139261, 134217728)),
    (F(3228477, 512000000), F(2017799, 320000000)),
]

degree = (1, 1, 1, 1, 1, 1, 5)


def support_rows(slabs: list[tuple[F, F]]) -> list[tuple[float, list[float], tuple[str, tuple[F, F], tuple[int, ...]]]]:
    basis = [
        (F(1), F(0), F(0), F(0), F(0), F(0)),
        (F(0), F(1), F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(1), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(1), F(0), F(0)),
        (F(0), F(0), F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(0), F(0), F(1)),
    ]
    rows: list[tuple[float, list[float], tuple[str, tuple[F, F], tuple[int, ...]]]] = []
    for vertex, coeffs in ctx.vertices.items():
        polys = [ctx.frequency_poly(coeffs, basis_sel) for basis_sel in basis]
        for slab in slabs:
            intervals = box + [slab]
            betas = [
                bernstein_coefficients(substitute_box(poly, intervals), degree)
                for poly in polys
            ]
            ranges = [range(d + 1) for d in degree]
            for index in __import__("itertools").product(*ranges):
                const = betas[0].get(index, F(0))
                vec = [betas[j].get(index, F(0)) for j in range(1, 6)]
                if not const and not any(vec):
                    continue
                scale = sqrt(float(const * const + sum(v * v for v in vec)))
                if scale == 0.0:
                    continue
                rows.append((float(const) / scale, [float(v) / scale for v in vec], (vertex, slab, index)))
    return rows


def selector_tuple(x: list[float], den: int) -> tuple[F, F, F, F, F, F]:
    return (
        F(1),
        F(x[0]).limit_denominator(den),
        F(x[1]).limit_denominator(den),
        F(x[2]).limit_denominator(den),
        F(x[3]).limit_denominator(den),
        F(x[4]).limit_denominator(den),
    )


def exact_try(name: str, x: list[float], den: int = 1000000) -> bool:
    sel = selector_tuple(x, den)
    hside = selector_hurwitz_side(sel)
    h_ok = all(value > 0 for value in hside)
    freq = ctx.frequency_positive(box, sel, max_depth=24) if h_ok else None
    print(name, "selector", sel, flush=True)
    print(name, "selector_hurwitz", hside, h_ok, flush=True)
    print(name, "frequency", freq, flush=True)
    if h_ok and freq is not None and freq.ok:
        print("FOUND", name, sel, flush=True)
        return True
    return False


def min_row(rows, x: list[float]):
    worst = None
    for const, vec, meta in rows:
        value = const + sum(v * xi for v, xi in zip(vec, x))
        if worst is None or value < worst[0]:
            worst = (value, meta)
    assert worst is not None
    return worst


def project(rows, start: list[float], bounds: list[tuple[float, float]], epochs: int, target: float):
    x = start[:]
    order = list(range(len(rows)))
    rng = random.Random(20260606)
    best = (min_row(rows, x)[0], x[:], min_row(rows, x)[1])
    for epoch in range(epochs):
        rng.shuffle(order)
        for row_index in order:
            const, vec, _meta = rows[row_index]
            value = const + sum(v * xi for v, xi in zip(vec, x))
            if value >= target:
                continue
            norm2 = sum(v * v for v in vec)
            if norm2 == 0.0:
                continue
            step = (target - value) / norm2
            for j, v in enumerate(vec):
                lo, hi = bounds[j]
                x[j] = min(hi, max(lo, x[j] + step * v))
        current = min_row(rows, x)
        if current[0] > best[0]:
            best = (current[0], x[:], current[1])
        if epoch % 20 == 0:
            print("epoch", epoch, "current", current, "best", best[0], best[2], "x", x, flush=True)
    return best


def main() -> None:
    slabs = [(F(31, 64), F(1, 2))]
    rows = support_rows(slabs)
    print("support_rows", len(rows), flush=True)

    starts = [
        ("b_7299", [7520.0, 10010.0, 10010.0, 7299.0, 0.09]),
        ("b_001", [7520.0, 10010.0, 10010.0, 7299.0, 0.01]),
        ("r2_boundary_new", [37599629 / 5000, 200199547 / 20000, 100100999 / 10000, 729900183 / 100000, 89999101 / 1000000000]),
        ("r2_mixed_d", [9399837 / 1250, 50049899 / 5000, 50050499 / 5000, 364948701 / 50000, 450991 / 5000000]),
        ("lp_old", [2172.0, 9880.0, 11832.0, 3107.0, 2203.0]),
    ]
    bounds = [
        (1000.0, 12000.0),
        (1000.0, 16000.0),
        (1000.0, 18000.0),
        (100.0, 12000.0),
        (1e-8, 5000.0),
    ]

    candidates = []
    for name, start in starts:
        print("START", name, "initial", min_row(rows, start), flush=True)
        best_value, best_x, best_meta = project(rows, start, bounds, epochs=100, target=1e-9)
        print("BEST", name, best_value, best_meta, best_x, flush=True)
        candidates.append((f"{name}_best", best_x))

    candidates.extend(starts)
    for name, x in candidates:
        for den in [1, 1000, 1000000]:
            if exact_try(f"{name}_den{den}", x, den=den):
                print("R2_CLOSURE15_SELECTOR_SEARCH_1_DONE", flush=True)
                return

    print("NO_SELECTOR_FOUND", flush=True)
    print("R2_CLOSURE15_SELECTOR_SEARCH_1_DONE", flush=True)


if __name__ == "__main__":
    main()
