#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CORE_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_core_band_unified_selector_lp.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_unit_slice_map_l8_2020_2026.md"


def import_core():
    spec = importlib.util.spec_from_file_location("alpha_sd14_core_band_lp_for_unit_map", CORE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {CORE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


core = import_core()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def index_text(index: Any) -> str:
    if index is None:
        return "-"
    return "(" + ",".join(str(part) for part in tuple(index)) + ")"


def shape_text(shape: tuple[str, tuple[int, ...]]) -> str:
    vertex, index = shape
    return f"{vertex}{index_text(index)}"


def top_shapes_text(counter: Counter[tuple[str, tuple[int, ...]]], count: int = 3) -> str:
    if not counter:
        return "-"
    return "; ".join(f"{shape_text(shape)}:{n}" for shape, n in counter.most_common(count))


def replay_failure_counter(replay_rows: list[dict[str, Any]]) -> Counter[tuple[str, tuple[int, ...]]]:
    out: Counter[tuple[str, tuple[int, ...]]] = Counter()
    for row in replay_rows:
        if row["ok"]:
            continue
        out[(str(row["vertex"]), tuple(row["index"]))] += 1
    return out


def run_slice(
    items: list[Any],
    slab: tuple[F, F],
    args: argparse.Namespace,
) -> dict[str, Any]:
    segments = [slab]
    cuts = core.collect_cuts(items, segments, set(args.vertex), progress=False)
    seed_selectors = core.candidate_selectors(args.lower)
    active_cuts, _seed_log = core.seed_active_cuts(cuts, seed_selectors, args.seed_cuts_per_selector)
    seen = {core.cut_key(cut) for cut in active_cuts}

    terminal_status = "not_run"
    final_selector = None
    final_global_min = None
    final_worst: list[tuple[F, Any]] = []
    final_shape_counter: Counter[tuple[str, tuple[int, ...]]] = Counter()
    attempted_total = 0
    feasible_total = 0
    cycle_count = 0

    for cycle in range(1, args.max_cycles + 1):
        cycle_count = cycle
        try:
            selector, _t_value, attempted, feasible_float = core.solve_active_lp(
                active_cuts,
                args.lower,
                args.max_main_coeff,
                args.max_p5,
                args.max_t,
                args.max_combos,
                args.top_keep,
            )
        except core.ActiveLPError as exc:
            terminal_status = f"active_lp_failed:{exc}"
            break

        attempted_total += attempted
        feasible_total += feasible_float
        global_min, worst, shape_counter = core.worst_cuts(
            cuts,
            selector,
            max(args.add_cuts_per_cycle, args.report_worst),
        )
        final_selector = selector
        final_global_min = global_min
        final_worst = worst
        final_shape_counter = shape_counter

        if global_min > 0:
            terminal_status = "global_coeff_positive"
            break

        added = core.add_new_cuts(active_cuts, seen, worst, args.add_cuts_per_cycle)
        terminal_status = "global_coeff_residual" if added else "repeated_worst_cut_stop"
        if not added:
            break

    replay_rows: list[dict[str, Any]] = []
    if final_selector is not None:
        replay_rows = core.replay_selector(items, segments, final_selector)
    replay_ok = sum(1 for row in replay_rows if row["ok"])
    replay_failures = replay_failure_counter(replay_rows)
    active_shapes = Counter((cut.vertex, cut.index) for cut in active_cuts)
    worst_cut = final_worst[0][1] if final_worst else None

    return {
        "slab": slab,
        "terminal_status": terminal_status,
        "cycles": cycle_count,
        "active_cuts": len(active_cuts),
        "attempted_total": attempted_total,
        "feasible_total": feasible_total,
        "global_min": final_global_min,
        "replay_ok": replay_ok,
        "replay_total": len(replay_rows),
        "replay_failures": replay_failures,
        "active_shapes": active_shapes,
        "final_shape_counter": final_shape_counter,
        "worst_cut": worst_cut,
    }


def write_report(out: Path, args: argparse.Namespace, rows: list[dict[str, Any]]) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Core-Band Unit-Slice Mode Map\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic runs the existing exact max-depth-zero fixed-selector LP "
            "separately on each requested `1/4096` frequency slice. It is a local "
            "strategy map only, not proof evidence and not a closure certificate.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows: {resolve(args.rows)}\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"slice_denominator: {args.denominator}\n")
        handle.write(f"slice_start: {args.start}\n")
        handle.write(f"slice_end: {args.end}\n")
        handle.write(f"vertices: {','.join(args.vertex)}\n")
        handle.write(f"max_cycles: {args.max_cycles}\n")
        handle.write(f"max_combos: {args.max_combos}\n")
        handle.write("```\n\n")

        handle.write("## Slice Summary\n\n")
        handle.write(
            "| Slice | Terminal status | Replay | Replay failure faces | Active LP faces | Final worst cut | Final global min |\n"
        )
        handle.write(
            "|---|---:|---:|---|---|---|---:|\n"
        )
        for row in rows:
            slab = core.slab_text(row["slab"])
            replay = f"{row['replay_ok']}/{row['replay_total']}"
            replay_faces = top_shapes_text(row["replay_failures"])
            active_faces = top_shapes_text(row["active_shapes"])
            worst_cut = row["worst_cut"]
            if worst_cut is None:
                worst_text = "-"
            else:
                worst_text = f"{worst_cut.vertex}{index_text(worst_cut.index)}"
            handle.write(
                f"| `{slab}` | `{row['terminal_status']}` | `{replay}` | "
                f"`{replay_faces}` | `{active_faces}` | `{worst_text}` | "
                f"`{core.format_fraction(row['global_min'])}` |\n"
            )

        handle.write("\n## Interpretation Guardrail\n\n")
        handle.write(
            "A slice marked `global_coeff_positive` only means the configured local "
            "fixed-selector/max-depth-zero diagnostic found a positive selector for "
            "the loaded representative rows on that slice. A failed slice is not an "
            "infeasibility proof; it records where the present LP/certificate format "
            "gets stuck.\n"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=core.synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--denominator", type=int, default=4096)
    parser.add_argument("--start", type=int, default=2020)
    parser.add_argument("--end", type=int, default=2026)
    parser.add_argument("--vertex", action="append", default=["k1", "k2", "k3", "k4"])
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--seed-cuts-per-selector", type=int, default=2)
    parser.add_argument("--add-cuts-per-cycle", type=int, default=4)
    parser.add_argument("--max-cycles", type=int, default=6)
    parser.add_argument("--max-combos", type=int, default=200000)
    parser.add_argument("--top-keep", type=int, default=20)
    parser.add_argument("--report-worst", type=int, default=2)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.end <= args.start:
        raise SystemExit("--end must be larger than --start")
    rows_path = resolve(args.rows)
    items = core.synth.load_probe_rows(rows_path, args.limit)
    if not items:
        raise SystemExit("no residual rows loaded")

    rows: list[dict[str, Any]] = []
    for numerator in range(args.start, args.end):
        slab = (F(numerator, args.denominator), F(numerator + 1, args.denominator))
        print(f"SLICE {core.slab_text(slab)}", flush=True)
        rows.append(run_slice(items, slab, args))

    write_report(resolve(args.output), args, rows)
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
