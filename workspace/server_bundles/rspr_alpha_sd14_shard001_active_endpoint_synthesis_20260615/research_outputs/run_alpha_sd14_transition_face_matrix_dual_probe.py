#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import random
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SIDECAR = ROOT / "research_outputs" / "core_band_transition_active_face_barrier_l8.sidecar.jsonl"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_transition_face_matrix_dual_probe_fixed_l8.md"


@dataclass(frozen=True)
class FaceCut:
    source: str
    cycle_added: int | None
    serial: int
    vertex: str
    index: tuple[int, ...]
    slab: tuple[str, str]
    coeffs_affine: tuple[F, ...]
    coeffs_fixed: tuple[F, ...]


@dataclass(frozen=True)
class Ineq:
    name: str
    kind: str
    a: tuple[F, ...]
    b: F
    cut: FaceCut | None = None


@dataclass(frozen=True)
class DualCert:
    attempted: int
    float_candidates: int
    exact_rejections: int
    support: tuple[int, ...]
    lambdas: tuple[F, ...]
    constant: F


@dataclass(frozen=True)
class SearchStats:
    attempted: int
    float_candidates: int
    exact_rejections: int
    stopped_by_limit: bool
    deterministic_done: int
    random_done: int


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_fraction(value: Any) -> F:
    return F(str(value))


def fmt(value: F | None) -> str:
    if value is None:
        return "-"
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def sign(value: F) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def sign_pattern(coeffs: Iterable[F]) -> str:
    return "".join(sign(value) for value in coeffs)


def parse_index(values: Iterable[Any]) -> tuple[int, ...]:
    return tuple(int(value) for value in values)


def load_sidecar(path: Path) -> tuple[dict[str, Any], list[FaceCut], list[dict[str, Any]]]:
    metadata: dict[str, Any] = {}
    cuts: list[FaceCut] = []
    minimax: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            row = json.loads(line)
            kind = row.get("kind")
            if kind == "metadata":
                metadata = row
            elif kind == "face_cut":
                cuts.append(
                    FaceCut(
                        source=str(row["source"]),
                        cycle_added=row.get("cycle_added"),
                        serial=int(row["serial"]),
                        vertex=str(row["vertex"]),
                        index=parse_index(row["index"]),
                        slab=(str(row["slab"][0]), str(row["slab"][1])),
                        coeffs_affine=tuple(parse_fraction(value) for value in row["coeffs_affine"]),
                        coeffs_fixed=tuple(parse_fraction(value) for value in row["coeffs_fixed_projection"]),
                    )
                )
            elif kind == "minimax":
                minimax.append(row)
    if not cuts:
        raise SystemExit(f"no face_cut rows found in {path}")
    return metadata, cuts, minimax


def determinant_float(matrix: list[list[float]]) -> float:
    n = len(matrix)
    mat = [row[:] for row in matrix]
    det = 1.0
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(mat[row][col]))
        if abs(mat[pivot][col]) < 1e-300:
            return 0.0
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
            det = -det
        pivot_value = mat[col][col]
        det *= pivot_value
        for row in range(col + 1, n):
            factor = mat[row][col] / pivot_value
            if factor == 0.0:
                continue
            for idx in range(col + 1, n):
                mat[row][idx] -= factor * mat[col][idx]
    return det


def determinant_exact(matrix: list[list[F]]) -> F:
    n = len(matrix)
    mat = [row[:] for row in matrix]
    det = F(1)
    for col in range(n):
        pivot = None
        for row in range(col, n):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            return F(0)
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
            det = -det
        pivot_value = mat[col][col]
        det *= pivot_value
        for row in range(col + 1, n):
            factor = mat[row][col] / pivot_value
            if factor == 0:
                continue
            for idx in range(col + 1, n):
                mat[row][idx] -= factor * mat[col][idx]
    return det


def cofactor_null_vector_float(cols: list[tuple[float, ...]], dim: int) -> list[float]:
    out: list[float] = []
    for skip in range(dim + 1):
        kept = [cols[col] for col in range(dim + 1) if col != skip]
        matrix = [[kept[col][row] for col in range(dim)] for row in range(dim)]
        value = determinant_float(matrix)
        if skip % 2:
            value = -value
        out.append(value)
    return out


def cofactor_null_vector_exact(cols: list[tuple[F, ...]], dim: int) -> tuple[F, ...]:
    out: list[F] = []
    for skip in range(dim + 1):
        kept = [cols[col] for col in range(dim + 1) if col != skip]
        matrix = [[kept[col][row] for col in range(dim)] for row in range(dim)]
        value = determinant_exact(matrix)
        if skip % 2:
            value = -value
        out.append(value)
    return tuple(out)


def orient_float(lambdas: list[float], eps: float) -> list[float] | None:
    if max(abs(value) for value in lambdas) < eps:
        return None
    if all(value >= -eps for value in lambdas):
        return lambdas
    if all(value <= eps for value in lambdas):
        return [-value for value in lambdas]
    return None


def orient_exact(lambdas: tuple[F, ...]) -> tuple[F, ...] | None:
    if all(value == 0 for value in lambdas):
        return None
    if all(value >= 0 for value in lambdas):
        return lambdas
    if all(value <= 0 for value in lambdas):
        return tuple(-value for value in lambdas)
    return None


def build_rows(
    cuts: list[FaceCut],
    template: str,
    lower: F,
    max_main: F,
    max_p5: F,
    max_t: F,
    include_t_upper: bool,
) -> tuple[list[Ineq], list[str]]:
    if template == "fixed":
        variable_names = ["p1", "p2", "p3", "p4", "p5", "t"]
        coeff_getter = lambda cut: cut.coeffs_fixed
        p_uppers = [max_main, max_main, max_main, max_main, max_p5]
    elif template == "affine":
        variable_names = ["p1L", "p2L", "p3L", "p4L", "p5L", "p1R", "p2R", "p3R", "p4R", "p5R", "t"]
        coeff_getter = lambda cut: cut.coeffs_affine
        p_uppers = [max_main, max_main, max_main, max_main, max_p5] * 2
    else:
        raise SystemExit(f"unknown template {template}")

    rows: list[Ineq] = []
    for idx, cut in enumerate(cuts, start=1):
        coeffs = coeff_getter(cut)
        rows.append(
            Ineq(
                name=f"cut{idx}:{cut.source}:serial{cut.serial}:{cut.vertex}:{cut.index}",
                kind="cut",
                a=tuple(coeffs[1:]) + (F(-1),),
                b=coeffs[0],
                cut=cut,
            )
        )

    dim = len(variable_names)
    for idx, upper in enumerate(p_uppers):
        lower_row = [F(0)] * dim
        lower_row[idx] = F(1)
        rows.append(Ineq(f"{variable_names[idx]}_lower", "bound", tuple(lower_row), -lower))

        upper_row = [F(0)] * dim
        upper_row[idx] = F(-1)
        rows.append(Ineq(f"{variable_names[idx]}_upper", "bound", tuple(upper_row), upper))

    t_lower = [F(0)] * dim
    t_lower[-1] = F(1)
    rows.append(Ineq("t_lower", "t_lower", tuple(t_lower), F(0)))

    if include_t_upper:
        t_upper = [F(0)] * dim
        t_upper[-1] = F(-1)
        rows.append(Ineq("t_upper", "bound", tuple(t_upper), max_t))

    return rows, variable_names


def category(row: Ineq) -> str:
    if row.cut is None:
        return row.kind
    if row.cut.source == "affine_active_replay_left_edge":
        return "replay_k1"
    return row.cut.vertex


def row_detail(row: Ineq) -> str:
    if row.cut is None:
        return row.name
    cut = row.cut
    return (
        f"{row.name} slab=[{cut.slab[0]},{cut.slab[1]}] "
        f"fixed_signs={sign_pattern(cut.coeffs_fixed)} affine_signs={sign_pattern(cut.coeffs_affine)}"
    )


def verify_combo_exact(combo: tuple[int, ...], rows: list[Ineq], dim: int) -> tuple[tuple[F, ...], F] | None:
    cols = [rows[idx].a for idx in combo]
    lambdas = orient_exact(cofactor_null_vector_exact(cols, dim))
    if lambdas is None:
        return None
    constant = sum(lam * rows[idx].b for lam, idx in zip(lambdas, combo))
    if constant < 0:
        return lambdas, constant
    return None


def combo_has_required_mix(combo: tuple[int, ...], rows: list[Ineq], require_replay: bool, require_terminal: bool) -> bool:
    cats = {category(rows[idx]) for idx in combo}
    if require_replay and "replay_k1" not in cats:
        return False
    if require_terminal and not (cats & {"k1", "k2", "k3", "k4"}):
        return False
    return True


def deterministic_combo_stream(
    cuts: list[int],
    bounds: list[int],
    t_lower: int,
    support_size: int,
    max_count: int,
    require_t_lower: bool,
):
    fixed = (t_lower,) if require_t_lower else ()
    remaining = support_size - len(fixed)
    yielded = 0
    min_cut_count = 1
    max_cut_count = min(len(cuts), remaining)
    for cut_count in range(min_cut_count, max_cut_count + 1):
        bound_count = remaining - cut_count
        if bound_count < 0 or bound_count > len(bounds):
            continue
        for cut_combo in combinations(cuts, cut_count):
            for bound_combo in combinations(bounds, bound_count):
                combo = tuple(sorted(fixed + cut_combo + bound_combo))
                yield combo
                yielded += 1
                if yielded >= max_count:
                    return


def random_combo_stream(
    cuts: list[int],
    bounds: list[int],
    t_lower: int,
    support_size: int,
    count: int,
    seed: int,
    require_t_lower: bool,
    already: set[tuple[int, ...]],
):
    if count <= 0:
        return
    rng = random.Random(seed)
    fixed = (t_lower,) if require_t_lower else ()
    remaining = support_size - len(fixed)
    if remaining <= 0:
        return
    max_cut_count = min(len(cuts), remaining)
    min_cut_count = max(1, remaining - len(bounds))
    produced = 0
    attempts = 0
    while produced < count and attempts < count * 100:
        attempts += 1
        cut_count = rng.randint(min_cut_count, max_cut_count)
        bound_count = remaining - cut_count
        if bound_count < 0 or bound_count > len(bounds):
            continue
        combo = tuple(sorted(fixed + tuple(rng.sample(cuts, cut_count)) + tuple(rng.sample(bounds, bound_count))))
        if combo in already:
            continue
        already.add(combo)
        produced += 1
        yield combo


def search_dual(
    rows: list[Ineq],
    dim: int,
    max_combos: int,
    deterministic_limit: int,
    random_seed: int,
    require_t_lower: bool,
    require_replay: bool,
    require_terminal: bool,
    float_eps: float,
    float_tol: float,
) -> tuple[DualCert | None, SearchStats]:
    cuts = [idx for idx, row in enumerate(rows) if row.kind == "cut"]
    bounds = [idx for idx, row in enumerate(rows) if row.kind == "bound"]
    t_lowers = [idx for idx, row in enumerate(rows) if row.kind == "t_lower"]
    if not t_lowers:
        raise SystemExit("internal error: no t_lower row")
    t_lower = t_lowers[0]
    if not require_t_lower:
        bounds = bounds + [t_lower]

    support_size = dim + 1
    attempted = 0
    float_candidates = 0
    exact_rejections = 0
    deterministic_done = 0
    random_done = 0
    seen: set[tuple[int, ...]] = set()

    def check(combo: tuple[int, ...]) -> DualCert | None:
        nonlocal attempted, float_candidates, exact_rejections
        if not combo_has_required_mix(combo, rows, require_replay, require_terminal):
            return None
        attempted += 1
        cols_float = [tuple(float(value) for value in rows[idx].a) for idx in combo]
        lambdas_float = orient_float(cofactor_null_vector_float(cols_float, dim), float_eps)
        if lambdas_float is None:
            return None
        const_float = sum(lam * float(rows[idx].b) for lam, idx in zip(lambdas_float, combo))
        if const_float >= -float_tol:
            return None
        float_candidates += 1
        exact = verify_combo_exact(combo, rows, dim)
        if exact is None:
            exact_rejections += 1
            return None
        lambdas, constant = exact
        return DualCert(attempted, float_candidates, exact_rejections, combo, lambdas, constant)

    det_limit = min(max_combos, deterministic_limit)
    for combo in deterministic_combo_stream(cuts, bounds, t_lower, support_size, det_limit, require_t_lower):
        seen.add(combo)
        deterministic_done += 1
        cert = check(combo)
        if cert is not None:
            return cert, SearchStats(attempted, float_candidates, exact_rejections, False, deterministic_done, random_done)
        if attempted >= max_combos:
            return None, SearchStats(attempted, float_candidates, exact_rejections, True, deterministic_done, random_done)

    random_budget = max(0, max_combos - attempted)
    for combo in random_combo_stream(cuts, bounds, t_lower, support_size, random_budget, random_seed, require_t_lower, seen):
        random_done += 1
        cert = check(combo)
        if cert is not None:
            return cert, SearchStats(attempted, float_candidates, exact_rejections, False, deterministic_done, random_done)
        if attempted >= max_combos:
            return None, SearchStats(attempted, float_candidates, exact_rejections, True, deterministic_done, random_done)

    return None, SearchStats(attempted, float_candidates, exact_rejections, False, deterministic_done, random_done)


def write_report(
    output: Path,
    args: argparse.Namespace,
    sidecar: Path,
    metadata: dict[str, Any],
    cuts: list[FaceCut],
    minimax: list[dict[str, Any]],
    rows: list[Ineq],
    variable_names: list[str],
    cert: DualCert | None,
    stats: SearchStats,
) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    face_counts = Counter((cut.source, cut.vertex, cut.index) for cut in cuts)
    serial_counts = Counter(cut.serial for cut in cuts)
    row_counts = Counter(category(row) for row in rows)
    with output.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Transition Face-Matrix Dual Probe\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic reads the active-face barrier sidecar and searches "
            "for an exact finite-support Farkas dual for the frozen face matrix. "
            "It does not recompute Bernstein cuts and does not prove the original "
            "RSPR statement. A found certificate only concerns the declared "
            "frozen matrix, template, and coefficient bounds; failure to find one "
            "is not a feasibility theorem.\n\n"
        )

        handle.write("## Parameters\n\n```text\n")
        handle.write(f"sidecar: {sidecar}\n")
        handle.write(f"template: {args.template}\n")
        handle.write(f"variables: {','.join(variable_names)}\n")
        handle.write(f"lower: {fmt(args.lower)}\n")
        handle.write(f"max_main_coeff: {fmt(args.max_main_coeff)}\n")
        handle.write(f"max_p5: {fmt(args.max_p5)}\n")
        handle.write(f"max_t: {fmt(args.max_t)}\n")
        handle.write(f"include_t_upper: {args.include_t_upper}\n")
        handle.write(f"require_t_lower: {args.require_t_lower}\n")
        handle.write(f"require_replay: {args.require_replay}\n")
        handle.write(f"require_terminal: {args.require_terminal}\n")
        handle.write(f"dual_max_combos: {args.dual_max_combos}\n")
        handle.write(f"deterministic_limit: {args.deterministic_limit}\n")
        handle.write("```\n\n")

        handle.write("## Sidecar Summary\n\n```text\n")
        handle.write(f"transition_slab: {metadata.get('transition_slab')}\n")
        handle.write(f"replay_slab: {metadata.get('replay_slab')}\n")
        handle.write(f"face_cuts: {len(cuts)}\n")
        handle.write(f"lp_rows_with_bounds: {len(rows)}\n")
        handle.write("row_categories:\n")
        for cat, count in row_counts.most_common():
            handle.write(f"  {cat}: {count}\n")
        handle.write("serial_counts:\n")
        for serial, count in sorted(serial_counts.items()):
            handle.write(f"  serial {serial}: {count}\n")
        handle.write("face_counts:\n")
        for (source, vertex, index), count in face_counts.most_common():
            handle.write(f"  {source} {vertex} {index}: {count}\n")
        handle.write("prior_minimax_rows:\n")
        for row in minimax:
            handle.write(
                f"  template={row.get('template')} status={row.get('status')} "
                f"attempted={row.get('attempted')} feasible_float={row.get('feasible_float')} "
                f"checked_exact={row.get('checked_exact')}\n"
            )
        handle.write("```\n\n")

        handle.write("## Dual Search Result\n\n")
        if cert is None:
            handle.write("No exact finite-support Farkas dual was found under the configured search.\n\n")
            handle.write("```text\n")
            handle.write(f"attempted_combos: {stats.attempted}\n")
            handle.write(f"float_candidates: {stats.float_candidates}\n")
            handle.write(f"exact_rejections: {stats.exact_rejections}\n")
            handle.write(f"deterministic_done: {stats.deterministic_done}\n")
            handle.write(f"random_done: {stats.random_done}\n")
            handle.write(f"stopped_by_limit: {stats.stopped_by_limit}\n")
            handle.write("status: no_certificate_found\n")
            handle.write("```\n\n")
        else:
            handle.write("An exact finite-support Farkas dual was found for the frozen matrix.\n\n")
            handle.write("```text\n")
            handle.write(f"attempted_combos: {cert.attempted}\n")
            handle.write(f"float_candidates: {cert.float_candidates}\n")
            handle.write(f"exact_rejections: {cert.exact_rejections}\n")
            handle.write(f"constant_sum: {fmt(cert.constant)}\n")
            handle.write("support:\n")
            for lam, idx in zip(cert.lambdas, cert.support):
                row = rows[idx]
                handle.write(
                    f"  lambda={fmt(lam)} category={category(row)} "
                    f"kind={row.kind} name={row.name}\n"
                )
                handle.write(f"    {row_detail(row)}\n")
            handle.write("```\n\n")
            handle.write(
                "Interpretation: the nonnegative linear combination cancels all "
                "declared variables and leaves a negative constant, so the frozen "
                "matrix has no feasible point with the declared bounds and "
                "`t >= 0`. This remains local to the sidecar matrix.\n\n"
            )

        handle.write("## Face Ledger\n\n```text\n")
        for idx, cut in enumerate(cuts, start=1):
            handle.write(
                f"{idx}: source={cut.source} cycle_added={cut.cycle_added} "
                f"serial={cut.serial} slab=[{cut.slab[0]},{cut.slab[1]}] "
                f"vertex={cut.vertex} index={cut.index} "
                f"fixed_signs={sign_pattern(cut.coeffs_fixed)} "
                f"affine_signs={sign_pattern(cut.coeffs_affine)}\n"
            )
        handle.write("```\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sidecar", type=Path, default=DEFAULT_SIDECAR)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--template", choices=["fixed", "affine"], default="fixed")
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--include-t-upper", action="store_true")
    parser.add_argument("--require-t-lower", action="store_true", default=True)
    parser.add_argument("--no-require-t-lower", dest="require_t_lower", action="store_false")
    parser.add_argument("--require-replay", action="store_true", default=True)
    parser.add_argument("--no-require-replay", dest="require_replay", action="store_false")
    parser.add_argument("--require-terminal", action="store_true", default=True)
    parser.add_argument("--no-require-terminal", dest="require_terminal", action="store_false")
    parser.add_argument("--dual-max-combos", type=int, default=300000)
    parser.add_argument("--deterministic-limit", type=int, default=40000)
    parser.add_argument("--random-seed", type=int, default=730031)
    parser.add_argument("--float-eps", type=float, default=1e-12)
    parser.add_argument("--float-tol", type=float, default=1e-9)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    sidecar = resolve(args.sidecar)
    metadata, cuts, minimax = load_sidecar(sidecar)
    rows, variable_names = build_rows(
        cuts,
        args.template,
        args.lower,
        args.max_main_coeff,
        args.max_p5,
        args.max_t,
        args.include_t_upper,
    )
    cert, stats = search_dual(
        rows,
        len(variable_names),
        args.dual_max_combos,
        args.deterministic_limit,
        args.random_seed,
        args.require_t_lower,
        args.require_replay,
        args.require_terminal,
        args.float_eps,
        args.float_tol,
    )
    out = resolve(args.output)
    write_report(out, args, sidecar, metadata, cuts, minimax, rows, variable_names, cert, stats)
    print(f"WROTE {out}")


if __name__ == "__main__":
    main()
