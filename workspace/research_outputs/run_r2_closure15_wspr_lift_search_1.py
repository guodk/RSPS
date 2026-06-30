from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import sqrt
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_closure14_frequency_residual_probe_1 import box  # noqa: E402
from tools.rspr_bernstein import (  # noqa: E402
    CheckResult,
    Poly,
    RSPRContext,
    bernstein_bounds,
    bernstein_coefficients,
    substitute_box,
)


ctx = RSPRContext()
degree = (1, 1, 1, 1, 1, 1, 5)
wspr_degree = (1, 1, 1, 1, 1, 1, 4)


def wspr_poly(coeffs: list[Poly], x: tuple[F, F, F, F]) -> Poly:
    a1, a2, a3, a4, a5 = coeffs
    x1, x2, x3, x4 = [Poly.const(v, ctx.n) for v in x]
    v = ctx.u
    w = ctx.one_minus_u
    c4 = a1 - x1
    c3 = x3 - a1 * x2 + a2 * x1 - a3
    c2 = a1 * x4 - a2 * x3 + a3 * x2 - a4 * x1 + a5
    c1 = -(a3 * x4) + a4 * x3 - a5 * x2
    c0 = a5 * x4
    return c4 * (v ** 4) + c3 * (v ** 3) * w + c2 * (v ** 2) * (w ** 2) + c1 * v * (w ** 3) + c0 * (w ** 4)


def frequency_positive_wspr(
    box6: list[tuple[F, F]],
    x: tuple[F, F, F, F],
    max_depth: int = 24,
) -> CheckResult:
    terminal_worst: CheckResult | None = None
    total = accepted = splits = max_seen_depth = 0
    for vertex, coeffs in ctx.vertices.items():
        row = wspr_poly(coeffs, x)
        stack = [(F(0), F(1), 0)]
        while stack:
            left, right, depth = stack.pop()
            total += 1
            max_seen_depth = max(max_seen_depth, depth)
            intervals = box6 + [(left, right)]
            power = substitute_box(row, intervals)
            lower, lower_index, _upper, _upper_index = bernstein_bounds(power, wspr_degree)
            if lower > 0:
                accepted += 1
                current = CheckResult(True, lower, lower_index, vertex, "hatW", (left, right), depth)
                if terminal_worst is None or current.value < terminal_worst.value:
                    terminal_worst = current
                continue
            if depth >= max_depth:
                return CheckResult(
                    False,
                    lower,
                    lower_index,
                    vertex,
                    "hatW",
                    (left, right),
                    depth,
                    (total, accepted, splits, max_seen_depth),
                )
            mid = (left + right) / 2
            splits += 1
            stack.append((mid, right, depth + 1))
            stack.append((left, mid, depth + 1))
    assert terminal_worst is not None
    return CheckResult(
        True,
        terminal_worst.value,
        terminal_worst.index,
        terminal_worst.vertex,
        terminal_worst.row,
        terminal_worst.slab,
        terminal_worst.depth,
        (total, accepted, splits, max_seen_depth),
    )


def support_rows_wspr(
    slabs: list[tuple[F, F]],
) -> list[tuple[float, list[float], tuple[str, tuple[F, F], tuple[int, ...]]]]:
    const_x = (F(0), F(0), F(0), F(0))
    basis = [
        (F(1), F(0), F(0), F(0)),
        (F(0), F(1), F(0), F(0)),
        (F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(1)),
    ]
    rows: list[tuple[float, list[float], tuple[str, tuple[F, F], tuple[int, ...]]]] = []
    for vertex, coeffs in ctx.vertices.items():
        const_poly = wspr_poly(coeffs, const_x)
        basis_polys = [wspr_poly(coeffs, basis_sel) for basis_sel in basis]
        for slab in slabs:
            intervals = box + [slab]
            const_betas = bernstein_coefficients(substitute_box(const_poly, intervals), wspr_degree)
            basis_betas = [
                bernstein_coefficients(substitute_box(poly, intervals), wspr_degree)
                for poly in basis_polys
            ]
            for index in product(*[range(d + 1) for d in wspr_degree]):
                const = const_betas.get(index, F(0))
                vec = [betas.get(index, F(0)) for betas in basis_betas]
                if not const and not any(vec):
                    continue
                scale = sqrt(float(const * const + sum(v * v for v in vec)))
                if scale == 0.0:
                    continue
                rows.append((float(const) / scale, [float(v) / scale for v in vec], (vertex, slab, index)))
    return rows


def support_rows_lift(
    slabs: list[tuple[F, F]],
) -> list[tuple[float, list[float], tuple[str, tuple[F, F], tuple[int, ...]]]]:
    const_sel = (F(0), F(1), F(0), F(0), F(0), F(0))
    basis = [
        (F(1), F(0), F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(1), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(1), F(0), F(0)),
        (F(0), F(0), F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(0), F(0), F(1)),
    ]
    rows: list[tuple[float, list[float], tuple[str, tuple[F, F], tuple[int, ...]]]] = []
    for vertex, coeffs in ctx.vertices.items():
        const_poly = ctx.frequency_poly(coeffs, const_sel)
        basis_polys = [ctx.frequency_poly(coeffs, basis_sel) for basis_sel in basis]
        for slab in slabs:
            intervals = box + [slab]
            const_betas = bernstein_coefficients(substitute_box(const_poly, intervals), degree)
            basis_betas = [
                bernstein_coefficients(substitute_box(poly, intervals), degree)
                for poly in basis_polys
            ]
            for index in product(*[range(d + 1) for d in degree]):
                const = const_betas.get(index, F(0))
                vec = [betas.get(index, F(0)) for betas in basis_betas]
                if not const and not any(vec):
                    continue
                scale = sqrt(float(const * const + sum(v * v for v in vec)))
                if scale == 0.0:
                    continue
                rows.append((float(const) / scale, [float(v) / scale for v in vec], (vertex, slab, index)))
    return rows


def min_row(rows, x: list[float]):
    worst = None
    for const, vec, meta in rows:
        value = const + sum(v * xi for v, xi in zip(vec, x))
        if worst is None or value < worst[0]:
            worst = (value, meta)
    assert worst is not None
    return worst


def project(
    rows,
    start: list[float],
    bounds: list[tuple[float, float]],
    epochs: int,
    target: float,
    seed: int,
):
    x = start[:]
    order = list(range(len(rows)))
    rng = random.Random(seed)
    current = min_row(rows, x)
    best = (current[0], x[:], current[1])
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
        if epoch % 25 == 0:
            print("epoch", epoch, "current", current, "best", best[0], best[2], "x", x, flush=True)
        if best[0] > target:
            break
    return best


def quartic_hurwitz(x: tuple[F, F, F, F]) -> tuple[F, F, F, F, F, F]:
    x1, x2, x3, x4 = x
    return (x1, x2, x3, x4, x1 * x2 - x3, x1 * x2 * x3 - x3 * x3 - x1 * x1 * x4)


def quintic_hurwitz_side(sel: tuple[F, F, F, F, F, F]) -> tuple[F, F, F, F, F, F, F, F]:
    lead, b1, b2, b3, b4, b5 = sel
    a1, a2, a3, a4, a5 = b1 / lead, b2 / lead, b3 / lead, b4 / lead, b5 / lead
    delta2 = a1 * a2 - a3
    delta3 = a1 * a2 * a3 - a3 * a3 - a1 * a1 * a4 + a1 * a5
    delta4 = (
        a1 * a2 * a3 * a4
        - a1 * (a2 ** 2) * a5
        + a2 * a3 * a5
        - (a1 ** 2) * (a4 ** 2)
        - (a3 ** 2) * a4
        + 2 * a1 * a4 * a5
        - (a5 ** 2)
    )
    return a1, a2, a3, a4, a5, delta2, delta3, delta4


def exact_wspr_try(name: str, x: list[float], den: int) -> tuple[bool, tuple[F, F, F, F]]:
    xr = tuple(F(v).limit_denominator(den) for v in x)
    qh = quartic_hurwitz(xr)
    qh_ok = all(v > 0 for v in qh)
    freq = frequency_positive_wspr(box, xr, max_depth=24) if qh_ok else None
    print(name, "x", xr, flush=True)
    print(name, "quartic_hurwitz", qh, qh_ok, flush=True)
    print(name, "wspr_frequency", freq, flush=True)
    return bool(qh_ok and freq is not None and freq.ok), xr


def exact_lift_try(name: str, eps: F, x: tuple[F, F, F, F], depth: int = 24) -> bool:
    sel = (eps, F(1), x[0], x[1], x[2], x[3])
    hside = quintic_hurwitz_side(sel)
    h_ok = eps > 0 and all(v > 0 for v in hside)
    freq = ctx.frequency_positive(box, sel, max_depth=depth) if h_ok else None
    print(name, "eps", eps, "selector", sel, flush=True)
    print(name, "monic_hurwitz", hside, h_ok, flush=True)
    print(name, "lift_frequency", freq, flush=True)
    if h_ok and freq is not None and freq.ok:
        print("FOUND_LIFT", name, sel, flush=True)
        return True
    return False


def exact_lift_from_float_try(name: str, x: list[float], den: int) -> bool:
    eps = F(x[0]).limit_denominator(den)
    if eps <= 0:
        return False
    xr = tuple(F(v).limit_denominator(den) for v in x[1:])
    return exact_lift_try(name, eps, xr)


def main() -> None:
    slabs = [(F(i, 16), F(i + 1, 16)) for i in range(16)]
    rows_wspr = support_rows_wspr(slabs)
    rows_lift = support_rows_lift(slabs)
    print("wspr_rows", len(rows_wspr), "lift_rows", len(rows_lift), flush=True)

    wspr_starts = [
        ("norm_b7299", [10010 / 7520, 10010 / 7520, 7299 / 7520, 0.09 / 7520]),
        ("norm_b001", [10010 / 7520, 10010 / 7520, 7299 / 7520, 0.01 / 7520]),
        ("norm_search3", [9566 / 2606, 12113 / 2606, 2676 / 2606, 1905 / 2606]),
        ("pilot", [125 / 34, 229 / 51, 67 / 76, 5 / 12]),
        ("mid", [3.4, 4.6, 1.0, 0.6]),
        ("wide", [4.0, 6.0, 1.5, 0.8]),
    ]
    wspr_bounds = [(0.001, 30.0), (0.001, 60.0), (0.001, 30.0), (1e-8, 30.0)]
    wspr_candidates: list[tuple[str, tuple[F, F, F, F]]] = []
    for offset, (name, start) in enumerate(wspr_starts):
        print("WSPR_START", name, "initial", min_row(rows_wspr, start), flush=True)
        best_value, best_x, best_meta = project(
            rows_wspr, start, wspr_bounds, epochs=180, target=1e-8, seed=20260606 + offset
        )
        print("WSPR_BEST", name, best_value, best_meta, best_x, flush=True)
        for den in [1000, 1000000, 1000000000]:
            ok, xr = exact_wspr_try(f"{name}_wspr_den{den}", best_x, den)
            if ok:
                wspr_candidates.append((f"{name}_den{den}", xr))
                for eps in [
                    F(1, 1000),
                    F(1, 2000),
                    F(1, 5000),
                    F(1, 10000),
                    F(1, 20000),
                    F(1, 50000),
                    F(1, 100000),
                    F(1, 1000000),
                    F(1, 10000000),
                ]:
                    if exact_lift_try(f"{name}_den{den}_eps_{eps.denominator}", eps, xr):
                        print("R2_CLOSURE15_WSPR_LIFT_SEARCH_1_DONE", flush=True)
                        return

    lift_starts = [
        ("lift_norm_b7299", [1 / 7520, 10010 / 7520, 10010 / 7520, 7299 / 7520, 0.09 / 7520]),
        ("lift_norm_search3", [1 / 2606, 9566 / 2606, 12113 / 2606, 2676 / 2606, 1905 / 2606]),
        ("lift_pilot_small", [1e-4, 125 / 34, 229 / 51, 67 / 76, 5 / 12]),
        ("lift_mid", [1e-4, 3.4, 4.6, 1.0, 0.6]),
    ]
    lift_bounds = [(1e-9, 0.01), (0.001, 30.0), (0.001, 60.0), (0.001, 30.0), (1e-9, 30.0)]
    for offset, (name, start) in enumerate(lift_starts):
        print("LIFT_START", name, "initial", min_row(rows_lift, start), flush=True)
        best_value, best_x, best_meta = project(
            rows_lift, start, lift_bounds, epochs=220, target=1e-8, seed=20260700 + offset
        )
        print("LIFT_BEST", name, best_value, best_meta, best_x, flush=True)
        for den in [1000000, 1000000000, 1000000000000]:
            if exact_lift_from_float_try(f"{name}_lift_den{den}", best_x, den):
                print("R2_CLOSURE15_WSPR_LIFT_SEARCH_1_DONE", flush=True)
                return

    print("NO_WSPR_LIFT_FOUND", flush=True)
    print("R2_CLOSURE15_WSPR_LIFT_SEARCH_1_DONE", flush=True)


if __name__ == "__main__":
    main()
