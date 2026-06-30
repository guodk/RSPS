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
CORE_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_core_band_unified_selector_lp.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "core_band_transition_affine_selector_probe_l8.md"
DEGREE_AFFINE = (1, 1, 1, 1, 1, 1, 6)


def import_core():
    spec = importlib.util.spec_from_file_location("alpha_sd14_core_band_lp_for_affine", CORE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {CORE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


core = import_core()


@dataclass(frozen=True)
class AffineCandidate:
    name: str
    left: tuple[F, F, F, F, F, F]
    right: tuple[F, F, F, F, F, F]
    source: str


@dataclass(frozen=True)
class AffineResult:
    ok: bool
    value: F
    index: tuple[int, ...]
    vertex: str
    slab: tuple[F, F]
    depth: int
    stats: tuple[int, int, int, int]


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_slab(text: str) -> tuple[F, F]:
    return core.parse_slab(text)


def fmt(value: F | None) -> str:
    return core.format_fraction(value)


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return core.selector_text(selector)


def poly_value(value: Any, n: int):
    if isinstance(value, core.synth.Poly):
        return value
    return core.synth.Poly.const(value, n)


def frequency_poly_general(ctx: Any, coeffs: list[Any], selector: tuple[Any, Any, Any, Any, Any, Any]):
    b0, b1, b2, b3, b4, b5 = [poly_value(item, ctx.n) for item in selector]
    a1, a2, a3, a4, a5 = coeffs
    c5 = b0
    c4 = a1 * b1 - a2 * b0 - b2
    c3 = b4 - a1 * b3 + a2 * b2 - a3 * b1 + a4 * b0
    c2 = a1 * b5 - a2 * b4 + a3 * b3 - a4 * b2 + a5 * b1
    c1 = -(a3 * b5) + a4 * b4 - a5 * b3
    c0 = a5 * b5
    v = ctx.u
    w = ctx.one_minus_u
    return c5 * (v**5) + c4 * (v**4) * w + c3 * (v**3) * (w**2) + c2 * (v**2) * (w**3) + c1 * v * (w**4) + c0 * (w**5)


def affine_selector_exprs(
    ctx: Any,
    left: tuple[F, F, F, F, F, F],
    right: tuple[F, F, F, F, F, F],
    transition_slab: tuple[F, F],
) -> tuple[Any, Any, Any, Any, Any, Any]:
    lo, hi = transition_slab
    z = (ctx.u - lo) * (F(1, 1) / (hi - lo))
    one = core.synth.Poly.const(1, ctx.n)
    exprs: list[Any] = []
    for lval, rval in zip(left, right):
        exprs.append(poly_value(lval, ctx.n) * (one - z) + poly_value(rval, ctx.n) * z)
    return tuple(exprs)  # type: ignore[return-value]


def fixed_selector_for_slab(
    items: list[Any],
    slab: tuple[F, F],
    args: argparse.Namespace,
) -> tuple[F, F, F, F, F, F] | None:
    segments = [slab]
    cuts = core.collect_cuts(items, segments, set(args.vertex), progress=False)
    active_cuts, _seed_log = core.seed_active_cuts(
        cuts,
        core.candidate_selectors(args.lower),
        args.seed_cuts_per_selector,
    )
    seen = {core.cut_key(cut) for cut in active_cuts}
    final_selector: tuple[F, F, F, F, F, F] | None = None
    for _cycle in range(args.edge_max_cycles):
        try:
            selector, _t_value, _attempted, _feasible_float = core.solve_active_lp(
                active_cuts,
                args.lower,
                args.max_main_coeff,
                args.max_p5,
                args.max_t,
                args.edge_max_combos,
                args.top_keep,
            )
        except core.ActiveLPError:
            return None
        final_selector = selector
        global_min, worst, _shape_counter = core.worst_cuts(
            cuts,
            selector,
            max(args.add_cuts_per_cycle, args.report_worst),
        )
        if global_min > 0:
            return selector
        added = core.add_new_cuts(active_cuts, seen, worst, args.add_cuts_per_cycle)
        if not added:
            break
    return None if final_selector is None else final_selector


def affine_frequency_positive(
    item: Any,
    candidate: AffineCandidate,
    transition_slab: tuple[F, F],
    max_depth: int,
) -> AffineResult:
    ctx = core.synth.RSPRContext()
    exprs = affine_selector_exprs(ctx, candidate.left, candidate.right, transition_slab)
    terminal_worst: AffineResult | None = None
    total = accepted = splits = max_seen_depth = 0
    for vertex, coeffs in ctx.vertices.items():
        row = frequency_poly_general(ctx, coeffs, exprs)
        stack = [(transition_slab[0], transition_slab[1], 0)]
        while stack:
            left, right, depth = stack.pop()
            total += 1
            max_seen_depth = max(max_seen_depth, depth)
            power = core.synth.diag.substitute_box(row, list(item.box) + [(left, right)])
            lower, lower_index, _upper, _upper_index = core.synth.diag.bernstein_bounds(power, DEGREE_AFFINE)
            current = AffineResult(
                ok=lower > 0,
                value=lower,
                index=lower_index,
                vertex=vertex,
                slab=(left, right),
                depth=depth,
                stats=(total, accepted, splits, max_seen_depth),
            )
            if lower > 0:
                accepted += 1
                if terminal_worst is None or current.value < terminal_worst.value:
                    terminal_worst = current
                continue
            if depth >= max_depth:
                return current
            mid = (left + right) / 2
            splits += 1
            stack.append((mid, right, depth + 1))
            stack.append((left, mid, depth + 1))
    assert terminal_worst is not None
    return AffineResult(
        ok=True,
        value=terminal_worst.value,
        index=terminal_worst.index,
        vertex=terminal_worst.vertex,
        slab=terminal_worst.slab,
        depth=terminal_worst.depth,
        stats=(total, accepted, splits, max_seen_depth),
    )


def affine_candidates(
    left_selector: tuple[F, F, F, F, F, F],
    right_selector: tuple[F, F, F, F, F, F],
) -> list[AffineCandidate]:
    midpoint = tuple((a + b) / 2 for a, b in zip(left_selector, right_selector))
    out = [
        AffineCandidate("edge_linear_left_to_right", left_selector, right_selector, "left/right adjacent fixed selectors"),
        AffineCandidate("edge_linear_right_to_left", right_selector, left_selector, "reversed adjacent fixed selectors"),
        AffineCandidate("constant_left_edge", left_selector, left_selector, "left adjacent fixed selector"),
        AffineCandidate("constant_right_edge", right_selector, right_selector, "right adjacent fixed selector"),
        AffineCandidate("constant_midpoint_edges", midpoint, midpoint, "average of adjacent fixed selectors"),
    ]
    for name, selector in core.candidate_selectors(F(1, 1000000)):
        out.append(AffineCandidate(f"constant_seed_{name}", selector, selector, "seed fixed selector"))
    return out


def result_text(row: AffineResult) -> str:
    return (
        f"ok={row.ok} value={fmt(row.value)} vertex={row.vertex} index={row.index} "
        f"slab={core.slab_text(row.slab)} depth={row.depth} stats={row.stats}"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    left_selector: tuple[F, F, F, F, F, F] | None,
    right_selector: tuple[F, F, F, F, F, F] | None,
    candidates: list[AffineCandidate],
    replay_rows: list[tuple[AffineCandidate, list[tuple[int, AffineResult]]]],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Transition-Band Affine Selector Probe\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic tests selectors whose coefficients vary affinely with "
            "frequency across the finite transition band. It is a local strategy "
            "probe only, not proof evidence and not an audited computation packet.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows: {resolve(args.rows)}\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"transition_slab: {core.slab_text(args.transition_slab)}\n")
        handle.write(f"left_edge_slab: {core.slab_text(args.left_edge_slab)}\n")
        handle.write(f"right_edge_slab: {core.slab_text(args.right_edge_slab)}\n")
        handle.write(f"max_depth: {args.max_depth}\n")
        handle.write(f"degree: {DEGREE_AFFINE}\n")
        handle.write("```\n\n")

        handle.write("## Edge Selectors\n\n```text\n")
        handle.write(f"left_selector: {selector_text(left_selector) if left_selector else 'not_found'}\n")
        handle.write(f"right_selector: {selector_text(right_selector) if right_selector else 'not_found'}\n")
        handle.write("```\n\n")
        if left_selector is None or right_selector is None:
            handle.write("At least one adjacent fixed selector was not recovered; affine replay was skipped.\n")
            return

        handle.write("## Candidate Summary\n\n")
        handle.write("| Candidate | Source | Replay | Failure faces | Worst |\n")
        handle.write("|---|---|---:|---|---|\n")
        for candidate, rows in replay_rows:
            ok_count = sum(1 for _serial, row in rows if row.ok)
            failures = Counter((row.vertex, row.index) for _serial, row in rows if not row.ok)
            failure_text = "; ".join(f"{vertex}{index}:{count}" for (vertex, index), count in failures.most_common(3)) or "-"
            worst = min((row for _serial, row in rows), key=lambda item: item.value)
            handle.write(
                f"| `{candidate.name}` | `{candidate.source}` | `{ok_count}/{len(rows)}` | "
                f"`{failure_text}` | `{result_text(worst)}` |\n"
            )

        handle.write("\n## Candidate Selectors\n\n```text\n")
        for candidate in candidates:
            handle.write(
                f"{candidate.name}: left={selector_text(candidate.left)} "
                f"right={selector_text(candidate.right)} source={candidate.source}\n"
            )
        handle.write("```\n\n")

        handle.write("## Row Ledger\n\n```text\n")
        for candidate, rows in replay_rows:
            handle.write(f"candidate={candidate.name}\n")
            for serial, row in rows:
                handle.write(f"  serial={serial} {result_text(row)}\n")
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
    parser.add_argument("--add-cuts-per-cycle", type=int, default=4)
    parser.add_argument("--top-keep", type=int, default=20)
    parser.add_argument("--report-worst", type=int, default=2)
    parser.add_argument("--max-depth", type=int, default=8)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    items = core.synth.load_probe_rows(rows_path, args.limit)
    if not items:
        raise SystemExit("no residual rows loaded")

    print(f"EDGE left {core.slab_text(args.left_edge_slab)}", flush=True)
    left_selector = fixed_selector_for_slab(items, args.left_edge_slab, args)
    print(f"EDGE right {core.slab_text(args.right_edge_slab)}", flush=True)
    right_selector = fixed_selector_for_slab(items, args.right_edge_slab, args)

    candidates: list[AffineCandidate] = []
    replay_rows: list[tuple[AffineCandidate, list[tuple[int, AffineResult]]]] = []
    if left_selector is not None and right_selector is not None:
        candidates = affine_candidates(left_selector, right_selector)
        for candidate in candidates:
            print(f"REPLAY {candidate.name}", flush=True)
            rows = [(item.serial, affine_frequency_positive(item, candidate, args.transition_slab, args.max_depth)) for item in items]
            replay_rows.append((candidate, rows))
            if all(row.ok for _serial, row in rows):
                break

    out = resolve(args.output)
    write_report(out, args, left_selector, right_selector, candidates, replay_rows)
    print(f"WROTE {out}")


if __name__ == "__main__":
    main()
