#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing as mp
import os
import re
import sys
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from rspr_bernstein import F, Poly, RSPRContext, bernstein_bounds, substitute_box


H = F(23, 1000)
ALPHA_LO = F(
    36913657988392450700556103962923703961214855501257929747520817,
    784637716923335095479473677900958302012794430558004314112000000,
)
ALPHA_HI = F(
    18456828994196225350278051981461851980607427750628964873760409,
    392318858461667547739736838950479151006397215279002157056000000,
)

SOURCE_SD12_DIGEST = "fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628"
TOTAL_SD13_COUNT = 11644348
TOTAL_SD13_DIGEST = "5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1"

SHARD_ID = "sd13-006"
SHARD_START = 10_000_001
SHARD_END = 11_644_348
SHARD_COUNT = 1_644_348
SHARD_DIGEST = "5b66a0ae60196fc2d9cdfbaeacd2b3203fe3e8b7e9fb791b4d15eb6f55a85f94"
SUPPORTED_FAMILY_COUNTS = {
    "AX_125__StrictStrictLoLoStrict": 1_089_344,
    "AX_13__StrictLoStrictLoLo": 22_672,
    "AX_234__LoStrictStrictStrictLo": 530_176,
    "AX_2__LoStrictLoLoLo": 224,
    "AX_5__LoLoLoLoStrict": 1_932,
}
U_BY_COORD = {1: F(15, 4), 2: F(15, 2), 3: F(15, 2), 4: F(15, 4), 5: F(3, 4)}


_ROWS: dict[str, Poly] | None = None
_SELECTED_MODE = "filter"


def delta2(coeffs: list[Poly]) -> Poly:
    a1, a2, a3, _a4, _a5 = coeffs
    return a1 * a2 - a3


def delta3(coeffs: list[Poly]) -> Poly:
    a1, a2, a3, a4, a5 = coeffs
    return a1 * a2 * a3 - (a1 ** 2) * a4 - (a3 ** 2) + a1 * a5


def delta4(ctx: RSPRContext, coeffs: list[Poly]) -> Poly:
    return ctx.delta4(coeffs)


def delta5(ctx: RSPRContext, coeffs: list[Poly]) -> Poly:
    a5 = coeffs[4]
    return a5 * ctx.delta4(coeffs)


def init_worker(selected_mode: str) -> None:
    global _ROWS, _SELECTED_MODE
    _SELECTED_MODE = selected_mode
    ctx = RSPRContext()
    k1 = ctx.vertices["k1"]
    k2 = ctx.vertices["k2"]
    _ROWS = {
        "S_23": F(2) * delta3(k2) - delta2(k2),
        "S_15": F(2) * delta5(ctx, k1) - delta4(ctx, k1),
        "k2_Delta4": delta4(ctx, k2),
    }


def parse_fraction(text: str) -> F:
    return F(text.strip())


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def family_from_line(line: str) -> str:
    return line.split("__SD", 1)[0]


def strict_coords_from_family(family: str) -> list[int]:
    mask = family.split("__", 1)[0]
    if not mask.startswith("AX_"):
        raise ValueError(f"unsupported family mask in line: {family}")
    return [int(ch) for ch in mask[3:]]


def last_bits_by_coord(label: str) -> dict[int, str]:
    out: dict[int, str] = {}
    for coord, bits in re.findall(r"h([1-5])N([01]*)", label):
        out[int(coord)] = bits
    return out


def q_interval_from_bits(bits: str) -> tuple[F, F]:
    denom = 2 ** (len(bits) + 1)
    numer = int(bits, 2) if bits else 0
    return F(numer, denom), F(numer + 1, denom)


def make_q_fields(bits_by_coord: dict[int, str], coords: list[int]) -> str:
    fields = []
    for coord in coords:
        lo, hi = q_interval_from_bits(bits_by_coord[coord])
        fields.append(f"h{coord}:q=[{format_fraction(lo)},{format_fraction(hi)}]")
    return "; ".join(fields)


def split_child_lines(line: str, stage: str) -> Iterable[str]:
    label, _sep, _fields = line.partition(" | ")
    family = family_from_line(label)
    coords = strict_coords_from_family(family)
    bits = last_bits_by_coord(label)
    if any(coord not in bits for coord in coords):
        raise ValueError(f"missing strict-coordinate bits in line: {line[:200]}")
    for child_bits_tuple in product("01", repeat=len(coords)):
        child_bits = dict(bits)
        for coord, bit in zip(coords, child_bits_tuple):
            child_bits[coord] = bits[coord] + bit
        suffix = "__" + stage + "__" + "_".join(f"h{coord}N{child_bits[coord]}" for coord in coords)
        yield f"{label}{suffix} | {make_q_fields(child_bits, coords)}"


def iter_restart_block(path: Path, heading: str) -> Iterable[str]:
    seen_heading = False
    in_block = False
    yielded_from_block = False
    with path.open("r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            if not seen_heading:
                if line.strip() == heading:
                    seen_heading = True
                continue
            if line.startswith("```"):
                if not in_block:
                    in_block = True
                    yielded_from_block = False
                    continue
                if yielded_from_block:
                    break
                in_block = False
                continue
            if in_block and line.startswith("AX_"):
                yielded_from_block = True
                yield line


def iter_sd13_shard(source: Path, limit: int | None = None) -> Iterable[tuple[int, str]]:
    produced = 0
    global_line = 0
    for sd12_line in iter_restart_block(source, "### SD12 Restart List"):
        for sd13_line in split_child_lines(sd12_line, "SD13"):
            global_line += 1
            if global_line < SHARD_START:
                continue
            if global_line > SHARD_END:
                return
            yield global_line, sd13_line
            produced += 1
            if limit is not None and produced >= limit:
                return


def lo_q_interval(coord: int) -> tuple[F, F]:
    upper = U_BY_COORD[coord]
    # q=(h-alpha)/(U-alpha), h in [0,H]. This is a conservative rational
    # enclosure over alpha in [ALPHA_LO,ALPHA_HI].
    lo = (F(0) - ALPHA_HI) / (upper - ALPHA_HI)
    hi = (H - ALPHA_LO) / (upper - ALPHA_LO)
    return lo, hi


def strict_h_interval(coord: int, q_interval: tuple[F, F]) -> tuple[F, F]:
    upper = U_BY_COORD[coord]
    q_lo, q_hi = q_interval
    left = q_lo * upper + (F(1) - q_lo) * ALPHA_LO
    right = q_hi * upper + (F(1) - q_hi) * ALPHA_HI
    return left, right


def intervals_for_supported_line(line: str) -> list[tuple[F, F]]:
    label, _sep, fields = line.partition(" | ")
    family = family_from_line(label)
    if family not in SUPPORTED_FAMILY_COUNTS:
        raise ValueError(f"{SHARD_ID} runner supports only {sorted(SUPPORTED_FAMILY_COUNTS)}; got {family}")
    strict_coords = set(strict_coords_from_family(family))
    q: dict[int, tuple[F, F]] = {}
    for coord, left, right in re.findall(r"h([1-5]):q=\[([^,\]]+),([^\]]+)\]", fields):
        q[int(coord)] = (parse_fraction(left), parse_fraction(right))
    for coord in strict_coords:
        if coord != 4 and coord not in q:
            raise ValueError(f"missing q interval h{coord} in line: {line[:200]}")
    q_intervals: dict[int, tuple[F, F]] = {}
    for coord in (1, 2, 3, 5):
        q_intervals[coord] = q[coord] if coord in strict_coords else lo_q_interval(coord)
    h4_interval = strict_h_interval(4, q[4]) if 4 in strict_coords else (F(0), H)
    return [
        (ALPHA_LO, ALPHA_HI),
        q_intervals[1],
        q_intervals[2],
        q_intervals[3],
        q_intervals[5],
        h4_interval,
        (F(0), F(1)),
    ]


def row_upper(row: Poly, intervals: list[tuple[F, F]]) -> tuple[F, tuple[int, ...], tuple[int, ...]]:
    power = substitute_box(row, intervals)
    degree = tuple(max((monom[i] for monom in power), default=0) for i in range(row.n))
    _lower, _lower_index, upper, upper_index = bernstein_bounds(power, degree)
    return upper, upper_index, degree


def row_interval_upper_float(row: Poly, intervals: list[tuple[F, F]]) -> float:
    bounds = [(float(left), float(right)) for left, right in intervals]
    total = 0.0
    for monom, coeff in row.t.items():
        value = float(coeff)
        for exponent, (left, right) in zip(monom, bounds):
            if exponent:
                value *= (right if value >= 0 else left) ** exponent
        total += value
    return total


def line_digest(lines: Iterable[str]) -> str:
    h = hashlib.sha256()
    for line in lines:
        h.update(line.encode("utf-8"))
        h.update(b"\n")
    return h.hexdigest()


@dataclass(frozen=True)
class TaskResult:
    global_line: int
    line: str
    family: str
    status: str
    cert: str
    children: int
    child_digest: str | None
    first_child: str | None
    last_child: str | None
    accepted_row: str | None
    upper: str | None
    upper_index: tuple[int, ...] | None
    degree: tuple[int, ...] | None
    checks_done: tuple[str, ...]
    filters_done: tuple[str, ...]


def classify_task(task: tuple[int, str]) -> TaskResult:
    if _ROWS is None:
        init_worker(_SELECTED_MODE)
    assert _ROWS is not None
    global_line, line = task
    family = family_from_line(line)
    intervals = intervals_for_supported_line(line)

    if _SELECTED_MODE == "exact":
        upper, index, degree = row_upper(_ROWS["S_23"], intervals)
        if upper <= 0:
            return TaskResult(
                global_line, line, family, "S_23_selected_empty",
                "S_23_exact_interval_upper_nonpositive", 0, None, None, None,
                "S_23", format_fraction(upper), index, degree,
                ("S_23",), (),
            )
        upper, index, degree = row_upper(_ROWS["S_15"], intervals)
        if upper <= 0:
            return TaskResult(
                global_line, line, family, "S_15_selected_empty",
                "S_15_exact_interval_upper_nonpositive", 0, None, None, None,
                "S_15", format_fraction(upper), index, degree,
                ("S_23", "S_15"), (),
            )
        filters_done: tuple[str, ...] = ()
    elif _SELECTED_MODE == "filter":
        filters: list[str] = []
        if row_interval_upper_float(_ROWS["S_23"], intervals) <= 0.0:
            filters.append("S_23")
            upper, index, degree = row_upper(_ROWS["S_23"], intervals)
            if upper <= 0:
                return TaskResult(
                    global_line, line, family, "S_23_selected_empty",
                    "S_23_exact_interval_upper_nonpositive", 0, None, None, None,
                    "S_23", format_fraction(upper), index, degree,
                    ("S_23",), tuple(filters),
                )
        if row_interval_upper_float(_ROWS["S_15"], intervals) <= 0.0:
            filters.append("S_15")
            upper, index, degree = row_upper(_ROWS["S_15"], intervals)
            if upper <= 0:
                return TaskResult(
                    global_line, line, family, "S_15_selected_empty",
                    "S_15_exact_interval_upper_nonpositive", 0, None, None, None,
                    "S_15", format_fraction(upper), index, degree,
                    ("S_15",), tuple(filters),
                )
        filters_done = tuple(filters)
    else:
        filters_done = ()

    run_k2_exact = _SELECTED_MODE in {"exact", "skip"} or row_interval_upper_float(_ROWS["k2_Delta4"], intervals) <= 0.0
    if _SELECTED_MODE == "filter" and run_k2_exact:
        filters_done = filters_done + ("k2_Delta4",)
    if run_k2_exact:
        upper, index, degree = row_upper(_ROWS["k2_Delta4"], intervals)
        if upper <= 0:
            checks = ("k2_Delta4",) if _SELECTED_MODE in {"skip", "filter"} else ("S_23", "S_15", "k2_Delta4")
            return TaskResult(
                global_line, line, family, "Hurwitz_empty",
                "k2_Delta4_exact_interval_upper_nonpositive", 0, None, None, None,
                "k2_Delta4", format_fraction(upper), index, degree,
                checks, filters_done,
            )

    children = list(split_child_lines(line, "SD14"))
    if _SELECTED_MODE == "exact":
        checks = ("S_23", "S_15", "k2_Delta4")
    elif _SELECTED_MODE == "skip":
        checks = ("k2_Delta4",)
    else:
        checks = ("k2_Delta4",) if run_k2_exact else ()
    return TaskResult(
        global_line, line, family, "subdivided", "SD14_strict_coordinate_halving",
        len(children), line_digest(children), children[0], children[-1],
        None, None, None, None, checks, filters_done,
    )


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def status_line(result: TaskResult) -> str:
    extra = ""
    if result.child_digest is not None:
        extra = f" | child_digest={result.child_digest}"
    return (
        f"{result.line} | status={result.status} | cert={result.cert} | "
        f"children={result.children}{extra}"
    )


def process_results(args: argparse.Namespace) -> dict[str, object]:
    source = ROOT / "routes" / "routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md"
    t0 = time.time()
    source_hash = sha256_file(source) if args.source_hash else "not_computed"
    t1 = time.time()

    shard_hash = hashlib.sha256()
    status_hash = hashlib.sha256()
    empty_hash = hashlib.sha256()
    subdiv_hash = hashlib.sha256()
    new_sd14_hash = hashlib.sha256()

    counts = Counter()
    family_counts = Counter()
    row_counts = Counter()
    exact_checks = Counter()
    filter_candidates = Counter()
    upper_samples: dict[str, dict[str, object]] = {}
    first_line = last_line = None
    first_child = last_child = None
    new_sd14_count = 0
    run_rows: list[tuple[int, int, str]] = []
    current_run_status: str | None = None
    current_run_start: int | None = None
    current_run_end: int | None = None

    rows_handle = None
    if args.rows_jsonl:
        rows_path = Path(args.rows_jsonl)
        rows_path.parent.mkdir(parents=True, exist_ok=True)
        rows_handle = rows_path.open("w", encoding="utf-8")

    def consume(result: TaskResult) -> None:
        nonlocal first_line, last_line, first_child, last_child
        nonlocal new_sd14_count
        nonlocal current_run_status, current_run_start, current_run_end
        line_bytes = result.line.encode("utf-8")
        shard_hash.update(line_bytes)
        shard_hash.update(b"\n")
        sline = status_line(result)
        status_hash.update(sline.encode("utf-8"))
        status_hash.update(b"\n")
        if result.status == "subdivided":
            new_sd14_count += result.children
            subdiv_hash.update(sline.encode("utf-8"))
            subdiv_hash.update(b"\n")
            for child in split_child_lines(result.line, "SD14"):
                new_sd14_hash.update(child.encode("utf-8"))
                new_sd14_hash.update(b"\n")
            if first_child is None:
                first_child = result.first_child
            last_child = result.last_child
        else:
            empty_hash.update(sline.encode("utf-8"))
            empty_hash.update(b"\n")

        if first_line is None:
            first_line = result.line
        last_line = result.line
        counts[result.status] += 1
        family_counts[result.family] += 1
        if result.accepted_row:
            row_counts[result.accepted_row] += 1
            upper_samples.setdefault(
                result.accepted_row,
                {
                    "global_line": result.global_line,
                    "upper": result.upper,
                    "upper_index": result.upper_index,
                    "degree": result.degree,
                },
            )
        for row_name in result.checks_done:
            exact_checks[row_name] += 1
        for row_name in result.filters_done:
            filter_candidates[row_name] += 1

        if current_run_status is None:
            current_run_status = result.status
            current_run_start = current_run_end = result.global_line
        elif result.status == current_run_status and current_run_end is not None and result.global_line == current_run_end + 1:
            current_run_end = result.global_line
        else:
            assert current_run_start is not None and current_run_end is not None
            run_rows.append((current_run_start, current_run_end, current_run_status))
            current_run_status = result.status
            current_run_start = current_run_end = result.global_line

        if rows_handle is not None:
            rows_handle.write(json.dumps({
                "global_line": result.global_line,
                "status": result.status,
                "cert": result.cert,
                "children": result.children,
                "child_digest": result.child_digest,
                "accepted_row": result.accepted_row,
                "upper": result.upper,
                "upper_index": result.upper_index,
                "degree": result.degree,
                "checks_done": result.checks_done,
                "filters_done": result.filters_done,
                "line": result.line,
            }, sort_keys=True) + "\n")

    iterator = iter_sd13_shard(source, args.limit)
    processed = 0
    if args.workers <= 1:
        init_worker(args.selected_mode)
        for task in iterator:
            consume(classify_task(task))
            processed += 1
            if args.progress_every and processed % args.progress_every == 0:
                print(f"[progress] processed={processed} elapsed={time.time() - t1:.1f}s", file=sys.stderr, flush=True)
    else:
        with mp.Pool(args.workers, initializer=init_worker, initargs=(args.selected_mode,)) as pool:
            for result in pool.imap(classify_task, iterator, chunksize=args.chunksize):
                consume(result)
                processed += 1
                if args.progress_every and processed % args.progress_every == 0:
                    print(f"[progress] processed={processed} elapsed={time.time() - t1:.1f}s", file=sys.stderr, flush=True)

    if rows_handle is not None:
        rows_handle.close()

    if current_run_status is not None:
        assert current_run_start is not None and current_run_end is not None
        run_rows.append((current_run_start, current_run_end, current_run_status))

    elapsed = time.time() - t0
    source_hash_elapsed = t1 - t0
    partial = args.limit is not None and processed < SHARD_COUNT
    return {
        "packet_id": "routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_6_batch_server",
        "shard_id": SHARD_ID,
        "partial_smoke": int(partial),
        "processed_line_range": f"{SHARD_START}-{SHARD_START + processed - 1}" if processed else "empty",
        "input_count": processed,
        "expected_count": SHARD_COUNT,
        "source_file_sha256": source_hash,
        "source_file_hash_elapsed_seconds": round(source_hash_elapsed, 3),
        "source_sd12_digest_from_rank380": SOURCE_SD12_DIGEST,
        "total_sd13_count_from_manifest": TOTAL_SD13_COUNT,
        "total_sd13_digest_from_manifest": TOTAL_SD13_DIGEST,
        "assigned_shard_digest_expected": SHARD_DIGEST,
        "assigned_shard_digest_reconstructed": shard_hash.hexdigest(),
        "assigned_shard_digest_confirmed": int((not partial) and shard_hash.hexdigest() == SHARD_DIGEST),
        "first_input_sd13_line": first_line,
        "last_input_sd13_line": last_line,
        "input_family_counts": dict(family_counts),
        "expected_family_counts": dict(SUPPORTED_FAMILY_COUNTS),
        "selected_mode": args.selected_mode,
        "S_23_selected_empty": counts["S_23_selected_empty"],
        "S_15_selected_empty": counts["S_15_selected_empty"],
        "Hurwitz_empty": counts["Hurwitz_empty"],
        "subdivided": counts["subdivided"],
        "still_pending": 0,
        "new_SD14_children_expected": new_sd14_count,
        "new_SD14_children_pending": new_sd14_count,
        "first_new_sd14_line": first_child,
        "last_new_sd14_line": last_child,
        "aggregate_new_SD14_digest_sha256": new_sd14_hash.hexdigest(),
        "status_table_digest_sha256": status_hash.hexdigest(),
        "empty_status_digest_sha256": empty_hash.hexdigest(),
        "subdivided_status_digest_sha256": subdiv_hash.hexdigest(),
        "status_run_ledger_digest_sha256": line_digest(
            f"{start}-{end} {status}" for start, end, status in run_rows
        ),
        "status_run_ledger_rows": len(run_rows),
        "status_run_ledger_first_rows": [f"{start}-{end} {status}" for start, end, status in run_rows[:12]],
        "accepted_row_counts": dict(row_counts),
        "exact_checks": dict(exact_checks),
        "filter_candidates": dict(filter_candidates),
        "upper_samples": upper_samples,
        "elapsed_seconds": round(elapsed, 3),
        "workers": args.workers,
        "chunksize": args.chunksize,
        "rows_jsonl": args.rows_jsonl or "not_written",
    }


def write_report(summary: dict[str, object], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        handle.write("# Computation Packet\n\n")
        handle.write("Classification: `local-finite-computation-packet`.\n\n")
        handle.write("This packet processes rank-386 taxonomy-seed SD13 shard `sd13-006` only. It is not a proof, not global alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a counterexample, and not branch exhaustion.\n\n")
        handle.write("## Scope\n\n")
        handle.write("```text\n")
        for key in [
            "packet_id",
            "shard_id",
            "partial_smoke",
            "processed_line_range",
            "input_count",
            "expected_count",
            "selected_mode",
            "workers",
            "chunksize",
            "elapsed_seconds",
        ]:
            handle.write(f"{key}: {summary[key]}\n")
        handle.write("```\n\n")
        handle.write("## Shard Reconstruction\n\n")
        handle.write("```text\n")
        for key in [
            "source_file_sha256",
            "source_file_hash_elapsed_seconds",
            "source_sd12_digest_from_rank380",
            "total_sd13_count_from_manifest",
            "total_sd13_digest_from_manifest",
            "assigned_shard_digest_expected",
            "assigned_shard_digest_reconstructed",
            "assigned_shard_digest_confirmed",
        ]:
            handle.write(f"{key}: {summary[key]}\n")
        handle.write("```\n\n")
        handle.write("## Outcomes\n\n")
        handle.write("```text\n")
        for key in [
            "S_23_selected_empty",
            "S_15_selected_empty",
            "Hurwitz_empty",
            "subdivided",
            "still_pending",
            "new_SD14_children_expected",
            "new_SD14_children_pending",
            "status_table_digest_sha256",
            "empty_status_digest_sha256",
            "subdivided_status_digest_sha256",
            "aggregate_new_SD14_digest_sha256",
            "status_run_ledger_digest_sha256",
            "status_run_ledger_rows",
            "rows_jsonl",
        ]:
            handle.write(f"{key}: {summary[key]}\n")
        handle.write("```\n\n")
        handle.write("Input family counts:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["input_family_counts"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("Expected family counts from manifest:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["expected_family_counts"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("Accepted row counts:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["accepted_row_counts"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("Exact row checks:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["exact_checks"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("Filter candidates sent to exact replay:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["filter_candidates"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("Status run ledger first rows:\n\n")
        handle.write("```text\n")
        for row in summary["status_run_ledger_first_rows"]:
            handle.write(f"{row}\n")
        handle.write("```\n\n")
        handle.write("Upper-bound samples:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["upper_samples"], indent=2, sort_keys=True, default=str))
        handle.write("\n```\n\n")
        handle.write("First input SD13 line:\n\n")
        handle.write("```text\n")
        handle.write(str(summary["first_input_sd13_line"]) + "\n")
        handle.write("```\n\n")
        handle.write("Last input SD13 line:\n\n")
        handle.write("```text\n")
        handle.write(str(summary["last_input_sd13_line"]) + "\n")
        handle.write("```\n\n")
        handle.write("First new SD14 line:\n\n")
        handle.write("```text\n")
        handle.write(str(summary["first_new_sd14_line"]) + "\n")
        handle.write("```\n\n")
        handle.write("Last new SD14 line:\n\n")
        handle.write("```text\n")
        handle.write(str(summary["last_new_sd14_line"]) + "\n")
        handle.write("```\n\n")
        handle.write("## Conclusion Mapping\n\n")
        handle.write("```text\n")
        handle.write(f"DECLARED_RANK386_SD13_SHARD_SD13_006_PROCESSED={summary['input_count']}\n")
        handle.write(f"S_23_SELECTED_EMPTY={summary['S_23_selected_empty']}\n")
        handle.write(f"S_15_SELECTED_EMPTY={summary['S_15_selected_empty']}\n")
        handle.write(f"HURWITZ_EMPTY={summary['Hurwitz_empty']}\n")
        handle.write(f"SUBDIVIDED={summary['subdivided']}\n")
        handle.write(f"NEW_SD14_RESTARTABLE_CHILDREN={summary['new_SD14_children_expected']}\n")
        handle.write("DECLARED_SD13_PENDING_AFTER_REPLACEMENT=0\n")
        handle.write("```\n\n")
        if summary["partial_smoke"]:
            handle.write("SMOKE_DONE partial packet only; do not use as computation evidence.\n")
        else:
            handle.write("ALPHA_SD13_SHARD6_DONE\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", "1")))
    parser.add_argument("--chunksize", type=int, default=int(os.environ.get("CHUNKSIZE", "32")))
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--selected-mode", choices=["exact", "filter", "skip"], default=os.environ.get("SELECTED_MODE", "filter"))
    parser.add_argument("--progress-every", type=int, default=int(os.environ.get("PROGRESS_EVERY", "10000")))
    parser.add_argument("--rows-jsonl", default="")
    parser.add_argument("--source-hash", action="store_true", default=os.environ.get("SOURCE_HASH", "1") != "0")
    parser.add_argument("--output", type=Path, default=ROOT / "research_outputs" / "computation_alpha_sd13_shard6.md")
    args = parser.parse_args()

    if args.workers < 1:
        raise SystemExit("--workers must be positive")
    if args.chunksize < 1:
        raise SystemExit("--chunksize must be positive")

    summary = process_results(args)
    write_report(summary, args.output)
    print(f"wrote {args.output}")
    if summary["partial_smoke"]:
        print("SMOKE_DONE")
    else:
        print("ALPHA_SD13_SHARD6_DONE")


if __name__ == "__main__":
    main()
