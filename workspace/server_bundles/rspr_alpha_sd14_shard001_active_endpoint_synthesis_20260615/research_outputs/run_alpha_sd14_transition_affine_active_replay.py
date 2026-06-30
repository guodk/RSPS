#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
ACTIVE_LP_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_transition_affine_active_lp.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_transition_affine_active_replay_l8.md"


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


alp = import_module("alpha_sd14_transition_affine_active_lp_for_replay", ACTIVE_LP_SCRIPT)
core = alp.core
aff = alp.aff


@dataclass(frozen=True)
class ReplayRow:
    serial: int
    ok: bool
    value: F
    vertex: str
    index: tuple[int, ...]
    slab: tuple[F, F]
    depth: int
    stats: tuple[int, int, int, int]


@dataclass(frozen=True)
class CycleReplay:
    cycle: int
    status: str
    active_cuts: int
    t_value: F | None
    global_min: F | None
    attempted: int
    feasible_float: int
    added: int
    left: tuple[F, F, F, F, F, F] | None
    right: tuple[F, F, F, F, F, F] | None
    rows: list[ReplayRow]


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_slab(text: str) -> tuple[F, F]:
    return alp.parse_slab(text)


def fmt(value: F | None) -> str:
    return core.format_fraction(value)


def replay_candidate(
    items: list[Any],
    name: str,
    left: tuple[F, F, F, F, F, F],
    right: tuple[F, F, F, F, F, F],
    transition_slab: tuple[F, F],
    max_depth: int,
) -> list[ReplayRow]:
    candidate = aff.AffineCandidate(name, left, right, "active LP cycle candidate")
    rows: list[ReplayRow] = []
    for item in items:
        result = aff.affine_frequency_positive(item, candidate, transition_slab, max_depth)
        rows.append(
            ReplayRow(
                serial=item.serial,
                ok=result.ok,
                value=result.value,
                vertex=result.vertex,
                index=result.index,
                slab=result.slab,
                depth=result.depth,
                stats=result.stats,
            )
        )
    return rows


def run(args: argparse.Namespace) -> tuple[list[Any], list[Any], list[CycleReplay], Any | None, Any | None]:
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
    cycles: list[CycleReplay] = []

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
                CycleReplay(
                    cycle=cycle,
                    status="active_lp_failed",
                    active_cuts=len(active_cuts),
                    t_value=None,
                    global_min=None,
                    attempted=attempted,
                    feasible_float=feasible_float,
                    added=0,
                    left=None,
                    right=None,
                    rows=[],
                )
            )
            break

        y = tuple(y_lp[:10])
        left, right = alp.selectors_from_y(y)
        replay_rows = replay_candidate(items, f"active_cycle_{cycle}", left, right, args.transition_slab, args.max_depth)
        global_min, worst, _shapes = alp.worst_cuts(cuts, y, max(args.add_cuts_per_cycle, args.report_worst))
        added = alp.add_new_cuts(active_cuts, seen, worst, args.add_cuts_per_cycle) if global_min <= 0 else 0
        status = "global_coeff_positive" if global_min > 0 else ("global_coeff_residual" if added else "repeated_worst_cut_stop")
        cycles.append(
            CycleReplay(
                cycle=cycle,
                status=status,
                active_cuts=len(active_cuts),
                t_value=t_value,
                global_min=global_min,
                attempted=attempted,
                feasible_float=feasible_float,
                added=added,
                left=left,
                right=right,
                rows=replay_rows,
            )
        )
        if global_min > 0 or not added:
            break
    return items, cuts, cycles, left_edge, right_edge


def write_report(
    out: Path,
    args: argparse.Namespace,
    items: list[Any],
    cuts: list[Any],
    cycles: list[CycleReplay],
    left_edge: Any | None,
    right_edge: Any | None,
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Transition-Band Affine Active Replay\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This local diagnostic replays affine active-LP cycle candidates with "
            "recursive exact Bernstein frequency subdivision.  It tests whether "
            "a candidate rejected by max-depth-zero coefficients might still "
            "certify positivity after frequency subdivision.  It is not audited "
            "proof evidence.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows: {resolve(args.rows)}\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"serial_filter: {args.serial}\n")
        handle.write(f"transition_slab: {core.slab_text(args.transition_slab)}\n")
        handle.write(f"max_depth: {args.max_depth}\n")
        handle.write(f"full_affine_cuts: {len(cuts)}\n")
        handle.write(f"left_edge_selector: {alp.selector_text(left_edge)}\n")
        handle.write(f"right_edge_selector: {alp.selector_text(right_edge)}\n")
        handle.write("```\n\n")

        handle.write("## Cycle Replay Summary\n\n")
        handle.write("| Cycle | LP status | Active cuts | t | global min | Replay positive | Replay residual | Failure faces |\n")
        handle.write("|---:|---|---:|---:|---:|---:|---:|---|\n")
        for cycle in cycles:
            ok_count = sum(1 for row in cycle.rows if row.ok)
            fail_count = len(cycle.rows) - ok_count
            failures = Counter((row.vertex, row.index) for row in cycle.rows if not row.ok)
            failure_text = "; ".join(f"{vertex} {index}: {count}" for (vertex, index), count in failures.most_common(5))
            handle.write(
                f"| {cycle.cycle} | {cycle.status} | {cycle.active_cuts} | {fmt(cycle.t_value)} | "
                f"{fmt(cycle.global_min)} | {ok_count} | {fail_count} | {failure_text or '-'} |\n"
            )

        for cycle in cycles:
            if cycle.left is None or cycle.right is None:
                continue
            handle.write(f"\n## Cycle {cycle.cycle} Details\n\n```text\n")
            handle.write(f"left={alp.selector_text(cycle.left)}\n")
            handle.write(f"right={alp.selector_text(cycle.right)}\n")
            for row in cycle.rows:
                handle.write(
                    f"serial={row.serial} ok={row.ok} value={fmt(row.value)} "
                    f"vertex={row.vertex} index={row.index} slab={core.slab_text(row.slab)} "
                    f"depth={row.depth} stats={row.stats}\n"
                )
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
    parser.add_argument("--max-cycles", type=int, default=3)
    parser.add_argument("--active-lp-max-combos", type=int, default=200000)
    parser.add_argument("--top-keep", type=int, default=20)
    parser.add_argument("--max-depth", type=int, default=10)
    parser.add_argument("--random-seed", type=int, default=20260615)
    parser.add_argument("--report-worst", type=int, default=4)
    parser.add_argument("--no-progress", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    items, cuts, cycles, left_edge, right_edge = run(args)
    out = resolve(args.output)
    write_report(out, args, items, cuts, cycles, left_edge, right_edge)
    print(f"WROTE {out}")


if __name__ == "__main__":
    main()
