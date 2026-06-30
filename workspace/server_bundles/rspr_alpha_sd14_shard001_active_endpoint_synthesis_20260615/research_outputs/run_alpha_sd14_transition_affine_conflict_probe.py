#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import random
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
ACTIVE_LP_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_transition_affine_active_lp.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_transition_affine_conflict_probe_l8.md"


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


alp = import_module("alpha_sd14_transition_affine_active_lp_for_conflict", ACTIVE_LP_SCRIPT)
core = alp.core


@dataclass(frozen=True)
class Ineq:
    name: str
    kind: str
    a: tuple[F, ...]
    b: F
    cut: Any | None = None


@dataclass(frozen=True)
class CycleSummary:
    cycle: int
    status: str
    active_cuts: int
    t_value: F | None
    global_min: F | None
    attempted: int
    feasible_float: int
    added: int


@dataclass(frozen=True)
class FarkasCert:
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


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_slab(text: str) -> tuple[F, F]:
    return alp.parse_slab(text)


def format_fraction(value: F | None) -> str:
    return core.format_fraction(value)


def sign(value: F) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def sign_pattern(values: Iterable[F]) -> str:
    return "".join(sign(value) for value in values)


def cut_name(cut: Any) -> str:
    return f"serial{cut.serial}:{cut.vertex}:{cut.index}"


def cut_detail(cut: Any) -> str:
    return (
        f"serial={cut.serial} window={cut.window} slab={core.slab_text(cut.slab)} "
        f"vertex={cut.vertex} index={cut.index} signs={sign_pattern(cut.coeffs)}"
    )


def category(ineq: Ineq) -> str:
    if ineq.kind == "bound" or ineq.cut is None:
        return "bound"
    return str(ineq.cut.vertex)


def build_ineqs(active_cuts: list[Any], lower: F, max_main: F, max_p5: F) -> list[Ineq]:
    out: list[Ineq] = []
    for idx, cut in enumerate(active_cuts, start=1):
        out.append(
            Ineq(
                name=f"cut{idx}:{cut_name(cut)}",
                kind="cut",
                a=tuple(cut.coeffs[1:]),
                b=cut.coeffs[0],
                cut=cut,
            )
        )
    uppers = [max_main, max_main, max_main, max_main, max_p5] * 2
    for idx, upper in enumerate(uppers):
        lower_a = [F(0)] * 10
        lower_a[idx] = F(1)
        out.append(Ineq(name=f"y{idx+1}_lower", kind="bound", a=tuple(lower_a), b=-lower))
        upper_a = [F(0)] * 10
        upper_a[idx] = F(-1)
        out.append(Ineq(name=f"y{idx+1}_upper", kind="bound", a=tuple(upper_a), b=upper))
    return out


def solve_square_float(matrix: list[list[float]], rhs: list[float]) -> list[float] | None:
    n = len(rhs)
    mat = [row[:] + [rhs[idx]] for idx, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(mat[row][col]))
        if abs(mat[pivot][col]) < 1e-13:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = 1.0 / mat[col][col]
        for j in range(col, n + 1):
            mat[col][j] *= inv
        for row in range(n):
            if row == col:
                continue
            factor = mat[row][col]
            if factor == 0.0:
                continue
            for j in range(col, n + 1):
                mat[row][j] -= factor * mat[col][j]
    return [mat[row][n] for row in range(n)]


def solve_square_exact(matrix: list[list[F]], rhs: list[F]) -> tuple[F, ...] | None:
    n = len(rhs)
    mat = [row[:] + [rhs[idx]] for idx, row in enumerate(matrix)]
    for col in range(n):
        pivot = None
        for row in range(col, n):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = F(1, 1) / mat[col][col]
        for j in range(col, n + 1):
            mat[col][j] *= inv
        for row in range(n):
            if row == col:
                continue
            factor = mat[row][col]
            if factor == 0:
                continue
            for j in range(col, n + 1):
                mat[row][j] -= factor * mat[col][j]
    return tuple(mat[row][n] for row in range(n))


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


def null_vector_float(combo: tuple[int, ...], ineqs: list[Ineq], eps: float) -> tuple[int, list[float]] | None:
    cols: list[tuple[float, ...]] = []
    for idx in combo:
        try:
            cols.append(tuple(float(value) for value in ineqs[idx].a))
        except OverflowError:
            return None
    dim = len(cols[0])
    for fixed in range(len(combo)):
        others = [idx for idx in range(len(combo)) if idx != fixed]
        matrix = [[cols[col][row] for col in others] for row in range(dim)]
        rhs = [-cols[fixed][row] for row in range(dim)]
        sol = solve_square_float(matrix, rhs)
        if sol is None:
            continue
        lambdas = [0.0] * len(combo)
        lambdas[fixed] = 1.0
        for local, value in zip(others, sol):
            lambdas[local] = value
        oriented = orient_float(lambdas, eps)
        if oriented is not None:
            return fixed, oriented
    return None


def null_vector_exact(combo: tuple[int, ...], ineqs: list[Ineq], fixed: int) -> tuple[F, ...] | None:
    cols = [ineqs[idx].a for idx in combo]
    dim = len(cols[0])
    others = [idx for idx in range(len(combo)) if idx != fixed]
    matrix = [[cols[col][row] for col in others] for row in range(dim)]
    rhs = [-cols[fixed][row] for row in range(dim)]
    sol = solve_square_exact(matrix, rhs)
    if sol is None:
        return None
    lambdas = [F(0)] * len(combo)
    lambdas[fixed] = F(1)
    for local, value in zip(others, sol):
        lambdas[local] = value
    return orient_exact(tuple(lambdas))


def coefficient_sum(combo: tuple[int, ...], ineqs: list[Ineq], lambdas: tuple[F, ...]) -> tuple[F, ...]:
    dim = len(ineqs[combo[0]].a)
    return tuple(sum(lam * ineqs[idx].a[pos] for lam, idx in zip(lambdas, combo)) for pos in range(dim))


def combo_passes_filters(
    combo: tuple[int, ...],
    ineqs: list[Ineq],
    require_cut: bool,
    min_cut_vertices: int,
) -> bool:
    cut_vertices = {category(ineqs[idx]) for idx in combo if ineqs[idx].kind == "cut"}
    if require_cut and not cut_vertices:
        return False
    if len(cut_vertices) < min_cut_vertices:
        return False
    return True


def combo_stream(
    active: list[int],
    bounds: list[int],
    choose: int,
    max_combos: int,
    deterministic_limit: int,
    seed: int,
) -> Iterable[tuple[int, ...]]:
    profiles = []
    for bound_count in range(0, min(choose, len(bounds)) + 1):
        cut_count = choose - bound_count
        if 0 <= cut_count <= len(active):
            profiles.append((cut_count, bound_count))
    yielded: set[tuple[int, ...]] = set()
    per_profile = max(1, deterministic_limit // max(1, len(profiles)))
    for cut_count, bound_count in profiles:
        profile_count = 0
        for cut_combo in combinations(active, cut_count):
            for bound_combo in combinations(bounds, bound_count):
                combo = tuple(sorted(cut_combo + bound_combo))
                if combo in yielded:
                    continue
                yielded.add(combo)
                profile_count += 1
                yield combo
                if len(yielded) >= max_combos or profile_count >= per_profile:
                    break
            if len(yielded) >= max_combos or profile_count >= per_profile:
                break
        if len(yielded) >= max_combos:
            return

    rng = random.Random(seed)
    while len(yielded) < max_combos and profiles:
        cut_count, bound_count = profiles[len(yielded) % len(profiles)]
        combo = tuple(sorted(rng.sample(active, cut_count) + rng.sample(bounds, bound_count)))
        if combo in yielded:
            continue
        yielded.add(combo)
        yield combo


def verify_combo_exact(
    combo: tuple[int, ...],
    ineqs: list[Ineq],
    fixed: int,
) -> tuple[tuple[F, ...], F] | None:
    lambdas = null_vector_exact(combo, ineqs, fixed)
    if lambdas is None:
        return None
    if any(value != 0 for value in coefficient_sum(combo, ineqs, lambdas)):
        return None
    constant = sum(lam * ineqs[idx].b for lam, idx in zip(lambdas, combo))
    if constant < 0:
        return lambdas, constant
    return None


def search_farkas(
    ineqs: list[Ineq],
    max_combos: int,
    deterministic_combos: int,
    random_seed: int,
    require_cut: bool,
    min_cut_vertices: int,
    float_eps: float,
    float_tol: float,
) -> tuple[FarkasCert | None, SearchStats]:
    active = [idx for idx, ineq in enumerate(ineqs) if ineq.kind == "cut"]
    bounds = [idx for idx, ineq in enumerate(ineqs) if ineq.kind == "bound"]
    attempted = 0
    float_candidates = 0
    exact_rejections = 0
    stopped_by_limit = False
    max_combos = max_combos if max_combos > 0 else 10**18

    for combo in combo_stream(active, bounds, 11, max_combos, deterministic_combos, random_seed):
        if not combo_passes_filters(combo, ineqs, require_cut, min_cut_vertices):
            continue
        attempted += 1
        if attempted > max_combos:
            stopped_by_limit = True
            break
        null_float = null_vector_float(combo, ineqs, float_eps)
        if null_float is None:
            continue
        fixed, lambdas_float = null_float
        try:
            constant_float = sum(lam * float(ineqs[idx].b) for lam, idx in zip(lambdas_float, combo))
        except OverflowError:
            continue
        if constant_float >= -float_tol:
            continue
        float_candidates += 1
        exact = verify_combo_exact(combo, ineqs, fixed)
        if exact is None:
            exact_rejections += 1
            continue
        lambdas, constant = exact
        return (
            FarkasCert(attempted, float_candidates, exact_rejections, combo, lambdas, constant),
            SearchStats(attempted, float_candidates, exact_rejections, stopped_by_limit),
        )
    return None, SearchStats(attempted, float_candidates, exact_rejections, stopped_by_limit)


def reproduce_active_set(args: argparse.Namespace) -> tuple[list[Any], list[Any], list[Any], list[CycleSummary], Any | None, Any | None]:
    rows_path = resolve(args.rows)
    items = core.synth.load_probe_rows(rows_path, args.limit)
    if args.serial:
        wanted = set(args.serial)
        items = [item for item in items if item.serial in wanted]
    if not items:
        raise SystemExit("no residual rows loaded after filtering")

    candidates, left_edge, right_edge = alp.initial_candidates(items, args)
    cuts = alp.collect_affine_cuts(items, args.transition_slab, set(args.vertex), progress=not args.no_progress)
    active_cuts = alp.seed_active_cuts(cuts, candidates, args.active_seed_cuts_per_candidate)
    seen = {alp.cut_key(cut) for cut in active_cuts}
    cycles: list[CycleSummary] = []

    for cycle in range(1, args.max_cycles + 1):
        ineqs_lp = alp.build_inequalities(active_cuts, args.lower, args.max_main_coeff, args.max_p5, args.max_t)
        y_lp, attempted, feasible_float, t_value = alp.solve_active_lp(
            ineqs_lp,
            max_combos=args.active_lp_max_combos,
            seed=args.random_seed + cycle,
            top_keep=args.top_keep,
        )
        if y_lp is None:
            cycles.append(
                CycleSummary(
                    cycle=cycle,
                    status="active_lp_failed",
                    active_cuts=len(active_cuts),
                    t_value=None,
                    global_min=None,
                    attempted=attempted,
                    feasible_float=feasible_float,
                    added=0,
                )
            )
            break
        y = tuple(y_lp[:10])
        global_min, worst, _shapes = alp.worst_cuts(cuts, y, max(args.add_cuts_per_cycle, args.report_worst))
        added = alp.add_new_cuts(active_cuts, seen, worst, args.add_cuts_per_cycle) if global_min <= 0 else 0
        status = "global_coeff_positive" if global_min > 0 else ("global_coeff_residual" if added else "repeated_worst_cut_stop")
        cycles.append(
            CycleSummary(
                cycle=cycle,
                status=status,
                active_cuts=len(active_cuts),
                t_value=t_value,
                global_min=global_min,
                attempted=attempted,
                feasible_float=feasible_float,
                added=added,
            )
        )
        if global_min > 0 or not added:
            break
    return items, cuts, active_cuts, cycles, left_edge, right_edge


def write_report(
    out: Path,
    args: argparse.Namespace,
    items: list[Any],
    cuts: list[Any],
    active_cuts: list[Any],
    cycles: list[CycleSummary],
    ineqs: list[Ineq],
    cert: FarkasCert | None,
    stats: SearchStats,
    left_edge: Any | None,
    right_edge: Any | None,
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    active_shapes = Counter((cut.vertex, cut.index) for cut in active_cuts)
    active_serials = Counter(cut.serial for cut in active_cuts)
    category_counts = Counter(category(ineq) for ineq in ineqs)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Transition-Band Affine Conflict Probe\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This local diagnostic reproduces the affine active-LP terminal active "
            "set on the transition band and then searches for an exact Farkas-style "
            "contradiction among those active cuts and the affine endpoint-variable "
            "bounds.  A found certificate only concerns the tested active set; "
            "failure to find one is not a feasibility theorem.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows: {resolve(args.rows)}\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"serial_filter: {args.serial}\n")
        handle.write(f"transition_slab: {core.slab_text(args.transition_slab)}\n")
        handle.write(f"vertices: {','.join(args.vertex)}\n")
        handle.write(f"max_cycles: {args.max_cycles}\n")
        handle.write(f"active_lp_max_combos: {args.active_lp_max_combos}\n")
        handle.write(f"farkas_max_combos: {args.farkas_max_combos}\n")
        handle.write(f"deterministic_combos: {args.deterministic_combos}\n")
        handle.write(f"min_cut_vertices: {args.min_cut_vertices}\n")
        handle.write("```\n\n")

        handle.write("## Reproduced Active Set\n\n```text\n")
        handle.write(f"rows_loaded: {len(items)}\n")
        handle.write(f"full_affine_cuts: {len(cuts)}\n")
        handle.write(f"terminal_active_cuts: {len(active_cuts)}\n")
        handle.write(f"left_edge_selector: {alp.selector_text(left_edge)}\n")
        handle.write(f"right_edge_selector: {alp.selector_text(right_edge)}\n")
        for row in cycles:
            handle.write(
                f"cycle={row.cycle} status={row.status} active_cuts={row.active_cuts} "
                f"t={format_fraction(row.t_value)} global_min={format_fraction(row.global_min)} "
                f"attempted={row.attempted} feasible_float={row.feasible_float} added={row.added}\n"
            )
        handle.write("```\n\n")

        handle.write("## Active Cut Shapes\n\n```text\n")
        for (vertex, index), count in active_shapes.most_common(40):
            handle.write(f"{vertex} {index}: {count}\n")
        handle.write("serial_counts:\n")
        for serial, count in sorted(active_serials.items()):
            handle.write(f"  serial {serial}: {count}\n")
        handle.write("inequality_categories:\n")
        for cat, count in category_counts.most_common():
            handle.write(f"  {cat}: {count}\n")
        handle.write("```\n\n")

        handle.write("## Farkas Probe Result\n\n")
        if cert is None:
            handle.write("No exact eleven-inequality Farkas certificate was found under the configured search.\n\n")
            handle.write("```text\n")
            handle.write(f"farkas_max_combos: {args.farkas_max_combos}\n")
            handle.write(f"attempted_combos: {stats.attempted}\n")
            handle.write(f"float_candidates: {stats.float_candidates}\n")
            handle.write(f"exact_rejections: {stats.exact_rejections}\n")
            handle.write(f"stopped_by_limit: {stats.stopped_by_limit}\n")
            handle.write("status: no_certificate_found\n")
            handle.write("```\n\n")
        else:
            handle.write("An exact eleven-inequality Farkas-style contradiction was found for the tested active set.\n\n")
            handle.write("```text\n")
            handle.write(f"attempted_combos: {cert.attempted}\n")
            handle.write(f"float_candidates: {cert.float_candidates}\n")
            handle.write(f"exact_rejections: {cert.exact_rejections}\n")
            handle.write(f"constant_sum: {format_fraction(cert.constant)}\n")
            handle.write("coefficient_sum: ")
            handle.write(",".join(format_fraction(value) for value in coefficient_sum(cert.support, ineqs, cert.lambdas)))
            handle.write("\n")
            handle.write("support:\n")
            for lam, idx in zip(cert.lambdas, cert.support):
                ineq = ineqs[idx]
                handle.write(
                    f"  lambda={format_fraction(lam)} name={ineq.name} "
                    f"kind={ineq.kind} category={category(ineq)}\n"
                )
                if ineq.cut is not None:
                    handle.write(f"    {cut_detail(ineq.cut)}\n")
            handle.write("```\n\n")

        handle.write("## Active Cut Ledger\n\n```text\n")
        for idx, cut in enumerate(active_cuts, start=1):
            handle.write(f"{idx}: {cut_detail(cut)}\n")
        handle.write("```\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=core.synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--serial", type=int, action="append", default=[])
    parser.add_argument("--transition-slab", type=parse_slab, default=parse_slab("[4041/8192,4043/8192]"))
    parser.add_argument("--left-edge-slab", type=parse_slab, default=parse_slab("[505/1024,4041/8192]"))
    parser.add_argument("--right-edge-slab", type=parse_slab, default=parse_slab("[4043/8192,1011/2048]"))
    parser.add_argument("--vertex", action="append", default=["k1", "k2", "k3", "k4"])
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--edge-max-cycles", type=int, default=6)
    parser.add_argument("--edge-max-combos", type=int, default=200000)
    parser.add_argument("--seed-cuts-per-selector", type=int, default=2)
    parser.add_argument("--active-seed-cuts-per-candidate", type=int, default=2)
    parser.add_argument("--add-cuts-per-cycle", type=int, default=8)
    parser.add_argument("--max-cycles", type=int, default=6)
    parser.add_argument("--active-lp-max-combos", type=int, default=120000)
    parser.add_argument("--top-keep", type=int, default=20)
    parser.add_argument("--farkas-max-combos", type=int, default=250000)
    parser.add_argument("--deterministic-combos", type=int, default=30000)
    parser.add_argument("--random-seed", type=int, default=20260615)
    parser.add_argument("--float-eps", type=float, default=1e-12)
    parser.add_argument("--float-tol", type=float, default=1e-9)
    parser.add_argument("--require-cut", action="store_true", default=True)
    parser.add_argument("--no-require-cut", dest="require_cut", action="store_false")
    parser.add_argument("--min-cut-vertices", type=int, default=1)
    parser.add_argument("--report-worst", type=int, default=4)
    parser.add_argument("--no-progress", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    items, cuts, active_cuts, cycles, left_edge, right_edge = reproduce_active_set(args)
    ineqs = build_ineqs(active_cuts, args.lower, args.max_main_coeff, args.max_p5)
    cert, stats = search_farkas(
        ineqs,
        max_combos=args.farkas_max_combos,
        deterministic_combos=args.deterministic_combos,
        random_seed=args.random_seed,
        require_cut=args.require_cut,
        min_cut_vertices=args.min_cut_vertices,
        float_eps=args.float_eps,
        float_tol=args.float_tol,
    )
    out = resolve(args.output)
    write_report(out, args, items, cuts, active_cuts, cycles, ineqs, cert, stats, left_edge, right_edge)
    print(f"WROTE {out}")


if __name__ == "__main__":
    main()
