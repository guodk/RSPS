#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "alpha_sd14_k1_face_tradeoff_diagnostic.md"
TARGET_K1_INDEX = (0, 0, 1, 0, 0, 1, 5)


def load_synth_module():
    spec = importlib.util.spec_from_file_location("alpha_sd14_active_synth", SYNTH_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import synthesis script at {SYNTH_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


synth = load_synth_module()


@dataclass(frozen=True)
class Cut:
    source: str
    serial: int
    window: str
    vertex: str
    index: tuple[int, ...]
    slab: tuple[F, F]
    coeffs: tuple[F, F, F, F, F, F]


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return "(" + ",".join(format_fraction(value) for value in selector) + ")"


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def cut_key(cut: Cut) -> tuple[Any, ...]:
    return (cut.source, cut.serial, cut.vertex, cut.index, cut.slab)


def sign(value: F) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def sign_pattern(coeffs: tuple[F, F, F, F, F, F]) -> str:
    return "".join(sign(value) for value in coeffs)


def midpoint(slab: tuple[F, F]) -> F:
    return (slab[0] + slab[1]) / 2


def load_initial_cuts(items: list[Any], source: str) -> list[Cut]:
    ctx = synth.RSPRContext()
    cuts: list[Cut] = []
    for item in items:
        failure = item.failure
        coeffs = synth.active_failure_coefficients(ctx, item, failure)
        cuts.append(
            Cut(
                source=source,
                serial=item.serial,
                window=item.window,
                vertex=failure.vertex,
                index=failure.index,
                slab=failure.slab,
                coeffs=coeffs,
            )
        )
    return cuts


def load_sidecar_cuts(path: Path, item_by_serial: dict[int, Any], source: str) -> list[Cut]:
    ctx = synth.RSPRContext()
    cuts: list[Cut] = []
    with resolve(path).open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            raw = json.loads(raw_line)
            if raw.get("kind") != "frequency_residual" or raw.get("selected_result") is None:
                continue
            serial = int(raw["serial"])
            item = item_by_serial.get(serial)
            if item is None:
                continue
            failure = synth.failure_from_selected_result(str(raw["selected"]), raw["selected_result"])
            coeffs = synth.active_failure_coefficients(ctx, item, failure)
            cuts.append(
                Cut(
                    source=source,
                    serial=serial,
                    window=item.window,
                    vertex=failure.vertex,
                    index=failure.index,
                    slab=failure.slab,
                    coeffs=coeffs,
                )
            )
    return cuts


def dedupe_cuts(cuts: list[Cut]) -> list[Cut]:
    out: list[Cut] = []
    seen: set[tuple[Any, ...]] = set()
    for cut in cuts:
        key = cut_key(cut)
        if key in seen:
            continue
        seen.add(key)
        out.append(cut)
    return out


def dot(coeffs: tuple[F, F, F, F, F, F], selector: tuple[F, F, F, F, F, F]) -> F:
    return sum(c * p for c, p in zip(coeffs, selector))


def corner_selectors(lower: F, max_main: F, max_p5: F) -> list[tuple[str, tuple[F, F, F, F, F, F]]]:
    selectors: list[tuple[str, tuple[F, F, F, F, F, F]]] = []
    bounds = [(lower, max_main)] * 4 + [(lower, max_p5)]
    for bits in product((0, 1), repeat=5):
        tail = tuple(bounds[i][bit] for i, bit in enumerate(bits))
        name = "corner_" + "".join(str(bit) for bit in bits)
        selectors.append((name, (F(1),) + tail))  # type: ignore[operator]
    return selectors


def write_report(
    out: Path,
    args: argparse.Namespace,
    items: list[Any],
    cuts: list[Cut],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    cut_sources = Counter(cut.source for cut in cuts)
    shapes = Counter((cut.vertex, cut.index) for cut in cuts)
    patterns = Counter((cut.vertex, cut.index, sign_pattern(cut.coeffs)) for cut in cuts)
    target_cuts = [cut for cut in cuts if cut.vertex == "k1" and cut.index == TARGET_K1_INDEX]
    by_serial: dict[int, list[Cut]] = defaultdict(list)
    for cut in target_cuts:
        by_serial[cut.serial].append(cut)
    for serial in by_serial:
        by_serial[serial].sort(key=lambda cut: (midpoint(cut.slab), cut.source))

    corners = []
    for name, selector in corner_selectors(args.lower, args.max_main_coeff, args.max_p5):
        values = [dot(cut.coeffs, selector) for cut in cuts]
        target_values = [dot(cut.coeffs, selector) for cut in target_cuts]
        corners.append(
            {
                "name": name,
                "selector": selector,
                "all_min": min(values) if values else F(0),
                "target_k1_min": min(target_values) if target_values else F(0),
                "all_positive": all(value > 0 for value in values),
                "target_k1_positive": all(value > 0 for value in target_values),
            }
        )
    corners.sort(key=lambda row: (row["all_min"], row["target_k1_min"]), reverse=True)

    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 K1 Active-Face Tradeoff Diagnostic\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic summarizes the exact affine coefficient signs for the "
            "moving `k1` active face and compares them with the collected endpoint "
            "cuts. It does not certify closure or infeasibility.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"rows loaded: {len(items)}\n")
        handle.write(f"serial filter: {args.serial}\n")
        handle.write(f"extra cut rows: {[str(path) for path in args.extra_cut_rows]}\n")
        handle.write(f"lower: {args.lower}\n")
        handle.write(f"max_main_coeff: {args.max_main_coeff}\n")
        handle.write(f"max_p5: {args.max_p5}\n")
        handle.write("```\n\n")

        handle.write("## Cut Counts\n\n```text\n")
        handle.write(f"cuts: {len(cuts)}\n")
        handle.write(f"target_k1_cuts: {len(target_cuts)}\n")
        for source, count in cut_sources.most_common():
            handle.write(f"{source}: {count}\n")
        handle.write("```\n\n")

        handle.write("## Shape Counts\n\n```text\n")
        for (vertex, index), count in shapes.most_common():
            handle.write(f"{vertex} {index}: {count}\n")
        handle.write("```\n\n")

        handle.write("## Sign Patterns\n\n")
        handle.write("Signs are for `(c0,c1,c2,c3,c4,c5)` in `c0+c1*p1+...+c5*p5`.\n\n")
        handle.write("```text\n")
        for (vertex, index, pattern), count in patterns.most_common():
            handle.write(f"{vertex} {index} {pattern}: {count}\n")
        handle.write("```\n\n")

        handle.write("## Target K1 Slab Chains\n\n```text\n")
        for serial, serial_cuts in sorted(by_serial.items()):
            handle.write(f"serial{serial}:\n")
            for cut in serial_cuts:
                handle.write(
                    f"  {cut.source}: slab=[{format_fraction(cut.slab[0])},{format_fraction(cut.slab[1])}] "
                    f"mid={format_fraction(midpoint(cut.slab))} signs={sign_pattern(cut.coeffs)}\n"
                )
        handle.write("```\n\n")

        handle.write("## Boundary-Corner Stress Test\n\n")
        handle.write("Only the 32 coefficient-box corners are checked; this is not LP feasibility.\n\n")
        handle.write("```text\n")
        for row in corners[:12]:
            handle.write(
                f"{row['name']}: all_min={format_fraction(row['all_min'])} "
                f"target_k1_min={format_fraction(row['target_k1_min'])} "
                f"all_positive={row['all_positive']} "
                f"target_k1_positive={row['target_k1_positive']} "
                f"selector={selector_text(row['selector'])}\n"
            )
        handle.write("```\n\n")

        handle.write("## Interpretation\n\n")
        handle.write(
            "The persistent `k1` face has a stable sign pattern in the sampled cuts. "
            "Negative coefficients mark parameters that the `k1` face wants small; "
            "positive coefficients mark parameters it wants large.  The repeated "
            "replay failures show that finite endpoint cuts alone can be satisfied "
            "while a nearby `k1` subslab remains negative.\n"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=synth.DEFAULT_ROWS)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--serial", type=int, action="append", default=[])
    parser.add_argument("--extra-cut-rows", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    items = synth.load_probe_rows(rows_path, args.limit)
    if args.serial:
        wanted = set(args.serial)
        items = [item for item in items if item.serial in wanted]
    if not items:
        raise SystemExit("no residual rows loaded after serial filtering")

    item_by_serial = {item.serial: item for item in items}
    cuts = load_initial_cuts(items, "initial_probe")
    for path in args.extra_cut_rows:
        cuts.extend(load_sidecar_cuts(path, item_by_serial, Path(path).name))
    cuts = dedupe_cuts(cuts)
    write_report(resolve(args.output), args, items, cuts)
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
