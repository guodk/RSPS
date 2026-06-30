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
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_1.md"
)
FREQUENCY_SHARD_SIZE = 14


def worker_count() -> int:
    return max(1, min(4, os.cpu_count() or 1))


def hurwitz_positive_children() -> list[tuple[str, list[tuple]]]:
    parent = residual_inputs_from_batch9()[0]
    labels = ["".join(bits) for bits in product("LH", repeat=4)]
    mixed_labels = {"HHHL", "HHHH"}
    children = []
    for child_label in labels:
        if child_label in mixed_labels:
            continue
        box6 = child_box(parent, child_label)
        children.append((f"{parent.label}/{child_label}", box6))
    if len(children) != FREQUENCY_SHARD_SIZE:
        raise RuntimeError(f"expected {FREQUENCY_SHARD_SIZE} first-parent children, found {len(children)}")
    return children


def frequency_task(task: tuple[int, str, list[tuple]]) -> tuple[int, str, list[tuple], str, object]:
    index, label, box6 = task
    ctx = RSPRContext()
    result = ctx.frequency_positive(box6, SEL, max_depth=16)
    kind = "frequency_positive" if result.ok else "frequency_residual"
    return index, label, box6, kind, result


def box_text(box6: list[tuple]) -> str:
    return (
        f"q1={interval_s(box6[1])}; "
        f"q2={interval_s(box6[2])}; "
        f"q3={interval_s(box6[3])}; "
        f"q5={interval_s(box6[4])}; "
        f"h4={interval_s(box6[5])}"
    )


def main() -> None:
    all_positive = hurwitz_positive_children()
    shard = all_positive[:FREQUENCY_SHARD_SIZE]
    tasks = [(index, label, box6) for index, (label, box6) in enumerate(shard, start=1)]

    print(
        "FREQUENCY_TASKS",
        len(tasks),
        "of",
        len(all_positive),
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
            print("FREQUENCY_PROGRESS", completed, "of", len(tasks), result[1], result[3], flush=True)
    results.sort(key=lambda item: item[0])

    counts: Counter[str] = Counter(kind for _index, _label, _box6, kind, _result in results)
    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-frequency-replay-micro-shard`.",
        "",
        "This packet replays compactified frequency positivity for the first",
        f"{FREQUENCY_SHARD_SIZE} known Hurwitz-positive seventh-level children",
        "from the first batch-9 `LLLH` sixth-level residual parent. The two",
        "Hurwitz-mixed labels `HHHL` and `HHHH` were excluded according to",
        "the Hurwitz-only probe. It uses the fixed `b_7299` selector and",
        "`max_depth=16`.",
        "",
        "It is local first-SD14 transition-band evidence only: not a global",
        "proof, not a counterexample, not a no-common-`P^5` obstruction,",
        "and not branch exhaustion.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_frequency_replay_1.py",
        "```",
        "",
        "## Counts",
        "",
        "```text",
        f"known Hurwitz-positive children available from first parent: {len(all_positive)}",
        f"frequency children checked in this micro-shard: {len(shard)}",
        f"frequency-positive children: {counts['frequency_positive']}",
        f"frequency-residual children: {counts['frequency_residual']}",
        "```",
        "",
        "## Replay Ledger",
        "",
        "```text",
    ]
    for _index, label, box6, kind, result in results:
        lines.extend(
            [
                f"- {label}: {kind}; {box_text(box6)}; F={result}",
            ]
        )
    lines.extend(
        [
            "```",
            "",
            "## Carry Forward",
            "",
            "This packet covers only the first parent of the batch9 Hurwitz",
            "probe. It does not replace the full batch-9 residual ledger.",
            "",
            "R3A_LLLH_BATCH9_FREQUENCY_REPLAY_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", dict(counts), flush=True)


if __name__ == "__main__":
    main()
