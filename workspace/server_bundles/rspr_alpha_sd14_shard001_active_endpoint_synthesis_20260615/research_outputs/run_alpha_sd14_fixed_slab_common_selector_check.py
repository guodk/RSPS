#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
DEFAULT_SOURCE_SLAB_FILE = ROOT / "research_outputs" / "lp8_iter2_forced_p2upper_p5lower_replay_depth20.rows.jsonl"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "fixed_slab_common_selector_check.md"


def import_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


synth = import_module("alpha_sd14_active_synth_common_slab", SYNTH_SCRIPT)


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def parse_slab(text: str) -> tuple[F, F]:
    left, right = text.strip()[1:-1].split(",", 1) if text.strip().startswith("[") else text.split(",", 1)
    return F(left), F(right)


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return "(" + ",".join(format_fraction(value) for value in selector) + ")"


def load_slabs(path: Path) -> dict[int, tuple[F, F]]:
    slabs: dict[int, tuple[F, F]] = {}
    with resolve(path).open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            raw = json.loads(raw_line)
            payload = raw.get("selected_result")
            if not payload or payload.get("slab") is None:
                continue
            serial = int(raw["serial"])
            slab = payload["slab"]
            if isinstance(slab, str):
                left, right = slab.strip()[1:-1].split(",", 1)
                slabs[serial] = (F(left), F(right))
            else:
                slabs[serial] = (F(str(slab[0])), F(str(slab[1])))
    return slabs


def result_payload(result: Any) -> str:
    slab = "None" if result.slab is None else f"[{format_fraction(result.slab[0])},{format_fraction(result.slab[1])}]"
    return (
        f"ok={result.ok} value={format_fraction(result.value)} vertex={result.vertex} "
        f"index={result.index} slab={slab} depth={result.depth} stats={result.stats}"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=synth.DEFAULT_ROWS)
    parser.add_argument("--source-slab-file", type=Path, default=DEFAULT_SOURCE_SLAB_FILE)
    parser.add_argument("--slab", type=parse_slab, default=None, help="override all source slabs, e.g. '[1/3,1/2]'")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--p1", type=F, default=F(1, 1000000))
    parser.add_argument("--p2", type=F, default=F(20000))
    parser.add_argument("--p3", type=F, default=F(20000))
    parser.add_argument("--p4", type=F, default=F(17808))
    parser.add_argument("--p5", type=F, default=F(1, 1000000))
    parser.add_argument("--max-depth", type=int, default=0)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    items = synth.load_probe_rows(rows_path, args.limit)
    slabs = load_slabs(args.source_slab_file)
    selector = (F(1), args.p1, args.p2, args.p3, args.p4, args.p5)
    ctx = synth.RSPRContext()
    rows: list[dict[str, Any]] = []
    counts: Counter[str] = Counter()
    for item in items:
        slab = args.slab if args.slab is not None else slabs.get(item.serial)
        if slab is None:
            rows.append({"serial": item.serial, "status": "missing_slab"})
            counts["missing_slab"] += 1
            continue
        result = ctx.frequency_positive(list(item.box), selector, max_depth=args.max_depth, initial_slabs=[slab])
        status = "fixed_slab_positive" if result.ok else "fixed_slab_residual"
        counts[status] += 1
        rows.append({"serial": item.serial, "status": status, "slab": slab, "result": result})

    out = resolve(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Fixed-Slab Common Selector Check\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This diagnostic checks one simple selector against the current fixed "
            "frequency slabs from the eight representative `w2` residual rows.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"source_slab_file: {args.source_slab_file}\n")
        if args.slab is not None:
            handle.write(f"override_slab: [{format_fraction(args.slab[0])},{format_fraction(args.slab[1])}]\n")
        handle.write(f"selector: {selector_text(selector)}\n")
        handle.write(f"max_depth: {args.max_depth}\n")
        handle.write("```\n\n")
        handle.write("## Counts\n\n```text\n")
        for key, count in counts.most_common():
            handle.write(f"{key}: {count}\n")
        handle.write("```\n\n")
        handle.write("## Row Ledger\n\n```text\n")
        for row in rows:
            if row["status"] == "missing_slab":
                handle.write(f"serial{row['serial']}: missing_slab\n")
                continue
            slab = row["slab"]
            handle.write(
                f"serial{row['serial']}: {row['status']} "
                f"slab=[{format_fraction(slab[0])},{format_fraction(slab[1])}] "
                f"{result_payload(row['result'])}\n"
            )
        handle.write("```\n")
    print(f"WROTE {out}")


if __name__ == "__main__":
    main()
