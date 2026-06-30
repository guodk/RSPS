from __future__ import annotations

from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
from pathlib import Path
import multiprocessing as mp
import os
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import CheckResult, RSPRContext, selector  # noqa: E402


ctx = RSPRContext()

OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_frequency_residual_closure_18.md"
)

ALPHA = (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000))

SELECTORS = [
    ("b_7299", selector(7520, 10010, 10010, 7299, F(9, 100))),
    ("b_001", selector(7520, 10010, 10010, 7299, F(1, 100))),
    ("b_0001", selector(7520, 10010, 10010, 7299, F(1, 10000))),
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

DIM_NAMES = {
    1: "q1",
    2: "q2",
    3: "q3",
    4: "q5",
    5: "h4",
}


def parse_interval(left: str, right: str) -> tuple[F, F]:
    return F(left), F(right)


def interval_text(interval: tuple[F, F]) -> str:
    return f"[{interval[0]},{interval[1]}]"


def box_text(box: list[tuple[F, F]]) -> str:
    return (
        f"q1={interval_text(box[1])}; "
        f"q2={interval_text(box[2])}; "
        f"q3={interval_text(box[3])}; "
        f"q5={interval_text(box[4])}; "
        f"h4={interval_text(box[5])}"
    )


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_dim(box: list[tuple[F, F]], dim: int) -> list[tuple[str, list[tuple[F, F]]]]:
    children = []
    for side, child_interval in enumerate(bisect_interval(box[dim])):
        child = list(box)
        child[dim] = child_interval
        children.append((f"{DIM_NAMES[dim]}{side}", child))
    return children


def split_by_dims(
    box: list[tuple[F, F]], dims: tuple[int, ...]
) -> list[tuple[str, list[tuple[F, F]]]]:
    children = [("", box)]
    for dim in dims:
        next_children = []
        for prefix, current in children:
            for suffix, child in split_dim(current, dim):
                label = suffix if not prefix else f"{prefix}_{suffix}"
                next_children.append((label, child))
        children = next_children
    return children


def residual_boxes() -> list[tuple[str, list[tuple[F, F]]]]:
    rows = [
        (
            "closure15_unique_frequency_residual",
            ("5537791/1073741824", "169/32768"),
            ("1605631/1073741824", "49/32768"),
            ("2162687/2147483648", "4325375/4294967296"),
            ("34815/33554432", "139261/134217728"),
            ("3228477/512000000", "2017799/320000000"),
        ),
        (
            "closure17_c10_C_H_101_q3H_h4H_q31_h41_q51_q51_q20",
            ("2768895/536870912", "169/32768"),
            ("401407/268435456", "1605629/1073741824"),
            ("2162687/2147483648", "33/32768"),
            ("278527/268435456", "17/16384"),
            ("8071189/1280000000", "2017799/320000000"),
        ),
        (
            "closure17_c11_C_H_011_q3L_h4H_q30_h41_q51_q50_q21",
            ("1384447/268435456", "2768895/536870912"),
            ("1605631/1073741824", "49/32768"),
            ("540671/536870912", "4325371/4294967296"),
            ("139263/134217728", "278527/268435456"),
            ("8071189/1280000000", "2017799/320000000"),
        ),
        (
            "closure17_c11_C_H_111_q3H_h4H_q30_h40_q50_q51_q20",
            ("2768895/536870912", "169/32768"),
            ("802815/536870912", "1605631/1073741824"),
            ("2162687/2147483648", "4325375/4294967296"),
            ("278525/268435456", "139263/134217728"),
            ("4035591/640000000", "8071189/1280000000"),
        ),
        (
            "closure17_c11_M_H_011_q3H_h4H_q30_h41_q51_q51_q20",
            ("2768895/536870912", "5537791/1073741824"),
            ("1605631/1073741824", "3211263/2147483648"),
            ("4325375/4294967296", "8650751/8589934592"),
            ("278523/268435456", "69631/67108864"),
            ("3228477/512000000", "2017799/320000000"),
        ),
        (
            "closure17_c12_M_H_111_q3H_h4H_q30_h40_q51_q51_q20",
            ("5537791/1073741824", "169/32768"),
            ("1605631/1073741824", "3211263/2147483648"),
            ("2162687/2147483648", "4325375/4294967296"),
            ("278523/268435456", "69631/67108864"),
            ("8071189/1280000000", "3228477/512000000"),
        ),
    ]
    boxes = []
    for label, q1, q2, q3, q5, h4 in rows:
        boxes.append(
            (
                label,
                [
                    ALPHA,
                    parse_interval(*q1),
                    parse_interval(*q2),
                    parse_interval(*q3),
                    parse_interval(*q5),
                    parse_interval(*h4),
                ],
            )
        )
    return boxes


def first_frequency_certificate(
    box: list[tuple[F, F]], max_depth: int = 24
) -> tuple[str | None, CheckResult]:
    failures = []
    for name, sel in SELECTORS:
        result = ctx.frequency_positive(box, sel, max_depth=max_depth)
        if result.ok:
            return name, result
        failures.append((name, result))
    return None, max(failures, key=lambda item: item[1].value)[1]


def classify(box: list[tuple[F, F]]) -> tuple[str, CheckResult, CheckResult, str | None]:
    hurwitz = ctx.hurwitz_positive_delta4(box)
    if hurwitz.ok:
        selector_name, frequency = first_frequency_certificate(box)
        if selector_name is not None:
            return "selector_positive", hurwitz, frequency, selector_name
        return "frequency_residual", hurwitz, frequency, None
    empty = ctx.hurwitz_empty_delta4(box)
    if empty.ok:
        return "hurwitz_empty", hurwitz, empty, None
    return "hurwitz_mixed", hurwitz, empty, None


def classify_task(
    task: tuple[str, list[tuple[F, F]]]
) -> tuple[str, str, list[tuple[F, F]], CheckResult, CheckResult, str | None]:
    label, box = task
    kind, hurwitz, blocker, selector_name = classify(box)
    return label, kind, box, hurwitz, blocker, selector_name


def worker_count() -> int:
    return max(1, min(6, os.cpu_count() or 1))


def classify_tasks(
    tasks: list[tuple[str, list[tuple[F, F]]]]
) -> list[tuple[str, str, list[tuple[F, F]], CheckResult, CheckResult, str | None]]:
    results = []
    workers = worker_count()
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("fork")) as pool:
        futures = [pool.submit(classify_task, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if completed % 20 == 0:
                print("PROGRESS", completed, "of", len(tasks), flush=True)
    return sorted(results, key=lambda item: item[0])


def summarize(
    results: list[tuple[str, str, list[tuple[F, F]], CheckResult, CheckResult, str | None]]
) -> tuple[Counter[str], Counter[str]]:
    counts: Counter[str] = Counter()
    selector_counts: Counter[str] = Counter()
    for _label, kind, _box, _hurwitz, _blocker, selector_name in results:
        counts[kind] += 1
        if selector_name is not None:
            selector_counts[selector_name] += 1
    return counts, selector_counts


def format_counts(counts: Counter[str]) -> str:
    return (
        f"selector_positive={counts['selector_positive']}, "
        f"frequency_residual={counts['frequency_residual']}, "
        f"hurwitz_empty={counts['hurwitz_empty']}, "
        f"hurwitz_mixed={counts['hurwitz_mixed']}"
    )


def main() -> None:
    boxes = residual_boxes()
    parent_results = classify_tasks(boxes)
    parent_counts, _parent_selector_counts = summarize(parent_results)
    print("PARENTS", format_counts(parent_counts), flush=True)

    one_dim_results: dict[str, list[tuple[str, str, list[tuple[F, F]], CheckResult, CheckResult, str | None]]] = {}
    one_dim_selector_counts: dict[str, Counter[str]] = {}
    for dim, dim_name in DIM_NAMES.items():
        tasks = []
        for label, box in boxes:
            for suffix, child in split_dim(box, dim):
                tasks.append((f"{label}_{suffix}", child))
        results = classify_tasks(tasks)
        one_dim_results[dim_name] = results
        _counts, selector_counts = summarize(results)
        one_dim_selector_counts[dim_name] = selector_counts
        print("ONE_DIM", dim_name, format_counts(_counts), flush=True)

    pair_candidates = [
        (2, 4),
        (2, 3),
        (3, 4),
        (1, 2),
        (2, 5),
        (3, 5),
    ]
    pair_results: dict[str, list[tuple[str, str, list[tuple[F, F]], CheckResult, CheckResult, str | None]]] = {}
    pair_selector_counts: dict[str, Counter[str]] = {}
    for dims in pair_candidates:
        tag = "_".join(DIM_NAMES[dim] for dim in dims)
        tasks = []
        for label, box in boxes:
            for suffix, child in split_by_dims(box, dims):
                tasks.append((f"{label}_{suffix}", child))
        results = classify_tasks(tasks)
        pair_results[tag] = results
        _counts, selector_counts = summarize(results)
        pair_selector_counts[tag] = selector_counts
        print("PAIR", tag, format_counts(_counts), flush=True)

    lines: list[str] = [
        "# Computation / Sketch Diagnostic",
        "",
        "Classification: `partial-r2-frequency-residual-closure`.",
        "",
        "This packet attacks the six current `000x` R2 frequency residuals:",
        "the unique closure-15 residual and the five q5/q2 residual children",
        "from closure 17. It uses only the current four-vertex selector list",
        "and exact Bernstein checks from `tools/rspr_bernstein.py`.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global",
        "proof, not a counterexample, not a no-common-`P^5` obstruction,",
        "and not branch exhaustion.",
        "",
        "## Inputs",
        "",
        "- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_15.md`",
        "- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md`",
        "- `tools/rspr_bernstein.py`",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_frequency_residual_closure_18.py",
        "```",
        "",
        "## Parent Check",
        "",
        "```text",
        f"parents checked: {len(parent_results)}",
        format_counts(parent_counts),
        "```",
        "",
    ]

    lines.extend(["Parent residuals:", "", "```text"])
    for label, kind, box, hurwitz, blocker, selector_name in parent_results:
        selector_part = f"; selector={selector_name}" if selector_name is not None else ""
        lines.append(
            f"- {label}: {kind}{selector_part}; {box_text(box)}; "
            f"H={hurwitz}; B={blocker}"
        )
    lines.extend(["```", ""])

    lines.extend(["## One-Dimensional Split Probe", ""])
    lines.append("Each parent is split once in the displayed coordinate.")
    lines.append("")
    lines.append("```text")
    for dim_name, results in one_dim_results.items():
        counts, _selector_counts = summarize(results)
        lines.append(f"{dim_name}: {format_counts(counts)}")
    lines.append("```")
    lines.append("")
    lines.append("Selector use among one-dimensional positives:")
    lines.append("")
    lines.append("```text")
    for dim_name in one_dim_results:
        selector_counts = one_dim_selector_counts[dim_name]
        if selector_counts:
            selector_text = ", ".join(f"{name}={selector_counts[name]}" for name in sorted(selector_counts))
        else:
            selector_text = "NONE"
        lines.append(f"{dim_name}: {selector_text}")
    lines.append("```")
    lines.append("")

    lines.extend(["## Two-Dimensional Split Probe", ""])
    lines.append("The listed coordinate pairs are the focused follow-up probes.")
    lines.append("")
    lines.append("```text")
    for tag, results in pair_results.items():
        counts, _selector_counts = summarize(results)
        lines.append(f"{tag}: {format_counts(counts)}")
    lines.append("```")
    lines.append("")
    lines.append("Selector use among pair-split positives:")
    lines.append("")
    lines.append("```text")
    for tag in pair_results:
        selector_counts = pair_selector_counts[tag]
        if selector_counts:
            selector_text = ", ".join(f"{name}={selector_counts[name]}" for name in sorted(selector_counts))
        else:
            selector_text = "NONE"
        lines.append(f"{tag}: {selector_text}")
    lines.append("```")
    lines.append("")

    best_tag = None
    best_residual = None
    for tag, results in {**one_dim_results, **pair_results}.items():
        counts, _selector_counts = summarize(results)
        residual = counts["frequency_residual"] + counts["hurwitz_mixed"]
        if best_residual is None or residual < best_residual:
            best_tag = tag
            best_residual = residual

    assert best_tag is not None and best_residual is not None
    best_results = {**one_dim_results, **pair_results}[best_tag]
    best_counts, _best_selectors = summarize(best_results)
    lines.extend(
        [
            "## Best Current Probe",
            "",
            "```text",
            f"best split tag: {best_tag}",
            format_counts(best_counts),
            f"residual children carried: {best_residual}",
            "closed: " + str(int(best_residual == 0)),
            "```",
            "",
        ]
    )

    if best_residual:
        lines.extend(["Residual ledger for best split:", "", "```text"])
        for label, kind, box, hurwitz, blocker, selector_name in best_results:
            if kind == "selector_positive":
                continue
            selector_part = f"; selector={selector_name}" if selector_name is not None else ""
            lines.append(
                f"- {label}: {kind}{selector_part}; {box_text(box)}; "
                f"H={hurwitz}; B={blocker}"
            )
        lines.extend(["```", ""])
    else:
        lines.append("The best split closes all six frequency residual parents.")
        lines.append("")

    lines.extend(
        [
            "## Carry Forward",
            "",
            "This packet does not close R2 unconditionally unless the best split has",
            "zero residual children. It gives a restartable finite next branch for",
            "the R2 frequency lane and leaves the R2 mixed lane independent.",
            "",
            "R2_FREQUENCY_RESIDUAL_CLOSURE_18_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_closure_18.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("BEST", best_tag, format_counts(best_counts), "residual", best_residual, flush=True)


if __name__ == "__main__":
    main()
