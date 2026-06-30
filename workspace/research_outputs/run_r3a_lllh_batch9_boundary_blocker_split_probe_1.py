from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research_outputs.run_r3a_lllh_batch9_boundary_carry_audit_1 import (  # noqa: E402
    active_carry_boxes,
    lambda_audit,
)
from research_outputs.run_r3a_lllh_sixth_batch_4 import RSPRContext, SEL, interval_s  # noqa: E402


OUT = Path(
    "research_outputs/"
    "computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_blocker_split_probe_1.md"
)
DIMENSIONS = ((1, "q1"), (2, "q2"), (3, "q3"), (4, "q5"), (5, "h4"))
BLOCKER_LABEL = "P1/HHHL_q11_q11"


def bisect_interval(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_dim(box6: list[tuple[F, F]], dim: int) -> list[list[tuple[F, F]]]:
    children = []
    for interval in bisect_interval(box6[dim]):
        child = list(box6)
        child[dim] = interval
        children.append(child)
    return children


def classify_child(ctx: RSPRContext, box6: list[tuple[F, F]]) -> tuple[str, object, object | None, object | None]:
    empty = ctx.hurwitz_empty_delta4(box6, "k2")
    if empty.ok:
        return "hurwitz_empty", empty, None, None
    hurwitz = ctx.hurwitz_positive_delta4(box6)
    if hurwitz.ok:
        frequency = ctx.frequency_positive(box6, SEL, max_depth=18)
        if frequency.ok:
            return "selector_positive", hurwitz, frequency, None
        return "frequency_residual", hurwitz, frequency, None

    frequency = ctx.frequency_positive(box6, SEL, max_depth=18)
    if frequency.ok:
        return "frequency_positive_conditional_hurwitz", hurwitz, frequency, None
    audit = lambda_audit(ctx, box6, frequency.slab)
    if audit.feasible:
        return "constrained_positive", hurwitz, frequency, audit
    return "blocked", hurwitz, frequency, audit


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
    blocker_rows = [(label, box6) for label, box6 in active_carry_boxes(ctx) if label == BLOCKER_LABEL]
    if len(blocker_rows) != 1:
        raise RuntimeError(f"expected one blocker row {BLOCKER_LABEL}, found {len(blocker_rows)}")
    blocker_label, blocker = blocker_rows[0]

    summary: dict[str, Counter[str]] = {name: Counter() for _dim, name in DIMENSIONS}
    rows = []
    for dim, name in DIMENSIONS:
        for side, child in enumerate(split_dim(blocker, dim)):
            kind, hurwitz, frequency, audit = classify_child(ctx, child)
            summary[name][kind] += 1
            rows.append((name, side, kind, child, hurwitz, frequency, audit))
            print("PROBE", name, side, kind, flush=True)

    lines = [
        "# Computation Audit",
        "",
        "Classification: `r3a-lllh-batch9-boundary-blocker-split-probe`.",
        "",
        "This packet probes the only carry box not closed by the first",
        "one-constraint boundary audit, `P1/HHHL_q11_q11`.  It bisects the",
        "box once in each coordinate q1, q2, q3, q5, and h4. Each child is",
        "classified as ordinary selector-positive, conditional frequency",
        "positive, one-constraint constrained-positive, Hurwitz-empty, or",
        "still blocked.",
        "",
        "It is local first-SD14 transition-band evidence only.",
        "",
        "## Reproducer",
        "",
        "```text",
        "PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_boundary_blocker_split_probe_1.py",
        "```",
        "",
        "## Direction Counts",
        "",
        "```text",
    ]
    for _dim, name in DIMENSIONS:
        counts = summary[name]
        compact = ", ".join(f"{key}={counts[key]}" for key in sorted(counts))
        lines.append(f"{name}: {compact}")
    lines.extend(["```", "", "## Probe Ledger", "", "```text"])
    for name, side, kind, child, hurwitz, frequency, audit in rows:
        extra = []
        if frequency is not None:
            extra.append(
                f"F(ok={frequency.ok}, value={frequency.value}, slab={interval_s(frequency.slab)}, depth={frequency.depth})"
            )
        if audit is not None:
            extra.append(
                f"lambda(feasible={audit.feasible}, lower={audit.lower}, upper={audit.upper}, min_residual={audit.min_residual})"
            )
        lines.append(
            f"- {name}{side}: {kind}; {box_text(child)}; "
            f"H(ok={hurwitz.ok}, value={hurwitz.value}, index={hurwitz.index}); "
            + "; ".join(extra)
        )
    lines.extend(
        [
            "```",
            "",
            "R3A_LLLH_BATCH9_BOUNDARY_BLOCKER_SPLIT_PROBE_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_blocker_split_probe_1.md",
            "",
        ]
    )
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", OUT, flush=True)
    print("SUMMARY", {name: dict(summary[name]) for _dim, name in DIMENSIONS}, flush=True)


if __name__ == "__main__":
    main()
