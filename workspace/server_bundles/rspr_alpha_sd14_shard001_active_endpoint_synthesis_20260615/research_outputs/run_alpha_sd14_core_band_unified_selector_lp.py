#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
LP_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_endpoint_lp_diagnostic.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_unified_selector_lp.md"
DEGREE = (1, 1, 1, 1, 1, 1, 5)


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


synth = import_module("alpha_sd14_active_synth_core_band_lp", SYNTH_SCRIPT)
lp = import_module("alpha_sd14_endpoint_lp_core_band", LP_SCRIPT)


class ActiveLPError(RuntimeError):
    pass


@dataclass(frozen=True)
class CoeffCut:
    serial: int
    window: str
    segment: int
    slab: tuple[F, F]
    vertex: str
    index: tuple[int, ...]
    coeffs: tuple[F, F, F, F, F, F]


@dataclass(frozen=True)
class CycleRow:
    cycle: int
    active_cuts: int
    status: str
    t: F | None
    selector: tuple[F, F, F, F, F, F] | None
    global_min: F | None
    worst: list[tuple[F, CoeffCut]]
    added: int
    attempted: int
    feasible_float: int


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_fraction(text: str) -> F:
    return F(str(text).strip())


def format_fraction(value: F | None) -> str:
    if value is None:
        return "-"
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def selector_text(selector: tuple[F, F, F, F, F, F] | None) -> str:
    if selector is None:
        return "-"
    return "(" + ",".join(format_fraction(value) for value in selector) + ")"


def parse_slab(text: str) -> tuple[F, F]:
    stripped = text.strip()
    if stripped.startswith("[") and stripped.endswith("]"):
        stripped = stripped[1:-1]
    left, right = stripped.split(",", 1)
    return F(left), F(right)


def slab_text(slab: tuple[F, F]) -> str:
    return f"[{format_fraction(slab[0])},{format_fraction(slab[1])}]"


def focused_segments(slab: tuple[F, F], parts: int) -> list[tuple[F, F]]:
    if parts <= 0:
        raise ValueError("parts must be positive")
    left, right = slab
    width = (right - left) / parts
    return [(left + i * width, left + (i + 1) * width) for i in range(parts)]


def dot(coeffs: tuple[F, F, F, F, F, F], selector: tuple[F, F, F, F, F, F]) -> F:
    return sum(c * p for c, p in zip(coeffs, selector))


def cut_key(cut: CoeffCut) -> tuple[Any, ...]:
    return (cut.serial, cut.segment, cut.vertex, cut.index)


def candidate_selectors(lower: F) -> list[tuple[str, tuple[F, F, F, F, F, F]]]:
    out = list(synth.base_selectors())
    out.append(("local_mid_p4_17808", (F(1), lower, F(20000), F(20000), F(17808), lower)))
    out.append(("local_high_p1_7000", (F(1), F(7000), lower, lower, lower, lower)))
    out.append(("lower_corner", (F(1), lower, lower, lower, lower, lower)))
    return out


def collect_cuts(
    items: list[Any],
    segments: list[tuple[F, F]],
    vertex_names: set[str],
    progress: bool,
) -> list[CoeffCut]:
    ctx = synth.RSPRContext()
    cuts: list[CoeffCut] = []
    all_indices = list(product(*[range(d + 1) for d in DEGREE]))
    basis_selectors: list[tuple[F, F, F, F, F, F]] = []
    for basis_index in range(6):
        basis = [F(0)] * 6
        basis[basis_index] = F(1)
        basis_selectors.append(tuple(basis))  # type: ignore[arg-type]

    for item_pos, item in enumerate(items, start=1):
        if progress:
            print(f"COLLECT row {item_pos}/{len(items)} serial={item.serial}", flush=True)
        box = list(item.box)
        for segment_index, slab in enumerate(segments, start=1):
            intervals = box + [slab]
            for vertex, vertex_coeffs in ctx.vertices.items():
                if vertex not in vertex_names:
                    continue
                beta_by_basis: list[dict[tuple[int, ...], F]] = []
                for basis in basis_selectors:
                    row_poly = ctx.frequency_poly(vertex_coeffs, basis)
                    power = synth.diag.substitute_box(row_poly, intervals)
                    beta_by_basis.append(synth.bernstein_coefficients(power, DEGREE))
                for index in all_indices:
                    coeffs = tuple(beta.get(index, F(0)) for beta in beta_by_basis)
                    cuts.append(
                        CoeffCut(
                            serial=item.serial,
                            window=item.window,
                            segment=segment_index,
                            slab=slab,
                            vertex=vertex,
                            index=index,
                            coeffs=coeffs,  # type: ignore[arg-type]
                        )
                    )
    return cuts


def worst_cuts(
    cuts: list[CoeffCut],
    selector: tuple[F, F, F, F, F, F],
    count: int,
) -> tuple[F, list[tuple[F, CoeffCut]], Counter[tuple[str, tuple[int, ...]]]]:
    ordered: list[tuple[F, CoeffCut]] = []
    shape_counter: Counter[tuple[str, tuple[int, ...]]] = Counter()
    global_min: F | None = None
    for cut in cuts:
        value = dot(cut.coeffs, selector)
        if global_min is None or value < global_min:
            global_min = value
        if value <= 0:
            shape_counter[(cut.vertex, cut.index)] += 1
        if len(ordered) < count:
            ordered.append((value, cut))
            ordered.sort(key=lambda row: row[0])
        elif value < ordered[-1][0]:
            ordered[-1] = (value, cut)
            ordered.sort(key=lambda row: row[0])
    if global_min is None:
        global_min = F(0)
    return global_min, ordered, shape_counter


def build_lp_rows(active_cuts: list[CoeffCut]) -> tuple[list[F], list[list[F]], list[F]]:
    objective = [F(0), F(0), F(0), F(0), F(0), F(-1)]
    matrix: list[list[F]] = []
    rhs: list[F] = []
    for cut in active_cuts:
        c0, c1, c2, c3, c4, c5 = cut.coeffs
        matrix.append([-c1, -c2, -c3, -c4, -c5, F(1)])
        rhs.append(c0)
    return objective, matrix, rhs


def solve_active_lp(
    active_cuts: list[CoeffCut],
    lower: F,
    max_main_coeff: F,
    max_p5: F,
    max_t: F,
    max_combos: int,
    top_keep: int,
) -> tuple[tuple[F, F, F, F, F, F], F, int, int]:
    lp_cuts = [
        lp.Cut(
            source="active_core_band",
            serial=cut.serial,
            window=cut.window,
            vertex=cut.vertex,
            index=cut.index,
            slab=cut.slab,
            coeffs=cut.coeffs,
        )
        for cut in active_cuts
    ]
    inequalities = lp.build_inequalities(lp_cuts, lower, max_main_coeff, max_p5, max_t)
    best_float, attempted, feasible_float = lp.enumerate_vertices(
        inequalities,
        max_combos=max_combos,
        endpoint_required=True,
        top_keep=top_keep,
        force_active_bound_names=None,
    )
    best_exact = lp.exactify_best(inequalities, best_float)
    if not best_exact:
        raise ActiveLPError("no feasible active LP vertex found by configured enumeration")
    best = best_exact[0]
    y = best["y_exact"]
    selector = (F(1), y[0], y[1], y[2], y[3], y[4])
    return selector, y[5], attempted, feasible_float


def add_new_cuts(
    active_cuts: list[CoeffCut],
    seen: set[tuple[Any, ...]],
    candidates: list[tuple[F, CoeffCut]],
    max_add: int,
) -> int:
    added = 0
    for _value, cut in candidates:
        key = cut_key(cut)
        if key in seen:
            continue
        active_cuts.append(cut)
        seen.add(key)
        added += 1
        if added >= max_add:
            break
    return added


def seed_active_cuts(
    cuts: list[CoeffCut],
    selectors: list[tuple[str, tuple[F, F, F, F, F, F]]],
    per_selector: int,
) -> tuple[list[CoeffCut], list[tuple[str, F, list[tuple[F, CoeffCut]]]]]:
    active: list[CoeffCut] = []
    seen: set[tuple[Any, ...]] = set()
    seed_log: list[tuple[str, F, list[tuple[F, CoeffCut]]]] = []
    for name, selector in selectors:
        global_min, worst, _shape_counter = worst_cuts(cuts, selector, per_selector)
        seed_log.append((name, global_min, worst))
        add_new_cuts(active, seen, worst, per_selector)
    return active, seed_log


def replay_selector(
    items: list[Any],
    segments: list[tuple[F, F]],
    selector: tuple[F, F, F, F, F, F],
) -> list[dict[str, Any]]:
    ctx = synth.RSPRContext()
    results: list[dict[str, Any]] = []
    for item in items:
        result = ctx.frequency_positive(list(item.box), selector, max_depth=0, initial_slabs=segments)
        results.append(
            {
                "serial": item.serial,
                "window": item.window,
                "ok": bool(result.ok),
                "value": result.value,
                "index": result.index,
                "vertex": result.vertex,
                "row": result.row,
                "slab": result.slab,
                "depth": result.depth,
                "stats": result.stats,
            }
        )
    return results


def result_text(row: dict[str, Any]) -> str:
    slab = "-" if row["slab"] is None else slab_text(row["slab"])
    return (
        f"serial={row['serial']} ok={row['ok']} value={format_fraction(row['value'])} "
        f"vertex={row['vertex']} index={row['index']} slab={slab} "
        f"depth={row['depth']} stats={row['stats']}"
    )


def cut_text(value: F, cut: CoeffCut) -> str:
    return (
        f"value={format_fraction(value)} serial={cut.serial} segment={cut.segment} "
        f"slab={slab_text(cut.slab)} vertex={cut.vertex} index={cut.index}"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    items: list[Any],
    segments: list[tuple[F, F]],
    cuts: list[CoeffCut],
    seed_log: list[tuple[str, F, list[tuple[F, CoeffCut]]]],
    cycles: list[CycleRow],
    active_cuts: list[CoeffCut],
    final_shape_counter: Counter[tuple[str, tuple[int, ...]]],
    replay_rows: list[dict[str, Any]],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    active_shapes = Counter((cut.vertex, cut.index) for cut in active_cuts)
    segment_counter = Counter(cut.segment for cut in active_cuts)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Core-Band Unified Selector LP\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic asks whether one fixed normalized selector "
            "`p=(1,p1,p2,p3,p4,p5)` can make all max-depth-zero Bernstein "
            "coefficients positive on a dyadic partition of the current core "
            "frequency band. It is a local strategy diagnostic, not proof evidence.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows: {resolve(args.rows)}\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"serial_filter: {args.serial}\n")
        handle.write(f"core_slab: {slab_text(args.core_slab)}\n")
        handle.write(f"parts: {args.parts}\n")
        handle.write(f"vertices: {','.join(args.vertex)}\n")
        handle.write(f"lower: {args.lower}\n")
        handle.write(f"max_main_coeff: {args.max_main_coeff}\n")
        handle.write(f"max_p5: {args.max_p5}\n")
        handle.write(f"max_t: {args.max_t}\n")
        handle.write(f"seed_cuts_per_selector: {args.seed_cuts_per_selector}\n")
        handle.write(f"add_cuts_per_cycle: {args.add_cuts_per_cycle}\n")
        handle.write(f"max_cycles: {args.max_cycles}\n")
        handle.write(f"max_combos: {args.max_combos}\n")
        handle.write(f"top_keep: {args.top_keep}\n")
        handle.write("```\n\n")

        handle.write("## Cut Universe\n\n```text\n")
        handle.write(f"rows_loaded: {len(items)}\n")
        handle.write(f"segments: {len(segments)}\n")
        handle.write(f"total_coeff_cuts: {len(cuts)}\n")
        handle.write("segments:\n")
        for idx, slab in enumerate(segments, start=1):
            handle.write(f"  {idx}: {slab_text(slab)}\n")
        handle.write("```\n\n")

        handle.write("## Seed Selectors\n\n```text\n")
        for name, global_min, worst in seed_log:
            handle.write(f"{name}: global_min={format_fraction(global_min)}")
            if worst:
                handle.write(f" worst={cut_text(worst[0][0], worst[0][1])}")
            handle.write("\n")
        handle.write("```\n\n")

        handle.write("## Cycle Log\n\n```text\n")
        for row in cycles:
            handle.write(
                f"cycle={row.cycle} active_cuts={row.active_cuts} status={row.status} "
                f"t={format_fraction(row.t)} global_min={format_fraction(row.global_min)} "
                f"attempted={row.attempted} feasible_float={row.feasible_float} "
                f"added={row.added} selector={selector_text(row.selector)}\n"
            )
            for value, cut in row.worst[: min(len(row.worst), args.report_worst)]:
                handle.write(f"  worst {cut_text(value, cut)}\n")
        handle.write("```\n\n")

        last_selector_row = next((row for row in reversed(cycles) if row.selector is not None), None)
        if last_selector_row is not None:
            handle.write("## Last Replayed Selector\n\n```text\n")
            handle.write(f"selector_cycle_status: {last_selector_row.status}\n")
            handle.write(f"terminal_cycle_status: {cycles[-1].status if cycles else '-'}\n")
            handle.write(f"selector: {selector_text(last_selector_row.selector)}\n")
            handle.write(f"t_active_lp: {format_fraction(last_selector_row.t)}\n")
            handle.write(f"global_min_all_coeffs: {format_fraction(last_selector_row.global_min)}\n")
            handle.write("```\n\n")

        handle.write("## Active Cut Shapes\n\n```text\n")
        for (vertex, index), count in active_shapes.most_common(30):
            handle.write(f"{vertex} {index}: {count}\n")
        handle.write("segment_active_counts:\n")
        for segment, count in sorted(segment_counter.items()):
            handle.write(f"  segment {segment}: {count}\n")
        handle.write("```\n\n")

        if final_shape_counter:
            handle.write("## Nonpositive Shape Counts At Final Selector\n\n```text\n")
            for (vertex, index), count in final_shape_counter.most_common(30):
                handle.write(f"{vertex} {index}: {count}\n")
            handle.write("```\n\n")

        if replay_rows:
            ok_count = sum(1 for row in replay_rows if row["ok"])
            handle.write("## Exact Replay On Partition\n\n```text\n")
            handle.write(f"selector_positive_rows: {ok_count}\n")
            handle.write(f"frequency_residual_rows: {len(replay_rows) - ok_count}\n")
            for row in replay_rows:
                handle.write(result_text(row) + "\n")
            handle.write("```\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--serial", type=int, action="append", default=[])
    parser.add_argument("--core-slab", type=parse_slab, default=parse_slab("[505/1024,127/256]"))
    parser.add_argument("--parts", type=int, default=8)
    parser.add_argument("--vertex", action="append", default=["k1", "k2", "k3", "k4"])
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--seed-cuts-per-selector", type=int, default=4)
    parser.add_argument("--add-cuts-per-cycle", type=int, default=8)
    parser.add_argument("--max-cycles", type=int, default=20)
    parser.add_argument("--max-combos", type=int, default=1000000)
    parser.add_argument("--top-keep", type=int, default=20)
    parser.add_argument("--report-worst", type=int, default=4)
    parser.add_argument("--no-progress", action="store_true")
    parser.add_argument("--no-replay", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    items = synth.load_probe_rows(rows_path, args.limit)
    if args.serial:
        wanted = set(args.serial)
        items = [item for item in items if item.serial in wanted]
    if not items:
        raise SystemExit("no residual rows loaded after filtering")

    segments = focused_segments(args.core_slab, args.parts)
    cuts = collect_cuts(items, segments, set(args.vertex), progress=not args.no_progress)
    seed_selectors = candidate_selectors(args.lower)
    active_cuts, seed_log = seed_active_cuts(cuts, seed_selectors, args.seed_cuts_per_selector)
    seen = {cut_key(cut) for cut in active_cuts}
    cycles: list[CycleRow] = []
    final_shape_counter: Counter[tuple[str, tuple[int, ...]]] = Counter()
    final_selector: tuple[F, F, F, F, F, F] | None = None

    for cycle in range(1, args.max_cycles + 1):
        try:
            selector, t_value, attempted, feasible_float = solve_active_lp(
                active_cuts,
                args.lower,
                args.max_main_coeff,
                args.max_p5,
                args.max_t,
                args.max_combos,
                args.top_keep,
            )
        except ActiveLPError as exc:
            cycles.append(
                CycleRow(
                    cycle=cycle,
                    active_cuts=len(active_cuts),
                    status=f"active_lp_failed:{exc}",
                    t=None,
                    selector=None,
                    global_min=None,
                    worst=[],
                    added=0,
                    attempted=0,
                    feasible_float=0,
                )
            )
            break

        global_min, worst, shape_counter = worst_cuts(cuts, selector, max(args.add_cuts_per_cycle, args.report_worst))
        final_selector = selector
        final_shape_counter = shape_counter
        if global_min > 0:
            cycles.append(
                CycleRow(
                    cycle=cycle,
                    active_cuts=len(active_cuts),
                    status="global_coeff_positive",
                    t=t_value,
                    selector=selector,
                    global_min=global_min,
                    worst=worst,
                    added=0,
                    attempted=attempted,
                    feasible_float=feasible_float,
                )
            )
            break
        added = add_new_cuts(active_cuts, seen, worst, args.add_cuts_per_cycle)
        status = "global_coeff_residual" if added else "repeated_worst_cut_stop"
        cycles.append(
            CycleRow(
                cycle=cycle,
                active_cuts=len(active_cuts),
                status=status,
                t=t_value,
                selector=selector,
            global_min=global_min,
            worst=worst,
            added=added,
            attempted=attempted,
            feasible_float=feasible_float,
        )
        )
        if not added:
            break

    replay_rows: list[dict[str, Any]] = []
    if final_selector is not None and not args.no_replay:
        replay_rows = replay_selector(items, segments, final_selector)

    write_report(
        resolve(args.output),
        args,
        items,
        segments,
        cuts,
        seed_log,
        cycles,
        active_cuts,
        final_shape_counter,
        replay_rows,
    )
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
