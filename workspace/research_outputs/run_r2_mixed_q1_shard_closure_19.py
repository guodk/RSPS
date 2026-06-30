from __future__ import annotations

from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
from pathlib import Path
import multiprocessing as mp
import os
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.rspr_bernstein import CheckResult, RSPRContext, selector  # noqa: E402


LEDGER = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md"
)
OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md"
)

ALPHA = (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000))
SHARD_SIZE = 20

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

ctx = RSPRContext()


def parse_fraction(text: str) -> F:
    return F(text.strip())


def parse_interval(line: str, name: str) -> tuple[F, F]:
    match = re.search(rf"{name}=\[([^,\]]+),([^\]]+)\]", line)
    if match is None:
        raise ValueError(f"missing {name} interval in line: {line}")
    return parse_fraction(match.group(1)), parse_fraction(match.group(2))


def parse_mixed_line(line: str) -> tuple[str, list[tuple[F, F]]]:
    label_match = re.match(r"- MIXED `([^`]+)`", line)
    if label_match is None:
        raise ValueError(f"not a mixed ledger line: {line}")
    label = label_match.group(1)
    return (
        label,
        [
            ALPHA,
            parse_interval(line, "q1"),
            parse_interval(line, "q2"),
            parse_interval(line, "q3"),
            parse_interval(line, "q5"),
            parse_interval(line, "h4"),
        ],
    )


def closure17_mixed_residuals() -> list[tuple[str, list[tuple[F, F]]]]:
    residuals = [
        parse_mixed_line(line)
        for line in LEDGER.read_text(encoding="utf-8").splitlines()
        if line.startswith("- MIXED `")
    ]
    if len(residuals) != 140:
        raise RuntimeError(f"expected 140 closure-17 mixed residuals, found {len(residuals)}")
    return residuals


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_q1(box: list[tuple[F, F]]) -> list[tuple[str, list[tuple[F, F]]]]:
    children = []
    for side, child_interval in enumerate(bisect_interval(box[1])):
        child = list(box)
        child[1] = child_interval
        children.append((f"q1{side}", child))
    return children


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
    task: tuple[int, str, list[tuple[F, F]]]
) -> tuple[int, str, list[tuple[F, F]], str, CheckResult, CheckResult, str | None]:
    index, label, box = task
    kind, hurwitz, blocker, selector_name = classify(box)
    return index, label, box, kind, hurwitz, blocker, selector_name


def worker_count() -> int:
    return max(1, min(4, os.cpu_count() or 1))


def format_counts(counts: Counter[str]) -> str:
    return (
        f"selector_positive={counts['selector_positive']}, "
        f"frequency_residual={counts['frequency_residual']}, "
        f"hurwitz_empty={counts['hurwitz_empty']}, "
        f"hurwitz_mixed={counts['hurwitz_mixed']}"
    )


def result_line(
    prefix: str,
    label: str,
    kind: str,
    box: list[tuple[F, F]],
    hurwitz: CheckResult,
    blocker: CheckResult,
    selector_name: str | None,
) -> str:
    selector_part = f"; selector={selector_name}" if selector_name is not None else ""
    return (
        f"- {prefix} `{label}`: `{kind}`{selector_part}; "
        f"{box_text(box)}; H={hurwitz}; B={blocker}"
    )


def main() -> None:
    all_mixed = closure17_mixed_residuals()
    shard = all_mixed[:SHARD_SIZE]
    tasks: list[tuple[int, str, list[tuple[F, F]]]] = []
    task_index = 0
    for label, box in shard:
        for suffix, child in split_q1(box):
            task_index += 1
            tasks.append((task_index, f"{label}_{suffix}", child))

    print("Q1_SHARD_TASKS", len(tasks), "workers", worker_count(), flush=True)
    results = []
    with ProcessPoolExecutor(max_workers=worker_count(), mp_context=mp.get_context("fork")) as pool:
        futures = [pool.submit(classify_task, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if completed % 10 == 0:
                print("Q1_SHARD_PROGRESS", completed, "of", len(tasks), flush=True)
    results.sort(key=lambda item: item[0])

    counts: Counter[str] = Counter()
    selector_counts: Counter[str] = Counter()
    ledgers: dict[str, list[tuple[str, list[tuple[F, F]], CheckResult, CheckResult, str | None]]] = {
        "selector_positive": [],
        "frequency_residual": [],
        "hurwitz_empty": [],
        "hurwitz_mixed": [],
    }
    for _index, label, box, kind, hurwitz, blocker, selector_name in results:
        counts[kind] += 1
        if selector_name is not None:
            selector_counts[selector_name] += 1
        ledgers[kind].append((label, box, hurwitz, blocker, selector_name))

    residual_count = counts["frequency_residual"] + counts["hurwitz_mixed"]
    closed = residual_count == 0

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `partial-r2-mixed-q1-shard-closure-19`.",
        "",
        "This packet converts the shard-level q1 direction signal from",
        "`research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_18.md`",
        "into a full selector classification for the first 20 closure-17",
        "`k2,Delta4` mixed residual children. Each selected residual is split",
        "once in q1.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global",
        "proof, not a counterexample, not a no-common-`P^5` obstruction,",
        "and not branch exhaustion.",
        "",
        "## Inputs",
        "",
        "- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md`",
        "- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_18.md`",
        "- `tools/rspr_bernstein.py`",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_mixed_q1_shard_closure_19.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"closure-17 mixed residuals parsed: {len(all_mixed)}",
        f"shard residuals processed: {len(shard)}",
        f"q1 children checked: {len(tasks)}",
        f"selector-positive children: {counts['selector_positive']}",
        f"frequency residual children: {counts['frequency_residual']}",
        f"Hurwitz-empty children: {counts['hurwitz_empty']}",
        f"k2,Delta4 mixed children: {counts['hurwitz_mixed']}",
        f"residual children carried in this shard: {residual_count}",
        f"closed: {int(closed)}",
        "```",
        "",
        "Count string:",
        "",
        "```text",
        format_counts(counts),
        "```",
        "",
        "Selector use among positives:",
        "",
        "```text",
    ]
    if selector_counts:
        for name in sorted(selector_counts):
            lines.append(f"{name}: {selector_counts[name]}")
    else:
        lines.append("NONE")
    lines.extend(["```", ""])

    for title, kind, prefix in [
        ("Positive Ledger", "selector_positive", "POS"),
        ("Frequency Residual Ledger", "frequency_residual", "FREQ"),
        ("Hurwitz-Empty Ledger", "hurwitz_empty", "EMPTY"),
        ("Mixed Residual Ledger", "hurwitz_mixed", "MIXED"),
    ]:
        lines.extend([f"## {title}", ""])
        rows = ledgers[kind]
        if rows:
            lines.append("```text")
            for label, box, hurwitz, blocker, selector_name in rows:
                lines.append(result_line(prefix, label, kind, box, hurwitz, blocker, selector_name))
            lines.append("```")
        else:
            lines.append(f"No `{kind}` child appears in this shard.")
        lines.append("")

    lines.extend(
        [
            "## Carry Forward",
            "",
            "This packet replaces only the first 20 of the 140 closure-17 mixed",
            "residual children. The other 120 closure-17 mixed residuals are",
            "unchanged. The six R2 frequency residuals from closure 18 are also",
            "unchanged.",
            "",
            "```text",
            f"first-shard q1 children certified positive: {counts['selector_positive']}",
            f"first-shard q1 children residual: {residual_count}",
            f"unprocessed closure-17 mixed residuals outside this shard: {len(all_mixed) - len(shard)}",
            "```",
            "",
            "R2_MIXED_Q1_SHARD_CLOSURE_19_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", format_counts(counts), "residual_count", residual_count, flush=True)


if __name__ == "__main__":
    main()
