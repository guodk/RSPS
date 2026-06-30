#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import multiprocessing as mp
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parents[1]
DIAG_BUNDLE = WORKSPACE / "server_bundles" / "rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614"
DIAG_RUNNER = DIAG_BUNDLE / "research_outputs" / "run_alpha_sd14_shard001_sd15_diagnostic.py"
DEFAULT_ROWS = (
    DIAG_BUNDLE
    / "research_outputs"
    / "selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl"
)
DEFAULT_OUTPUT = ROOT / "research_outputs" / "alpha_sd14_shard001_active_endpoint_synthesis_focused_depth20.md"

BOX_ORDER = ("alpha", "q1", "q2", "q3", "q5", "h4")
TOP_INDEX = (1, 1, 1, 1, 1, 1, 5)


def load_diag_module():
    spec = importlib.util.spec_from_file_location("alpha_sd15_diag", DIAG_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import diagnostic runner at {DIAG_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


diag = load_diag_module()
RSPRContext = diag.RSPRContext
Poly = diag.Poly
from rspr_bernstein import bernstein_coefficients  # noqa: E402


@dataclass(frozen=True)
class ActiveFailure:
    selected: str
    value: F
    index: tuple[int, ...]
    vertex: str
    row: str
    slab: tuple[F, F]
    depth: int
    stats: tuple[int, int, int, int]


@dataclass(frozen=True)
class ProbeInput:
    serial: int
    window: str
    sd14_line: int
    child_index: int
    suffix: str
    line: str
    box: tuple[tuple[F, F], ...]
    prior_selector: str
    failure: ActiveFailure


@dataclass(frozen=True)
class ActiveConstraint:
    serial: int
    window: str
    coeffs: tuple[F, F, F, F, F, F]
    failure: ActiveFailure
    endpoint_match: bool
    endpoint_delta: F


@dataclass(frozen=True)
class Candidate:
    name: str
    selector: tuple[F, F, F, F, F, F]
    source: str
    active_min: F


_WORKER_CANDIDATES: list[Candidate] | None = None
_WORKER_CTX: Any = None


def parse_fraction(text: str) -> F:
    return F(str(text).strip())


def format_fraction(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def parse_slab(text: str) -> tuple[F, F]:
    stripped = text.strip()
    if not stripped.startswith("[") or not stripped.endswith("]") or "," not in stripped:
        raise ValueError(f"bad slab text: {text!r}")
    left, right = stripped[1:-1].split(",", 1)
    return parse_fraction(left), parse_fraction(right)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def selector_text(selector: tuple[F, F, F, F, F, F]) -> str:
    return "(" + ",".join(format_fraction(value) for value in selector) + ")"


def eval_poly(poly: Any, point: tuple[F, ...]) -> F:
    total = F(0)
    for monom, coeff in poly.t.items():
        term = coeff
        for value, exponent in zip(point, monom):
            if exponent:
                term *= value**exponent
        total += term
    return total


def get_ctx():
    global _WORKER_CTX
    if _WORKER_CTX is None:
        _WORKER_CTX = RSPRContext()
    return _WORKER_CTX


def load_probe_rows(path: Path, limit: int | None) -> list[ProbeInput]:
    rows: list[ProbeInput] = []
    with path.open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            raw = json.loads(raw_line)
            if raw.get("selector_status") != "frequency_residual":
                continue
            failure = ActiveFailure(
                selected=str(raw["selector_name"]),
                value=parse_fraction(raw["selector_value"]),
                index=tuple(int(x) for x in raw["selector_index"]),
                vertex=str(raw["selector_vertex"]),
                row="hatF",
                slab=parse_slab(str(raw["selector_slab"])),
                depth=int(raw["selector_depth"]),
                stats=tuple(int(x) for x in raw["selector_stats"]),
            )
            box = tuple(diag.intervals_for_line(raw["line"])[:6])
            rows.append(
                ProbeInput(
                    serial=int(raw["serial"]),
                    window=str(raw["window"]),
                    sd14_line=int(raw["sd14_line"]),
                    child_index=int(raw["child_index"]),
                    suffix=str(raw["suffix"]),
                    line=str(raw["line"]),
                    box=box,
                    prior_selector=failure.selected,
                    failure=failure,
                )
            )
            if limit is not None and len(rows) >= limit:
                break
    return rows


def active_failure_coefficients(ctx: Any, item: ProbeInput, failure: ActiveFailure) -> tuple[F, F, F, F, F, F]:
    degree = (1, 1, 1, 1, 1, 1, 5)
    intervals = list(item.box) + [failure.slab]
    coeffs: list[F] = []
    for index in range(6):
        basis = [F(0)] * 6
        basis[index] = F(1)
        row_poly = ctx.frequency_poly(ctx.vertices[failure.vertex], tuple(basis))
        power = diag.substitute_box(row_poly, intervals)
        betas = bernstein_coefficients(power, degree)
        coeffs.append(betas.get(failure.index, F(0)))
    return tuple(coeffs)  # type: ignore[return-value]


def top_endpoint_coefficients(ctx: Any, item: ProbeInput) -> tuple[F, F, F, F, F, F]:
    failure = item.failure
    if failure.vertex != "k2" or failure.row != "hatF" or failure.index != TOP_INDEX:
        raise ValueError(
            f"serial {item.serial} is not a k2/hatF top-index failure: "
            f"{failure.vertex}/{failure.row}/{failure.index}"
        )
    point = tuple(interval[1] for interval in item.box) + (failure.slab[1],)
    coeffs: list[F] = []
    for index in range(6):
        basis = [F(0)] * 6
        basis[index] = F(1)
        row_poly = ctx.frequency_poly(ctx.vertices[failure.vertex], tuple(basis))
        coeffs.append(eval_poly(row_poly, point))
    return tuple(coeffs)  # type: ignore[return-value]


def dot(coeffs: tuple[F, F, F, F, F, F], selector: tuple[F, F, F, F, F, F]) -> F:
    return sum(c * p for c, p in zip(coeffs, selector))


def base_selectors() -> list[tuple[str, tuple[F, F, F, F, F, F]]]:
    return list(diag.CURRENT_SELECTORS) + list(diag.MIDPOINT_SELECTORS)


def extract_constraints(
    items: list[ProbeInput],
    failures_by_serial: dict[int, ActiveFailure] | None = None,
    selector_map: dict[str, tuple[F, F, F, F, F, F]] | None = None,
) -> list[ActiveConstraint]:
    ctx = RSPRContext()
    if selector_map is None:
        selector_map = dict(base_selectors())
    constraints: list[ActiveConstraint] = []
    for item in items:
        failure = failures_by_serial[item.serial] if failures_by_serial is not None else item.failure
        coeffs = active_failure_coefficients(ctx, item, failure)
        selected = selector_map.get(failure.selected)
        if selected is None:
            raise ValueError(f"unknown selected selector {failure.selected!r}")
        endpoint_value = dot(coeffs, selected)
        delta = endpoint_value - failure.value
        constraints.append(
            ActiveConstraint(
                serial=item.serial,
                window=item.window,
                coeffs=coeffs,
                failure=failure,
                endpoint_match=(delta == 0),
                endpoint_delta=delta,
            )
        )
    return constraints


def constraint_key(constraint: ActiveConstraint) -> tuple[Any, ...]:
    failure = constraint.failure
    return (
        constraint.serial,
        failure.vertex,
        failure.row,
        failure.index,
        failure.slab,
    )


def failure_from_selected_result(selected: str, payload: dict[str, Any]) -> ActiveFailure:
    if payload["slab"] is None:
        raise ValueError("selected_result has no frequency slab")
    return ActiveFailure(
        selected=selected,
        value=parse_fraction(payload["value"]),
        index=tuple(int(x) for x in payload["index"]),
        vertex=str(payload["vertex"]),
        row=str(payload["row"]),
        slab=(parse_fraction(payload["slab"][0]), parse_fraction(payload["slab"][1])),
        depth=int(payload["depth"]),
        stats=tuple(int(x) for x in payload["stats"]),
    )


def active_min(constraints: list[ActiveConstraint], selector: tuple[F, F, F, F, F, F]) -> F:
    values = [dot(constraint.coeffs, selector) for constraint in constraints]
    return min(values) if values else F(0)


def update_lower_bound(current: F, proposed: F) -> F:
    return proposed if proposed > current else current


def update_upper_bound(current: F | None, proposed: F) -> F:
    return proposed if current is None or proposed < current else current


def p5_interval_for_base(
    constraints: list[ActiveConstraint],
    base: tuple[F, F, F, F, F, F],
) -> tuple[bool, F, F | None]:
    lower = F(0)
    upper: F | None = None
    for constraint in constraints:
        coeffs = constraint.coeffs
        fixed = sum(coeffs[i] * base[i] for i in range(5))
        c5 = coeffs[5]
        if c5 > 0:
            lower = update_lower_bound(lower, -fixed / c5)
        elif c5 < 0:
            upper = update_upper_bound(upper, -fixed / c5)
        elif fixed <= 0:
            return False, lower, upper
    if lower < 0:
        lower = F(0)
    return upper is None or lower < upper, lower, upper


def blend_interval(
    constraints: list[ActiveConstraint],
    left_selector: tuple[F, F, F, F, F, F],
    right_selector: tuple[F, F, F, F, F, F],
) -> tuple[bool, F, F]:
    lower = F(0)
    upper = F(1)
    for constraint in constraints:
        left_value = dot(constraint.coeffs, left_selector)
        right_value = dot(constraint.coeffs, right_selector)
        delta = right_value - left_value
        if delta > 0:
            lower = update_lower_bound(lower, -left_value / delta)
        elif delta < 0:
            upper = update_upper_bound(upper, -left_value / delta)
        elif left_value <= 0:
            return False, lower, upper
    return lower < upper, lower, upper


def candidate_ratios(mode: str) -> list[F]:
    if mode == "base-only":
        return []
    if mode == "focused":
        return [F(1, 2)]
    return [F(1, 5), F(1, 3), F(1, 2), F(2, 3), F(4, 5)]


def strict_interval_candidate(left: F, right: F | None, ratio: F) -> F | None:
    if right is None:
        return left + F(1)
    if not left < right:
        return None
    return left + (right - left) * ratio


def strict_interval_candidates(left: F, right: F | None, mode: str) -> list[F]:
    if right is None:
        offsets = [F(1, 10), F(1), F(5)] if mode == "focused" else [F(1, 100), F(1, 10), F(1), F(5), F(20)]
        return [left + offset for offset in offsets]
    return [candidate for ratio in candidate_ratios(mode) if (candidate := strict_interval_candidate(left, right, ratio))]


def ray_interval_for_base(
    constraints: list[ActiveConstraint],
    base: tuple[F, F, F, F, F, F],
    direction: tuple[F, F, F, F, F, F],
) -> tuple[bool, F, F | None]:
    lower = F(0)
    upper: F | None = None
    for constraint in constraints:
        value = dot(constraint.coeffs, base)
        slope = dot(constraint.coeffs, direction)
        if slope > 0:
            lower = update_lower_bound(lower, -value / slope)
        elif slope < 0:
            upper = update_upper_bound(upper, -value / slope)
        elif value <= 0:
            return False, lower, upper

    for value, slope in zip(base, direction):
        if slope < 0:
            upper = update_upper_bound(upper, value / (-slope))
        elif slope == 0 and value <= 0:
            return False, lower, upper

    if lower < 0:
        lower = F(0)
    return upper is None or lower < upper, lower, upper


def active_directions() -> list[tuple[str, tuple[F, F, F, F, F, F]]]:
    zero = F(0)
    one = F(1)
    return [
        ("inc_p4", (zero, zero, zero, zero, one, zero)),
        ("inc_p3", (zero, zero, zero, one, zero, zero)),
        ("inc_p3p4", (zero, zero, zero, one, one, zero)),
        ("dec_p1_inc_p3", (zero, -one, zero, one, zero, zero)),
        ("dec_p2_inc_p4", (zero, zero, -one, zero, one, zero)),
        ("dec_p1p2_inc_p3p4", (zero, -one, -one, one, one, zero)),
        ("dec_p1p2_inc_p4", (zero, -one, -one, zero, one, zero)),
        ("dec_p2_inc_p3p4", (zero, zero, -one, one, one, zero)),
    ]


def add_candidate(
    candidates: list[Candidate],
    seen: set[tuple[F, F, F, F, F, F]],
    constraints: list[ActiveConstraint],
    name: str,
    selector: tuple[F, F, F, F, F, F],
    source: str,
) -> None:
    if selector in seen:
        return
    if any(value <= 0 for value in selector):
        return
    seen.add(selector)
    candidates.append(
        Candidate(name=name, selector=selector, source=source, active_min=active_min(constraints, selector))
    )


def synthesize_candidates(constraints: list[ActiveConstraint], mode: str) -> tuple[list[Candidate], dict[str, Any]]:
    candidates: list[Candidate] = []
    seen: set[tuple[F, F, F, F, F, F]] = set()
    p5_intervals: dict[str, dict[str, str | bool]] = {}
    bases = base_selectors()

    for name, selector in bases:
        add_candidate(candidates, seen, constraints, name, selector, "base")

    ratios = candidate_ratios(mode)
    if mode != "base-only":
        for name, base in bases:
            feasible, lower, upper = p5_interval_for_base(constraints, base)
            p5_intervals[name] = {
                "feasible": feasible,
                "lower": format_fraction(lower),
                "upper": "inf" if upper is None else format_fraction(upper),
            }
            if not feasible:
                continue
            for ratio in ratios:
                p5 = strict_interval_candidate(lower, upper, ratio)
                if p5 is None:
                    continue
                selector = (base[0], base[1], base[2], base[3], base[4], p5)
                add_candidate(
                    candidates,
                    seen,
                    constraints,
                    f"{name}_sd14s001_p5_q{ratio.numerator}_{ratio.denominator}",
                    selector,
                    (
                        "sd14_shard001 active-endpoint p5 interval "
                        f"lower={format_fraction(lower)} "
                        f"upper={'inf' if upper is None else format_fraction(upper)}"
                    ),
                )

        for base_name, base in bases:
            for direction_name, direction in active_directions():
                feasible, lower, upper = ray_interval_for_base(constraints, base, direction)
                if not feasible:
                    continue
                for ordinal, t in enumerate(strict_interval_candidates(lower, upper, mode), start=1):
                    selector = tuple(value + t * delta for value, delta in zip(base, direction))
                    add_candidate(
                        candidates,
                        seen,
                        constraints,
                        f"{base_name}_sd14s001_{direction_name}_{ordinal}",
                        selector,  # type: ignore[arg-type]
                        (
                            f"active ray base={base_name} direction={direction_name} "
                            f"t={format_fraction(t)} lower={format_fraction(lower)} "
                            f"upper={'inf' if upper is None else format_fraction(upper)}"
                        ),
                    )

        pair_bases = list(candidates)
        blend_counter = 0
        for i, left in enumerate(pair_bases):
            for right in pair_bases[i + 1 :]:
                feasible, lower, upper = blend_interval(constraints, left.selector, right.selector)
                if not feasible:
                    continue
                for ratio in ratios:
                    t = lower + (upper - lower) * ratio
                    selector = tuple((F(1) - t) * a + t * b for a, b in zip(left.selector, right.selector))
                    blend_counter += 1
                    add_candidate(
                        candidates,
                        seen,
                        constraints,
                        f"blend_sd14s001_{blend_counter:04d}",
                        selector,  # type: ignore[arg-type]
                        (
                            f"active blend left={left.name} right={right.name} "
                            f"t={format_fraction(t)} lower={format_fraction(lower)} upper={format_fraction(upper)}"
                        ),
                    )

    candidates.sort(key=lambda item: (item.active_min <= 0, -item.active_min, item.name))
    return candidates, {"p5_intervals": p5_intervals}


def selector_within_bounds(selector: tuple[F, F, F, F, F, F], max_main_coeff: F, max_p5: F) -> bool:
    if selector[0] != 1:
        return False
    if any(value <= 0 for value in selector):
        return False
    if any(selector[index] > max_main_coeff for index in range(1, 5)):
        return False
    return selector[5] <= max_p5


def check_result_payload(result: Any | None) -> dict[str, Any] | None:
    if result is None:
        return None
    return {
        "ok": result.ok,
        "value": format_fraction(result.value),
        "index": list(result.index),
        "vertex": result.vertex,
        "row": result.row,
        "slab": [format_fraction(result.slab[0]), format_fraction(result.slab[1])] if result.slab else None,
        "depth": result.depth,
        "stats": list(result.stats) if result.stats is not None else None,
    }


def init_worker(candidates: list[Candidate]) -> None:
    global _WORKER_CANDIDATES
    _WORKER_CANDIDATES = candidates


def replay_task(task: tuple[int, ProbeInput, int, bool]) -> dict[str, Any]:
    task_index, item, max_depth, check_hurwitz = task
    candidates = _WORKER_CANDIDATES
    if candidates is None:
        raise RuntimeError("worker candidates not initialized")
    ctx = get_ctx()
    box = list(item.box)
    hurwitz = ctx.hurwitz_positive_delta4(box) if check_hurwitz else None

    passing: list[tuple[str, Any]] = []
    best_failure_name: str | None = None
    best_failure: Any | None = None
    candidate_status: dict[str, bool] = {}
    for candidate in candidates:
        result = ctx.frequency_positive(box, candidate.selector, max_depth=max_depth)
        candidate_status[candidate.name] = bool(result.ok)
        if result.ok:
            passing.append((candidate.name, result))
        elif best_failure is None or result.value > best_failure.value:
            best_failure = result
            best_failure_name = candidate.name

    selected_name = passing[0][0] if passing else best_failure_name
    selected_result = passing[0][1] if passing else best_failure
    return {
        "task_index": task_index,
        "serial": item.serial,
        "window": item.window,
        "sd14_line": item.sd14_line,
        "child_index": item.child_index,
        "suffix": item.suffix,
        "prior_selector": item.prior_selector,
        "prior_failure": {
            "value": format_fraction(item.failure.value),
            "index": list(item.failure.index),
            "vertex": item.failure.vertex,
            "row": item.failure.row,
            "slab": [format_fraction(item.failure.slab[0]), format_fraction(item.failure.slab[1])],
            "depth": item.failure.depth,
            "stats": list(item.failure.stats),
        },
        "kind": "selector_positive" if passing else "frequency_residual",
        "selected": selected_name,
        "passing": [name for name, _result in passing],
        "candidate_status": candidate_status,
        "hurwitz": check_result_payload(hurwitz),
        "selected_result": check_result_payload(selected_result),
    }


def run_pool(
    items: list[ProbeInput],
    candidates: list[Candidate],
    workers: int,
    max_depth: int,
    check_hurwitz: bool,
    progress_every: int,
) -> list[dict[str, Any]]:
    method = "fork" if "fork" in mp.get_all_start_methods() else "spawn"
    tasks = [(index, item, max_depth, check_hurwitz) for index, item in enumerate(items, start=1)]
    results: list[dict[str, Any]] = []
    with ProcessPoolExecutor(
        max_workers=workers,
        mp_context=mp.get_context(method),
        initializer=init_worker,
        initargs=(candidates,),
    ) as pool:
        futures = [pool.submit(replay_task, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if progress_every and (completed % progress_every == 0 or completed == len(tasks)):
                print("PROGRESS", completed, "of", len(tasks), flush=True)
    results.sort(key=lambda row: int(row["task_index"]))
    return results


def candidate_coverage(results: list[dict[str, Any]], candidates: list[Candidate]) -> list[tuple[str, int]]:
    counts: Counter[str] = Counter()
    for row in results:
        for name in row["passing"]:
            counts[name] += 1
    ordered = [(candidate.name, counts[candidate.name]) for candidate in candidates]
    ordered.sort(key=lambda item: (-item[1], item[0]))
    return ordered


def greedy_atlas(results: list[dict[str, Any]], candidates: list[Candidate]) -> list[tuple[str, int]]:
    uncovered = {int(row["serial"]) for row in results if row["kind"] == "selector_positive"}
    coverage: dict[str, set[int]] = defaultdict(set)
    for row in results:
        serial = int(row["serial"])
        for name in row["passing"]:
            coverage[name].add(serial)

    atlas: list[tuple[str, int]] = []
    while uncovered:
        best_name = None
        best_hits: set[int] = set()
        for candidate in candidates:
            hits = coverage[candidate.name] & uncovered
            if len(hits) > len(best_hits):
                best_name = candidate.name
                best_hits = hits
        if best_name is None or not best_hits:
            break
        atlas.append((best_name, len(best_hits)))
        uncovered -= best_hits
    return atlas


def write_jsonl_sidecar(out: Path, results: list[dict[str, Any]]) -> Path:
    sidecar = out.with_suffix(".rows.jsonl")
    with sidecar.open("w", encoding="utf-8") as handle:
        for row in results:
            handle.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
    return sidecar


def result_line(row: dict[str, Any]) -> str:
    selected_result = row["selected_result"]
    if selected_result is None:
        result = "None"
    else:
        result = (
            f"ok={selected_result['ok']}, value={selected_result['value']}, "
            f"index={tuple(selected_result['index'])}, vertex={selected_result['vertex']}, "
            f"row={selected_result['row']}, slab={selected_result['slab']}, "
            f"depth={selected_result['depth']}, stats={selected_result['stats']}"
        )
    return (
        f"- `serial{int(row['serial'])}` window={row['window']} sd14_line={row['sd14_line']} "
        f"child={row['child_index']} suffix={row['suffix']}: `{row['kind']}`; "
        f"selected={row['selected']}; passing_count={len(row['passing'])}; "
        f"prior_selector={row['prior_selector']}; result=({result})"
    )


def write_report(
    out: Path,
    args: argparse.Namespace,
    rows_path: Path,
    items: list[ProbeInput],
    constraints: list[ActiveConstraint],
    candidates_all: list[Candidate],
    candidates_used: list[Candidate],
    synth_info: dict[str, Any],
    results: list[dict[str, Any]],
    cycle_summaries: list[dict[str, Any]],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    sidecar = write_jsonl_sidecar(out, results)
    counts = Counter(row["kind"] for row in results)
    window_counts = Counter(item.window for item in items)
    prior_counts = Counter(item.prior_selector for item in items)
    stats_counts = Counter(tuple(item.failure.stats) for item in items)
    endpoint_match_count = sum(1 for c in constraints if c.endpoint_match)
    coverage = candidate_coverage(results, candidates_used)
    full_covers = [(name, count) for name, count in coverage if count == len(items)]
    atlas = greedy_atlas(results, candidates_used)

    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Shard001 Active-Endpoint Selector Synthesis\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This local packet reads the 128 structured selector-probe failures, "
            "extracts their active `k2/hatF` top-endpoint linear constraints, "
            "synthesizes rational selector candidates, and replays those candidates "
            "with exact Bernstein frequency checks. It is not proof evidence until "
            "a separate computation audit accepts a declared finite scope.\n\n"
        )

        handle.write("## Reproducer\n\n```text\n")
        handle.write(" ".join(sys.argv) + "\n")
        handle.write("```\n\n")

        handle.write("## Inputs\n\n")
        handle.write(f"- rows JSONL: `{rows_path}`\n")
        handle.write(f"  - sha256: `{sha256_file(rows_path)}`\n")
        handle.write(f"- diagnostic runner imported: `{DIAG_RUNNER}`\n")
        handle.write(f"  - sha256: `{sha256_file(DIAG_RUNNER)}`\n")
        handle.write(f"- row result JSONL sidecar: `{sidecar}`\n")
        handle.write(f"  - sha256: `{sha256_file(sidecar)}`\n\n")

        handle.write("## Finite Universe\n\n```text\n")
        handle.write(f"frequency_residual rows loaded: {len(items)}\n")
        handle.write(f"active constraints extracted: {len(constraints)}\n")
        handle.write(f"endpoint value matches prior B value: {endpoint_match_count}/{len(constraints)}\n")
        handle.write(f"candidate mode: {args.candidate_mode}\n")
        handle.write(f"candidate selectors synthesized total: {len(candidates_all)}\n")
        handle.write(f"candidate selectors replayed: {len(candidates_used)}\n")
        handle.write(f"max frequency depth: {args.max_depth}\n")
        handle.write(f"recomputed Hurwitz Delta4: {int(args.check_hurwitz)}\n")
        handle.write(f"workers: {args.workers}\n")
        handle.write("```\n\n")

        handle.write("Cutting-plane cycles:\n\n```text\n")
        for summary in cycle_summaries:
            handle.write(
                f"cycle {summary['cycle']}: constraints={summary['constraints']} "
                f"candidates_total={summary['candidates_total']} "
                f"candidates_replayed={summary['candidates_replayed']} "
                f"selector_positive={summary['selector_positive']} "
                f"frequency_residual={summary['frequency_residual']} "
                f"new_cuts_added={summary['new_cuts_added']}\n"
            )
        handle.write("```\n\n")

        handle.write("Window counts:\n\n```text\n")
        for name, count in sorted(window_counts.items()):
            handle.write(f"{name}: {count}\n")
        handle.write("```\n\n")

        handle.write("Prior best-selector counts among residual rows:\n\n```text\n")
        for name, count in prior_counts.most_common():
            handle.write(f"{name}: {count}\n")
        handle.write("```\n\n")

        handle.write("Prior failure B.stats buckets:\n\n```text\n")
        for stats, count in stats_counts.most_common():
            handle.write(f"{stats}: {count}\n")
        handle.write("```\n\n")

        handle.write("## Active P5 Intervals\n\n```text\n")
        for name, payload in synth_info["p5_intervals"].items():
            handle.write(
                f"{name}: feasible={payload['feasible']} "
                f"lower={payload['lower']} upper={payload['upper']}\n"
            )
        handle.write("```\n\n")

        handle.write("## Replay Counts\n\n```text\n")
        handle.write(f"selector_positive_rows: {counts['selector_positive']}\n")
        handle.write(f"frequency_residual_rows: {counts['frequency_residual']}\n")
        if args.check_hurwitz:
            hurwitz_failures = sum(1 for row in results if row["hurwitz"] and not row["hurwitz"]["ok"])
            handle.write(f"hurwitz_recompute_failures: {hurwitz_failures}\n")
        handle.write(f"single_selector_full_cover_count: {len(full_covers)}\n")
        handle.write("```\n\n")

        handle.write("## Top Candidate Coverage\n\n```text\n")
        for candidate in candidates_used[: min(30, len(candidates_used))]:
            count = dict(coverage).get(candidate.name, 0)
            handle.write(
                f"{candidate.name}: ok={count} active_min={format_fraction(candidate.active_min)} "
                f"source={candidate.source}\n"
            )
        handle.write("```\n\n")

        if full_covers:
            handle.write("## Single Selector Full Covers\n\n```text\n")
            for name, count in full_covers[:30]:
                candidate = next(c for c in candidates_used if c.name == name)
                handle.write(
                    f"{name}: ok={count} selector={selector_text(candidate.selector)} "
                    f"active_min={format_fraction(candidate.active_min)}\n"
                )
            handle.write("```\n\n")

        handle.write("## Greedy Atlas\n\n```text\n")
        if atlas:
            for name, hits in atlas:
                handle.write(f"{name}: new_hits={hits}\n")
        else:
            handle.write("none\n")
        handle.write("```\n\n")

        residual_rows = [row for row in results if row["kind"] != "selector_positive"]
        if residual_rows:
            handle.write("## Residual Ledger\n\n```text\n")
            for row in residual_rows:
                handle.write(result_line(row) + "\n")
            handle.write("```\n\n")

        handle.write("## Row Ledger\n\n```text\n")
        for row in results:
            handle.write(result_line(row) + "\n")
        handle.write("```\n")


def worker_count_default() -> int:
    return max(1, min(8, mp.cpu_count() or 1))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, default=DEFAULT_ROWS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--candidate-mode", choices=("base-only", "focused", "wide"), default="focused")
    parser.add_argument("--top-candidates", type=int, default=20, help="0 means replay all synthesized candidates")
    parser.add_argument("--max-depth", type=int, default=20)
    parser.add_argument("--workers", type=int, default=worker_count_default())
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--check-hurwitz", action="store_true")
    parser.add_argument("--progress-every", type=int, default=16)
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--cycles", type=int, default=1)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = args.rows if args.rows.is_absolute() else ROOT / args.rows
    out = args.output if args.output.is_absolute() else ROOT / args.output
    items = load_probe_rows(rows_path, args.limit)
    if not items:
        raise SystemExit("no frequency_residual rows loaded")
    constraints = extract_constraints(items)
    seen_constraint_keys = {constraint_key(constraint) for constraint in constraints}
    cycle_summaries: list[dict[str, Any]] = []
    candidates_all: list[Candidate] = []
    candidates_used: list[Candidate] = []
    synth_info: dict[str, Any] = {"p5_intervals": {}}
    results: list[dict[str, Any]] = []

    for cycle in range(1, args.cycles + 1):
        candidates_all, synth_info = synthesize_candidates(constraints, args.candidate_mode)
        synthesized_count = len(candidates_all)
        candidates_all = [
            candidate
            for candidate in candidates_all
            if selector_within_bounds(candidate.selector, args.max_main_coeff, args.max_p5)
        ]
        candidates_used = candidates_all if args.top_candidates == 0 else candidates_all[: args.top_candidates]
        if not candidates_used:
            raise SystemExit(f"no candidates to replay after coefficient bounds; synthesized={synthesized_count}")
        results = run_pool(
            items,
            candidates_used,
            workers=args.workers,
            max_depth=args.max_depth,
            check_hurwitz=args.check_hurwitz,
            progress_every=args.progress_every,
        )
        counts = Counter(row["kind"] for row in results)
        new_cuts_added = 0
        if cycle < args.cycles and counts["frequency_residual"]:
            item_by_serial = {item.serial: item for item in items}
            selector_map = {candidate.name: candidate.selector for candidate in candidates_used}
            failures: dict[int, ActiveFailure] = {}
            for row in results:
                if row["kind"] != "frequency_residual" or row["selected_result"] is None:
                    continue
                failures[int(row["serial"])] = failure_from_selected_result(str(row["selected"]), row["selected_result"])
            cut_items = [item_by_serial[serial] for serial in sorted(failures)]
            for constraint in extract_constraints(cut_items, failures, selector_map):
                key = constraint_key(constraint)
                if key in seen_constraint_keys:
                    continue
                constraints.append(constraint)
                seen_constraint_keys.add(key)
                new_cuts_added += 1
        cycle_summaries.append(
            {
                "cycle": cycle,
                "constraints": len(constraints),
                "candidates_total": len(candidates_all),
                "candidates_replayed": len(candidates_used),
                "selector_positive": counts["selector_positive"],
                "frequency_residual": counts["frequency_residual"],
                "new_cuts_added": new_cuts_added,
            }
        )
        if counts["frequency_residual"] == 0 or new_cuts_added == 0:
            break

    write_report(
        out,
        args,
        rows_path,
        items,
        constraints,
        candidates_all,
        candidates_used,
        synth_info,
        results,
        cycle_summaries,
    )
    print(f"WROTE {out}")
    print(f"WROTE {out.with_suffix('.rows.jsonl')}")


if __name__ == "__main__":
    main()
