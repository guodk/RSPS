from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_outputs.run_r3a_lllh_sixth_batch_4 import (  # noqa: E402
    RSPRContext,
    child_box,
    interval_s,
)
from research_outputs.run_r3a_lllh_sixth_batch_5 import residual_inputs_from_batch9  # noqa: E402


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_1.md"
)
DIMENSIONS = ((1, "q1"), (2, "q2"), (3, "q3"), (4, "q5"))
MIXED_LABELS = ("HHHL", "HHHH")


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_dim(box6: list[tuple[F, F]], dim: int) -> list[tuple[str, list[tuple[F, F]]]]:
    children = []
    for side, interval in enumerate(bisect_interval(box6[dim])):
        child = list(box6)
        child[dim] = interval
        children.append((f"{DIMENSIONS[dim - 1][1]}{side}", child))
    return children


def classify_hurwitz(ctx: RSPRContext, box6: list[tuple[F, F]]) -> tuple[str, object, object]:
    empty = ctx.hurwitz_empty_delta4(box6, "k2")
    if empty.ok:
        return "hurwitz_empty", empty, empty
    positive = ctx.hurwitz_positive_delta4(box6)
    if positive.ok:
        return "hurwitz_positive", positive, positive
    return "hurwitz_mixed", positive, empty


def box_text(box6: list[tuple[F, F]]) -> str:
    return (
        f"q1={interval_s(box6[1])}; "
        f"q2={interval_s(box6[2])}; "
        f"q3={interval_s(box6[3])}; "
        f"q5={interval_s(box6[4])}; "
        f"h4={interval_s(box6[5])}"
    )


def main() -> None:
    ctx = RSPRContext()
    parent = residual_inputs_from_batch9()[0]
    mixed_boxes = [(label, child_box(parent, label)) for label in MIXED_LABELS]

    summary: dict[str, Counter[str]] = {name: Counter() for _dim, name in DIMENSIONS}
    rows = []
    for label, box6 in mixed_boxes:
        for dim, name in DIMENSIONS:
            for suffix, child in split_dim(box6, dim):
                kind, positive, blocker = classify_hurwitz(ctx, child)
                summary[name][kind] += 1
                rows.append((label, suffix, kind, child, positive, blocker))
                print("PROBE", label, suffix, kind, flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-mixed-direction-probe`.",
        "",
        "This packet probes the two Hurwitz-mixed seventh-level children left",
        "by the first batch-9 parent after frequency replay closed the other",
        "14 children. It uses only Hurwitz checks after one bisection in q1,",
        "q2, q3, or q5.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_mixed_direction_probe_1.py",
        "```",
        "",
        "## Direction Counts",
        "",
        "```text",
    ]
    for _dim, name in DIMENSIONS:
        counts = summary[name]
        lines.append(
            f"{name}: hurwitz_positive={counts['hurwitz_positive']}, "
            f"hurwitz_empty={counts['hurwitz_empty']}, hurwitz_mixed={counts['hurwitz_mixed']}"
        )
    lines.extend(["```", "", "## Probe Ledger", "", "```text"])
    for label, suffix, kind, child, positive, blocker in rows:
        lines.append(f"- {label}_{suffix}: {kind}; {box_text(child)}; A={positive}; B={blocker}")
    lines.extend(
        [
            "```",
            "",
            "R3A_LLLH_BATCH9_MIXED_DIRECTION_PROBE_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", {name: dict(summary[name]) for _dim, name in DIMENSIONS}, flush=True)


if __name__ == "__main__":
    main()
