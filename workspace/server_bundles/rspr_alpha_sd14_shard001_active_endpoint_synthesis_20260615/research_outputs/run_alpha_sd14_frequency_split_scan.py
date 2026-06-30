#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import sys
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "frequency_split_low_high_scan.md"


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


synth = import_module("alpha_sd14_active_synth_frequency_split", SYNTH_SCRIPT)


@dataclass(frozen=True)
class SplitResult:
    q: F
    low_ok: int
    high_ok: int
    both_ok: int
    low_failures: list[tuple[int, Any]]
    high_failures: list[tuple[int, Any]]


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def slab_text(slab: tuple[F, F]) -> str:
    return f"[{format_fraction(slab[0])},{format_fraction(slab[1])}]"


def result_text(result: Any) -> str:
    slab = "None" if result.slab is None else slab_text(result.slab)
    return (
        f"ok={result.ok} value={format_fraction(result.value)} vertex={result.vertex} "
        f"index={result.index} slab={slab} depth={result.depth} stats={result.stats}"
    )


def parse_q_list(text: str) -> list[F]:
    values: list[F] = []
    for raw in text.split(","):
        raw = raw.strip()
        if raw:
            values.append(F(raw))
    return values


def scan_split(
    ctx: Any,
    items: list[Any],
    q: F,
    low_selector: tuple[F, F, F, F, F, F],
    high_selector: tuple[F, F, F, F, F, F],
) -> SplitResult:
    low_ok = 0
    high_ok = 0
    both_ok = 0
    low_failures: list[tuple[int, Any]] = []
    high_failures: list[tuple[int, Any]] = []
    for item in items:
        box = list(item.box)
        low = ctx.frequency_positive(box, low_selector, max_depth=0, initial_slabs=[(F(0), q)])
        high = ctx.frequency_positive(box, high_selector, max_depth=0, initial_slabs=[(q, F(1))])
        if low.ok:
            low_ok += 1
        else:
            low_failures.append((item.serial, low))
        if high.ok:
            high_ok += 1
        else:
            high_failures.append((item.serial, high))
        if low.ok and high.ok:
            both_ok += 1
    return SplitResult(q, low_ok, high_ok, both_ok, low_failures, high_failures)


def write_report(out: Path, args: argparse.Namespace, results: list[SplitResult]) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    total = args.limit
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Low/High Frequency Split Scan\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic tests a two-chart frequency split. For each candidate "
            "`q`, the low selector is checked on `[0,q]` and the high selector on "
            "`[q,1]` by exact Bernstein coefficients without recursive subdivision. "
            "It is not audited proof evidence.\n\n"
        )
        handle.write("## Selectors\n\n```text\n")
        handle.write(
            "low:  p=(1,1/1000000,20000,20000,17808,1/1000000)\n"
            "high: p=(1,7000,1/1000000,1/1000000,1/1000000,1/1000000)\n"
        )
        handle.write("```\n\n")
        handle.write("## Summary\n\n```text\n")
        for result in results:
            status = "PASS_SPLIT" if result.both_ok == total else "residual"
            handle.write(
                f"q={format_fraction(result.q)} status={status} "
                f"low_ok={result.low_ok}/{total} high_ok={result.high_ok}/{total} "
                f"both_ok={result.both_ok}/{total}\n"
            )
        handle.write("```\n\n")
        for result in results:
            if result.both_ok == total:
                continue
            handle.write(f"## Residuals q={format_fraction(result.q)}\n\n```text\n")
            for serial, low in result.low_failures[:20]:
                handle.write(f"low serial{serial}: {result_text(low)}\n")
            for serial, high in result.high_failures[:20]:
                handle.write(f"high serial{serial}: {result_text(high)}\n")
            handle.write("```\n\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=synth.DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument(
        "--q-list",
        default="1/2,3/4,7/8,29/32,117/128,59/64,15/16,31/32",
        help="comma-separated rational split points",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    items = synth.load_probe_rows(resolve(args.rows), args.limit)
    ctx = synth.RSPRContext()
    lower = F(1, 1000000)
    low_selector = (F(1), lower, F(20000), F(20000), F(17808), lower)
    high_selector = (F(1), F(7000), lower, lower, lower, lower)
    results = [
        scan_split(ctx, items, q, low_selector, high_selector)
        for q in parse_q_list(args.q_list)
    ]
    write_report(resolve(args.output), args, results)
    print(f"WROTE {resolve(args.output)}")


if __name__ == "__main__":
    main()
