from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import comb


F = Fraction


class Poly:
    def __init__(self, terms: dict[tuple[int, ...], F] | None = None, n: int = 0):
        self.n = n
        self.t: dict[tuple[int, ...], F] = {}
        if terms:
            for monom, coeff in terms.items():
                coeff = F(coeff)
                if coeff:
                    monom = tuple(monom)
                    self.t[monom] = self.t.get(monom, F(0)) + coeff
            self.t = {m: c for m, c in self.t.items() if c}

    @staticmethod
    def const(coeff, n: int) -> "Poly":
        coeff = F(coeff)
        if not coeff:
            return Poly({}, n)
        return Poly({(0,) * n: coeff}, n)

    @staticmethod
    def var(index: int, n: int) -> "Poly":
        monom = [0] * n
        monom[index] = 1
        return Poly({tuple(monom): F(1)}, n)

    def __add__(self, other) -> "Poly":
        other = as_poly(other, self.n)
        out = dict(self.t)
        for monom, coeff in other.t.items():
            out[monom] = out.get(monom, F(0)) + coeff
            if not out[monom]:
                del out[monom]
        return Poly(out, self.n)

    __radd__ = __add__

    def __neg__(self) -> "Poly":
        return Poly({m: -c for m, c in self.t.items()}, self.n)

    def __sub__(self, other) -> "Poly":
        return self + (-as_poly(other, self.n))

    def __rsub__(self, other) -> "Poly":
        return as_poly(other, self.n) + (-self)

    def __mul__(self, other) -> "Poly":
        other = as_poly(other, self.n)
        out: dict[tuple[int, ...], F] = {}
        for monom, coeff in self.t.items():
            for monom2, coeff2 in other.t.items():
                merged = tuple(a + b for a, b in zip(monom, monom2))
                out[merged] = out.get(merged, F(0)) + coeff * coeff2
        return Poly(out, self.n)

    __rmul__ = __mul__

    def __pow__(self, exponent: int) -> "Poly":
        result = Poly.const(1, self.n)
        base = self
        while exponent:
            if exponent & 1:
                result = result * base
            base = base * base
            exponent >>= 1
        return result

    def __repr__(self) -> str:
        return f"Poly({len(self.t)} terms,n={self.n})"


def as_poly(value, n: int) -> Poly:
    if isinstance(value, Poly):
        return value
    return Poly.const(value, n)


def parse_fraction(text: str) -> F:
    text = str(text).strip()
    if "/" in text:
        num, den = text.split("/", 1)
        return F(int(num), int(den))
    return F(int(text), 1)


def interval(left, right) -> tuple[F, F]:
    return (F(left), F(right))


def substitute_box(poly: Poly, intervals: list[tuple[F, F]]) -> dict[tuple[int, ...], F]:
    n = poly.n
    out: dict[tuple[int, ...], F] = {}
    for monom, coeff in poly.t.items():
        partial: dict[tuple[int, ...], F] = {(0,) * n: coeff}
        for index, exponent in enumerate(monom):
            if exponent == 0:
                continue
            left, right = intervals[index]
            width = right - left
            factors = []
            for power in range(exponent + 1):
                factor = F(comb(exponent, power)) * left ** (exponent - power) * width ** power
                if factor:
                    factor_monom = [0] * n
                    factor_monom[index] = power
                    factors.append((tuple(factor_monom), factor))
            new_partial: dict[tuple[int, ...], F] = {}
            for base_monom, base_coeff in partial.items():
                for factor_monom, factor_coeff in factors:
                    merged = tuple(a + b for a, b in zip(base_monom, factor_monom))
                    new_partial[merged] = new_partial.get(merged, F(0)) + base_coeff * factor_coeff
            partial = new_partial
        for expanded_monom, expanded_coeff in partial.items():
            out[expanded_monom] = out.get(expanded_monom, F(0)) + expanded_coeff
    return {m: c for m, c in out.items() if c}


def bernstein_bounds(
    power_coeffs: dict[tuple[int, ...], F], degree: tuple[int, ...]
) -> tuple[F, tuple[int, ...], F, tuple[int, ...]]:
    betas = bernstein_coefficients(power_coeffs, degree)
    return bernstein_bounds_from_coefficients(betas, degree)


def bernstein_coefficients(
    power_coeffs: dict[tuple[int, ...], F], degree: tuple[int, ...]
) -> dict[tuple[int, ...], F]:
    n = len(degree)
    betas: dict[tuple[int, ...], F] = {}
    for power, coeff in power_coeffs.items():
        ranges = [range(power[k], degree[k] + 1) for k in range(n)]
        denominator = 1
        for k in range(n):
            denominator *= comb(degree[k], power[k])
        for index in product(*ranges):
            numerator = 1
            for k in range(n):
                numerator *= comb(index[k], power[k])
            betas[index] = betas.get(index, F(0)) + coeff * F(numerator, denominator)
    return {index: value for index, value in betas.items() if value}


def bernstein_bounds_from_coefficients(
    betas: dict[tuple[int, ...], F], degree: tuple[int, ...]
) -> tuple[F, tuple[int, ...], F, tuple[int, ...]]:
    n = len(degree)
    beta_min = beta_max = None
    min_index = max_index = None
    for index in product(*[range(d + 1) for d in degree]):
        value = betas.get(index, F(0))
        if beta_min is None or value < beta_min:
            beta_min = value
            min_index = index
        if beta_max is None or value > beta_max:
            beta_max = value
            max_index = index
    assert beta_min is not None and beta_max is not None
    assert min_index is not None and max_index is not None
    return beta_min, min_index, beta_max, max_index


def bernstein_split(
    betas: dict[tuple[int, ...], F], degree: tuple[int, ...], dim: int
) -> tuple[dict[tuple[int, ...], F], dict[tuple[int, ...], F]]:
    dim_degree = degree[dim]
    if dim_degree == 0:
        return dict(betas), dict(betas)

    left: dict[tuple[int, ...], F] = {}
    right: dict[tuple[int, ...], F] = {}
    other_ranges = [range(degree[k] + 1) for k in range(len(degree)) if k != dim]

    for fixed in product(*other_ranges):
        values: list[F] = []
        for index_in_dim in range(dim_degree + 1):
            full_index = []
            fixed_pos = 0
            for k in range(len(degree)):
                if k == dim:
                    full_index.append(index_in_dim)
                else:
                    full_index.append(fixed[fixed_pos])
                    fixed_pos += 1
            values.append(betas.get(tuple(full_index), F(0)))

        levels = [values]
        for level in range(1, dim_degree + 1):
            previous = levels[-1]
            levels.append([(previous[i] + previous[i + 1]) / 2 for i in range(dim_degree - level + 1)])

        left_values = [levels[i][0] for i in range(dim_degree + 1)]
        right_values = [levels[dim_degree - i][i] for i in range(dim_degree + 1)]

        for target, side_values in ((left, left_values), (right, right_values)):
            for index_in_dim, value in enumerate(side_values):
                if not value:
                    continue
                full_index = []
                fixed_pos = 0
                for k in range(len(degree)):
                    if k == dim:
                        full_index.append(index_in_dim)
                    else:
                        full_index.append(fixed[fixed_pos])
                        fixed_pos += 1
                target[tuple(full_index)] = value

    return left, right


@dataclass(frozen=True)
class CheckResult:
    ok: bool
    value: F
    index: tuple[int, ...]
    vertex: str
    row: str
    slab: tuple[F, F] | None = None
    depth: int | None = None
    stats: tuple[int, int, int, int] | None = None


class RSPRContext:
    def __init__(self):
        self.n = 7
        self.alpha, self.q1, self.q2, self.q3, self.q5, self.h4, self.u = [
            Poly.var(i, self.n) for i in range(self.n)
        ]
        one = Poly.const(1, self.n)
        u1, u2, u3, u4, u5 = F(15, 4), F(15, 2), F(15, 2), F(15, 4), F(3, 4)
        h1 = self.alpha + (u1 - self.alpha) * self.q1
        h2 = self.alpha + (u2 - self.alpha) * self.q2
        h3 = self.alpha + (u3 - self.alpha) * self.q3
        h5 = self.alpha + (u5 - self.alpha) * self.q5
        lower = [u1 - h1, u2 - h2, u3 - h3, u4 - self.h4, u5 - h5]
        upper = [F(25, 4) + h1, F(25, 2) + h2, F(25, 2) + h3, F(25, 4) + self.h4, F(5, 4) + h5]
        self.vertices = {
            "k1": [lower[0], upper[1], upper[2], lower[3], lower[4]],
            "k2": [upper[0], lower[1], lower[2], upper[3], upper[4]],
            "k3": [upper[0], upper[1], lower[2], lower[3], upper[4]],
            "k4": [lower[0], lower[1], upper[2], upper[3], lower[4]],
        }
        self.one_minus_u = one - self.u

    def delta4(self, coeffs: list[Poly]) -> Poly:
        a1, a2, a3, a4, a5 = coeffs
        return (
            a1 * a2 * a3 * a4
            - a1 * (a2 ** 2) * a5
            + a2 * a3 * a5
            - (a1 ** 2) * (a4 ** 2)
            - (a3 ** 2) * a4
            + 2 * a1 * a4 * a5
            - (a5 ** 2)
        )

    def frequency_poly(self, coeffs: list[Poly], selector: tuple[F, F, F, F, F, F]) -> Poly:
        b0, b1, b2, b3, b4, b5 = selector
        a1, a2, a3, a4, a5 = coeffs
        c5 = Poly.const(b0, self.n)
        c4 = a1 * b1 - a2 * b0 - Poly.const(b2, self.n)
        c3 = Poly.const(b4, self.n) - a1 * b3 + a2 * b2 - a3 * b1 + a4 * b0
        c2 = a1 * b5 - a2 * b4 + a3 * b3 - a4 * b2 + a5 * b1
        c1 = -(a3 * b5) + a4 * b4 - a5 * b3
        c0 = a5 * b5
        v = self.u
        w = self.one_minus_u
        return c5 * (v ** 5) + c4 * (v ** 4) * w + c3 * (v ** 3) * (w ** 2) + c2 * (v ** 2) * (w ** 3) + c1 * v * (w ** 4) + c0 * (w ** 5)

    def hurwitz_positive_delta4(self, box6: list[tuple[F, F]]) -> CheckResult:
        intervals = box6 + [(F(0), F(1))]
        degree = (4, 2, 2, 2, 2, 2, 0)
        worst: CheckResult | None = None
        for vertex, coeffs in self.vertices.items():
            row = self.delta4(coeffs)
            power = substitute_box(row, intervals)
            lower, lower_index, _upper, _upper_index = bernstein_bounds(power, degree)
            current = CheckResult(lower > 0, lower, lower_index, vertex, "Delta4")
            if worst is None or current.value < worst.value:
                worst = current
            if lower <= 0:
                return current
        assert worst is not None
        return worst

    def hurwitz_empty_delta4(self, box6: list[tuple[F, F]], vertex: str = "k2") -> CheckResult:
        intervals = box6 + [(F(0), F(1))]
        degree = (4, 2, 2, 2, 2, 2, 0)
        row = self.delta4(self.vertices[vertex])
        power = substitute_box(row, intervals)
        _lower, _lower_index, upper, upper_index = bernstein_bounds(power, degree)
        return CheckResult(upper < 0, upper, upper_index, vertex, "Delta4")

    def frequency_positive(
        self,
        box6: list[tuple[F, F]],
        selector: tuple[F, F, F, F, F, F],
        max_depth: int = 20,
        initial_slabs: list[tuple[F, F]] | None = None,
    ) -> CheckResult:
        degree = (1, 1, 1, 1, 1, 1, 5)
        terminal_worst: CheckResult | None = None
        total = accepted = splits = max_seen_depth = 0
        slabs = initial_slabs or [(F(0), F(1))]
        for vertex, coeffs in self.vertices.items():
            row = self.frequency_poly(coeffs, selector)
            stack = [(left, right, 0) for left, right in slabs]
            while stack:
                left, right, depth = stack.pop()
                total += 1
                max_seen_depth = max(max_seen_depth, depth)
                intervals = box6 + [(left, right)]
                power = substitute_box(row, intervals)
                lower, lower_index, _upper, _upper_index = bernstein_bounds(power, degree)
                if lower > 0:
                    accepted += 1
                    current = CheckResult(True, lower, lower_index, vertex, "hatF", (left, right), depth)
                    if terminal_worst is None or current.value < terminal_worst.value:
                        terminal_worst = current
                    continue
                if depth >= max_depth:
                    return CheckResult(
                        False,
                        lower,
                        lower_index,
                        vertex,
                        "hatF",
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


def selector(b4: int, b3: int, b2: int, b1: int, b0) -> tuple[F, F, F, F, F, F]:
    return (F(1), F(b4), F(b3), F(b2), F(b1), F(b0))
