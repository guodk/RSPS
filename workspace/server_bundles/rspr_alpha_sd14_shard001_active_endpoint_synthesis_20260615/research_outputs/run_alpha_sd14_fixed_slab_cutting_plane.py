#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
LP_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_endpoint_lp_diagnostic.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "fixed_slab_cutting_plane.md"


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


synth = import_module("alpha_sd14_active_synth_fixed_slab", SYNTH_SCRIPT)
lp = import_module("alpha_sd14_endpoint_lp_fixed_slab", LP_SCRIPT)


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def parse_fraction(value: str) -> F:
    return F(str(value).strip())


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return "(" + ",".join(format_fraction(value) for value in selector) + ")"


def parse_slab_text(text: str) -> tuple[F, F]:
    stripped = text.strip()
    if not stripped.startswith("[") or not stripped.endswith("]"):
        raise ValueError(f"bad slab text: {text!r}")
    left, right = stripped[1:-1].split(",", 1)
    return F(left), F(right)


def source_slab(path: Path, serial: int) -> tuple[F, F]:
    with resolve(path).open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            raw = json.loads(raw_line)
            if int(raw.get("serial", -1)) != serial:
                continue
            payload = raw.get("selected_result")
            if not payload or payload.get("slab") is None:
                raise ValueError(f"serial {serial} in {path} has no selected_result slab")
            slab = payload["slab"]
            if isinstance(slab, str):
                return parse_slab_text(slab)
            return F(str(slab[0])), F(str(slab[1]))
    raise ValueError(f"serial {serial} not found in {path}")


def check_result_to_failure(selected: str, result: Any) -> Any:
    if result.slab is None or result.depth is None or result.stats is None:
        stats = (0, 0, 0, 0) if result.stats is None else result.stats
        depth = 0 if result.depth is None else result.depth
        slab = (F(0), F(1)) if result.slab is None else result.slab
    else:
        stats = result.stats
        depth = result.depth
        slab = result.slab
    return synth.ActiveFailure(
        selected=selected,
        value=result.value,
        index=result.index,
        vertex=result.vertex,
        row=result.row,
        slab=slab,
        depth=depth,
        stats=stats,
    )


def make_cut(ctx: Any, item: Any, result: Any, source: str) -> Any:
    failure = check_result_to_failure(source, result)
    coeffs = synth.active_failure_coefficients(ctx, item, failure)
    return lp.Cut(
        source=source,
        serial=item.serial,
        window=item.window,
        vertex=failure.vertex,
        index=failure.index,
        slab=failure.slab,
        coeffs=coeffs,
    )


def best_lp_selector(cuts: list[Any], args: argparse.Namespace) -> tuple[tuple[F, F, F, F, F, F] | None, dict[str, Any] | None, int, int]:
    ineqs = lp.build_inequalities(cuts, args.lower, args.max_main_coeff, args.max_p5, args.max_t)
    best_float, attempted, feasible_float = lp.enumerate_vertices(
        ineqs,
        max_combos=args.max_combos,
        endpoint_required=True,
        top_keep=args.top_keep,
        force_active_bound_names=set(args.force_active_bound),
    )
    best_exact = lp.exactify_best(ineqs, best_float)
    if not best_exact:
        return None, None, attempted, feasible_float
    best = best_exact[0]
    y = best["y_exact"]
    return (F(1), y[0], y[1], y[2], y[3], y[4]), best, attempted, feasible_float


def cut_key(cut: Any) -> tuple[Any, ...]:
    return (cut.vertex, cut.index, cut.slab)


def write_report(
    out: Path,
    args: argparse.Namespace,
    item: Any,
    focus_slab: tuple[F, F],
    cycles: list[dict[str, Any]],
    cuts: list[Any],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Fixed-Slab Cutting Plane Diagnostic\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This local diagnostic freezes one frequency slab and asks whether "
            "a selector can make the exact Bernstein frequency test positive on "
            "that fixed slab. It is not a closure certificate until audited.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"serial: {item.serial}\n")
        handle.write(f"window: {item.window}\n")
        handle.write(f"source_slab_file: {args.source_slab_file}\n")
        handle.write(f"focus_slab: [{format_fraction(focus_slab[0])},{format_fraction(focus_slab[1])}]\n")
        handle.write(f"max_cycles: {args.max_cycles}\n")
        handle.write(f"max_combos: {args.max_combos}\n")
        handle.write(f"force_active_bound: {args.force_active_bound}\n")
        handle.write(f"lower: {args.lower}\n")
        handle.write(f"max_main_coeff: {args.max_main_coeff}\n")
        handle.write(f"max_p5: {args.max_p5}\n")
        handle.write("```\n\n")

        handle.write("## Cycle Log\n\n```text\n")
        for row in cycles:
            handle.write(
                f"cycle {row['cycle']}: cuts={row['cuts']} attempted={row['attempted']} "
                f"feasible_float={row['feasible_float']} status={row['status']}"
            )
            if row.get("selector"):
                handle.write(f" selector={row['selector']}")
            if row.get("failure"):
                handle.write(f" failure={row['failure']}")
            handle.write("\n")
        handle.write("```\n\n")

        handle.write("## Final Cut Ledger\n\n```text\n")
        for idx, cut in enumerate(cuts, start=1):
            handle.write(
                f"cut{idx}: source={cut.source} vertex={cut.vertex} index={cut.index} "
                f"slab=[{format_fraction(cut.slab[0])},{format_fraction(cut.slab[1])}]\n"
            )
        handle.write("```\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=synth.DEFAULT_ROWS)
    parser.add_argument("--serial", type=int, required=True)
    parser.add_argument("--source-slab-file", type=Path, required=True)
    parser.add_argument("--slab", type=parse_slab_text, default=None)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--max-combos", type=int, default=0)
    parser.add_argument("--top-keep", type=int, default=30)
    parser.add_argument("--force-active-bound", action="append", default=[])
    parser.add_argument("--max-cycles", type=int, default=20)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    items = [item for item in synth.load_probe_rows(rows_path, None) if item.serial == args.serial]
    if len(items) != 1:
        raise SystemExit(f"expected one residual row for serial {args.serial}, got {len(items)}")
    item = items[0]
    focus_slab = args.slab if args.slab is not None else source_slab(args.source_slab_file, args.serial)
    ctx = synth.RSPRContext()
    box = list(item.box)

    initial_result = ctx.frequency_positive(
        box,
        (F(1), args.lower, args.lower, args.lower, args.lower, args.lower),
        max_depth=0,
        initial_slabs=[focus_slab],
    )
    cuts = [make_cut(ctx, item, initial_result, "initial_fixed_slab")]
    seen = {cut_key(cuts[0])}
    cycles: list[dict[str, Any]] = []

    for cycle in range(1, args.max_cycles + 1):
        selector, best, attempted, feasible_float = best_lp_selector(cuts, args)
        if selector is None or best is None:
            cycles.append(
                {
                    "cycle": cycle,
                    "cuts": len(cuts),
                    "attempted": attempted,
                    "feasible_float": feasible_float,
                    "status": "no_lp_vertex",
                }
            )
            break

        check = ctx.frequency_positive(box, selector, max_depth=0, initial_slabs=[focus_slab])
        if check.ok:
            cycles.append(
                {
                    "cycle": cycle,
                    "cuts": len(cuts),
                    "attempted": attempted,
                    "feasible_float": feasible_float,
                    "status": f"fixed_slab_positive value={format_fraction(check.value)}",
                    "selector": selector_text(selector),
                }
            )
            break

        new_cut = make_cut(ctx, item, check, f"cycle{cycle}_fixed_slab_failure")
        failure = (
            f"{check.vertex} {check.index} "
            f"slab=[{format_fraction(check.slab[0])},{format_fraction(check.slab[1])}] "
            f"value={format_fraction(check.value)}"
        )
        key = cut_key(new_cut)
        cycles.append(
            {
                "cycle": cycle,
                "cuts": len(cuts),
                "attempted": attempted,
                "feasible_float": feasible_float,
                "status": "fixed_slab_residual",
                "selector": selector_text(selector),
                "failure": failure,
            }
        )
        if key in seen:
            cycles.append(
                {
                    "cycle": cycle,
                    "cuts": len(cuts),
                    "attempted": attempted,
                    "feasible_float": feasible_float,
                    "status": "repeated_cut_stop",
                    "failure": failure,
                }
            )
            break
        cuts.append(new_cut)
        seen.add(key)

    write_report(resolve(args.output), args, item, focus_slab, cycles, cuts)
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
