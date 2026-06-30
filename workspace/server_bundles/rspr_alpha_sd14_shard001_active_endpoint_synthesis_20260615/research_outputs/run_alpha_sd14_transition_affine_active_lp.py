#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import random
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
AFFINE_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_transition_affine_selector_probe.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_transition_affine_active_lp_l8.md"
DEGREE_AFFINE = (1, 1, 1, 1, 1, 1, 6)


def import_affine():
    spec = importlib.util.spec_from_file_location("alpha_sd14_transition_affine_probe_for_lp", AFFINE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {AFFINE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


aff = import_affine()
core = aff.core


@dataclass(frozen=True)
class AffineCut:
    serial: int
    window: str
    vertex: str
    index: tuple[int, ...]
    slab: tuple[F, F]
    coeffs: tuple[F, ...]  # constant, then p1L..p5L,p1R..p5R


@dataclass(frozen=True)
class Inequality:
    name: str
    a: tuple[F, ...]
    b: F
    kind: str


@dataclass(frozen=True)
class CycleRow:
    cycle: int
    active_cuts: int
    status: str
    selector_left: tuple[F, F, F, F, F, F] | None
    selector_right: tuple[F, F, F, F, F, F] | None
    t_value: F | None
    global_min: F | None
    added: int
    attempted: int
    feasible_float: int
    worst: list[tuple[F, AffineCut]]


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def fmt(value: F | None) -> str:
    return core.format_fraction(value)


def parse_slab(text: str) -> tuple[F, F]:
    return core.parse_slab(text)


def selector_text(selector: tuple[F, F, F, F, F, F] | None) -> str:
    if selector is None:
        return "-"
    return core.selector_text(selector)


def y_from_candidate(candidate: aff.AffineCandidate) -> tuple[F, ...]:
    return tuple(candidate.left[1:] + candidate.right[1:])  # type: ignore[return-value]


def selectors_from_y(y: tuple[F, ...]) -> tuple[tuple[F, F, F, F, F, F], tuple[F, F, F, F, F, F]]:
    left = (F(1), y[0], y[1], y[2], y[3], y[4])
    right = (F(1), y[5], y[6], y[7], y[8], y[9])
    return left, right


def affine_basis_exprs(ctx: Any, transition_slab: tuple[F, F]) -> list[tuple[Any, Any, Any, Any, Any, Any]]:
    lo, hi = transition_slab
    z = (ctx.u - lo) * (F(1, 1) / (hi - lo))
    one = core.synth.Poly.const(1, ctx.n)
    zero = core.synth.Poly.const(0, ctx.n)
    const_expr = (one, zero, zero, zero, zero, zero)
    out = [const_expr]
    for slot in range(1, 6):
        exprs_left = [zero, zero, zero, zero, zero, zero]
        exprs_left[slot] = one - z
        out.append(tuple(exprs_left))  # type: ignore[arg-type]
    for slot in range(1, 6):
        exprs_right = [zero, zero, zero, zero, zero, zero]
        exprs_right[slot] = z
        out.append(tuple(exprs_right))  # type: ignore[arg-type]
    return out


def collect_affine_cuts(
    items: list[Any],
    transition_slab: tuple[F, F],
    vertex_names: set[str],
    progress: bool,
) -> list[AffineCut]:
    ctx = core.synth.RSPRContext()
    basis_exprs = affine_basis_exprs(ctx, transition_slab)
    all_indices = list(product(*[range(d + 1) for d in DEGREE_AFFINE]))
    cuts: list[AffineCut] = []
    for item_pos, item in enumerate(items, start=1):
        if progress:
            print(f"COLLECT row {item_pos}/{len(items)} serial={item.serial}", flush=True)
        intervals = list(item.box) + [transition_slab]
        for vertex, vertex_coeffs in ctx.vertices.items():
            if vertex not in vertex_names:
                continue
            beta_by_basis: list[dict[tuple[int, ...], F]] = []
            for exprs in basis_exprs:
                row_poly = aff.frequency_poly_general(ctx, vertex_coeffs, exprs)
                power = core.synth.diag.substitute_box(row_poly, intervals)
                beta_by_basis.append(core.synth.bernstein_coefficients(power, DEGREE_AFFINE))
            for index in all_indices:
                coeffs = tuple(beta.get(index, F(0)) for beta in beta_by_basis)
                cuts.append(
                    AffineCut(
                        serial=item.serial,
                        window=item.window,
                        vertex=vertex,
                        index=index,
                        slab=transition_slab,
                        coeffs=coeffs,
                    )
                )
    return cuts


def cut_value(cut: AffineCut, y: tuple[F, ...]) -> F:
    return cut.coeffs[0] + sum(a * yy for a, yy in zip(cut.coeffs[1:], y))


def worst_cuts(cuts: list[AffineCut], y: tuple[F, ...], count: int) -> tuple[F, list[tuple[F, AffineCut]], Counter[tuple[str, tuple[int, ...]]]]:
    ordered: list[tuple[F, AffineCut]] = []
    shapes: Counter[tuple[str, tuple[int, ...]]] = Counter()
    global_min: F | None = None
    for cut in cuts:
        value = cut_value(cut, y)
        if global_min is None or value < global_min:
            global_min = value
        if value <= 0:
            shapes[(cut.vertex, cut.index)] += 1
        if len(ordered) < count:
            ordered.append((value, cut))
            ordered.sort(key=lambda item: item[0])
        elif value < ordered[-1][0]:
            ordered[-1] = (value, cut)
            ordered.sort(key=lambda item: item[0])
    return global_min if global_min is not None else F(0), ordered, shapes


def cut_key(cut: AffineCut) -> tuple[Any, ...]:
    return (cut.serial, cut.vertex, cut.index, cut.slab)


def add_new_cuts(active: list[AffineCut], seen: set[tuple[Any, ...]], candidates: list[tuple[F, AffineCut]], max_add: int) -> int:
    added = 0
    for _value, cut in candidates:
        key = cut_key(cut)
        if key in seen:
            continue
        active.append(cut)
        seen.add(key)
        added += 1
        if added >= max_add:
            break
    return added


def initial_candidates(
    items: list[Any],
    args: argparse.Namespace,
) -> tuple[list[aff.AffineCandidate], tuple[F, F, F, F, F, F] | None, tuple[F, F, F, F, F, F] | None]:
    left_selector = aff.fixed_selector_for_slab(items, args.left_edge_slab, args)
    right_selector = aff.fixed_selector_for_slab(items, args.right_edge_slab, args)
    candidates: list[aff.AffineCandidate] = []
    if left_selector is not None and right_selector is not None:
        candidates.extend(aff.affine_candidates(left_selector, right_selector))
    for name, selector in core.candidate_selectors(args.lower):
        candidates.append(aff.AffineCandidate(f"constant_seed_{name}", selector, selector, "seed fixed selector"))
    return candidates, left_selector, right_selector


def seed_active_cuts(cuts: list[AffineCut], candidates: list[aff.AffineCandidate], per_candidate: int) -> list[AffineCut]:
    active: list[AffineCut] = []
    seen: set[tuple[Any, ...]] = set()
    for candidate in candidates:
        _global_min, worst, _shapes = worst_cuts(cuts, y_from_candidate(candidate), per_candidate)
        add_new_cuts(active, seen, worst, per_candidate)
    return active


def build_inequalities(active_cuts: list[AffineCut], lower: F, max_main: F, max_p5: F, max_t: F) -> list[Inequality]:
    ineqs: list[Inequality] = []
    for index, cut in enumerate(active_cuts, start=1):
        ineqs.append(
            Inequality(
                name=f"cut{index}:serial{cut.serial}:{cut.vertex}:{cut.index}",
                a=tuple(cut.coeffs[1:]) + (F(-1),),
                b=cut.coeffs[0],
                kind="cut",
            )
        )
    endpoint_bounds = [max_main, max_main, max_main, max_main, max_p5] * 2
    for i, upper in enumerate(endpoint_bounds):
        lower_a = [F(0)] * 11
        lower_a[i] = F(1)
        ineqs.append(Inequality(name=f"y{i+1}_lower", a=tuple(lower_a), b=-lower, kind="bound"))
        upper_a = [F(0)] * 11
        upper_a[i] = F(-1)
        ineqs.append(Inequality(name=f"y{i+1}_upper", a=tuple(upper_a), b=upper, kind="bound"))
    t_lower = [F(0)] * 11
    t_lower[10] = F(1)
    ineqs.append(Inequality(name="t_lower", a=tuple(t_lower), b=F(0), kind="bound"))
    t_upper = [F(0)] * 11
    t_upper[10] = F(-1)
    ineqs.append(Inequality(name="t_upper", a=tuple(t_upper), b=max_t, kind="bound"))
    return ineqs


def solve_linear_float(rows: list[Inequality]) -> list[float] | None:
    n = 11
    mat = [[float(value) for value in row.a] + [-float(row.b)] for row in rows]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(mat[r][col]))
        if abs(mat[pivot][col]) < 1e-13:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = 1.0 / mat[col][col]
        for j in range(col, n + 1):
            mat[col][j] *= inv
        for r in range(n):
            if r == col:
                continue
            factor = mat[r][col]
            if factor == 0.0:
                continue
            for j in range(col, n + 1):
                mat[r][j] -= factor * mat[col][j]
    return [mat[i][n] for i in range(n)]


def solve_linear_exact(rows: list[Inequality]) -> tuple[F, ...] | None:
    n = 11
    mat = [[value for value in row.a] + [-row.b] for row in rows]
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if mat[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = F(1, 1) / mat[col][col]
        for j in range(col, n + 1):
            mat[col][j] *= inv
        for r in range(n):
            if r == col:
                continue
            factor = mat[r][col]
            if factor == 0:
                continue
            for j in range(col, n + 1):
                mat[r][j] -= factor * mat[col][j]
    return tuple(mat[i][n] for i in range(n))


def min_slack_float(ineqs: list[Inequality], y: list[float]) -> float:
    return min(sum(float(a) * yy for a, yy in zip(row.a, y)) + float(row.b) for row in ineqs)


def min_slack_exact(ineqs: list[Inequality], y: tuple[F, ...]) -> F:
    return min(sum(a * yy for a, yy in zip(row.a, y)) + row.b for row in ineqs)


def combo_stream(total: int, choose: int, max_combos: int, seed: int):
    deterministic_limit = min(max_combos, 20000)
    yielded: set[tuple[int, ...]] = set()
    for combo in combinations(range(total), choose):
        yielded.add(combo)
        yield combo
        if len(yielded) >= deterministic_limit:
            break
    rng = random.Random(seed)
    while len(yielded) < max_combos:
        combo = tuple(sorted(rng.sample(range(total), choose)))
        if combo in yielded:
            continue
        yielded.add(combo)
        yield combo


def solve_active_lp(ineqs: list[Inequality], max_combos: int, seed: int, top_keep: int) -> tuple[tuple[F, ...] | None, int, int, F | None]:
    n = 11
    best: list[tuple[float, tuple[int, ...], list[float]]] = []
    attempted = feasible = 0
    for combo in combo_stream(len(ineqs), n, max_combos, seed):
        if not any(ineqs[i].kind == "cut" for i in combo):
            continue
        attempted += 1
        rows = [ineqs[i] for i in combo]
        y_float = solve_linear_float(rows)
        if y_float is None:
            continue
        slack = min_slack_float(ineqs, y_float)
        if slack < -1e-8:
            continue
        feasible += 1
        best.append((y_float[10], combo, y_float))
        best.sort(key=lambda item: item[0], reverse=True)
        if len(best) > top_keep:
            best.pop()
    for _score, combo, _y_float in best:
        rows = [ineqs[i] for i in combo]
        y_exact = solve_linear_exact(rows)
        if y_exact is None:
            continue
        if min_slack_exact(ineqs, y_exact) >= 0:
            return y_exact, attempted, feasible, y_exact[10]
    return None, attempted, feasible, None


def cut_text(value: F, cut: AffineCut) -> str:
    return (
        f"value={fmt(value)} serial={cut.serial} slab={core.slab_text(cut.slab)} "
        f"vertex={cut.vertex} index={cut.index}"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    cuts: list[AffineCut],
    active_cuts: list[AffineCut],
    cycles: list[CycleRow],
    left_edge: tuple[F, F, F, F, F, F] | None,
    right_edge: tuple[F, F, F, F, F, F] | None,
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Transition-Band Affine Active LP\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic searches for a selector whose coefficients are affine "
            "functions of frequency on the transition band. The active LP is a "
            "strategy probe only; it is not proof evidence unless separately audited.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows: {resolve(args.rows)}\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"transition_slab: {core.slab_text(args.transition_slab)}\n")
        handle.write(f"left_edge_slab: {core.slab_text(args.left_edge_slab)}\n")
        handle.write(f"right_edge_slab: {core.slab_text(args.right_edge_slab)}\n")
        handle.write(f"degree: {DEGREE_AFFINE}\n")
        handle.write(f"max_cycles: {args.max_cycles}\n")
        handle.write(f"max_combos: {args.max_combos}\n")
        handle.write("```\n\n")
        handle.write("## Edge Selectors\n\n```text\n")
        handle.write(f"left_edge_selector: {selector_text(left_edge)}\n")
        handle.write(f"right_edge_selector: {selector_text(right_edge)}\n")
        handle.write("```\n\n")
        handle.write("## Cut Universe\n\n```text\n")
        handle.write(f"full_affine_cuts: {len(cuts)}\n")
        handle.write(f"terminal_active_cuts: {len(active_cuts)}\n")
        handle.write("```\n\n")
        handle.write("## Cycle Log\n\n```text\n")
        for row in cycles:
            handle.write(
                f"cycle={row.cycle} active_cuts={row.active_cuts} status={row.status} "
                f"t={fmt(row.t_value)} global_min={fmt(row.global_min)} "
                f"attempted={row.attempted} feasible_float={row.feasible_float} added={row.added}\n"
            )
            handle.write(f"  left={selector_text(row.selector_left)}\n")
            handle.write(f"  right={selector_text(row.selector_right)}\n")
            for value, cut in row.worst[: args.report_worst]:
                handle.write(f"  worst {cut_text(value, cut)}\n")
        handle.write("```\n\n")
        if cycles:
            last = cycles[-1]
            handle.write("## Terminal Selector\n\n```text\n")
            handle.write(f"status: {last.status}\n")
            handle.write(f"left: {selector_text(last.selector_left)}\n")
            handle.write(f"right: {selector_text(last.selector_right)}\n")
            handle.write(f"global_min_all_coeffs: {fmt(last.global_min)}\n")
            handle.write("```\n\n")
        active_shapes = Counter((cut.vertex, cut.index) for cut in active_cuts)
        handle.write("## Active Cut Shapes\n\n```text\n")
        for (vertex, index), count in active_shapes.most_common(30):
            handle.write(f"{vertex} {index}: {count}\n")
        handle.write("```\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=core.synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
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
    parser.add_argument("--max-cycles", type=int, default=8)
    parser.add_argument("--max-combos", type=int, default=120000)
    parser.add_argument("--random-seed", type=int, default=20260615)
    parser.add_argument("--top-keep", type=int, default=20)
    parser.add_argument("--report-worst", type=int, default=4)
    parser.add_argument("--no-progress", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    items = core.synth.load_probe_rows(rows_path, args.limit)
    if not items:
        raise SystemExit("no residual rows loaded")
    candidates, left_edge, right_edge = initial_candidates(items, args)
    cuts = collect_affine_cuts(items, args.transition_slab, set(args.vertex), progress=not args.no_progress)
    active_cuts = seed_active_cuts(cuts, candidates, args.active_seed_cuts_per_candidate)
    seen = {cut_key(cut) for cut in active_cuts}
    cycles: list[CycleRow] = []

    for cycle in range(1, args.max_cycles + 1):
        ineqs = build_inequalities(active_cuts, args.lower, args.max_main_coeff, args.max_p5, args.max_t)
        y_lp, attempted, feasible_float, t_value = solve_active_lp(
            ineqs,
            max_combos=args.max_combos,
            seed=args.random_seed + cycle,
            top_keep=args.top_keep,
        )
        if y_lp is None:
            cycles.append(
                CycleRow(cycle, len(active_cuts), "active_lp_failed", None, None, None, None, 0, attempted, feasible_float, [])
            )
            break
        y = tuple(y_lp[:10])
        left, right = selectors_from_y(y)
        global_min, worst, _shapes = worst_cuts(cuts, y, max(args.add_cuts_per_cycle, args.report_worst))
        if global_min > 0:
            cycles.append(
                CycleRow(cycle, len(active_cuts), "global_coeff_positive", left, right, t_value, global_min, 0, attempted, feasible_float, worst)
            )
            break
        added = add_new_cuts(active_cuts, seen, worst, args.add_cuts_per_cycle)
        status = "global_coeff_residual" if added else "repeated_worst_cut_stop"
        cycles.append(
            CycleRow(cycle, len(active_cuts), status, left, right, t_value, global_min, added, attempted, feasible_float, worst)
        )
        if not added:
            break

    out = resolve(args.output)
    write_report(out, args, cuts, active_cuts, cycles, left_edge, right_edge)
    print(f"WROTE {out}")


if __name__ == "__main__":
    main()
