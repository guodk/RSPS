from __future__ import annotations

from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from itertools import product
from pathlib import Path
import multiprocessing as mp
import os
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_outputs.run_r3a_lllh_sixth_batch_4 import (  # noqa: E402
    RSPRContext,
    SEL,
    child_box,
    interval_s,
)
from research_outputs.run_r3a_lllh_sixth_batch_5 import residual_inputs_from_batch9  # noqa: E402


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_2.md"
)
PARENT_START = 2
PARENT_STOP = 3


def worker_count() -> int:
    return max(1, min(4, os.cpu_count() or 1))


def classify_hurwitz(ctx: RSPRContext, box6: list[tuple]) -> tuple[str, object, object]:
    empty = ctx.hurwitz_empty_delta4(box6, "k2")
    if empty.ok:
        return "hurwitz_empty", empty, empty
    positive = ctx.hurwitz_positive_delta4(box6)
    if positive.ok:
        return "hurwitz_positive", positive, positive
    return "hurwitz_mixed", positive, empty


def hurwitz_positive_children() -> tuple[list[tuple[str, str, list[tuple], object]], Counter[str], list[tuple]]:
    parents = residual_inputs_from_batch9()[PARENT_START - 1 : PARENT_STOP]
    labels = ["".join(bits) for bits in product("LH", repeat=4)]
    ctx = RSPRContext()
    children = []
    counts: Counter[str] = Counter()
    nonpositive_rows = []
    for parent_offset, parent in enumerate(parents, start=PARENT_START):
        for child_label in labels:
            box6 = child_box(parent, child_label)
            kind, positive, blocker = classify_hurwitz(ctx, box6)
            counts[f"parent{parent_offset}:{kind}"] += 1
            counts[kind] += 1
            if kind == "hurwitz_positive":
                children.append((parent.label, child_label, box6, positive))
            else:
                nonpositive_rows.append((parent.label, child_label, kind, box6, positive, blocker))
    expected = 29
    if len(children) != expected:
        raise RuntimeError(f"expected {expected} Hurwitz-positive children, found {len(children)}")
    return children, counts, nonpositive_rows


def frequency_task(task: tuple[int, str, str, list[tuple]]) -> tuple[int, str, str, list[tuple], str, object]:
    index, parent_label, child_label, box6 = task
    ctx = RSPRContext()
    result = ctx.frequency_positive(box6, SEL, max_depth=16)
    kind = "frequency_positive" if result.ok else "frequency_residual"
    return index, parent_label, child_label, box6, kind, result


def box_text(box6: list[tuple]) -> str:
    return (
        f"q1={interval_s(box6[1])}; "
        f"q2={interval_s(box6[2])}; "
        f"q3={interval_s(box6[3])}; "
        f"q5={interval_s(box6[4])}; "
        f"h4={interval_s(box6[5])}"
    )


def main() -> None:
    positives, hurwitz_counts, nonpositive_rows = hurwitz_positive_children()
    tasks = [
        (index, parent_label, child_label, box6)
        for index, (parent_label, child_label, box6, _positive) in enumerate(positives, start=1)
    ]

    print(
        "FREQUENCY_TASKS",
        len(tasks),
        "parents",
        f"{PARENT_START}-{PARENT_STOP}",
        "workers",
        worker_count(),
        flush=True,
    )
    results = []
    with ProcessPoolExecutor(max_workers=worker_count(), mp_context=mp.get_context("fork")) as pool:
        futures = [pool.submit(frequency_task, task) for task in tasks]
        for completed, future in enumerate(as_completed(futures), start=1):
            result = future.result()
            results.append(result)
            print(
                "FREQUENCY_PROGRESS",
                completed,
                "of",
                len(tasks),
                f"{result[1]}/{result[2]}",
                result[4],
                flush=True,
            )
    results.sort(key=lambda item: item[0])

    frequency_counts: Counter[str] = Counter(kind for _index, _parent, _child, _box6, kind, _result in results)
    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-frequency-replay-micro-shard`.",
        "",
        "This packet replays compactified frequency positivity for the known",
        "Hurwitz-positive seventh-level children from batch9 parents 2 and 3.",
        "The script first recomputes the exact Hurwitz gate for all 32",
        "children of those two parents, then runs the fixed `b_7299` selector",
        "with `max_depth=16` only on the 29 Hurwitz-positive children.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global",
        "proof, not a counterexample, not a no-common-`P^5` obstruction,",
        "and not branch exhaustion.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_frequency_replay_2.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"parents replayed: {PARENT_START}-{PARENT_STOP}",
        "seventh-level children checked by Hurwitz gate: 32",
        f"Hurwitz-positive children sent to frequency replay: {len(positives)}",
        f"Hurwitz-empty children: {hurwitz_counts['hurwitz_empty']}",
        f"Hurwitz-mixed children carried: {hurwitz_counts['hurwitz_mixed']}",
        f"frequency-positive children: {frequency_counts['frequency_positive']}",
        f"frequency-residual children: {frequency_counts['frequency_residual']}",
        "```",
        "",
        "Parent Hurwitz counts:",
        "",
        "```text",
    ]
    for parent_index in range(PARENT_START, PARENT_STOP + 1):
        lines.append(
            f"parent{parent_index}: "
            f"positive={hurwitz_counts[f'parent{parent_index}:hurwitz_positive']}, "
            f"empty={hurwitz_counts[f'parent{parent_index}:hurwitz_empty']}, "
            f"mixed={hurwitz_counts[f'parent{parent_index}:hurwitz_mixed']}"
        )
    lines.extend(
        [
            "```",
            "",
            "## Frequency Replay Ledger",
            "",
            "```text",
        ]
    )
    for _index, parent_label, child_label, box6, kind, result in results:
        lines.append(f"- {parent_label}/{child_label}: {kind}; {box_text(box6)}; F={result}")
    lines.extend(["```", "", "## Hurwitz Carry Ledger", ""])
    if nonpositive_rows:
        lines.append("```text")
        for parent_label, child_label, kind, box6, positive, blocker in nonpositive_rows:
            lines.append(f"- {parent_label}/{child_label}: {kind}; {box_text(box6)}; A={positive}; B={blocker}")
        lines.append("```")
    else:
        lines.append("No Hurwitz carry rows.")
    lines.extend(
        [
            "",
            "## Carry Forward",
            "",
            "This packet covers only batch9 parents 2 and 3. It does not replace",
            "the full batch9 residual ledger.",
            "",
            "R3A_LLLH_BATCH9_FREQUENCY_REPLAY_2_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_2.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(frequency_counts), "HURWITZ", dict(hurwitz_counts), flush=True)


if __name__ == "__main__":
    main()
