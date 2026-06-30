#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "frequency_grid_atlas_scan.md"


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


synth = import_module("alpha_sd14_active_synth_frequency_grid", SYNTH_SCRIPT)


@dataclass(frozen=True)
class CandidateResult:
    name: str
    ok_count: int
    first_failure: tuple[int, Any] | None


@dataclass(frozen=True)
class SegmentResult:
    slab: tuple[F, F]
    status: str
    common_selector: str | None
    rowwise_ok_count: int
    best_candidate: CandidateResult
    residual_serials: list[int]
    candidate_results: list[CandidateResult]


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def slab_text(slab: tuple[F, F]) -> str:
    return f"[{format_fraction(slab[0])},{format_fraction(slab[1])}]"


def parse_slab(text: str) -> tuple[F, F]:
    stripped = text.strip()
    if stripped.startswith("[") and stripped.endswith("]"):
        stripped = stripped[1:-1]
    left, right = stripped.split(",", 1)
    return F(left), F(right)


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return "(" + ",".join(format_fraction(value) for value in selector) + ")"


def result_text(result: Any) -> str:
    slab = "None" if result.slab is None else slab_text(result.slab)
    return (
        f"ok={result.ok} value={format_fraction(result.value)} vertex={result.vertex} "
        f"index={result.index} slab={slab} depth={result.depth} stats={result.stats}"
    )


def candidate_selectors(args: argparse.Namespace) -> list[tuple[str, tuple[F, F, F, F, F, F]]]:
    lower = args.lower
    candidates: list[tuple[str, tuple[F, F, F, F, F, F]]] = []
    if not args.no_base:
        candidates.extend(synth.base_selectors())
    candidates.append(("local_mid_p4_17808", (F(1), lower, F(20000), F(20000), F(17808), lower)))
    candidates.append(("local_high_p1_7000", (F(1), F(7000), lower, lower, lower, lower)))
    return candidates


def grid_segments(denominator: int) -> list[tuple[F, F]]:
    return [(F(i, denominator), F(i + 1, denominator)) for i in range(denominator)]


def focused_segments(slab: tuple[F, F], parts: int) -> list[tuple[F, F]]:
    left, right = slab
    width = (right - left) / parts
    return [(left + i * width, left + (i + 1) * width) for i in range(parts)]


def scan_segment(
    ctx: Any,
    items: list[Any],
    slab: tuple[F, F],
    candidates: list[tuple[str, tuple[F, F, F, F, F, F]]],
) -> SegmentResult:
    row_accepts: dict[int, list[str]] = defaultdict(list)
    candidate_results: list[CandidateResult] = []
    total = len(items)
    common_selector: str | None = None
    for name, selector in candidates:
        ok_count = 0
        first_failure: tuple[int, Any] | None = None
        for item in items:
            result = ctx.frequency_positive(list(item.box), selector, max_depth=0, initial_slabs=[slab])
            if result.ok:
                ok_count += 1
                row_accepts[item.serial].append(name)
            elif first_failure is None:
                first_failure = (item.serial, result)
        candidate_result = CandidateResult(name, ok_count, first_failure)
        candidate_results.append(candidate_result)
        if ok_count == total:
            common_selector = name
            break

    if common_selector is None and len(candidate_results) < len(candidates):
        raise AssertionError("candidate scan stopped without common selector")

    residual_serials = [item.serial for item in items if not row_accepts.get(item.serial)]
    rowwise_ok_count = total - len(residual_serials)
    best = max(candidate_results, key=lambda row: row.ok_count)
    if common_selector is not None:
        status = "PASS_COMMON"
    elif rowwise_ok_count == total:
        status = "PASS_ROWWISE"
    else:
        status = "RESIDUAL"
    return SegmentResult(
        slab=slab,
        status=status,
        common_selector=common_selector,
        rowwise_ok_count=rowwise_ok_count,
        best_candidate=best,
        residual_serials=residual_serials,
        candidate_results=candidate_results,
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    candidates: list[tuple[str, tuple[F, F, F, F, F, F]]],
    results: list[SegmentResult],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    counts = Counter(result.status for result in results)
    selector_counts = Counter(result.common_selector for result in results if result.common_selector is not None)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Frequency Grid Atlas Scan\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic scans a fixed dyadic frequency grid. On each frequency "
            "segment it tries the selector atlas by exact Bernstein coefficients "
            "with no recursive subdivision. It is not audited proof evidence.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"grid_denominator: {args.grid_denominator}\n")
        if args.focus_slab is not None:
            handle.write(f"focus_slab: {slab_text(args.focus_slab)}\n")
            handle.write(f"focus_parts: {args.focus_parts}\n")
        handle.write(f"no_base: {args.no_base}\n")
        handle.write("```\n\n")
        handle.write("## Selector Atlas\n\n```text\n")
        for name, selector in candidates:
            handle.write(f"{name}: {selector_text(selector)}\n")
        handle.write("```\n\n")
        handle.write("## Counts\n\n```text\n")
        for key, value in counts.most_common():
            handle.write(f"{key}: {value}\n")
        for key, value in selector_counts.most_common():
            handle.write(f"common_selector:{key}: {value}\n")
        handle.write("```\n\n")
        handle.write("## Segment Summary\n\n```text\n")
        for result in results:
            common = result.common_selector or "-"
            residuals = ",".join(str(serial) for serial in result.residual_serials) or "-"
            handle.write(
                f"{slab_text(result.slab)} status={result.status} common={common} "
                f"rowwise_ok={result.rowwise_ok_count}/{args.limit} "
                f"best={result.best_candidate.name}:{result.best_candidate.ok_count}/{args.limit} "
                f"residuals={residuals}\n"
            )
        handle.write("```\n\n")
        residual_segments = [result for result in results if result.status == "RESIDUAL"]
        if residual_segments:
            handle.write("## Residual Detail\n\n```text\n")
            for result in residual_segments:
                handle.write(f"segment {slab_text(result.slab)}\n")
                for candidate in result.candidate_results:
                    if candidate.first_failure is None:
                        handle.write(f"  {candidate.name}: ok_count={candidate.ok_count}, no sampled failure\n")
                    else:
                        serial, failure = candidate.first_failure
                        handle.write(
                            f"  {candidate.name}: ok_count={candidate.ok_count}, "
                            f"first_failure=serial{serial} {result_text(failure)}\n"
                        )
            handle.write("```\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--grid-denominator", type=int, default=16)
    parser.add_argument("--focus-slab", type=parse_slab, default=None)
    parser.add_argument("--focus-parts", type=int, default=16)
    parser.add_argument("--no-base", action="store_true")
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    items = synth.load_probe_rows(resolve(args.rows), args.limit)
    candidates = candidate_selectors(args)
    ctx = synth.RSPRContext()
    segments = focused_segments(args.focus_slab, args.focus_parts) if args.focus_slab is not None else grid_segments(args.grid_denominator)
    results = [scan_segment(ctx, items, slab, candidates) for slab in segments]
    write_report(resolve(args.output), args, candidates, results)
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
