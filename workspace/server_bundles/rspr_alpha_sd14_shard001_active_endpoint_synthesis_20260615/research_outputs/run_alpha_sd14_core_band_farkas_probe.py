#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CORE_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_core_band_unified_selector_lp.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_farkas_probe.md"
TARGET_K1 = (0, 0, 1, 0, 0, 1, 5)


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


core = import_module("alpha_sd14_core_band_lp_for_farkas", CORE_SCRIPT)


@dataclass(frozen=True)
class Ineq:
    name: str
    kind: str
    a: tuple[F, F, F, F, F]
    b: F
    cut: Any | None = None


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
    return core.parse_slab(text)


def format_fraction(value: F | None) -> str:
    if value is None:
        return "-"
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def slab_text(slab: tuple[F, F]) -> str:
    return core.slab_text(slab)


def sign(value: F) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def sign_pattern(coeffs: tuple[F, ...]) -> str:
    return "".join(sign(value) for value in coeffs)


def cut_name(cut: Any) -> str:
    return f"serial{cut.serial}:seg{cut.segment}:{cut.vertex}:{cut.index}"


def cut_detail(cut: Any) -> str:
    return (
        f"serial={cut.serial} segment={cut.segment} slab={slab_text(cut.slab)} "
        f"vertex={cut.vertex} index={cut.index} signs={sign_pattern(cut.coeffs)}"
    )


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


def cofactor_null_vector_float(cols: list[tuple[float, float, float, float, float]]) -> list[float]:
    out: list[float] = []
    for skip in range(6):
        kept = [cols[col] for col in range(6) if col != skip]
        matrix = [[kept[col][row] for col in range(5)] for row in range(5)]
        value = determinant_float(matrix)
        if skip % 2:
            value = -value
        out.append(value)
    return out


def cofactor_null_vector_exact(cols: list[tuple[F, F, F, F, F]]) -> tuple[F, F, F, F, F, F]:
    out: list[F] = []
    for skip in range(6):
        kept = [cols[col] for col in range(6) if col != skip]
        matrix = [[kept[col][row] for col in range(5)] for row in range(5)]
        value = determinant_exact(matrix)
        if skip % 2:
            value = -value
        out.append(value)
    return tuple(out)  # type: ignore[return-value]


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


def build_ineqs(active_cuts: list[Any], lower: F, max_main: F, max_p5: F) -> list[Ineq]:
    out: list[Ineq] = []
    for idx, cut in enumerate(active_cuts, start=1):
        c0, c1, c2, c3, c4, c5 = cut.coeffs
        out.append(Ineq(f"cut{idx}:{cut_name(cut)}", "cut", (c1, c2, c3, c4, c5), c0, cut))
    uppers = [max_main, max_main, max_main, max_main, max_p5]
    for idx in range(5):
        a_lower = [F(0)] * 5
        a_lower[idx] = F(1)
        out.append(Ineq(f"p{idx+1}_lower", "bound", tuple(a_lower), -lower))  # type: ignore[arg-type]
        a_upper = [F(0)] * 5
        a_upper[idx] = F(-1)
        out.append(Ineq(f"p{idx+1}_upper", "bound", tuple(a_upper), uppers[idx]))  # type: ignore[arg-type]
    return out


def category(ineq: Ineq) -> str:
    if ineq.kind == "bound" or ineq.cut is None:
        return "bound"
    if ineq.cut.vertex == "k1" and ineq.cut.index == TARGET_K1:
        return "target_k1"
    return ineq.cut.vertex


def has_required_categories(combo: tuple[int, ...], ineqs: list[Ineq], require_k1: bool, require_competing: bool) -> bool:
    cats = {category(ineqs[idx]) for idx in combo}
    if require_k1 and not (cats & {"target_k1", "k1"}):
        return False
    if require_competing and not (cats & {"k2", "k3", "k4"}):
        return False
    return True


def verify_combo_exact(combo: tuple[int, ...], ineqs: list[Ineq]) -> tuple[tuple[F, ...], F] | None:
    cols = [ineqs[idx].a for idx in combo]
    lambdas = orient_exact(cofactor_null_vector_exact(cols))
    if lambdas is None:
        return None
    constant = sum(lam * ineqs[idx].b for lam, idx in zip(lambdas, combo))
    if constant < 0:
        return lambdas, constant
    return None


def search_farkas(
    ineqs: list[Ineq],
    max_combos: int,
    require_k1: bool,
    require_competing: bool,
    float_eps: float,
    float_tol: float,
) -> tuple[FarkasCert | None, SearchStats]:
    active = [idx for idx, ineq in enumerate(ineqs) if ineq.kind == "cut"]
    bounds = [idx for idx, ineq in enumerate(ineqs) if ineq.kind == "bound"]
    attempted = 0
    float_candidates = 0
    exact_rejections = 0
    max_combos = max_combos if max_combos > 0 else 10**18

    for bound_count in range(1, min(5, len(bounds)) + 1):
        cut_count = 6 - bound_count
        if cut_count < 1:
            continue
        for cut_combo in combinations(active, cut_count):
            for bound_combo in combinations(bounds, bound_count):
                combo = tuple(cut_combo + bound_combo)
                if not has_required_categories(combo, ineqs, require_k1, require_competing):
                    continue
                attempted += 1
                if attempted > max_combos:
                    return None, SearchStats(attempted - 1, float_candidates, exact_rejections, True)
                cols_float = [tuple(float(value) for value in ineqs[idx].a) for idx in combo]
                lambda_float = orient_float(cofactor_null_vector_float(cols_float), float_eps)
                if lambda_float is None:
                    continue
                const_float = sum(lam * float(ineqs[idx].b) for lam, idx in zip(lambda_float, combo))
                if const_float >= -float_tol:
                    continue
                float_candidates += 1
                exact = verify_combo_exact(combo, ineqs)
                if exact is None:
                    exact_rejections += 1
                    continue
                lambdas, constant = exact
                return (
                    FarkasCert(attempted, float_candidates, exact_rejections, combo, lambdas, constant),
                    SearchStats(attempted, float_candidates, exact_rejections, False),
                )
    return None, SearchStats(attempted, float_candidates, exact_rejections, False)


def reproduce_active_set(args: argparse.Namespace) -> tuple[list[Any], list[tuple[F, F]], list[Any], list[Any], list[Any]]:
    rows_path = resolve(args.rows)
    items = core.synth.load_probe_rows(rows_path, args.limit)
    if args.serial:
        wanted = set(args.serial)
        items = [item for item in items if item.serial in wanted]
    if not items:
        raise SystemExit("no residual rows loaded after filtering")

    segments = core.focused_segments(args.core_slab, args.parts)
    cuts = core.collect_cuts(items, segments, set(args.vertex), progress=not args.no_progress)
    seed_selectors = core.candidate_selectors(args.lower)
    active_cuts, _seed_log = core.seed_active_cuts(cuts, seed_selectors, args.seed_cuts_per_selector)
    seen = {core.cut_key(cut) for cut in active_cuts}
    cycles: list[Any] = []

    for cycle in range(1, args.max_cycles + 1):
        try:
            selector, t_value, attempted, feasible_float = core.solve_active_lp(
                active_cuts,
                args.lower,
                args.max_main_coeff,
                args.max_p5,
                args.max_t,
                args.active_lp_max_combos,
                args.top_keep,
            )
        except core.ActiveLPError as exc:
            cycles.append(
                {
                    "cycle": cycle,
                    "status": f"active_lp_failed:{exc}",
                    "active_cuts": len(active_cuts),
                    "selector": None,
                    "t": None,
                    "global_min": None,
                    "added": 0,
                }
            )
            break

        global_min, worst, _shape_counter = core.worst_cuts(cuts, selector, args.add_cuts_per_cycle)
        added = core.add_new_cuts(active_cuts, seen, worst, args.add_cuts_per_cycle) if global_min <= 0 else 0
        cycles.append(
            {
                "cycle": cycle,
                "status": "global_coeff_positive" if global_min > 0 else ("global_coeff_residual" if added else "repeated_worst_cut_stop"),
                "active_cuts": len(active_cuts),
                "selector": selector,
                "t": t_value,
                "global_min": global_min,
                "added": added,
            }
        )
        if global_min > 0 or not added:
            break
    return items, segments, cuts, active_cuts, cycles


def write_report(
    out: Path,
    args: argparse.Namespace,
    items: list[Any],
    segments: list[tuple[F, F]],
    cuts: list[Any],
    active_cuts: list[Any],
    cycles: list[Any],
    ineqs: list[Ineq],
    cert: FarkasCert | None,
    stats: SearchStats,
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    active_shapes = Counter((cut.vertex, cut.index) for cut in active_cuts)
    active_segments = Counter(cut.segment for cut in active_cuts)
    active_serials = Counter(cut.serial for cut in active_cuts)
    ineq_categories = Counter(category(ineq) for ineq in ineqs)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Core-Band Farkas Probe\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This local diagnostic reproduces the two-piece core-band active-cut "
            "search and then looks for a small exact Farkas-style contradiction "
            "among the terminal active cuts and coefficient bounds.  Failure to "
            "find such a certificate is not a feasibility result.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"serial_filter: {args.serial}\n")
        handle.write(f"core_slab: {slab_text(args.core_slab)}\n")
        handle.write(f"parts: {args.parts}\n")
        handle.write(f"vertices: {','.join(args.vertex)}\n")
        handle.write(f"active_lp_max_combos: {args.active_lp_max_combos}\n")
        handle.write(f"farkas_max_combos: {args.farkas_max_combos}\n")
        handle.write(f"require_k1: {args.require_k1}\n")
        handle.write(f"require_competing: {args.require_competing}\n")
        handle.write("```\n\n")

        handle.write("## Reproduced Active Set\n\n```text\n")
        handle.write(f"rows_loaded: {len(items)}\n")
        handle.write(f"segments: {len(segments)}\n")
        handle.write(f"full_coeff_cuts: {len(cuts)}\n")
        handle.write(f"terminal_active_cuts: {len(active_cuts)}\n")
        for row in cycles:
            handle.write(
                f"cycle={row['cycle']} status={row['status']} active_cuts={row['active_cuts']} "
                f"t={format_fraction(row['t'])} global_min={format_fraction(row['global_min'])} "
                f"added={row['added']}\n"
            )
        handle.write("```\n\n")

        handle.write("## Active Cut Shapes\n\n```text\n")
        for (vertex, index), count in active_shapes.most_common():
            handle.write(f"{vertex} {index}: {count}\n")
        handle.write("segment_counts:\n")
        for segment, count in sorted(active_segments.items()):
            handle.write(f"  segment {segment}: {count}\n")
        handle.write("serial_counts:\n")
        for serial, count in sorted(active_serials.items()):
            handle.write(f"  serial {serial}: {count}\n")
        handle.write("inequality_categories:\n")
        for cat, count in ineq_categories.most_common():
            handle.write(f"  {cat}: {count}\n")
        handle.write("```\n\n")

        handle.write("## Farkas Probe Result\n\n")
        if cert is None:
            handle.write("No exact six-inequality Farkas certificate was found under the configured search.\n\n")
            handle.write("```text\n")
            handle.write(f"farkas_max_combos: {args.farkas_max_combos}\n")
            handle.write(f"attempted_combos: {stats.attempted}\n")
            handle.write(f"float_candidates: {stats.float_candidates}\n")
            handle.write(f"exact_rejections: {stats.exact_rejections}\n")
            handle.write(f"stopped_by_limit: {stats.stopped_by_limit}\n")
            handle.write("status: no_certificate_found\n")
            handle.write("```\n\n")
        else:
            handle.write("An exact six-inequality Farkas-style contradiction was found for the tested active set.\n\n")
            handle.write("```text\n")
            handle.write(f"attempted_combos: {cert.attempted}\n")
            handle.write(f"float_candidates: {cert.float_candidates}\n")
            handle.write(f"exact_rejections: {cert.exact_rejections}\n")
            handle.write(f"constant_sum: {format_fraction(cert.constant)}\n")
            handle.write("support:\n")
            for lam, idx in zip(cert.lambdas, cert.support):
                ineq = ineqs[idx]
                handle.write(f"  lambda={format_fraction(lam)} name={ineq.name} kind={ineq.kind} category={category(ineq)}\n")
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
    parser.add_argument("--core-slab", type=parse_slab, default=parse_slab("[505/1024,127/256]"))
    parser.add_argument("--parts", type=int, default=2)
    parser.add_argument("--vertex", action="append", default=["k1", "k2", "k3", "k4"])
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--seed-cuts-per-selector", type=int, default=2)
    parser.add_argument("--add-cuts-per-cycle", type=int, default=4)
    parser.add_argument("--max-cycles", type=int, default=8)
    parser.add_argument("--active-lp-max-combos", type=int, default=200000)
    parser.add_argument("--top-keep", type=int, default=20)
    parser.add_argument("--farkas-max-combos", type=int, default=300000)
    parser.add_argument("--float-eps", type=float, default=1e-12)
    parser.add_argument("--float-tol", type=float, default=1e-9)
    parser.add_argument("--require-k1", action="store_true", default=True)
    parser.add_argument("--no-require-k1", dest="require_k1", action="store_false")
    parser.add_argument("--require-competing", action="store_true", default=True)
    parser.add_argument("--no-require-competing", dest="require_competing", action="store_false")
    parser.add_argument("--no-progress", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    items, segments, cuts, active_cuts, cycles = reproduce_active_set(args)
    ineqs = build_ineqs(active_cuts, args.lower, args.max_main_coeff, args.max_p5)
    cert, stats = search_farkas(
        ineqs,
        args.farkas_max_combos,
        args.require_k1,
        args.require_competing,
        args.float_eps,
        args.float_tol,
    )
    write_report(resolve(args.output), args, items, segments, cuts, active_cuts, cycles, ineqs, cert, stats)
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
