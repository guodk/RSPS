#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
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
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_transition_active_face_barrier_l8.md"
DEFAULT_SIDECAR = ROOT / "research_outputs" / "core_band_transition_active_face_barrier_l8.sidecar.jsonl"
DEGREE_AFFINE = (1, 1, 1, 1, 1, 1, 6)


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


alp = import_module("alpha_sd14_transition_affine_active_lp_for_face_barrier", ACTIVE_LP_SCRIPT)
aff = alp.aff
core = alp.core


@dataclass(frozen=True)
class FaceRecord:
    source: str
    cycle_added: int | None
    cut: Any


@dataclass(frozen=True)
class LPRow:
    name: str
    a: tuple[F, ...]
    b: F
    kind: str


@dataclass(frozen=True)
class LPSolution:
    status: str
    variables: tuple[F, ...] | None
    margin: F | None
    attempted: int
    feasible_float: int
    checked_exact: int
    min_slack: F | None


@dataclass(frozen=True)
class CycleSummary:
    cycle: int
    active_cuts: int
    status: str
    t_value: F | None
    global_min: F | None
    attempted: int
    feasible_float: int
    added: int
    y: tuple[F, ...] | None


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_slab(text: str) -> tuple[F, F]:
    return alp.parse_slab(text)


def fmt(value: F | None) -> str:
    return core.format_fraction(value)


def fraction_json(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def tuple_json(values: Iterable[F]) -> list[str]:
    return [fraction_json(value) for value in values]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def cut_key(cut: Any) -> tuple[Any, ...]:
    return alp.cut_key(cut)


def fixed_projection(coeffs: tuple[F, ...]) -> tuple[F, F, F, F, F, F]:
    return (
        coeffs[0],
        coeffs[1] + coeffs[6],
        coeffs[2] + coeffs[7],
        coeffs[3] + coeffs[8],
        coeffs[4] + coeffs[9],
        coeffs[5] + coeffs[10],
    )


def cut_value_affine(cut: Any, y: tuple[F, ...]) -> F:
    return cut.coeffs[0] + sum(c * yy for c, yy in zip(cut.coeffs[1:], y))


def cut_value_fixed(cut: Any, p: tuple[F, F, F, F, F]) -> F:
    coeffs = fixed_projection(cut.coeffs)
    return coeffs[0] + sum(c * pp for c, pp in zip(coeffs[1:], p))


def add_active_cut(
    active: list[Any],
    seen: set[tuple[Any, ...]],
    cycle_added: dict[tuple[Any, ...], int],
    cut: Any,
    cycle: int,
) -> bool:
    key = cut_key(cut)
    if key in seen:
        return False
    active.append(cut)
    seen.add(key)
    cycle_added[key] = cycle
    return True


def reproduce_active_set(args: argparse.Namespace) -> tuple[list[Any], list[Any], list[Any], dict[tuple[Any, ...], int], list[CycleSummary], Any | None, Any | None]:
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
    seen = {cut_key(cut) for cut in active_cuts}
    cycle_added = {cut_key(cut): 0 for cut in active_cuts}
    cycles: list[CycleSummary] = []

    for cycle in range(1, args.max_cycles + 1):
        ineqs = alp.build_inequalities(active_cuts, args.lower, args.max_main_coeff, args.max_p5, args.max_t)
        y_lp, attempted, feasible_float, t_value = alp.solve_active_lp(
            ineqs,
            max_combos=args.active_lp_max_combos,
            seed=args.random_seed + cycle,
            top_keep=args.top_keep,
        )
        if y_lp is None:
            cycles.append(
                CycleSummary(
                    cycle=cycle,
                    active_cuts=len(active_cuts),
                    status="active_lp_failed",
                    t_value=None,
                    global_min=None,
                    attempted=attempted,
                    feasible_float=feasible_float,
                    added=0,
                    y=None,
                )
            )
            break
        y = tuple(y_lp[:10])
        global_min, worst, _shapes = alp.worst_cuts(cuts, y, max(args.add_cuts_per_cycle, args.report_worst))
        added = 0
        if global_min <= 0:
            for _value, cut in worst:
                if add_active_cut(active_cuts, seen, cycle_added, cut, cycle):
                    added += 1
                    if added >= args.add_cuts_per_cycle:
                        break
        status = "global_coeff_positive" if global_min > 0 else ("global_coeff_residual" if added else "repeated_worst_cut_stop")
        cycles.append(
            CycleSummary(
                cycle=cycle,
                active_cuts=len(active_cuts),
                status=status,
                t_value=t_value,
                global_min=global_min,
                attempted=attempted,
                feasible_float=feasible_float,
                added=added,
                y=y,
            )
        )
        if global_min > 0 or not added:
            break
    return items, cuts, active_cuts, cycle_added, cycles, left_edge, right_edge


def collect_specific_affine_cuts(
    items: list[Any],
    transition_slab: tuple[F, F],
    cut_slab: tuple[F, F],
    vertex: str,
    index: tuple[int, ...],
) -> list[Any]:
    ctx = core.synth.RSPRContext()
    basis_exprs = alp.affine_basis_exprs(ctx, transition_slab)
    vertex_coeffs = ctx.vertices[vertex]
    out = []
    for item in items:
        coeffs = []
        for exprs in basis_exprs:
            row_poly = aff.frequency_poly_general(ctx, vertex_coeffs, exprs)
            power = core.synth.diag.substitute_box(row_poly, list(item.box) + [cut_slab])
            beta = core.synth.bernstein_coefficients(power, DEGREE_AFFINE)
            coeffs.append(beta.get(index, F(0)))
        out.append(
            alp.AffineCut(
                serial=item.serial,
                window=item.window,
                vertex=vertex,
                index=index,
                slab=cut_slab,
                coeffs=tuple(coeffs),
            )
        )
    return out


def solve_linear_float(rows: list[LPRow], dim: int) -> list[float] | None:
    mat = [[float(value) for value in row.a] + [-float(row.b)] for row in rows]
    for col in range(dim):
        pivot = max(range(col, dim), key=lambda row: abs(mat[row][col]))
        if abs(mat[pivot][col]) < 1e-13:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = 1.0 / mat[col][col]
        for idx in range(col, dim + 1):
            mat[col][idx] *= inv
        for row in range(dim):
            if row == col:
                continue
            factor = mat[row][col]
            if factor == 0.0:
                continue
            for idx in range(col, dim + 1):
                mat[row][idx] -= factor * mat[col][idx]
    return [mat[row][dim] for row in range(dim)]


def solve_linear_exact(rows: list[LPRow], dim: int) -> tuple[F, ...] | None:
    mat = [[value for value in row.a] + [-row.b] for row in rows]
    for col in range(dim):
        pivot = None
        for row in range(col, dim):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = F(1, 1) / mat[col][col]
        for idx in range(col, dim + 1):
            mat[col][idx] *= inv
        for row in range(dim):
            if row == col:
                continue
            factor = mat[row][col]
            if factor == 0:
                continue
            for idx in range(col, dim + 1):
                mat[row][idx] -= factor * mat[col][idx]
    return tuple(mat[row][dim] for row in range(dim))


def min_slack_float(rows: list[LPRow], y: list[float]) -> float:
    return min(sum(float(a) * yy for a, yy in zip(row.a, y)) + float(row.b) for row in rows)


def min_slack_exact(rows: list[LPRow], y: tuple[F, ...]) -> F:
    return min(sum(a * yy for a, yy in zip(row.a, y)) + row.b for row in rows)


def combo_stream(total: int, choose: int, max_combos: int, seed: int):
    deterministic_limit = min(max_combos, 30000)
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


def solve_lp_vertex_sample(rows: list[LPRow], dim: int, max_combos: int, seed: int, top_keep: int) -> LPSolution:
    best: list[tuple[float, tuple[int, ...]]] = []
    attempted = feasible_float = checked_exact = 0
    for combo in combo_stream(len(rows), dim, max_combos, seed):
        if not any(rows[idx].kind == "cut" for idx in combo):
            continue
        attempted += 1
        selected = [rows[idx] for idx in combo]
        y_float = solve_linear_float(selected, dim)
        if y_float is None:
            continue
        slack = min_slack_float(rows, y_float)
        if slack < -1e-8:
            continue
        feasible_float += 1
        best.append((y_float[-1], combo))
        best.sort(key=lambda item: item[0], reverse=True)
        if len(best) > top_keep:
            best.pop()

    for _score, combo in best:
        checked_exact += 1
        selected = [rows[idx] for idx in combo]
        y_exact = solve_linear_exact(selected, dim)
        if y_exact is None:
            continue
        slack = min_slack_exact(rows, y_exact)
        if slack >= 0:
            margin = y_exact[-1]
            status = "positive_margin_vertex" if margin > 0 else "nonnegative_margin_vertex"
            return LPSolution(status, y_exact, margin, attempted, feasible_float, checked_exact, slack)
    return LPSolution("no_feasible_vertex_found", None, None, attempted, feasible_float, checked_exact, None)


def build_fixed_lp_rows(
    records: list[FaceRecord],
    lower: F,
    max_main: F,
    max_p5: F,
    max_t: F,
) -> list[LPRow]:
    rows: list[LPRow] = []
    for idx, record in enumerate(records, start=1):
        coeffs = fixed_projection(record.cut.coeffs)
        rows.append(
            LPRow(
                name=f"cut{idx}:{record.source}:serial{record.cut.serial}:{record.cut.vertex}:{record.cut.index}",
                a=tuple(coeffs[1:]) + (F(-1),),
                b=coeffs[0],
                kind="cut",
            )
        )
    uppers = [max_main, max_main, max_main, max_main, max_p5]
    for idx, upper in enumerate(uppers):
        a_lower = [F(0)] * 6
        a_lower[idx] = F(1)
        rows.append(LPRow(f"p{idx+1}_lower", tuple(a_lower), -lower, "bound"))
        a_upper = [F(0)] * 6
        a_upper[idx] = F(-1)
        rows.append(LPRow(f"p{idx+1}_upper", tuple(a_upper), upper, "bound"))
    t_lower = [F(0)] * 6
    t_lower[5] = F(1)
    rows.append(LPRow("t_lower", tuple(t_lower), F(0), "bound"))
    t_upper = [F(0)] * 6
    t_upper[5] = F(-1)
    rows.append(LPRow("t_upper", tuple(t_upper), max_t, "bound"))
    return rows


def build_affine_lp_rows(
    records: list[FaceRecord],
    lower: F,
    max_main: F,
    max_p5: F,
    max_t: F,
) -> list[LPRow]:
    rows: list[LPRow] = []
    for idx, record in enumerate(records, start=1):
        rows.append(
            LPRow(
                name=f"cut{idx}:{record.source}:serial{record.cut.serial}:{record.cut.vertex}:{record.cut.index}",
                a=tuple(record.cut.coeffs[1:]) + (F(-1),),
                b=record.cut.coeffs[0],
                kind="cut",
            )
        )
    uppers = [max_main, max_main, max_main, max_main, max_p5] * 2
    for idx, upper in enumerate(uppers):
        a_lower = [F(0)] * 11
        a_lower[idx] = F(1)
        rows.append(LPRow(f"y{idx+1}_lower", tuple(a_lower), -lower, "bound"))
        a_upper = [F(0)] * 11
        a_upper[idx] = F(-1)
        rows.append(LPRow(f"y{idx+1}_upper", tuple(a_upper), upper, "bound"))
    t_lower = [F(0)] * 11
    t_lower[10] = F(1)
    rows.append(LPRow("t_lower", tuple(t_lower), F(0), "bound"))
    t_upper = [F(0)] * 11
    t_upper[10] = F(-1)
    rows.append(LPRow("t_upper", tuple(t_upper), max_t, "bound"))
    return rows


def solution_json(solution: LPSolution, variable_names: list[str]) -> dict[str, Any]:
    out: dict[str, Any] = {
        "status": solution.status,
        "attempted": solution.attempted,
        "feasible_float": solution.feasible_float,
        "checked_exact": solution.checked_exact,
        "margin": None if solution.margin is None else fraction_json(solution.margin),
        "min_slack": None if solution.min_slack is None else fraction_json(solution.min_slack),
    }
    if solution.variables is not None:
        out["variables"] = {name: fraction_json(value) for name, value in zip(variable_names, solution.variables)}
    return out


def cut_record_json(record: FaceRecord, cycles: list[CycleSummary]) -> dict[str, Any]:
    cut = record.cut
    out = {
        "kind": "face_cut",
        "source": record.source,
        "cycle_added": record.cycle_added,
        "serial": cut.serial,
        "window": cut.window,
        "slab": tuple_json(cut.slab),
        "vertex": cut.vertex,
        "index": list(cut.index),
        "coeffs_affine": tuple_json(cut.coeffs),
        "coeffs_fixed_projection": tuple_json(fixed_projection(cut.coeffs)),
    }
    for cycle in cycles:
        if cycle.y is not None:
            out[f"value_at_cycle{cycle.cycle}"] = fraction_json(cut_value_affine(cut, cycle.y))
    return out


def write_sidecar(
    path: Path,
    metadata: dict[str, Any],
    records: list[FaceRecord],
    fixed_solution: LPSolution,
    affine_solution: LPSolution,
    cycles: list[CycleSummary],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        handle.write(json.dumps({"kind": "metadata", **metadata}, sort_keys=True) + "\n")
        for record in records:
            handle.write(json.dumps(cut_record_json(record, cycles), sort_keys=True) + "\n")
        handle.write(
            json.dumps(
                {
                    "kind": "minimax",
                    "template": "fixed_projection",
                    **solution_json(fixed_solution, ["p1", "p2", "p3", "p4", "p5", "t"]),
                },
                sort_keys=True,
            )
            + "\n"
        )
        handle.write(
            json.dumps(
                {
                    "kind": "minimax",
                    "template": "affine_endpoint",
                    **solution_json(
                        affine_solution,
                        ["p1L", "p2L", "p3L", "p4L", "p5L", "p1R", "p2R", "p3R", "p4R", "p5R", "t"],
                    ),
                },
                sort_keys=True,
            )
            + "\n"
        )


def write_report(
    path: Path,
    args: argparse.Namespace,
    sidecar: Path,
    items: list[Any],
    active_cuts: list[Any],
    replay_cuts: list[Any],
    records: list[FaceRecord],
    cycles: list[CycleSummary],
    fixed_solution: LPSolution,
    affine_solution: LPSolution,
    left_edge: Any | None,
    right_edge: Any | None,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    active_shapes = Counter((cut.vertex, cut.index) for cut in active_cuts)
    replay_shapes = Counter((cut.vertex, cut.index) for cut in replay_cuts)
    serial_counts = Counter(record.cut.serial for record in records)
    with path.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Transition Active-Face Barrier Diagnostic\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic exports exact affine active-face coefficient vectors "
            "for the isolated transition band and runs a finite frozen-face "
            "minimax check. It is a local strategy artifact only: a positive "
            "point is just a candidate `p_*` for later Markov-Lukacs/Sturm "
            "certification, and a failed or nonpositive result is only a local "
            "barrier for the declared frozen matrix.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows: {resolve(args.rows)}\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"serial_filter: {args.serial}\n")
        handle.write(f"transition_slab: {core.slab_text(args.transition_slab)}\n")
        handle.write(f"replay_slab: {core.slab_text(args.replay_slab)}\n")
        handle.write(f"replay_vertex: {args.replay_vertex}\n")
        handle.write(f"replay_index: {args.replay_index}\n")
        handle.write(f"degree: {DEGREE_AFFINE}\n")
        handle.write(f"sidecar: {sidecar}\n")
        handle.write("```\n\n")

        handle.write("## Reproduced Active Set\n\n```text\n")
        handle.write(f"rows_loaded: {len(items)}\n")
        handle.write(f"terminal_active_cuts: {len(active_cuts)}\n")
        handle.write(f"replay_left_edge_cuts: {len(replay_cuts)}\n")
        handle.write(f"total_frozen_face_records: {len(records)}\n")
        handle.write(f"left_edge_selector: {alp.selector_text(left_edge)}\n")
        handle.write(f"right_edge_selector: {alp.selector_text(right_edge)}\n")
        for row in cycles:
            handle.write(
                f"cycle={row.cycle} status={row.status} active_cuts={row.active_cuts} "
                f"t={fmt(row.t_value)} global_min={fmt(row.global_min)} "
                f"attempted={row.attempted} feasible_float={row.feasible_float} added={row.added}\n"
            )
        handle.write("```\n\n")

        handle.write("## Face Counts\n\n```text\n")
        handle.write("terminal_active_shapes:\n")
        for (vertex, index), count in active_shapes.most_common():
            handle.write(f"  {vertex} {index}: {count}\n")
        handle.write("replay_shapes:\n")
        for (vertex, index), count in replay_shapes.most_common():
            handle.write(f"  {vertex} {index}: {count}\n")
        handle.write("serial_counts:\n")
        for serial, count in sorted(serial_counts.items()):
            handle.write(f"  serial {serial}: {count}\n")
        handle.write("```\n\n")

        handle.write("## Frozen Minimax Results\n\n")
        handle.write("Fixed projection imposes `p_iL=p_iR=p_i` on the exported affine cuts.\n\n")
        handle.write("```text\n")
        handle.write(f"fixed_projection_status: {fixed_solution.status}\n")
        handle.write(f"fixed_projection_margin_t: {fmt(fixed_solution.margin)}\n")
        handle.write(f"fixed_projection_attempted: {fixed_solution.attempted}\n")
        handle.write(f"fixed_projection_feasible_float: {fixed_solution.feasible_float}\n")
        handle.write(f"fixed_projection_checked_exact: {fixed_solution.checked_exact}\n")
        if fixed_solution.variables is not None:
            p_star = fixed_solution.variables[:5]
            handle.write(f"candidate_p_star: (1,{','.join(fmt(value) for value in p_star)})\n")
        handle.write(f"affine_endpoint_status: {affine_solution.status}\n")
        handle.write(f"affine_endpoint_margin_t: {fmt(affine_solution.margin)}\n")
        handle.write(f"affine_endpoint_attempted: {affine_solution.attempted}\n")
        handle.write(f"affine_endpoint_feasible_float: {affine_solution.feasible_float}\n")
        handle.write(f"affine_endpoint_checked_exact: {affine_solution.checked_exact}\n")
        handle.write("```\n\n")

        handle.write("## Interpretation\n\n")
        if fixed_solution.variables is not None and fixed_solution.margin is not None and fixed_solution.margin > 0:
            handle.write(
                "The frozen fixed-projection matrix admits an exact positive-margin "
                "candidate. This is not a certificate for the transition band; it "
                "is a candidate `p_*` that must be replayed against the full "
                "continuous row/vertex constraints and then certified by a "
                "Markov-Lukacs or Sturm-Habicht sidecar.\n"
            )
        elif fixed_solution.status == "no_feasible_vertex_found":
            handle.write(
                "No feasible exact fixed-projection vertex was found under the "
                "configured finite vertex-sampling budget. This is not an "
                "infeasibility certificate. The sidecar preserves the exact matrix "
                "needed for a stronger solver or exact dual attempt.\n"
            )
        else:
            handle.write(
                "The fixed-projection minimax result is nonpositive or inconclusive "
                "for the frozen matrix. This is only a local barrier signal for the "
                "declared active-face template.\n"
            )

        handle.write("\n## Active Face Ledger\n\n```text\n")
        for idx, record in enumerate(records, start=1):
            cut = record.cut
            handle.write(
                f"{idx}: source={record.source} cycle_added={record.cycle_added} "
                f"serial={cut.serial} slab={core.slab_text(cut.slab)} vertex={cut.vertex} index={cut.index} "
                f"fixed_signs={''.join('+' if x > 0 else '-' if x < 0 else '0' for x in fixed_projection(cut.coeffs))}\n"
            )
        handle.write("```\n")


def parse_index(text: str) -> tuple[int, ...]:
    return tuple(int(part.strip()) for part in text.strip("()[]").split(",") if part.strip())


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=core.synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--sidecar", type=Path, default=DEFAULT_SIDECAR)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--serial", type=int, action="append", default=[])
    parser.add_argument("--transition-slab", type=parse_slab, default=parse_slab("[4041/8192,4043/8192]"))
    parser.add_argument("--left-edge-slab", type=parse_slab, default=parse_slab("[505/1024,4041/8192]"))
    parser.add_argument("--right-edge-slab", type=parse_slab, default=parse_slab("[4043/8192,1011/2048]"))
    parser.add_argument("--replay-slab", type=parse_slab, default=parse_slab("[4041/8192,2068993/4194304]"))
    parser.add_argument("--replay-vertex", default="k1")
    parser.add_argument("--replay-index", type=parse_index, default=parse_index("(1,1,0,1,1,0,6)"))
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
    parser.add_argument("--max-cycles", type=int, default=3)
    parser.add_argument("--active-lp-max-combos", type=int, default=200000)
    parser.add_argument("--fixed-minimax-max-combos", type=int, default=300000)
    parser.add_argument("--affine-minimax-max-combos", type=int, default=200000)
    parser.add_argument("--top-keep", type=int, default=30)
    parser.add_argument("--random-seed", type=int, default=20260615)
    parser.add_argument("--report-worst", type=int, default=4)
    parser.add_argument("--no-progress", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    items, _full_cuts, active_cuts, cycle_added, cycles, left_edge, right_edge = reproduce_active_set(args)
    replay_cuts = collect_specific_affine_cuts(items, args.transition_slab, args.replay_slab, args.replay_vertex, args.replay_index)

    records: list[FaceRecord] = []
    for cut in active_cuts:
        records.append(FaceRecord("affine_active_lp_terminal", cycle_added.get(cut_key(cut)), cut))
    for cut in replay_cuts:
        records.append(FaceRecord("affine_active_replay_left_edge", None, cut))

    fixed_rows = build_fixed_lp_rows(records, args.lower, args.max_main_coeff, args.max_p5, args.max_t)
    affine_rows = build_affine_lp_rows(records, args.lower, args.max_main_coeff, args.max_p5, args.max_t)
    fixed_solution = solve_lp_vertex_sample(
        fixed_rows,
        dim=6,
        max_combos=args.fixed_minimax_max_combos,
        seed=args.random_seed + 101,
        top_keep=args.top_keep,
    )
    affine_solution = solve_lp_vertex_sample(
        affine_rows,
        dim=11,
        max_combos=args.affine_minimax_max_combos,
        seed=args.random_seed + 202,
        top_keep=args.top_keep,
    )

    metadata = {
        "rows_source": str(rows_path),
        "rows_sha256": sha256_file(rows_path),
        "serials": [item.serial for item in items],
        "transition_slab": tuple_json(args.transition_slab),
        "replay_slab": tuple_json(args.replay_slab),
        "degree": list(DEGREE_AFFINE),
        "variable_order_affine": ["c0", "p1L", "p2L", "p3L", "p4L", "p5L", "p1R", "p2R", "p3R", "p4R", "p5R"],
        "variable_order_fixed_projection": ["d0", "p1", "p2", "p3", "p4", "p5"],
        "classification": "exploratory-diagnostic-not-proof-evidence",
    }
    sidecar = resolve(args.sidecar)
    output = resolve(args.output)
    write_sidecar(sidecar, metadata, records, fixed_solution, affine_solution, cycles)
    write_report(output, args, sidecar, items, active_cuts, replay_cuts, records, cycles, fixed_solution, affine_solution, left_edge, right_edge)
    print(f"WROTE {output}")
    print(f"WROTE {sidecar}")


if __name__ == "__main__":
    main()
