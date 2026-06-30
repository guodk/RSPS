#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import multiprocessing as mp
import os
import shutil
import time
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SIDECAR = ROOT / "inputs" / "core_band_transition_active_face_barrier_l8.sidecar.jsonl"
DEFAULT_REPORT = ROOT / "research_outputs" / "exact_matrix_lp_fixed_projection_report.md"
DEFAULT_CERT = ROOT / "research_outputs" / "exact_matrix_lp_fixed_projection_certificate.json"
EXPECTED_SIDECAR_SHA256 = "07578a015afb06eb6d4607347e102612d44467ea0bbed0c05fe21505dec5cbb8"

G_ROWS: list["Ineq"] = []
G_DIM = 0
G_PREFILTER = "float"
G_FLOAT_TOL = 1e-8
G_STOP_ON_POSITIVE = True


@dataclass(frozen=True)
class FaceCut:
    line_no: int
    source: str
    cycle_added: int | None
    serial: int
    vertex: str
    index: tuple[int, ...]
    slab: tuple[str, str]
    coeffs_fixed: tuple[F, ...]


@dataclass(frozen=True)
class Ineq:
    row_id: str
    name: str
    kind: str
    a: tuple[F, ...]
    b: F
    cut: FaceCut | None = None


@dataclass
class Candidate:
    variables: tuple[F, ...]
    min_slack: F
    active_combo: tuple[int, ...]


@dataclass
class ChunkResult:
    attempted: int = 0
    float_singular: int = 0
    float_rejected: int = 0
    float_survivors: int = 0
    exact_checked: int = 0
    exact_singular: int = 0
    exact_rejected: int = 0
    exact_feasible: int = 0
    best: Candidate | None = None
    positive: Candidate | None = None


def parse_fraction(value: Any) -> F:
    return F(str(value))


def fmt(value: F | None) -> str:
    if value is None:
        return "-"
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_index(values: Iterable[Any]) -> tuple[int, ...]:
    return tuple(int(value) for value in values)


def load_sidecar(path: Path) -> tuple[dict[str, Any], list[FaceCut], list[dict[str, Any]]]:
    metadata: dict[str, Any] = {}
    cuts: list[FaceCut] = []
    minimax: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            row = json.loads(line)
            kind = row.get("kind")
            if kind == "metadata":
                metadata = row
            elif kind == "face_cut":
                coeffs = tuple(parse_fraction(value) for value in row["coeffs_fixed_projection"])
                if len(coeffs) != 6:
                    raise SystemExit(f"bad fixed coefficient length on sidecar line {line_no}: {len(coeffs)}")
                cuts.append(
                    FaceCut(
                        line_no=line_no,
                        source=str(row["source"]),
                        cycle_added=row.get("cycle_added"),
                        serial=int(row["serial"]),
                        vertex=str(row["vertex"]),
                        index=parse_index(row["index"]),
                        slab=(str(row["slab"][0]), str(row["slab"][1])),
                        coeffs_fixed=coeffs,
                    )
                )
            elif kind == "minimax":
                minimax.append(row)
    if not cuts:
        raise SystemExit(f"no face_cut rows in {path}")
    return metadata, cuts, minimax


def build_fixed_rows(
    cuts: list[FaceCut],
    lower: F,
    max_main: F,
    max_p5: F,
    include_t_upper: bool,
    max_t: F,
) -> tuple[list[Ineq], list[str]]:
    variables = ["p1", "p2", "p3", "p4", "p5", "t"]
    rows: list[Ineq] = []
    for idx, cut in enumerate(cuts, start=1):
        c0, c1, c2, c3, c4, c5 = cut.coeffs_fixed
        rows.append(
            Ineq(
                row_id=f"cut{idx}",
                name=f"cut{idx}:line{cut.line_no}:{cut.source}:serial{cut.serial}:{cut.vertex}:{cut.index}",
                kind="cut",
                a=(c1, c2, c3, c4, c5, F(-1)),
                b=c0,
                cut=cut,
            )
        )

    uppers = [max_main, max_main, max_main, max_main, max_p5]
    for idx, upper in enumerate(uppers):
        lower_row = [F(0)] * 6
        lower_row[idx] = F(1)
        rows.append(Ineq(f"{variables[idx]}_lower", f"{variables[idx]}_lower", "bound", tuple(lower_row), -lower))

        upper_row = [F(0)] * 6
        upper_row[idx] = F(-1)
        rows.append(Ineq(f"{variables[idx]}_upper", f"{variables[idx]}_upper", "bound", tuple(upper_row), upper))

    t_lower = [F(0)] * 6
    t_lower[5] = F(1)
    rows.append(Ineq("t_lower", "t_lower", "bound", tuple(t_lower), F(0)))

    if include_t_upper:
        t_upper = [F(0)] * 6
        t_upper[5] = F(-1)
        rows.append(Ineq("t_upper", "t_upper", "bound", tuple(t_upper), max_t))

    return rows, variables


def solve_float(selected: list[Ineq], dim: int) -> list[float] | None:
    mat = [[float(value) for value in row.a] + [-float(row.b)] for row in selected]
    for col in range(dim):
        pivot = max(range(col, dim), key=lambda row: abs(mat[row][col]))
        if abs(mat[pivot][col]) < 1e-13:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = 1.0 / mat[col][col]
        for idx in range(col, dim + 1):
            mat[col][idx] *= inv
        for row in range(dim):
            if row == col:
                continue
            factor = mat[row][col]
            if factor == 0.0:
                continue
            for idx in range(col, dim + 1):
                mat[row][idx] -= factor * mat[col][idx]
    return [mat[row][dim] for row in range(dim)]


def solve_exact(selected: list[Ineq], dim: int) -> tuple[F, ...] | None:
    mat = [[value for value in row.a] + [-row.b] for row in selected]
    for col in range(dim):
        pivot = None
        for row in range(col, dim):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = F(1) / mat[col][col]
        for idx in range(col, dim + 1):
            mat[col][idx] *= inv
        for row in range(dim):
            if row == col:
                continue
            factor = mat[row][col]
            if factor == 0:
                continue
            for idx in range(col, dim + 1):
                mat[row][idx] -= factor * mat[col][idx]
    return tuple(mat[row][dim] for row in range(dim))


def min_slack_float(rows: list[Ineq], values: list[float]) -> float:
    return min(sum(float(a) * value for a, value in zip(row.a, values)) + float(row.b) for row in rows)


def slacks_exact(rows: list[Ineq], values: tuple[F, ...]) -> list[F]:
    return [sum(a * value for a, value in zip(row.a, values)) + row.b for row in rows]


def init_worker(rows: list[Ineq], dim: int, prefilter: str, float_tol: float, stop_on_positive: bool) -> None:
    global G_ROWS, G_DIM, G_PREFILTER, G_FLOAT_TOL, G_STOP_ON_POSITIVE
    G_ROWS = rows
    G_DIM = dim
    G_PREFILTER = prefilter
    G_FLOAT_TOL = float_tol
    G_STOP_ON_POSITIVE = stop_on_positive


def better_candidate(new: Candidate | None, old: Candidate | None) -> Candidate | None:
    if new is None:
        return old
    if old is None:
        return new
    if new.variables[-1] > old.variables[-1]:
        return new
    if new.variables[-1] == old.variables[-1] and new.min_slack > old.min_slack:
        return new
    return old


def process_chunk(combos: list[tuple[int, ...]]) -> ChunkResult:
    rows = G_ROWS
    dim = G_DIM
    result = ChunkResult()
    for combo in combos:
        result.attempted += 1
        selected = [rows[idx] for idx in combo]
        if G_PREFILTER != "none":
            y_float = solve_float(selected, dim)
            if y_float is None:
                result.float_singular += 1
                continue
            if min_slack_float(rows, y_float) < -G_FLOAT_TOL:
                result.float_rejected += 1
                continue
            result.float_survivors += 1

        result.exact_checked += 1
        y_exact = solve_exact(selected, dim)
        if y_exact is None:
            result.exact_singular += 1
            continue
        exact_slacks = slacks_exact(rows, y_exact)
        min_slack = min(exact_slacks)
        if min_slack < 0:
            result.exact_rejected += 1
            continue
        result.exact_feasible += 1
        cand = Candidate(y_exact, min_slack, combo)
        result.best = better_candidate(cand, result.best)
        if y_exact[-1] > 0 and (result.positive is None or y_exact[-1] > result.positive.variables[-1]):
            result.positive = cand
            if G_STOP_ON_POSITIVE:
                return result
    return result


def chunked_combinations(n: int, r: int, max_combos: int, chunk_size: int):
    count = 0
    chunk: list[tuple[int, ...]] = []
    for combo in itertools.combinations(range(n), r):
        if max_combos > 0 and count >= max_combos:
            break
        chunk.append(combo)
        count += 1
        if len(chunk) >= chunk_size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk


def merge_result(total: ChunkResult, part: ChunkResult) -> None:
    total.attempted += part.attempted
    total.float_singular += part.float_singular
    total.float_rejected += part.float_rejected
    total.float_survivors += part.float_survivors
    total.exact_checked += part.exact_checked
    total.exact_singular += part.exact_singular
    total.exact_rejected += part.exact_rejected
    total.exact_feasible += part.exact_feasible
    total.best = better_candidate(part.best, total.best)
    total.positive = better_candidate(part.positive, total.positive)


def run_search(rows: list[Ineq], dim: int, args: argparse.Namespace) -> tuple[ChunkResult, bool, float]:
    started = time.time()
    total = ChunkResult()
    total_possible = math.comb(len(rows), dim)
    target = total_possible if args.max_combos == 0 else min(args.max_combos, total_possible)
    workers = max(1, args.workers)
    chunks = chunked_combinations(len(rows), dim, args.max_combos, args.chunk_size)
    stopped_on_positive = False

    if workers == 1:
        init_worker(rows, dim, args.prefilter, args.float_tol, args.stop_on_positive)
        for idx, chunk in enumerate(chunks, start=1):
            part = process_chunk(chunk)
            merge_result(total, part)
            if args.progress_every and idx % args.progress_every == 0:
                print(f"progress attempted={total.attempted}/{target} exact_checked={total.exact_checked} feasible={total.exact_feasible}", flush=True)
            if args.stop_on_positive and part.positive is not None:
                stopped_on_positive = True
                break
    else:
        with mp.Pool(
            processes=workers,
            initializer=init_worker,
            initargs=(rows, dim, args.prefilter, args.float_tol, args.stop_on_positive),
        ) as pool:
            for idx, part in enumerate(pool.imap_unordered(process_chunk, chunks, chunksize=1), start=1):
                merge_result(total, part)
                if args.progress_every and idx % args.progress_every == 0:
                    print(f"progress attempted={total.attempted}/{target} exact_checked={total.exact_checked} feasible={total.exact_feasible}", flush=True)
                if args.stop_on_positive and part.positive is not None:
                    stopped_on_positive = True
                    pool.terminate()
                    break
    return total, stopped_on_positive, time.time() - started


def candidate_slack_rows(rows: list[Ineq], candidate: Candidate) -> list[dict[str, Any]]:
    slacks = slacks_exact(rows, candidate.variables)
    out = []
    for row, slack in zip(rows, slacks):
        entry: dict[str, Any] = {
            "row_id": row.row_id,
            "name": row.name,
            "kind": row.kind,
            "slack": fmt(slack),
        }
        if row.cut is not None:
            entry.update(
                {
                    "sidecar_line": row.cut.line_no,
                    "source": row.cut.source,
                    "serial": row.cut.serial,
                    "vertex": row.cut.vertex,
                    "index": list(row.cut.index),
                    "slab": list(row.cut.slab),
                }
            )
        out.append(entry)
    return out


def write_certificate(
    path: Path,
    args: argparse.Namespace,
    sidecar: Path,
    sidecar_sha: str,
    metadata: dict[str, Any],
    cuts: list[FaceCut],
    rows: list[Ineq],
    variables: list[str],
    result: ChunkResult,
    stopped_on_positive: bool,
    elapsed: float,
) -> dict[str, Any]:
    best = result.best
    positive = result.positive
    total_possible = math.comb(len(rows), len(variables))
    exhaustive = args.max_combos == 0 and not stopped_on_positive and result.attempted == total_possible
    if positive is not None:
        status = "feasible_candidate"
        selected = positive
    elif best is not None:
        status = "nonpositive_best_vertex"
        selected = best
    elif exhaustive and args.prefilter == "none":
        status = "no_feasible_vertex_exhaustive"
        selected = None
    else:
        status = "undecided_no_candidate_found"
        selected = None

    cert: dict[str, Any] = {
        "metadata": {
            "classification": "local-non-terminal-exact-matrix-lp",
            "status": status,
            "sidecar_path": str(sidecar),
            "sidecar_sha256": sidecar_sha,
            "expected_sidecar_sha256": EXPECTED_SIDECAR_SHA256,
            "transition_slab": metadata.get("transition_slab"),
            "replay_slab": metadata.get("replay_slab"),
            "scope": "limit8 transition band only",
            "template": "fixed_projection",
            "variables": variables,
            "bounds": {
                "lower": fmt(args.lower),
                "max_main_coeff": fmt(args.max_main_coeff),
                "max_p5": fmt(args.max_p5),
                "include_t_upper": args.include_t_upper,
                "max_t": fmt(args.max_t),
            },
            "prefilter": args.prefilter,
            "max_combos": args.max_combos,
            "workers": args.workers,
            "chunk_size": args.chunk_size,
            "stop_on_positive": args.stop_on_positive,
            "stopped_on_positive": stopped_on_positive,
            "exhaustive_all_combinations": exhaustive,
            "elapsed_seconds": elapsed,
        },
        "matrix": {
            "face_cuts": len(cuts),
            "rows_with_bounds": len(rows),
            "dimension": len(variables),
            "total_vertex_combinations": total_possible,
        },
        "counts": {
            "attempted": result.attempted,
            "float_singular": result.float_singular,
            "float_rejected": result.float_rejected,
            "float_survivors": result.float_survivors,
            "exact_checked": result.exact_checked,
            "exact_singular": result.exact_singular,
            "exact_rejected": result.exact_rejected,
            "exact_feasible": result.exact_feasible,
        },
        "row_table": [
            {
                "row_id": row.row_id,
                "name": row.name,
                "kind": row.kind,
                "sidecar_line": None if row.cut is None else row.cut.line_no,
                "source": None if row.cut is None else row.cut.source,
                "serial": None if row.cut is None else row.cut.serial,
                "vertex": None if row.cut is None else row.cut.vertex,
                "index": None if row.cut is None else list(row.cut.index),
                "slab": None if row.cut is None else list(row.cut.slab),
            }
            for row in rows
        ],
    }
    if selected is not None:
        cert["candidate"] = {
            "variables": {name: fmt(value) for name, value in zip(variables, selected.variables)},
            "p_star": ["1"] + [fmt(value) for value in selected.variables[:5]],
            "t_margin": fmt(selected.variables[-1]),
            "min_slack": fmt(selected.min_slack),
            "active_combo_row_ids": [rows[idx].row_id for idx in selected.active_combo],
            "slacks": candidate_slack_rows(rows, selected),
        }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cert, indent=2, sort_keys=True), encoding="utf-8")
    return cert


def write_report(path: Path, cert: dict[str, Any], minimax: list[dict[str, Any]]) -> None:
    md = cert["metadata"]
    counts = cert["counts"]
    matrix = cert["matrix"]
    candidate = cert.get("candidate")
    with path.open("w", encoding="utf-8") as handle:
        handle.write("# Exact Matrix LP Fixed-Projection Run\n\n")
        handle.write("classification: local-non-terminal-exact-matrix-lp\n\n")
        handle.write(
            "This run reads the compact active-face sidecar and solves the "
            "fixed-projection matrix LP by vertex enumeration. It is local to "
            "the declared `limit=8` transition-band face matrix. A positive "
            "candidate is only a candidate for later full positivity "
            "certification; a negative or undecided run is not a theorem about "
            "the original interval-family problem.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        for key in [
            "status",
            "sidecar_path",
            "sidecar_sha256",
            "template",
            "variables",
            "prefilter",
            "max_combos",
            "workers",
            "chunk_size",
            "stop_on_positive",
            "stopped_on_positive",
            "exhaustive_all_combinations",
            "elapsed_seconds",
        ]:
            handle.write(f"{key}: {md.get(key)}\n")
        handle.write("```\n\n")

        handle.write("## Matrix\n\n```text\n")
        handle.write(f"face_cuts: {matrix['face_cuts']}\n")
        handle.write(f"rows_with_bounds: {matrix['rows_with_bounds']}\n")
        handle.write(f"dimension: {matrix['dimension']}\n")
        handle.write(f"total_vertex_combinations: {matrix['total_vertex_combinations']}\n")
        for row in minimax:
            handle.write(
                f"prior_minimax template={row.get('template')} status={row.get('status')} "
                f"attempted={row.get('attempted')} checked_exact={row.get('checked_exact')}\n"
            )
        handle.write("```\n\n")

        handle.write("## Search Counts\n\n```text\n")
        for key, value in counts.items():
            handle.write(f"{key}: {value}\n")
        handle.write("```\n\n")

        handle.write("## Result\n\n")
        if candidate and md["status"] == "feasible_candidate":
            handle.write("An exact positive fixed-projection candidate was found for the frozen matrix.\n\n")
            handle.write("```text\n")
            handle.write(f"p_star: ({','.join(candidate['p_star'])})\n")
            handle.write(f"t_margin: {candidate['t_margin']}\n")
            handle.write(f"min_slack: {candidate['min_slack']}\n")
            handle.write(f"active_combo_row_ids: {candidate['active_combo_row_ids']}\n")
            handle.write("```\n\n")
            handle.write(
                "Next obligation: replay this `p_*` against the full row/vertex "
                "polynomial constraints and produce Markov-Lukacs/Sturm or "
                "equivalent exact local positivity certificates.\n"
            )
        elif candidate:
            handle.write("No positive candidate was returned, but a best exact feasible vertex was recorded.\n\n")
            handle.write("```text\n")
            handle.write(f"p_star: ({','.join(candidate['p_star'])})\n")
            handle.write(f"t_margin: {candidate['t_margin']}\n")
            handle.write(f"min_slack: {candidate['min_slack']}\n")
            handle.write("```\n")
        else:
            handle.write("No exact feasible vertex candidate was recorded in this run.\n\n")
            handle.write(
                "If `exhaustive_all_combinations` is false, this is only an "
                "undecided bounded run. If it is true with `prefilter=none`, it "
                "is an exhaustive result for this frozen finite matrix, still "
                "local and non-terminal.\n"
            )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sidecar", type=Path, default=DEFAULT_SIDECAR)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERT)
    parser.add_argument("--lower", type=F, default=F(1, 1000000))
    parser.add_argument("--max-main-coeff", type=F, default=F(20000))
    parser.add_argument("--max-p5", type=F, default=F(10))
    parser.add_argument("--include-t-upper", action="store_true")
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--max-combos", type=int, default=0, help="0 means all combinations")
    parser.add_argument("--workers", type=int, default=max(1, os.cpu_count() or 1))
    parser.add_argument("--chunk-size", type=int, default=1000)
    parser.add_argument("--prefilter", choices=["none", "float"], default="float")
    parser.add_argument("--float-tol", type=float, default=1e-8)
    parser.add_argument("--stop-on-positive", action="store_true", default=True)
    parser.add_argument("--no-stop-on-positive", dest="stop_on_positive", action="store_false")
    parser.add_argument("--progress-every", type=int, default=50)
    parser.add_argument("--min-free-gb", type=F, default=F(1, 1))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    free_bytes = shutil.disk_usage(ROOT).free
    min_free = int(args.min_free_gb * (1024**3))
    if free_bytes < min_free:
        raise SystemExit(f"aborted_low_disk: free_bytes={free_bytes} min_required={min_free}")

    sidecar = args.sidecar if args.sidecar.is_absolute() else ROOT / args.sidecar
    report = args.report if args.report.is_absolute() else ROOT / args.report
    certificate = args.certificate if args.certificate.is_absolute() else ROOT / args.certificate
    sidecar_sha = sha256_file(sidecar)
    if sidecar_sha != EXPECTED_SIDECAR_SHA256:
        print(f"WARNING sidecar sha mismatch: {sidecar_sha} expected {EXPECTED_SIDECAR_SHA256}", flush=True)

    metadata, cuts, minimax = load_sidecar(sidecar)
    rows, variables = build_fixed_rows(cuts, args.lower, args.max_main_coeff, args.max_p5, args.include_t_upper, args.max_t)
    result, stopped_on_positive, elapsed = run_search(rows, len(variables), args)
    cert = write_certificate(certificate, args, sidecar, sidecar_sha, metadata, cuts, rows, variables, result, stopped_on_positive, elapsed)
    write_report(report, cert, minimax)
    print(f"WROTE {report}")
    print(f"WROTE {certificate}")
    print(f"STATUS {cert['metadata']['status']}")


if __name__ == "__main__":
    main()
