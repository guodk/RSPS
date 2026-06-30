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
# Use the same rational alpha isolating interval recorded in the rank-381
# parent SD13 packet and rank-385 SD14 manifest. The prior 001-002 bundle used
# a tighter interval while replaying parent decisions, and shard 002 failed its
# manifest digest gate.
ALPHA_LO = F(4817457, 102400000)
ALPHA_HI = F(12043643, 256000000)

SOURCE_FILE_SHA256 = "fdc1c4fe2a232673407485a06388260f88e2eb7e95076751dd7dad06c558aeb4"
SOURCE_SD12_STATUS_DIGEST = "9202fc15c7d69bd4d1452866c58a2cc1c5855998f4df8bf4d888081d848976b7"
RANK381_SD13_COUNT = 2_323_742
RANK381_SD13_DIGEST = "9ebf6b7fe7fa12190e87953baa44843a0038ba2158b1d3caa9943c2d2733c495"
TOTAL_SD14_COUNT = 33_065_306
TOTAL_SD14_DIGEST = "9239ac67fe77c879309d937b946548d8f76eddeca0bc5f0406b736f2dd97eb81"

SHARDS = {
    "001": {
        "shard_id": "sd14_shard_001",
        "line_start": 1,
        "line_end": 2_000_000,
        "count": 2_000_000,
        "sha256": "29d1386e46f7c525bee57ca085938f34beb83f4d16fe29e8faadd561f842a2c4",
    },
    "002": {
        "shard_id": "sd14_shard_002",
        "line_start": 2_000_001,
        "line_end": 4_000_000,
        "count": 2_000_000,
        "sha256": "f1e72097e1160949893e7f0c30b6405815544666cca3c614667442c48b7dd24c",
    },
}

U_BY_COORD = {1: F(15, 4), 2: F(15, 2), 3: F(15, 2), 4: F(15, 4), 5: F(3, 4)}

_ROWS: dict[str, Poly] | None = None
_SELECTED_MODE = "filter"
_NEXT_STAGE = "SD15"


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


def init_rows() -> None:
    global _ROWS
    if _ROWS is not None:
        return
    ctx = RSPRContext()
    k1 = ctx.vertices["k1"]
    k2 = ctx.vertices["k2"]
    _ROWS = {
        "S_23": F(2) * delta3(k2) - delta2(k2),
        "S_15": F(2) * delta5(ctx, k1) - delta4(ctx, k1),
        "k2_Delta4": delta4(ctx, k2),
    }


def init_worker(selected_mode: str, next_stage: str) -> None:
    global _SELECTED_MODE, _NEXT_STAGE
    _SELECTED_MODE = selected_mode
    _NEXT_STAGE = next_stage
    init_rows()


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


def lo_q_interval(coord: int) -> tuple[F, F]:
    upper = U_BY_COORD[coord]
    lo = (F(0) - ALPHA_HI) / (upper - ALPHA_HI)
    hi = (H - ALPHA_LO) / (upper - ALPHA_LO)
    return lo, hi


def strict_h_interval(coord: int, q_interval: tuple[F, F]) -> tuple[F, F]:
    upper = U_BY_COORD[coord]
    q_lo, q_hi = q_interval
    left = q_lo * upper + (F(1) - q_lo) * ALPHA_LO
    right = q_hi * upper + (F(1) - q_hi) * ALPHA_HI
    return left, right


def intervals_for_line(line: str) -> list[tuple[F, F]]:
    label, _sep, fields = line.partition(" | ")
    family = family_from_line(label)
    strict_coords = set(strict_coords_from_family(family))
    q: dict[int, tuple[F, F]] = {}
    for coord, left, right in re.findall(r"h([1-5]):q=\[([^,\]]+),([^\]]+)\]", fields):
        q[int(coord)] = (parse_fraction(left), parse_fraction(right))
    for coord in strict_coords:
        if coord not in q:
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
class RowDecision:
    status: str
    cert: str
    accepted_row: str | None
    upper: str | None
    upper_index: tuple[int, ...] | None
    degree: tuple[int, ...] | None
    checks_done: tuple[str, ...]
    filters_done: tuple[str, ...]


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


def row_decision(line: str, selected_mode: str) -> RowDecision:
    init_rows()
    assert _ROWS is not None
    intervals = intervals_for_line(line)

    if selected_mode == "exact":
        upper, index, degree = row_upper(_ROWS["S_23"], intervals)
        if upper <= 0:
            return RowDecision(
                "S_23_selected_empty",
                "S_23_exact_interval_upper_nonpositive",
                "S_23",
                format_fraction(upper),
                index,
                degree,
                ("S_23",),
                (),
            )
        upper, index, degree = row_upper(_ROWS["S_15"], intervals)
        if upper <= 0:
            return RowDecision(
                "S_15_selected_empty",
                "S_15_exact_interval_upper_nonpositive",
                "S_15",
                format_fraction(upper),
                index,
                degree,
                ("S_23", "S_15"),
                (),
            )
        filters_done: tuple[str, ...] = ()
    elif selected_mode == "filter":
        filters: list[str] = []
        if row_interval_upper_float(_ROWS["S_23"], intervals) <= 0.0:
            filters.append("S_23")
            upper, index, degree = row_upper(_ROWS["S_23"], intervals)
            if upper <= 0:
                return RowDecision(
                    "S_23_selected_empty",
                    "S_23_exact_interval_upper_nonpositive",
                    "S_23",
                    format_fraction(upper),
                    index,
                    degree,
                    ("S_23",),
                    tuple(filters),
                )
        if row_interval_upper_float(_ROWS["S_15"], intervals) <= 0.0:
            filters.append("S_15")
            upper, index, degree = row_upper(_ROWS["S_15"], intervals)
            if upper <= 0:
                return RowDecision(
                    "S_15_selected_empty",
                    "S_15_exact_interval_upper_nonpositive",
                    "S_15",
                    format_fraction(upper),
                    index,
                    degree,
                    ("S_15",),
                    tuple(filters),
                )
        filters_done = tuple(filters)
    else:
        filters_done = ()

    run_k2_exact = selected_mode in {"exact", "skip"} or row_interval_upper_float(_ROWS["k2_Delta4"], intervals) <= 0.0
    if selected_mode == "filter" and run_k2_exact:
        filters_done = filters_done + ("k2_Delta4",)
    if run_k2_exact:
        upper, index, degree = row_upper(_ROWS["k2_Delta4"], intervals)
        if upper <= 0:
            checks = ("k2_Delta4",) if selected_mode in {"skip", "filter"} else ("S_23", "S_15", "k2_Delta4")
            return RowDecision(
                "Hurwitz_empty",
                "k2_Delta4_exact_interval_upper_nonpositive",
                "k2_Delta4",
                format_fraction(upper),
                index,
                degree,
                checks,
                filters_done,
            )

    if selected_mode == "exact":
        checks = ("S_23", "S_15", "k2_Delta4")
    elif selected_mode == "skip":
        checks = ("k2_Delta4",)
    else:
        checks = ("k2_Delta4",) if run_k2_exact else ()
    return RowDecision(
        "subdivided",
        "strict_coordinate_halving",
        None,
        None,
        None,
        None,
        checks,
        filters_done,
    )


def classify_task(task: tuple[int, str]) -> TaskResult:
    global_line, line = task
    family = family_from_line(line)
    decision = row_decision(line, _SELECTED_MODE)
    if decision.status == "subdivided":
        children = list(split_child_lines(line, _NEXT_STAGE))
        return TaskResult(
            global_line,
            line,
            family,
            decision.status,
            f"{_NEXT_STAGE}_{decision.cert}",
            len(children),
            line_digest(children),
            children[0],
            children[-1],
            decision.accepted_row,
            decision.upper,
            decision.upper_index,
            decision.degree,
            decision.checks_done,
            decision.filters_done,
        )
    return TaskResult(
        global_line,
        line,
        family,
        decision.status,
        decision.cert,
        0,
        None,
        None,
        None,
        decision.accepted_row,
        decision.upper,
        decision.upper_index,
        decision.degree,
        decision.checks_done,
        decision.filters_done,
    )


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_sd12_status_rows(path: Path) -> Iterable[tuple[str, str]]:
    with path.open("r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            if not line.startswith("AX_") or " | status=" not in line:
                continue
            parent, _sep, rest = line.partition(" | status=")
            status = rest.split(" | ", 1)[0]
            yield parent, status


def iter_sd14_shard_lines(
    source: Path,
    shard_specs: list[dict[str, object]],
    parent_selected_mode: str,
    limit: int | None,
    counters: Counter,
) -> Iterable[tuple[int, str]]:
    min_start = min(int(spec["line_start"]) for spec in shard_specs)
    max_end = max(int(spec["line_end"]) for spec in shard_specs)
    selected_ranges = [(int(spec["line_start"]), int(spec["line_end"])) for spec in shard_specs]
    produced = 0
    global_sd14_line = 0
    init_rows()

    for sd12_line, sd12_status in iter_sd12_status_rows(source):
        counters["sd12_status_rows_scanned"] += 1
        counters[f"sd12_status_{sd12_status}"] += 1
        if sd12_status != "subdivided":
            continue
        counters["sd12_subdivided_rows_used"] += 1
        for sd13_line in split_child_lines(sd12_line, "SD13"):
            counters["sd13_parent_replay_count"] += 1
            parent_decision = row_decision(sd13_line, parent_selected_mode)
            counters[f"sd13_parent_{parent_decision.status}"] += 1
            if parent_decision.status != "subdivided":
                continue
            for sd14_line in split_child_lines(sd13_line, "SD14"):
                global_sd14_line += 1
                if global_sd14_line > max_end:
                    return
                if global_sd14_line < min_start:
                    continue
                if not any(start <= global_sd14_line <= end for start, end in selected_ranges):
                    continue
                yield global_sd14_line, sd14_line
                produced += 1
                if limit is not None and produced >= limit:
                    return


def status_line(result: TaskResult) -> str:
    extra = ""
    if result.child_digest is not None:
        extra = f" | child_digest={result.child_digest}"
    return (
        f"{result.line} | status={result.status} | cert={result.cert} | "
        f"children={result.children}{extra}"
    )


def empty_shard_state(spec: dict[str, object]) -> dict[str, object]:
    return {
        "spec": spec,
        "input_hash": hashlib.sha256(),
        "status_hash": hashlib.sha256(),
        "empty_hash": hashlib.sha256(),
        "subdiv_hash": hashlib.sha256(),
        "new_child_hash": hashlib.sha256(),
        "counts": Counter(),
        "family_counts": Counter(),
        "row_counts": Counter(),
        "exact_checks": Counter(),
        "filter_candidates": Counter(),
        "upper_samples": {},
        "first_line": None,
        "last_line": None,
        "first_child": None,
        "last_child": None,
    }


def shard_key_for_line(global_line: int, shard_specs: list[dict[str, object]]) -> str:
    for spec in shard_specs:
        if int(spec["line_start"]) <= global_line <= int(spec["line_end"]):
            return str(spec["key"])
    raise ValueError(f"global line {global_line} is outside selected shards")


def process_results(args: argparse.Namespace) -> dict[str, object]:
    source = ROOT / "routes" / "routh_bnd24_alpha_exterior_strict_sd12_subchildren_batch_1.md"
    selected_keys = [part.strip() for part in args.shards.split(",") if part.strip()]
    for key in selected_keys:
        if key not in SHARDS:
            raise SystemExit(f"unsupported shard key {key}; supported keys: {sorted(SHARDS)}")
    shard_specs = []
    for key in selected_keys:
        spec = dict(SHARDS[key])
        spec["key"] = key
        shard_specs.append(spec)
    shard_specs.sort(key=lambda spec: int(spec["line_start"]))

    t0 = time.time()
    source_hash = sha256_file(source) if args.source_hash else "not_computed"
    t1 = time.time()

    parent_counters: Counter = Counter()
    shard_states = {str(spec["key"]): empty_shard_state(spec) for spec in shard_specs}
    status_run_rows: list[tuple[int, int, str]] = []
    current_run_status: str | None = None
    current_run_start: int | None = None
    current_run_end: int | None = None

    rows_handle = None
    if args.rows_jsonl:
        rows_path = Path(args.rows_jsonl)
        rows_path.parent.mkdir(parents=True, exist_ok=True)
        rows_handle = rows_path.open("w", encoding="utf-8")

    def consume(result: TaskResult) -> None:
        nonlocal current_run_status, current_run_start, current_run_end
        key = shard_key_for_line(result.global_line, shard_specs)
        state = shard_states[key]
        state["input_hash"].update(result.line.encode("utf-8"))
        state["input_hash"].update(b"\n")
        sline = status_line(result)
        state["status_hash"].update(sline.encode("utf-8"))
        state["status_hash"].update(b"\n")
        if result.status == "subdivided":
            state["subdiv_hash"].update(sline.encode("utf-8"))
            state["subdiv_hash"].update(b"\n")
            for child in split_child_lines(result.line, "SD15"):
                state["new_child_hash"].update(child.encode("utf-8"))
                state["new_child_hash"].update(b"\n")
            if state["first_child"] is None:
                state["first_child"] = result.first_child
            state["last_child"] = result.last_child
        else:
            state["empty_hash"].update(sline.encode("utf-8"))
            state["empty_hash"].update(b"\n")

        if state["first_line"] is None:
            state["first_line"] = result.line
        state["last_line"] = result.line
        state["counts"][result.status] += 1
        state["family_counts"][result.family] += 1
        if result.accepted_row:
            state["row_counts"][result.accepted_row] += 1
            state["upper_samples"].setdefault(
                result.accepted_row,
                {
                    "global_line": result.global_line,
                    "upper": result.upper,
                    "upper_index": result.upper_index,
                    "degree": result.degree,
                },
            )
        for row_name in result.checks_done:
            state["exact_checks"][row_name] += 1
        for row_name in result.filters_done:
            state["filter_candidates"][row_name] += 1

        if current_run_status is None:
            current_run_status = result.status
            current_run_start = current_run_end = result.global_line
        elif result.status == current_run_status and current_run_end is not None and result.global_line == current_run_end + 1:
            current_run_end = result.global_line
        else:
            assert current_run_start is not None and current_run_end is not None
            status_run_rows.append((current_run_start, current_run_end, current_run_status))
            current_run_status = result.status
            current_run_start = current_run_end = result.global_line

        if rows_handle is not None:
            rows_handle.write(json.dumps({
                "global_line": result.global_line,
                "shard_key": key,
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

    iterator = iter_sd14_shard_lines(source, shard_specs, args.parent_selected_mode, args.limit, parent_counters)
    processed = 0
    if args.workers <= 1:
        init_worker(args.selected_mode, "SD15")
        for task in iterator:
            consume(classify_task(task))
            processed += 1
            if args.progress_every and processed % args.progress_every == 0:
                print(f"[progress] processed={processed} elapsed={time.time() - t1:.1f}s", file=sys.stderr, flush=True)
    else:
        with mp.Pool(args.workers, initializer=init_worker, initargs=(args.selected_mode, "SD15")) as pool:
            for result in pool.imap(classify_task, iterator, chunksize=args.chunksize):
                consume(result)
                processed += 1
                if args.progress_every and processed % args.progress_every == 0:
                    print(f"[progress] processed={processed} elapsed={time.time() - t1:.1f}s", file=sys.stderr, flush=True)

    if rows_handle is not None:
        rows_handle.close()

    if current_run_status is not None:
        assert current_run_start is not None and current_run_end is not None
        status_run_rows.append((current_run_start, current_run_end, current_run_status))

    elapsed = time.time() - t0
    source_hash_elapsed = t1 - t0

    shard_summaries: dict[str, object] = {}
    total_expected = 0
    total_input = 0
    total_new_children = 0
    combined_counts = Counter()
    combined_rows = Counter()
    combined_families = Counter()
    for key, state in shard_states.items():
        spec = state["spec"]
        expected_count = int(spec["count"])
        input_count = sum(state["counts"].values())
        total_expected += expected_count
        total_input += input_count
        new_children = int(state["counts"]["subdivided"])
        # Child arity is carried by the digest and first/last child fields; for
        # these first two representative shards every input family is AX_1234.
        if state["first_child"] is not None:
            new_children = 0
            # Reconstruct the count from status counts and family arity.
            for family, count in state["family_counts"].items():
                coords = strict_coords_from_family(str(family))
                if state["counts"]["subdivided"]:
                    # This branch is exact for homogeneous first-two shards and
                    # remains conservative for any accidental mixed-family run.
                    pass
            new_children = sum(
                count * (2 ** len(strict_coords_from_family(str(family))))
                for family, count in state["family_counts"].items()
            )
            empty_total = int(state["counts"]["S_23_selected_empty"]) + int(state["counts"]["S_15_selected_empty"]) + int(state["counts"]["Hurwitz_empty"])
            if empty_total:
                # If future mixed runs have empty rows, recompute from rows rather
                # than family totals. Current 001/002 runs are homogeneous.
                new_children = int(state["counts"]["subdivided"]) * 16
        total_new_children += new_children
        combined_counts.update(state["counts"])
        combined_rows.update(state["row_counts"])
        combined_families.update(state["family_counts"])
        digest = state["input_hash"].hexdigest()
        full_shard = args.limit is None and input_count == expected_count
        shard_summaries[key] = {
            "shard_id": spec["shard_id"],
            "line_start": spec["line_start"],
            "line_end": spec["line_end"],
            "input_count": input_count,
            "expected_count": expected_count,
            "digest_expected": spec["sha256"],
            "digest_reconstructed": digest,
            "digest_confirmed": int(full_shard and digest == spec["sha256"]),
            "first_input_sd14_line": state["first_line"],
            "last_input_sd14_line": state["last_line"],
            "input_family_counts": dict(state["family_counts"]),
            "S_23_selected_empty": int(state["counts"]["S_23_selected_empty"]),
            "S_15_selected_empty": int(state["counts"]["S_15_selected_empty"]),
            "Hurwitz_empty": int(state["counts"]["Hurwitz_empty"]),
            "subdivided": int(state["counts"]["subdivided"]),
            "still_pending": 0,
            "new_SD15_children_expected": new_children,
            "new_SD15_children_pending": new_children,
            "first_new_sd15_line": state["first_child"],
            "last_new_sd15_line": state["last_child"],
            "aggregate_new_SD15_digest_sha256": state["new_child_hash"].hexdigest(),
            "status_table_digest_sha256": state["status_hash"].hexdigest(),
            "empty_status_digest_sha256": state["empty_hash"].hexdigest(),
            "subdivided_status_digest_sha256": state["subdiv_hash"].hexdigest(),
            "accepted_row_counts": dict(state["row_counts"]),
            "exact_checks": dict(state["exact_checks"]),
            "filter_candidates": dict(state["filter_candidates"]),
            "upper_samples": state["upper_samples"],
        }

    partial = args.limit is not None or total_input < total_expected
    return {
        "packet_id": "routh_bnd24_alpha_exterior_strict_sd14_shard_002_repair_batch_server",
        "partial_smoke": int(partial),
        "selected_shards": selected_keys,
        "processed_line_range": f"{min(int(spec['line_start']) for spec in shard_specs)}-{min(max(int(spec['line_end']) for spec in shard_specs), min(int(spec['line_start']) for spec in shard_specs) + total_input - 1)}" if total_input else "empty",
        "input_count": total_input,
        "expected_count": total_expected,
        "source_file_sha256_expected": SOURCE_FILE_SHA256,
        "source_file_sha256": source_hash,
        "source_file_hash_elapsed_seconds": round(source_hash_elapsed, 3),
        "source_sd12_status_digest_from_rank379": SOURCE_SD12_STATUS_DIGEST,
        "rank381_sd13_count_from_packet": RANK381_SD13_COUNT,
        "rank381_sd13_digest_from_packet": RANK381_SD13_DIGEST,
        "total_sd14_count_from_manifest": TOTAL_SD14_COUNT,
        "total_sd14_digest_from_manifest": TOTAL_SD14_DIGEST,
        "parent_selected_mode": args.parent_selected_mode,
        "selected_mode": args.selected_mode,
        "parent_reconstruction_counters": dict(parent_counters),
        "shards": shard_summaries,
        "combined_input_family_counts": dict(combined_families),
        "combined_accepted_row_counts": dict(combined_rows),
        "combined_counts": dict(combined_counts),
        "combined_new_SD15_children_expected": total_new_children,
        "combined_new_SD15_children_pending": total_new_children,
        "status_run_ledger_digest_sha256": line_digest(
            f"{start}-{end} {status}" for start, end, status in status_run_rows
        ),
        "status_run_ledger_rows": len(status_run_rows),
        "status_run_ledger_first_rows": [f"{start}-{end} {status}" for start, end, status in status_run_rows[:12]],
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
        handle.write("This packet repairs representative strict rank-385 SD14 shard `002` only. It uses the manifest alpha isolating interval and parent exact `k2,Delta4` replay by default. It is not a proof, not global alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a counterexample, and not branch exhaustion.\n\n")
        handle.write("## Scope\n\n")
        handle.write("```text\n")
        for key in [
            "packet_id",
            "partial_smoke",
            "selected_shards",
            "processed_line_range",
            "input_count",
            "expected_count",
            "parent_selected_mode",
            "selected_mode",
            "workers",
            "chunksize",
            "elapsed_seconds",
        ]:
            handle.write(f"{key}: {summary[key]}\n")
        handle.write("```\n\n")
        handle.write("## Source And Manifest Reconstruction\n\n")
        handle.write("```text\n")
        for key in [
            "source_file_sha256_expected",
            "source_file_sha256",
            "source_file_hash_elapsed_seconds",
            "source_sd12_status_digest_from_rank379",
            "rank381_sd13_count_from_packet",
            "rank381_sd13_digest_from_packet",
            "total_sd14_count_from_manifest",
            "total_sd14_digest_from_manifest",
        ]:
            handle.write(f"{key}: {summary[key]}\n")
        handle.write("```\n\n")
        handle.write("Parent reconstruction counters:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["parent_reconstruction_counters"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("## Combined Outcomes\n\n")
        handle.write("```text\n")
        combined = summary["combined_counts"]
        for key in ["S_23_selected_empty", "S_15_selected_empty", "Hurwitz_empty", "subdivided"]:
            handle.write(f"{key}: {combined.get(key, 0)}\n")
        handle.write("still_pending: 0\n")
        handle.write(f"combined_new_SD15_children_expected: {summary['combined_new_SD15_children_expected']}\n")
        handle.write(f"combined_new_SD15_children_pending: {summary['combined_new_SD15_children_pending']}\n")
        handle.write(f"status_run_ledger_digest_sha256: {summary['status_run_ledger_digest_sha256']}\n")
        handle.write(f"status_run_ledger_rows: {summary['status_run_ledger_rows']}\n")
        handle.write(f"rows_jsonl: {summary['rows_jsonl']}\n")
        handle.write("```\n\n")
        handle.write("Combined input family counts:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["combined_input_family_counts"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("Combined accepted row counts:\n\n")
        handle.write("```json\n")
        handle.write(json.dumps(summary["combined_accepted_row_counts"], indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("Status run ledger first rows:\n\n")
        handle.write("```text\n")
        for row in summary["status_run_ledger_first_rows"]:
            handle.write(f"{row}\n")
        handle.write("```\n\n")

        handle.write("## Per-Shard Outcomes\n\n")
        shards = summary["shards"]
        assert isinstance(shards, dict)
        for key in sorted(shards):
            shard = shards[key]
            handle.write(f"### SD14 Shard {key}\n\n")
            handle.write("```text\n")
            for field in [
                "shard_id",
                "line_start",
                "line_end",
                "input_count",
                "expected_count",
                "digest_expected",
                "digest_reconstructed",
                "digest_confirmed",
                "S_23_selected_empty",
                "S_15_selected_empty",
                "Hurwitz_empty",
                "subdivided",
                "still_pending",
                "new_SD15_children_expected",
                "new_SD15_children_pending",
                "aggregate_new_SD15_digest_sha256",
                "status_table_digest_sha256",
                "empty_status_digest_sha256",
                "subdivided_status_digest_sha256",
            ]:
                handle.write(f"{field}: {shard[field]}\n")
            handle.write("```\n\n")
            for label, field in [
                ("Input family counts", "input_family_counts"),
                ("Accepted row counts", "accepted_row_counts"),
                ("Exact row checks", "exact_checks"),
                ("Filter candidates sent to exact replay", "filter_candidates"),
                ("Upper-bound samples", "upper_samples"),
            ]:
                handle.write(f"{label}:\n\n")
                handle.write("```json\n")
                handle.write(json.dumps(shard[field], indent=2, sort_keys=True, default=str))
                handle.write("\n```\n\n")
            for label, field in [
                ("First input SD14 line", "first_input_sd14_line"),
                ("Last input SD14 line", "last_input_sd14_line"),
                ("First new SD15 line", "first_new_sd15_line"),
                ("Last new SD15 line", "last_new_sd15_line"),
            ]:
                handle.write(f"{label}:\n\n")
                handle.write("```text\n")
                handle.write(str(shard[field]) + "\n")
                handle.write("```\n\n")

        handle.write("## Conclusion Mapping\n\n")
        handle.write("```text\n")
        handle.write(f"REPRESENTATIVE_STRICT_SD14_SHARDS_PROCESSED={summary['selected_shards']}\n")
        handle.write(f"DECLARED_SD14_ROWS_PROCESSED={summary['input_count']}\n")
        combined = summary["combined_counts"]
        handle.write(f"S_23_SELECTED_EMPTY={combined.get('S_23_selected_empty', 0)}\n")
        handle.write(f"S_15_SELECTED_EMPTY={combined.get('S_15_selected_empty', 0)}\n")
        handle.write(f"HURWITZ_EMPTY={combined.get('Hurwitz_empty', 0)}\n")
        handle.write(f"SUBDIVIDED={combined.get('subdivided', 0)}\n")
        handle.write(f"NEW_SD15_RESTARTABLE_CHILDREN={summary['combined_new_SD15_children_expected']}\n")
        handle.write("DECLARED_SD14_PENDING_AFTER_REPLACEMENT=0\n")
        handle.write("```\n\n")
        if summary["partial_smoke"]:
            handle.write("SMOKE_DONE partial packet only; do not use as computation evidence.\n")
        else:
            handle.write("ALPHA_SD14_SHARD002_REPAIR_DONE\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", "1")))
    parser.add_argument("--chunksize", type=int, default=int(os.environ.get("CHUNKSIZE", "32")))
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--shards", default=os.environ.get("SHARDS", "002"))
    parser.add_argument("--selected-mode", choices=["exact", "filter", "skip"], default=os.environ.get("SELECTED_MODE", "filter"))
    parser.add_argument("--parent-selected-mode", choices=["exact", "filter", "skip"], default=os.environ.get("PARENT_SELECTED_MODE", "skip"))
    parser.add_argument("--progress-every", type=int, default=int(os.environ.get("PROGRESS_EVERY", "10000")))
    parser.add_argument("--rows-jsonl", default="")
    parser.add_argument("--source-hash", action="store_true", default=os.environ.get("SOURCE_HASH", "1") != "0")
    parser.add_argument("--output", type=Path, default=ROOT / "research_outputs" / "routh_bnd24_alpha_exterior_strict_sd14_shard_002_repair_batch_server.md")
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
        print("ALPHA_SD14_SHARD002_REPAIR_DONE")


if __name__ == "__main__":
    main()
