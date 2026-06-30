from __future__ import annotations

from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import multiprocessing as mp
import os
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_outputs.run_r2_mixed_q1_shard_closure_19 import (  # noqa: E402
    CheckResult,
    box_text,
    classify_task,
    closure17_mixed_residuals,
    format_counts,
    result_line,
    split_q1,
)


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md"
)
START_INDEX = 20
SHARD_SIZE = 20


def worker_count() -> int:
    return max(1, min(4, os.cpu_count() or 1))


def main() -> None:
    all_mixed = closure17_mixed_residuals()
    shard = all_mixed[START_INDEX : START_INDEX + SHARD_SIZE]
    if len(shard) != SHARD_SIZE:
        raise RuntimeError(f"expected shard size {SHARD_SIZE}, found {len(shard)}")

    tasks = []
    task_index = 0
    for label, box in shard:
        for suffix, child in split_q1(box):
            task_index += 1
            tasks.append((task_index, f"{label}_{suffix}", child))

    print(
        "Q1_SHARD20_TASKS",
        len(tasks),
        "source_indices",
        START_INDEX + 1,
        "to",
        START_INDEX + SHARD_SIZE,
        "workers",
        worker_count(),
        flush=True,
    )
    results = []
    with ProcessPoolExecutor(max_workers=worker_count(), mp_context=mp.get_context("fork")) as pool:
        futures = [pool.submit(classify_task, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            results.append(future.result())
            if completed % 10 == 0:
                print("Q1_SHARD20_PROGRESS", completed, "of", len(tasks), flush=True)
    results.sort(key=lambda item: item[0])

    counts: Counter[str] = Counter()
    selector_counts: Counter[str] = Counter()
    ledgers: dict[str, list[tuple[str, list[tuple], CheckResult, CheckResult, str | None]]] = {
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

    lines = [
        "# Computation Audit",
        "",
        "Classification: `partial-r2-mixed-q1-shard-closure-20`.",
        "",
        "This packet processes the second q1 shard of the closure-17",
        "`k2,Delta4` mixed residual children. It reuses the exact classifier",
        "from `run_r2_mixed_q1_shard_closure_19.py` and applies it to",
        "closure-17 mixed residual rows 21 through 40.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global",
        "proof, not a counterexample, not a no-common-`P^5` obstruction,",
        "and not branch exhaustion.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_mixed_q1_shard_closure_20.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"closure-17 mixed residuals parsed: {len(all_mixed)}",
        f"shard residuals processed: {len(shard)}",
        f"source row indices: {START_INDEX + 1}..{START_INDEX + SHARD_SIZE}",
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
            "This packet replaces only rows 21 through 40 of the 140 closure-17",
            "mixed residual children. The first shard is handled by closure 19;",
            "the remaining 100 closure-17 mixed residuals are unchanged.",
            "",
            "```text",
            f"second-shard q1 children certified positive: {counts['selector_positive']}",
            f"second-shard q1 children residual: {residual_count}",
            f"unprocessed closure-17 mixed residuals outside first two shards: {len(all_mixed) - START_INDEX - SHARD_SIZE}",
            "```",
            "",
            "R2_MIXED_Q1_SHARD_CLOSURE_20_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", format_counts(counts), "residual_count", residual_count, flush=True)


if __name__ == "__main__":
    main()
