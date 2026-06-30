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
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "frequency_atlas_cover.md"


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


synth = import_module("alpha_sd14_active_synth_frequency_atlas", SYNTH_SCRIPT)


@dataclass(frozen=True)
class AtlasHit:
    status: str
    serial: int
    slab: tuple[F, F]
    depth: int
    selector: str | None
    result: Any


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def slab_text(slab: tuple[F, F]) -> str:
    return f"[{format_fraction(slab[0])},{format_fraction(slab[1])}]"


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return "(" + ",".join(format_fraction(value) for value in selector) + ")"


def result_text(result: Any) -> str:
    slab = "None" if result.slab is None else slab_text(result.slab)
    return (
        f"ok={result.ok} value={format_fraction(result.value)} vertex={result.vertex} "
        f"index={result.index} slab={slab} depth={result.depth} stats={result.stats}"
    )


def candidate_selectors(args: argparse.Namespace) -> list[tuple[str, tuple[F, F, F, F, F, F]]]:
    candidates: list[tuple[str, tuple[F, F, F, F, F, F]]] = []
    if args.include_base:
        candidates.extend(synth.base_selectors())
    candidates.append(("local_low_p4_17808", (F(1), args.lower, F(20000), F(20000), F(17808), args.lower)))
    candidates.append(("local_high_p1_7000", (F(1), F(7000), args.lower, args.lower, args.lower, args.lower)))
    return candidates


def cover_item(
    ctx: Any,
    item: Any,
    candidates: list[tuple[str, tuple[F, F, F, F, F, F]]],
    max_depth: int,
    max_nodes: int,
) -> tuple[list[AtlasHit], Counter]:
    box = list(item.box)
    hits: list[AtlasHit] = []
    counts: Counter = Counter()
    stack: list[tuple[F, F, int]] = [(F(0), F(1), 0)]
    nodes = 0
    while stack:
        left, right, depth = stack.pop()
        nodes += 1
        if nodes > max_nodes:
            counts["node_limit"] += 1
            break
        best_name = None
        best_result = None
        for name, selector in candidates:
            result = ctx.frequency_positive(box, selector, max_depth=0, initial_slabs=[(left, right)])
            if best_result is None or result.value > best_result.value:
                best_result = result
                best_name = name
            if result.ok:
                hits.append(AtlasHit("accepted", item.serial, (left, right), depth, name, result))
                counts["accepted"] += 1
                counts[f"selector:{name}"] += 1
                break
        else:
            assert best_result is not None
            if depth >= max_depth:
                hits.append(AtlasHit("residual", item.serial, (left, right), depth, best_name, best_result))
                counts["residual"] += 1
            else:
                mid = (left + right) / 2
                counts["split"] += 1
                stack.append((mid, right, depth + 1))
                stack.append((left, mid, depth + 1))
    counts["nodes"] = nodes
    return hits, counts


def write_report(
    out: Path,
    args: argparse.Namespace,
    candidates: list[tuple[str, tuple[F, F, F, F, F, F]]],
    all_hits: list[AtlasHit],
    per_serial: dict[int, Counter],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    totals: Counter = Counter()
    for counts in per_serial.values():
        totals.update(counts)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Frequency-Atlas Cover Diagnostic\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic recursively subdivides the frequency interval and "
            "accepts a slab when one fixed selector from the atlas has all exact "
            "Bernstein coefficients positive on that slab. It is not audited proof evidence.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"max_depth: {args.max_depth}\n")
        handle.write(f"max_nodes_per_row: {args.max_nodes_per_row}\n")
        handle.write(f"include_base: {args.include_base}\n")
        handle.write("```\n\n")
        handle.write("## Selector Atlas\n\n```text\n")
        for name, selector in candidates:
            handle.write(f"{name}: {selector_text(selector)}\n")
        handle.write("```\n\n")
        handle.write("## Totals\n\n```text\n")
        for key, count in totals.most_common():
            handle.write(f"{key}: {count}\n")
        handle.write("```\n\n")
        handle.write("## Per Serial\n\n```text\n")
        for serial, counts in sorted(per_serial.items()):
            handle.write(
                f"serial{serial}: accepted={counts['accepted']} residual={counts['residual']} "
                f"split={counts['split']} nodes={counts['nodes']}\n"
            )
        handle.write("```\n\n")
        residuals = [hit for hit in all_hits if hit.status == "residual"]
        if residuals:
            handle.write("## Residual Ledger\n\n```text\n")
            for hit in residuals[:200]:
                handle.write(
                    f"serial{hit.serial} depth={hit.depth} slab={slab_text(hit.slab)} "
                    f"best_selector={hit.selector} {result_text(hit.result)}\n"
                )
            handle.write("```\n\n")
        handle.write("## Accepted Slab Sample\n\n```text\n")
        for hit in [h for h in all_hits if h.status == "accepted"][:200]:
            handle.write(
                f"serial{hit.serial} depth={hit.depth} slab={slab_text(hit.slab)} "
                f"selector={hit.selector} value={format_fraction(hit.result.value)}\n"
            )
        handle.write("```\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--max-depth", type=int, default=12)
    parser.add_argument("--max-nodes-per-row", type=int, default=20000)
    parser.add_argument("--include-base", action="store_true")
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    items = synth.load_probe_rows(resolve(args.rows), args.limit)
    candidates = candidate_selectors(args)
    ctx = synth.RSPRContext()
    all_hits: list[AtlasHit] = []
    per_serial: dict[int, Counter] = {}
    for item in items:
        hits, counts = cover_item(ctx, item, candidates, args.max_depth, args.max_nodes_per_row)
        all_hits.extend(hits)
        per_serial[item.serial] = counts
    write_report(resolve(args.output), args, candidates, all_hits, per_serial)
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
