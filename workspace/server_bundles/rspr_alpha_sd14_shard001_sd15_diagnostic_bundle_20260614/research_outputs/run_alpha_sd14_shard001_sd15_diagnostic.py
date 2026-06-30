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
ALPHA_TIGHT = (
    F(
        36913657988392450700556103962923703961214855501257929747520817,
        784637716923335095479473677900958302012794430558004314112000000,
    ),
    F(
        18456828994196225350278051981461851980607427750628964873760409,
        392318858461667547739736838950479151006397215279002157056000000,
    ),
)
ALPHA_MANIFEST = (F(4817457, 102400000), F(12043643, 256000000))
ALPHA_LO, ALPHA_HI = ALPHA_TIGHT

SOURCE_FILE_SHA256 = "fdc1c4fe2a232673407485a06388260f88e2eb7e95076751dd7dad06c558aeb4"
SHARD001 = {
    "shard_id": "sd14_shard_001",
    "line_start": 1,
    "line_end": 2_000_000,
    "count": 2_000_000,
    "sha256": "29d1386e46f7c525bee57ca085938f34beb83f4d16fe29e8faadd561f842a2c4",
    "sd15_children": 32_000_000,
    "sd15_digest": "9a756381b1ed51144cdddaeed24885af824dca2d0c8200ff2c9b7ef2c6161012",
}
U_BY_COORD = {1: F(15, 4), 2: F(15, 2), 3: F(15, 2), 4: F(15, 4), 5: F(3, 4)}

CURRENT_SELECTORS: list[tuple[str, tuple[F, F, F, F, F, F]]] = [
    ("b_7299", (F(1), F(7520), F(10010), F(10010), F(7299), F(9, 100))),
    ("b_001", (F(1), F(7520), F(10010), F(10010), F(7299), F(1, 100))),
    ("b_0001", (F(1), F(7520), F(10010), F(10010), F(7299), F(1, 10000))),
    (
        "r2_boundary_new",
        (
            F(1),
            F(37599629, 5000),
            F(200199547, 20000),
            F(100100999, 10000),
            F(729900183, 100000),
            F(89999101, 1000000000),
        ),
    ),
    (
        "r2_mixed_d_1_50000",
        (
            F(1),
            F(9399837, 1250),
            F(50049899, 5000),
            F(50050499, 5000),
            F(364948701, 50000),
            F(450991, 5000000),
        ),
    ),
]

MIDPOINT_SELECTORS: list[tuple[str, tuple[F, F, F, F, F, F]]] = [
    (
        "r2_boundary_new_p5_active_midpoint",
        (
            F(1),
            F(37599629, 5000),
            F(200199547, 20000),
            F(100100999, 10000),
            F(729900183, 100000),
            F(
                575622686015888366215240947952500040131464712898496333556500704834411706580774641687,
                16080720009728235959163350136058558216210440968984014897985873720641061864444515764000,
            ),
        ),
    ),
    (
        "r2_mixed_d_1_50000_p5_active_midpoint",
        (
            F(1),
            F(9399837, 1250),
            F(50049899, 5000),
            F(50050499, 5000),
            F(364948701, 50000),
            F(
                2276430932984849946862218924305568163067477941995107827982227252463152081440684731,
                50476200936281736411556444151125455352122958489517836942354367733747505040779230000,
            ),
        ),
    ),
]

SELECTOR_SETS = {
    "none": [],
    "current": CURRENT_SELECTORS,
    "midpoint": MIDPOINT_SELECTORS,
    "all": CURRENT_SELECTORS + MIDPOINT_SELECTORS,
}

_ROWS: dict[str, Poly] | None = None
_SELECTED_MODE = "filter"
_SELECTORS: list[tuple[str, tuple[F, F, F, F, F, F]]] = []
_SELECTOR_DEPTH = 12
_SUFFIX_BITS = 8


def set_alpha_mode(mode: str) -> None:
    global ALPHA_LO, ALPHA_HI
    if mode == "tight":
        ALPHA_LO, ALPHA_HI = ALPHA_TIGHT
    elif mode == "manifest":
        ALPHA_LO, ALPHA_HI = ALPHA_MANIFEST
    else:
        raise ValueError(f"unsupported alpha mode: {mode}")


def delta2(coeffs: list[Poly]) -> Poly:
    a1, a2, a3, _a4, _a5 = coeffs
    return a1 * a2 - a3


def delta3(coeffs: list[Poly]) -> Poly:
    a1, a2, a3, a4, a5 = coeffs
    return a1 * a2 * a3 - (a1 ** 2) * a4 - (a3 ** 2) + a1 * a5


def delta4(ctx: RSPRContext, coeffs: list[Poly]) -> Poly:
    return ctx.delta4(coeffs)


def delta5(ctx: RSPRContext, coeffs: list[Poly]) -> Poly:
    return coeffs[4] * ctx.delta4(coeffs)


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


def init_worker(alpha_mode: str, selected_mode: str, selector_set: str, selector_depth: int, suffix_bits: int) -> None:
    global _SELECTED_MODE, _SELECTORS, _SELECTOR_DEPTH, _SUFFIX_BITS
    set_alpha_mode(alpha_mode)
    _SELECTED_MODE = selected_mode
    _SELECTORS = SELECTOR_SETS[selector_set]
    _SELECTOR_DEPTH = selector_depth
    _SUFFIX_BITS = suffix_bits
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
    return {int(coord): bits for coord, bits in re.findall(r"h([1-5])N([01]*)", label)}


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


@dataclass(frozen=True)
class RowDecision:
    status: str
    accepted_row: str | None


def row_decision(line: str, selected_mode: str) -> RowDecision:
    init_rows()
    assert _ROWS is not None
    intervals = intervals_for_line(line)

    if selected_mode == "exact":
        for row_name in ("S_23", "S_15", "k2_Delta4"):
            upper, _index, _degree = row_upper(_ROWS[row_name], intervals)
            if upper <= 0:
                status = "Hurwitz_empty" if row_name == "k2_Delta4" else f"{row_name}_selected_empty"
                return RowDecision(status, row_name)
        return RowDecision("subdivided", None)

    if selected_mode == "filter":
        for row_name in ("S_23", "S_15"):
            if row_interval_upper_float(_ROWS[row_name], intervals) <= 0.0:
                upper, _index, _degree = row_upper(_ROWS[row_name], intervals)
                if upper <= 0:
                    return RowDecision(f"{row_name}_selected_empty", row_name)
        if row_interval_upper_float(_ROWS["k2_Delta4"], intervals) <= 0.0:
            upper, _index, _degree = row_upper(_ROWS["k2_Delta4"], intervals)
            if upper <= 0:
                return RowDecision("Hurwitz_empty", "k2_Delta4")
        return RowDecision("subdivided", None)

    if selected_mode == "skip":
        upper, _index, _degree = row_upper(_ROWS["k2_Delta4"], intervals)
        if upper <= 0:
            return RowDecision("Hurwitz_empty", "k2_Delta4")
        return RowDecision("subdivided", None)

    raise ValueError(f"unsupported selected mode: {selected_mode}")


def iter_sd12_status_rows(path: Path) -> Iterable[tuple[str, str]]:
    with path.open("r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            if not line.startswith("AX_") or " | status=" not in line:
                continue
            parent, _sep, rest = line.partition(" | status=")
            status = rest.split(" | ", 1)[0]
            yield parent, status


def iter_sd14_shard001_lines(source: Path, parent_selected_mode: str, counters: Counter) -> Iterable[tuple[int, str]]:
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
                if global_sd14_line > SHARD001["line_end"]:
                    return
                yield global_sd14_line, sd14_line


@dataclass(frozen=True)
class Window:
    name: str
    start: int
    end: int


@dataclass(frozen=True)
class DiagTask:
    serial: int
    sd14_line: int
    child_index: int
    window: str
    line: str


@dataclass(frozen=True)
class DiagResult:
    serial: int
    sd14_line: int
    child_index: int
    window: str
    family: str
    suffix: str
    exact_status: str
    best_row: str
    best_upper: str
    best_upper_index: tuple[int, ...]
    best_degree: tuple[int, ...]
    row_uppers: dict[str, str]
    row_indices: dict[str, tuple[int, ...]]
    selector_status: str
    selector_name: str | None
    selector_value: str | None
    selector_index: tuple[int, ...] | None
    selector_vertex: str | None
    selector_slab: str | None
    selector_depth: int | None
    selector_stats: tuple[int, int, int, int] | None
    line: str


def parse_windows(text: str) -> list[Window]:
    windows: list[Window] = []
    for idx, part in enumerate(text.split(","), start=1):
        part = part.strip()
        if not part:
            continue
        if ":" not in part:
            raise ValueError(f"bad window {part!r}; expected start:count")
        start_s, count_s = part.split(":", 1)
        start = int(start_s)
        count = int(count_s)
        if start <= 0 or count <= 0:
            raise ValueError(f"bad window {part!r}; start and count must be positive")
        windows.append(Window(f"w{idx}", start, start + count - 1))
    if not windows:
        raise ValueError("at least one window is required")
    windows.sort(key=lambda item: item.start)
    return windows


def find_window(serial: int, windows: list[Window]) -> str | None:
    for window in windows:
        if window.start <= serial <= window.end:
            return window.name
    return None


def short_suffix(line: str) -> str:
    label = line.partition(" | ")[0]
    bits = last_bits_by_coord(label)
    parts = []
    for coord in sorted(bits):
        tail = bits[coord][-_SUFFIX_BITS:] if _SUFFIX_BITS > 0 else bits[coord]
        parts.append(f"h{coord}:{tail}")
    return ";".join(parts)


def tuple_text(value: tuple[int, ...] | None) -> str:
    if value is None:
        return "None"
    return "(" + ",".join(str(x) for x in value) + ")"


def slab_text(value: tuple[F, F] | None) -> str | None:
    if value is None:
        return None
    return f"[{format_fraction(value[0])},{format_fraction(value[1])}]"


def classify_diag(task: DiagTask) -> DiagResult:
    init_rows()
    assert _ROWS is not None
    intervals = intervals_for_line(task.line)
    row_data: dict[str, tuple[F, tuple[int, ...], tuple[int, ...]]] = {}
    for row_name in ("S_23", "S_15", "k2_Delta4"):
        row_data[row_name] = row_upper(_ROWS[row_name], intervals)

    if row_data["S_23"][0] <= 0:
        exact_status = "S_23_selected_empty"
    elif row_data["S_15"][0] <= 0:
        exact_status = "S_15_selected_empty"
    elif row_data["k2_Delta4"][0] <= 0:
        exact_status = "Hurwitz_empty"
    else:
        exact_status = "exact_residual"

    best_row, best_tuple = min(row_data.items(), key=lambda item: item[1][0])
    row_uppers = {name: format_fraction(values[0]) for name, values in row_data.items()}
    row_indices = {name: values[1] for name, values in row_data.items()}

    selector_status = "not_run"
    selector_name = None
    selector_value = None
    selector_index = None
    selector_vertex = None
    selector_slab = None
    selector_depth = None
    selector_stats = None
    if exact_status == "exact_residual" and _SELECTORS:
        ctx = RSPRContext()
        selector_status = "frequency_residual"
        best_selector_result = None
        best_selector_name = None
        for name, selector in _SELECTORS:
            result = ctx.frequency_positive(intervals[:6], selector, max_depth=_SELECTOR_DEPTH)
            if best_selector_result is None or result.value > best_selector_result.value:
                best_selector_result = result
                best_selector_name = name
            if result.ok:
                selector_status = "selector_positive"
                best_selector_result = result
                best_selector_name = name
                break
        assert best_selector_result is not None and best_selector_name is not None
        selector_name = best_selector_name
        selector_value = format_fraction(best_selector_result.value)
        selector_index = best_selector_result.index
        selector_vertex = best_selector_result.vertex
        selector_slab = slab_text(best_selector_result.slab)
        selector_depth = best_selector_result.depth
        selector_stats = best_selector_result.stats

    return DiagResult(
        serial=task.serial,
        sd14_line=task.sd14_line,
        child_index=task.child_index,
        window=task.window,
        family=family_from_line(task.line),
        suffix=short_suffix(task.line),
        exact_status=exact_status,
        best_row=best_row,
        best_upper=format_fraction(best_tuple[0]),
        best_upper_index=best_tuple[1],
        best_degree=best_tuple[2],
        row_uppers=row_uppers,
        row_indices=row_indices,
        selector_status=selector_status,
        selector_name=selector_name,
        selector_value=selector_value,
        selector_index=selector_index,
        selector_vertex=selector_vertex,
        selector_slab=selector_slab,
        selector_depth=selector_depth,
        selector_stats=selector_stats,
        line=task.line,
    )


def result_json(result: DiagResult) -> dict[str, object]:
    return {
        "serial": result.serial,
        "sd14_line": result.sd14_line,
        "child_index": result.child_index,
        "window": result.window,
        "family": result.family,
        "suffix": result.suffix,
        "exact_status": result.exact_status,
        "best_row": result.best_row,
        "best_upper": result.best_upper,
        "best_upper_index": result.best_upper_index,
        "best_degree": result.best_degree,
        "row_uppers": result.row_uppers,
        "row_indices": result.row_indices,
        "selector_status": result.selector_status,
        "selector_name": result.selector_name,
        "selector_value": result.selector_value,
        "selector_index": result.selector_index,
        "selector_vertex": result.selector_vertex,
        "selector_slab": result.selector_slab,
        "selector_depth": result.selector_depth,
        "selector_stats": result.selector_stats,
        "line": result.line,
    }


def worker_count_default() -> int:
    return max(1, min(120, os.cpu_count() or 1))


def process(args: argparse.Namespace) -> dict[str, object]:
    set_alpha_mode(args.alpha_mode)
    init_rows()
    source = ROOT / "routes" / "routh_bnd24_alpha_exterior_strict_sd12_subchildren_batch_1.md"
    windows = parse_windows(args.windows)
    max_window_end = max(window.end for window in windows)
    parent_counters: Counter = Counter()
    shard_input_hash = hashlib.sha256()
    sampled_sd15_hash = hashlib.sha256()
    stream_counts: Counter = Counter()
    family_counts: Counter = Counter()
    first_sd14_line = None
    last_sd14_line = None
    first_sampled_line = None
    last_sampled_line = None

    jsonl_handle = None
    if args.jsonl:
        jsonl_path = Path(args.jsonl)
        jsonl_path.parent.mkdir(parents=True, exist_ok=True)
        jsonl_handle = jsonl_path.open("w", encoding="utf-8")

    source_hash = "not_computed"
    if args.source_hash:
        digest = hashlib.sha256()
        with source.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
        source_hash = digest.hexdigest()

    counters: dict[str, Counter] = {
        "window": Counter(),
        "family": Counter(),
        "exact_status": Counter(),
        "best_row": Counter(),
        "best_upper_index": Counter(),
        "k2_upper_index": Counter(),
        "S23_upper_index": Counter(),
        "S15_upper_index": Counter(),
        "selector_status": Counter(),
        "selector_name": Counter(),
        "suffix": Counter(),
    }
    samples: list[dict[str, object]] = []
    record_count = 0

    def task_iter() -> Iterable[DiagTask]:
        nonlocal first_sd14_line, last_sd14_line, first_sampled_line, last_sampled_line
        sd15_serial = 0
        for global_sd14_line, sd14_line in iter_sd14_shard001_lines(source, args.parent_selected_mode, parent_counters):
            stream_counts["sd14_input_rows_seen"] += 1
            if first_sd14_line is None:
                first_sd14_line = sd14_line
            last_sd14_line = sd14_line
            family_counts[family_from_line(sd14_line)] += 1
            shard_input_hash.update(sd14_line.encode("utf-8"))
            shard_input_hash.update(b"\n")

            for child_index, child_line in enumerate(split_child_lines(sd14_line, "SD15"), start=1):
                sd15_serial += 1
                window = find_window(sd15_serial, windows)
                if window is None:
                    continue
                stream_counts["sd15_children_sampled"] += 1
                if first_sampled_line is None:
                    first_sampled_line = child_line
                last_sampled_line = child_line
                sampled_sd15_hash.update(child_line.encode("utf-8"))
                sampled_sd15_hash.update(b"\n")
                yield DiagTask(sd15_serial, global_sd14_line, child_index, window, child_line)

            if not args.full_shard_digest and sd15_serial >= max_window_end:
                return

    def consume(result: DiagResult) -> None:
        nonlocal record_count
        counters["window"][result.window] += 1
        counters["family"][result.family] += 1
        counters["exact_status"][result.exact_status] += 1
        counters["best_row"][result.best_row] += 1
        counters["best_upper_index"][f"{result.best_row}:{tuple_text(result.best_upper_index)}"] += 1
        counters["k2_upper_index"][tuple_text(result.row_indices["k2_Delta4"])] += 1
        counters["S23_upper_index"][tuple_text(result.row_indices["S_23"])] += 1
        counters["S15_upper_index"][tuple_text(result.row_indices["S_15"])] += 1
        counters["selector_status"][result.selector_status] += 1
        if result.selector_name:
            counters["selector_name"][result.selector_name] += 1
        counters["suffix"][result.suffix] += 1

        interesting = result.exact_status == "exact_residual" or result.selector_status == "frequency_residual"
        if len(samples) < args.sample_limit and interesting:
            samples.append(result_json(result))
        if jsonl_handle is not None and record_count < args.record_limit:
            jsonl_handle.write(json.dumps(result_json(result), sort_keys=True) + "\n")
            record_count += 1

    t0 = time.time()
    processed = 0
    if args.workers <= 1:
        init_worker(args.alpha_mode, args.parent_selected_mode, args.selector_set, args.selector_depth, args.suffix_bits)
        for task in task_iter():
            consume(classify_diag(task))
            processed += 1
            if args.progress_every and processed % args.progress_every == 0:
                print(f"[progress] sampled={processed} elapsed={time.time() - t0:.1f}s", file=sys.stderr, flush=True)
    else:
        with mp.Pool(
            args.workers,
            initializer=init_worker,
            initargs=(args.alpha_mode, args.parent_selected_mode, args.selector_set, args.selector_depth, args.suffix_bits),
        ) as pool:
            for result in pool.imap(classify_diag, task_iter(), chunksize=args.chunksize):
                consume(result)
                processed += 1
                if args.progress_every and processed % args.progress_every == 0:
                    print(f"[progress] sampled={processed} elapsed={time.time() - t0:.1f}s", file=sys.stderr, flush=True)

    if jsonl_handle is not None:
        jsonl_handle.close()

    input_digest = shard_input_hash.hexdigest()
    full_digest = bool(args.full_shard_digest)
    digest_confirmed = int(full_digest and input_digest == SHARD001["sha256"] and stream_counts["sd14_input_rows_seen"] == SHARD001["count"])
    return {
        "params": {
            "alpha_mode": args.alpha_mode,
            "alpha_interval": [format_fraction(ALPHA_LO), format_fraction(ALPHA_HI)],
            "parent_selected_mode": args.parent_selected_mode,
            "selector_set": args.selector_set,
            "selector_depth": args.selector_depth,
            "windows": [(window.name, window.start, window.end) for window in windows],
            "workers": args.workers,
            "chunksize": args.chunksize,
            "full_shard_digest": int(args.full_shard_digest),
            "source_hash_requested": int(args.source_hash),
        },
        "source_file_sha256": source_hash,
        "expected_source_file_sha256": SOURCE_FILE_SHA256,
        "expected_shard": SHARD001,
        "parent_counters": dict(parent_counters),
        "stream_counts": dict(stream_counts),
        "family_counts": dict(family_counts),
        "input_digest": input_digest,
        "digest_confirmed": digest_confirmed,
        "sampled_sd15_digest": sampled_sd15_hash.hexdigest(),
        "first_sd14_line": first_sd14_line,
        "last_sd14_line": last_sd14_line,
        "first_sampled_line": first_sampled_line,
        "last_sampled_line": last_sampled_line,
        "diag_counts": {name: dict(counter) for name, counter in counters.items()},
        "samples": samples,
        "jsonl_records_written": record_count,
        "elapsed_seconds": time.time() - t0,
    }


def top_items(counter: dict[str, int], n: int = 20) -> list[tuple[str, int]]:
    return sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:n]


def write_report(summary: dict[str, object], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    params = summary["params"]
    counts = summary["diag_counts"]
    with output.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Shard001 SD15 Diagnostic\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write("This packet samples SD15 children generated from the already audited SD14 shard001 stream. ")
        handle.write("It is meant to guide the next strategy; it is not a full SD15 closure packet.\n\n")
        handle.write("## Parameters\n\n")
        for key, value in params.items():
            handle.write(f"- {key}: {value}\n")
        handle.write("\n## Digest Gate\n\n")
        handle.write(f"- expected_shard_id: {SHARD001['shard_id']}\n")
        handle.write(f"- expected_sd14_count: {SHARD001['count']}\n")
        handle.write(f"- expected_sd14_digest: {SHARD001['sha256']}\n")
        handle.write(f"- reconstructed_sd14_count: {summary['stream_counts'].get('sd14_input_rows_seen', 0)}\n")
        handle.write(f"- reconstructed_sd14_digest: {summary['input_digest']}\n")
        handle.write(f"- digest_confirmed: {summary['digest_confirmed']}\n")
        handle.write(f"- sampled_sd15_digest: {summary['sampled_sd15_digest']}\n")
        handle.write(f"- source_file_sha256: {summary['source_file_sha256']}\n")
        handle.write("\n## Stream Counters\n\n")
        for key, value in sorted(summary["parent_counters"].items()):
            handle.write(f"- parent_{key}: {value}\n")
        for key, value in sorted(summary["stream_counts"].items()):
            handle.write(f"- {key}: {value}\n")
        handle.write("\n## Diagnostic Counts\n\n")
        for name in ("window", "family", "exact_status", "best_row", "selector_status", "selector_name"):
            handle.write(f"\n### {name}\n\n")
            for key, value in top_items(counts.get(name, {}), 30):
                handle.write(f"- {key}: {value}\n")
        for name in ("best_upper_index", "k2_upper_index", "S23_upper_index", "S15_upper_index", "suffix"):
            handle.write(f"\n### top {name}\n\n")
            for key, value in top_items(counts.get(name, {}), 20):
                handle.write(f"- {key}: {value}\n")
        handle.write("\n## Representative Residual Samples\n\n")
        if not summary["samples"]:
            handle.write("- none recorded\n")
        for item in summary["samples"]:
            handle.write(f"- serial={item['serial']} sd14_line={item['sd14_line']} child={item['child_index']} ")
            handle.write(f"window={item['window']} status={item['exact_status']} best={item['best_row']} ")
            handle.write(f"best_upper={item['best_upper']} best_index={item['best_upper_index']} ")
            handle.write(f"selector={item['selector_status']}:{item['selector_name']} suffix={item['suffix']}\n")
        handle.write("\n## JSON Summary\n\n")
        compact = dict(summary)
        compact["first_sd14_line"] = "<omitted>"
        compact["last_sd14_line"] = "<omitted>"
        compact["first_sampled_line"] = "<omitted>"
        compact["last_sampled_line"] = "<omitted>"
        compact["samples"] = compact["samples"][:5]
        handle.write("```json\n")
        handle.write(json.dumps(compact, indent=2, sort_keys=True))
        handle.write("\n```\n\n")
        handle.write("ALPHA_SD14_SHARD001_SD15_DIAGNOSTIC_DONE\n")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alpha-mode", choices=("tight", "manifest"), default=os.environ.get("ALPHA_MODE", "tight"))
    parser.add_argument(
        "--parent-selected-mode",
        choices=("filter", "skip", "exact"),
        default=os.environ.get("PARENT_SELECTED_MODE", "filter"),
    )
    parser.add_argument("--windows", default=os.environ.get("WINDOWS", "1:20000,15990001:20000,31980001:20000"))
    parser.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", worker_count_default())))
    parser.add_argument("--chunksize", type=int, default=int(os.environ.get("CHUNKSIZE", "32")))
    parser.add_argument("--selector-set", choices=tuple(SELECTOR_SETS), default=os.environ.get("SELECTOR_SET", "none"))
    parser.add_argument("--selector-depth", type=int, default=int(os.environ.get("SELECTOR_DEPTH", "12")))
    parser.add_argument("--suffix-bits", type=int, default=int(os.environ.get("SUFFIX_BITS", "8")))
    parser.add_argument("--sample-limit", type=int, default=int(os.environ.get("SAMPLE_LIMIT", "30")))
    parser.add_argument("--record-limit", type=int, default=int(os.environ.get("RECORD_LIMIT", "2000")))
    parser.add_argument("--progress-every", type=int, default=int(os.environ.get("PROGRESS_EVERY", "5000")))
    parser.add_argument(
        "--full-shard-digest",
        action=argparse.BooleanOptionalAction,
        default=os.environ.get("FULL_SHARD_DIGEST", "1") != "0",
    )
    parser.add_argument(
        "--source-hash",
        action=argparse.BooleanOptionalAction,
        default=os.environ.get("SOURCE_HASH", "0") == "1",
    )
    parser.add_argument(
        "--output",
        default=os.environ.get(
            "OUTPUT",
            "research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shard001_sd15_diagnostic.md",
        ),
    )
    parser.add_argument(
        "--jsonl",
        default=os.environ.get(
            "JSONL",
            "research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shard001_sd15_diagnostic.rows.jsonl",
        ),
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    summary = process(args)
    write_report(summary, ROOT / args.output)


if __name__ == "__main__":
    main()
