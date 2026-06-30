#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import math
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SYNTH_SCRIPT = ROOT / "research_outputs" / "run_alpha_sd14_shard001_active_endpoint_synthesis.py"
DEFAULT_OUTPUT = ROOT / "research_outputs" / "alpha_sd14_endpoint_lp_diagnostic.md"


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


@dataclass(frozen=True)
class Inequality:
    name: str
    # a dot y + b >= 0, y=(p1,p2,p3,p4,p5,t)
    a: tuple[F, F, F, F, F, F]
    b: F
    kind: str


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
    return (cut.serial, cut.vertex, cut.index, cut.slab)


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


def build_inequalities(cuts: list[Cut], lower: F, max_main: F, max_p5: F, max_t: F | None) -> list[Inequality]:
    inequalities: list[Inequality] = []
    for idx, cut in enumerate(cuts, start=1):
        c0, c1, c2, c3, c4, c5 = cut.coeffs
        inequalities.append(
            Inequality(
                name=f"cut{idx}:serial{cut.serial}:{cut.vertex}:{cut.index}",
                a=(c1, c2, c3, c4, c5, F(-1)),
                b=c0,
                kind="endpoint",
            )
        )

    upper_bounds = [max_main, max_main, max_main, max_main, max_p5]
    for i in range(5):
        a_lower = [F(0)] * 6
        a_lower[i] = F(1)
        inequalities.append(Inequality(name=f"p{i+1}_lower", a=tuple(a_lower), b=-lower, kind="bound"))
        a_upper = [F(0)] * 6
        a_upper[i] = F(-1)
        inequalities.append(Inequality(name=f"p{i+1}_upper", a=tuple(a_upper), b=upper_bounds[i], kind="bound"))
    inequalities.append(Inequality(name="t_lower", a=(F(0), F(0), F(0), F(0), F(0), F(1)), b=F(0), kind="bound"))
    if max_t is not None:
        inequalities.append(Inequality(name="t_upper", a=(F(0), F(0), F(0), F(0), F(0), F(-1)), b=max_t, kind="bound"))
    return inequalities


def solve_linear_float(rows: list[Inequality]) -> list[float] | None:
    n = 6
    mat = [[float(value) for value in row.a] + [-float(row.b)] for row in rows]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(mat[r][col]))
        if abs(mat[pivot][col]) < 1e-14:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = 1.0 / mat[col][col]
        for j in range(col, n + 1):
            mat[col][j] *= inv
        for r in range(n):
            if r == col:
                continue
            factor = mat[r][col]
            if factor == 0.0:
                continue
            for j in range(col, n + 1):
                mat[r][j] -= factor * mat[col][j]
    return [mat[i][n] for i in range(n)]


def solve_linear_exact(rows: list[Inequality]) -> tuple[F, F, F, F, F, F] | None:
    n = 6
    mat = [[value for value in row.a] + [-row.b] for row in rows]
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if mat[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            return None
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
        inv = F(1, 1) / mat[col][col]
        for j in range(col, n + 1):
            mat[col][j] *= inv
        for r in range(n):
            if r == col:
                continue
            factor = mat[r][col]
            if factor == 0:
                continue
            for j in range(col, n + 1):
                mat[r][j] -= factor * mat[col][j]
    return tuple(mat[i][n] for i in range(n))  # type: ignore[return-value]


def min_slack_float(ineqs: list[Inequality], y: list[float]) -> float:
    return min(sum(float(a) * yy for a, yy in zip(row.a, y)) + float(row.b) for row in ineqs)


def min_slack_exact(ineqs: list[Inequality], y: tuple[F, F, F, F, F, F]) -> F:
    return min(sum(a * yy for a, yy in zip(row.a, y)) + row.b for row in ineqs)


def enumerate_vertices(
    ineqs: list[Inequality],
    max_combos: int | None,
    endpoint_required: bool,
    top_keep: int,
    force_active_bound_names: set[str] | None = None,
) -> tuple[list[tuple[float, tuple[int, ...], list[float]]], int, int]:
    n = 6
    best: list[tuple[float, tuple[int, ...], list[float]]] = []
    attempted = 0
    feasible = 0
    forced = []
    if force_active_bound_names:
        name_to_index = {row.name: index for index, row in enumerate(ineqs)}
        missing = sorted(force_active_bound_names - set(name_to_index))
        if missing:
            raise ValueError(f"unknown forced active bounds: {missing}")
        forced = [name_to_index[name] for name in sorted(force_active_bound_names)]
        if any(ineqs[index].kind != "bound" for index in forced):
            raise ValueError("forced active constraints must be bound constraints")
        if len(forced) >= n:
            raise ValueError("too many forced active constraints")
    remaining = [index for index in range(len(ineqs)) if index not in set(forced)]
    choose = n - len(forced)
    total = math.comb(len(remaining), choose)
    limit = total if max_combos is None or max_combos <= 0 else min(total, max_combos)
    for tail_combo in itertools.combinations(remaining, choose):
        if attempted >= limit:
            break
        combo = tuple(sorted(tuple(forced) + tail_combo))
        if endpoint_required and not any(ineqs[i].kind == "endpoint" for i in combo):
            continue
        attempted += 1
        rows = [ineqs[i] for i in combo]
        y = solve_linear_float(rows)
        if y is None:
            continue
        slack = min_slack_float(ineqs, y)
        if slack < -1e-9:
            continue
        feasible += 1
        score = y[5]
        best.append((score, combo, y))
        best.sort(key=lambda item: item[0], reverse=True)
        if len(best) > top_keep:
            best.pop()
    return best, attempted, feasible


def exactify_best(
    ineqs: list[Inequality],
    best_float: list[tuple[float, tuple[int, ...], list[float]]],
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for score, combo, y_float in best_float:
        rows = [ineqs[i] for i in combo]
        y_exact = solve_linear_exact(rows)
        if y_exact is None:
            continue
        slack = min_slack_exact(ineqs, y_exact)
        out.append(
            {
                "float_t": score,
                "combo": combo,
                "active_names": [ineqs[i].name for i in combo],
                "y_float": y_float,
                "y_exact": y_exact,
                "t_exact": y_exact[5],
                "min_slack_exact": slack,
                "exact_feasible": slack >= 0,
                "positive_endpoint_margin": y_exact[5] > 0,
                "strict_lp_slack": slack > 0,
            }
        )
    out.sort(key=lambda row: row["t_exact"], reverse=True)
    return out


def endpoint_value(cut: Cut, selector: tuple[F, F, F, F, F, F]) -> F:
    return synth.dot(cut.coeffs, selector)


def write_report(
    out: Path,
    args: argparse.Namespace,
    cuts: list[Cut],
    ineqs: list[Inequality],
    best_exact: list[dict[str, Any]],
    attempted: int,
    feasible_float: int,
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    cut_sources = Counter(cut.source for cut in cuts)
    cut_shapes = Counter((cut.vertex, cut.index) for cut in cuts)
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Endpoint LP Diagnostic\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This local diagnostic converts active Bernstein endpoint failures into "
            "linear inequalities in a normalized selector `p=(1,p1,p2,p3,p4,p5)`. "
            "It searches bounded LP vertices for a single selector maximizing the "
            "minimum endpoint slack `t`. This is a strategy diagnostic only.\n\n"
        )
        handle.write("## Parameters\n\n```text\n")
        handle.write(f"limit: {args.limit}\n")
        handle.write(f"serial: {args.serial}\n")
        handle.write(f"lower: {args.lower}\n")
        handle.write(f"max_main_coeff: {args.max_main_coeff}\n")
        handle.write(f"max_p5: {args.max_p5}\n")
        handle.write(f"max_t: {args.max_t}\n")
        handle.write(f"max_combos: {args.max_combos}\n")
        handle.write(f"force_active_bound: {args.force_active_bound}\n")
        handle.write(f"extra_cut_rows: {[str(path) for path in args.extra_cut_rows]}\n")
        handle.write("```\n\n")
        handle.write("## Cut Universe\n\n```text\n")
        handle.write(f"cuts: {len(cuts)}\n")
        handle.write(f"inequalities including bounds: {len(ineqs)}\n")
        handle.write(f"float vertex combos attempted: {attempted}\n")
        handle.write(f"float feasible vertices: {feasible_float}\n")
        handle.write("```\n\n")
        handle.write("Cut sources:\n\n```text\n")
        for source, count in cut_sources.most_common():
            handle.write(f"{source}: {count}\n")
        handle.write("```\n\n")
        handle.write("Cut shapes:\n\n```text\n")
        for (vertex, index), count in cut_shapes.most_common():
            handle.write(f"{vertex} {index}: {count}\n")
        handle.write("```\n\n")

        handle.write("## LP Result\n\n")
        if not best_exact:
            handle.write("No feasible LP vertex was found by the configured enumeration.\n")
            return
        best = best_exact[0]
        y = best["y_exact"]
        selector = (F(1), y[0], y[1], y[2], y[3], y[4])
        values = [endpoint_value(cut, selector) for cut in cuts]
        handle.write("```text\n")
        handle.write(f"exact_feasible: {best['exact_feasible']}\n")
        handle.write(f"positive_endpoint_margin: {best['positive_endpoint_margin']}\n")
        handle.write(f"strict_lp_slack: {best['strict_lp_slack']}\n")
        handle.write(f"t_exact: {format_fraction(best['t_exact'])}\n")
        handle.write(f"min_slack_exact: {format_fraction(best['min_slack_exact'])}\n")
        handle.write(f"selector: {selector_text(selector)}\n")
        handle.write(f"min_endpoint_value: {format_fraction(min(values))}\n")
        handle.write(f"max_endpoint_value: {format_fraction(max(values))}\n")
        handle.write("active vertex constraints:\n")
        for name in best["active_names"]:
            handle.write(f"  {name}\n")
        handle.write("```\n\n")

        handle.write("Top exact candidates:\n\n```text\n")
        for row in best_exact[:10]:
            yy = row["y_exact"]
            handle.write(
                f"t={format_fraction(row['t_exact'])} "
                f"min_slack={format_fraction(row['min_slack_exact'])} "
                f"positive_endpoint_margin={row['positive_endpoint_margin']} "
                f"strict_lp_slack={row['strict_lp_slack']} "
                f"selector={selector_text((F(1), yy[0], yy[1], yy[2], yy[3], yy[4]))}\n"
            )
        handle.write("```\n")


def write_replay_report(
    out: Path,
    args: argparse.Namespace,
    rows_path: Path,
    items: list[Any],
    cuts: list[Cut],
    selector: tuple[F, F, F, F, F, F],
    results: list[dict[str, Any]],
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    sidecar = synth.write_jsonl_sidecar(out, results)
    counts = Counter(row["kind"] for row in results)
    values = [endpoint_value(cut, selector) for cut in cuts]
    with out.open("w", encoding="utf-8") as handle:
        handle.write("# Alpha SD14 Endpoint LP Selector Replay\n\n")
        handle.write("classification: exploratory-diagnostic-not-proof-evidence\n\n")
        handle.write(
            "This local replay takes the best endpoint-LP selector and checks it "
            "against the loaded residual rows using the exact Bernstein frequency "
            "routine. This is still a strategy diagnostic, not audited proof evidence.\n\n"
        )
        handle.write("## Inputs\n\n")
        handle.write(f"- rows JSONL: `{rows_path}`\n")
        handle.write(f"- replay sidecar: `{sidecar}`\n\n")
        handle.write("## Selector\n\n```text\n")
        handle.write(f"name: lp_endpoint_margin_top\n")
        handle.write(f"selector: {selector_text(selector)}\n")
        handle.write(f"endpoint_cut_count: {len(cuts)}\n")
        handle.write(f"endpoint_min_value: {format_fraction(min(values))}\n")
        handle.write(f"endpoint_max_value: {format_fraction(max(values))}\n")
        handle.write("```\n\n")
        handle.write("## Replay Parameters\n\n```text\n")
        handle.write(f"rows loaded: {len(items)}\n")
        handle.write(f"max frequency depth: {args.replay_max_depth}\n")
        handle.write(f"recomputed Hurwitz Delta4: {int(args.replay_check_hurwitz)}\n")
        handle.write(f"workers: {args.replay_workers}\n")
        handle.write("```\n\n")
        handle.write("## Replay Counts\n\n```text\n")
        handle.write(f"selector_positive_rows: {counts['selector_positive']}\n")
        handle.write(f"frequency_residual_rows: {counts['frequency_residual']}\n")
        if args.replay_check_hurwitz:
            hurwitz_failures = sum(1 for row in results if row["hurwitz"] and not row["hurwitz"]["ok"])
            handle.write(f"hurwitz_recompute_failures: {hurwitz_failures}\n")
        handle.write("```\n\n")
        residual_rows = [row for row in results if row["kind"] != "selector_positive"]
        if residual_rows:
            handle.write("## Residual Ledger\n\n```text\n")
            for row in residual_rows:
                handle.write(synth.result_line(row) + "\n")
            handle.write("```\n\n")
        handle.write("## Row Ledger\n\n```text\n")
        for row in results:
            handle.write(synth.result_line(row) + "\n")
        handle.write("```\n")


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
    parser.add_argument("--max-t", type=F, default=F(1000))
    parser.add_argument("--max-combos", type=int, default=0, help="0 means enumerate all combinations")
    parser.add_argument("--top-keep", type=int, default=25)
    parser.add_argument("--force-active-bound", action="append", default=[])
    parser.add_argument("--replay-output", type=Path, default=None)
    parser.add_argument("--replay-max-depth", type=int, default=20)
    parser.add_argument("--replay-workers", type=int, default=synth.worker_count_default())
    parser.add_argument("--replay-progress-every", type=int, default=16)
    parser.add_argument("--replay-check-hurwitz", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_path = resolve(args.rows)
    out = resolve(args.output)
    items = synth.load_probe_rows(rows_path, args.limit)
    if args.serial:
        wanted = set(args.serial)
        items = [item for item in items if item.serial in wanted]
    item_by_serial = {item.serial: item for item in items}
    if not items:
        raise SystemExit("no residual rows loaded after serial filtering")
    cuts = load_initial_cuts(items, "initial_probe")
    for path in args.extra_cut_rows:
        cuts.extend(load_sidecar_cuts(path, item_by_serial, Path(path).name))
    cuts = dedupe_cuts(cuts)
    ineqs = build_inequalities(cuts, args.lower, args.max_main_coeff, args.max_p5, args.max_t)
    best_float, attempted, feasible_float = enumerate_vertices(
        ineqs,
        max_combos=args.max_combos,
        endpoint_required=True,
        top_keep=args.top_keep,
        force_active_bound_names=set(args.force_active_bound),
    )
    best_exact = exactify_best(ineqs, best_float)
    write_report(out, args, cuts, ineqs, best_exact, attempted, feasible_float)
    print(f"WROTE {out}")
    if args.replay_output is not None and best_exact:
        best = best_exact[0]
        y = best["y_exact"]
        selector = (F(1), y[0], y[1], y[2], y[3], y[4])
        active_min = min(endpoint_value(cut, selector) for cut in cuts)
        candidate = synth.Candidate(
            name="lp_endpoint_margin_top",
            selector=selector,
            source=f"endpoint_lp:{out.name}",
            active_min=active_min,
        )
        replay_results = synth.run_pool(
            items,
            [candidate],
            workers=args.replay_workers,
            max_depth=args.replay_max_depth,
            check_hurwitz=args.replay_check_hurwitz,
            progress_every=args.replay_progress_every,
        )
        replay_out = resolve(args.replay_output)
        write_replay_report(replay_out, args, rows_path, items, cuts, selector, replay_results)
        print(f"WROTE {replay_out}")
        print(f"WROTE {replay_out.with_suffix('.rows.jsonl')}")


if __name__ == "__main__":
    main()
