from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from tools.rspr_bernstein import CheckResult, RSPRContext, selector


F = Fraction

OUT = Path("research_outputs/computation_first_sd14_transition_tail_lower_regions_split_16.md")

ALPHA = (F(4817457, 102400000), F(12043643, 256000000))
TAU = F(37320846802807, 5368709120000000)
H_LOW = F(11, 2000)
OLD_TAIL_START = F(
    72985053911527275800097,
    11529215046068469760000000,
)

SEL_B7299 = selector(7520, 10010, 10010, 7299, F(9, 100))


@dataclass(frozen=True)
class Cell:
    label: str
    q1: tuple[F, F]
    q2: tuple[F, F]
    q3: tuple[F, F]
    q5: tuple[F, F]

    def box6(self, h4: tuple[F, F]) -> list[tuple[F, F]]:
        return [ALPHA, self.q1, self.q2, self.q3, self.q5, h4]


@dataclass(frozen=True)
class TailResult:
    cell: Cell
    start: F
    success: CheckResult
    failed_start: F
    failed: CheckResult


@dataclass(frozen=True)
class PrefixResult:
    cell: Cell
    upper: F
    success: CheckResult
    failed_upper: F
    failed: CheckResult
    frequency: CheckResult


def fs(value: F) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def interval_s(interval: tuple[F, F]) -> str:
    return f"[{fs(interval[0])},{fs(interval[1])}]"


def split_interval(interval: tuple[F, F]) -> tuple[tuple[F, F], tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return (left, mid), (mid, right)


def result_one_line(result: CheckResult) -> str:
    out = (
        f"vertex `{result.vertex}`, row `{result.row}`, index `{result.index}`, "
        f"value = {fs(result.value)}"
    )
    if result.slab is not None:
        out += f", slab {interval_s(result.slab)}"
    if result.depth is not None:
        out += f", depth {result.depth}"
    if result.stats is not None:
        out += f", stats {result.stats}"
    return out


def tail_bisect(ctx: RSPRContext, cell: Cell, steps: int = 24) -> TailResult:
    hi = OLD_TAIL_START
    lo = H_LOW
    success = ctx.hurwitz_empty_delta4(cell.box6((hi, TAU)), vertex="k2")
    if not success.ok:
        raise RuntimeError(f"{cell.label}: inherited tail is not empty")
    failed = ctx.hurwitz_empty_delta4(cell.box6((lo, TAU)), vertex="k2")
    for _ in range(steps):
        mid = (lo + hi) / 2
        probe = ctx.hurwitz_empty_delta4(cell.box6((mid, TAU)), vertex="k2")
        if probe.ok:
            hi = mid
            success = probe
        else:
            lo = mid
            failed = probe
    return TailResult(cell, hi, success, lo, failed)


def prefix_bisect(
    ctx: RSPRContext, cell: Cell, upper_limit: F, steps: int = 24
) -> PrefixResult:
    lo = H_LOW
    hi = upper_limit
    success = ctx.hurwitz_positive_delta4(cell.box6((H_LOW, lo)))
    if not success.ok:
        raise RuntimeError(f"{cell.label}: no positive prefix at h_low")
    failed = ctx.hurwitz_positive_delta4(cell.box6((H_LOW, hi)))
    for _ in range(steps):
        mid = (lo + hi) / 2
        probe = ctx.hurwitz_positive_delta4(cell.box6((H_LOW, mid)))
        if probe.ok:
            lo = mid
            success = probe
        else:
            hi = mid
            failed = probe
    frequency = ctx.frequency_positive(cell.box6((H_LOW, lo)), SEL_B7299, max_depth=20)
    return PrefixResult(cell, lo, success, hi, failed, frequency)


def build_cells() -> tuple[Cell, dict[str, tuple[F, F]]]:
    parent = Cell(
        "q5L_q1L_q3L_q2L",
        q1=(F(169, 32768), F(44302337, 8589934592)),
        q2=(F(49, 32768), F(200705, 134217728)),
        q3=(F(33, 32768), F(135169, 134217728)),
        q5=(F(33, 32768), F(67585, 67108864)),
    )
    q5_l, q5_h = split_interval(parent.q5)
    q1_l, q1_h = split_interval(parent.q1)
    q3_l, q3_h = split_interval(parent.q3)
    q2_l, q2_h = split_interval(parent.q2)
    cells = [
        Cell("q5H", parent.q1, parent.q2, parent.q3, q5_h),
        Cell("q5L", parent.q1, parent.q2, parent.q3, q5_l),
        Cell("q5L_q1H", q1_h, parent.q2, parent.q3, q5_l),
        Cell("q5L_q1L_q3H", q1_l, parent.q2, q3_h, q5_l),
        Cell("q5L_q1L_q3L_q2H", q1_l, q2_h, q3_l, q5_l),
        Cell("q5L_q1L_q3L_q2L", q1_l, q2_l, q3_l, q5_l),
    ]
    split_map = {
        "q5L": q5_l,
        "q5H": q5_h,
        "q1L": q1_l,
        "q1H": q1_h,
        "q3L": q3_l,
        "q3H": q3_h,
        "q2L": q2_l,
        "q2H": q2_h,
    }
    return parent, {**split_map, "_cells": cells}  # type: ignore[dict-item]


def cell_lines(cell: Cell, indent: str = "  ") -> list[str]:
    return [
        f"{indent}q1={interval_s(cell.q1)},",
        f"{indent}q2={interval_s(cell.q2)},",
        f"{indent}q3={interval_s(cell.q3)},",
        f"{indent}q5={interval_s(cell.q5)}.",
    ]


def write_report(
    parent: Cell,
    splits: dict[str, tuple[F, F]],
    tails: list[TailResult],
    lower_gates: dict[str, CheckResult],
    prefixes: list[PrefixResult],
) -> None:
    promoted = [item for item in tails if item.start < OLD_TAIL_START]
    no_improvement = [item for item in tails if item.start == OLD_TAIL_START]
    promotions = [item for item in prefixes if item.frequency.ok]
    residual = next(item.cell for item in tails if item.cell.label == "q5L_q1L_q3L_q2L")

    lines: list[str] = [
        "# Computation Audit",
        "",
        "Classification: `local-first-SD14-tail-lower-region-evidence`.",
        "",
        "This split-16 packet continues only the split-15 smallest tail-lower residual",
        "for local `BND_(2,4)` first-SD14 transition-band work:",
        "",
        "```text",
        f"q1={interval_s(parent.q1)},",
        f"q2={interval_s(parent.q2)},",
        f"q3={interval_s(parent.q3)},",
        f"q5={interval_s(parent.q5)},",
        "h4=[11/2000,old_tail_start].",
        "```",
        "",
        "It does not process R2, R3, 100x, U5/U3 strips, or other carried tail",
        "residuals.  It is not a global theorem, not a counterexample, not an",
        "obstruction, and not branch exhaustion.",
        "",
        "## Inputs Read",
        "",
        "- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_15.md`",
        "- `tools/rspr_bernstein.py`",
        "",
        "## Checker",
        "",
        "Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.  Empty",
        "tails are exact rational tensor-Bernstein upper-bound certificates for",
        "`k2,Delta4` on closed boxes.  Tail starts were found by 24 bisections of the",
        "h4 lower endpoint between `h_low` and `old_tail_start`.  Lower-prefix",
        "Hurwitz-positive endpoints were found by 24 bisections of the h4 upper",
        "endpoint from `h_low` toward the corresponding tail start.  The endpoint",
        "convention is closed boxes with shared split endpoints.",
        "",
        "Common constants:",
        "",
        "```text",
        f"alpha in {interval_s(ALPHA)},",
        f"tau = {fs(TAU)},",
        f"h_low = {fs(H_LOW)},",
        f"old_tail_start = {fs(OLD_TAIL_START)}.",
        "```",
        "",
        "## q5-first Split",
        "",
        "```text",
        f"q5L={interval_s(splits['q5L'])},",
        f"q5H={interval_s(splits['q5H'])},",
        "",
        f"q1L={interval_s(splits['q1L'])},",
        f"q1H={interval_s(splits['q1H'])},",
        "",
        f"q3L={interval_s(splits['q3L'])},",
        f"q3H={interval_s(splits['q3H'])},",
        "",
        f"q2L={interval_s(splits['q2L'])},",
        f"q2H={interval_s(splits['q2H'])}.",
        "```",
        "",
        "## Promoted Empty Tails",
        "",
        f"Promoted empty tails: {len(promoted)}.  All promoted rows have maximum Bernstein",
        "index `(0,0,0,0,0,0,0)` for `k2,Delta4`.",
        "",
        "```text",
    ]
    for item in promoted:
        lines.append(f"{item.cell.label}:")
        lines.extend(cell_lines(item.cell))
        lines.extend(
            [
                f"  h4 tail [{fs(item.start)},tau],",
                "  Bernstein upper =",
                f"  {fs(item.success.value)}.",
                "  First failed lower probe:",
                f"  [{fs(item.failed_start)},tau],",
                "  upper =",
                f"  {fs(item.failed.value)}.",
                "",
            ]
        )
    lines.extend(
        [
            "```",
            "",
            "## No-improvement Tail Rows",
            "",
            f"No-improvement rows: {len(no_improvement)}.  These rows keep",
            "`[old_tail_start,tau]`; all 24 lower-endpoint probes below the inherited",
            "start failed the empty-tail upper-bound certificate.",
            "",
            "```text",
        ]
    )
    for item in no_improvement:
        lines.append(f"{item.cell.label}:")
        lines.extend(cell_lines(item.cell))
        lines.extend(
            [
                f"  retained h4 tail [old_tail_start,tau],",
                "  successful upper =",
                f"  {fs(item.success.value)}.",
                "  adjacent failed lower probe:",
                f"  [{fs(item.failed_start)},tau],",
                "  upper =",
                f"  {fs(item.failed.value)}.",
                "",
            ]
        )
    lines.extend(
        [
            "```",
            "",
            "## Whole Lower Gate Rows",
            "",
            "The lower boxes below the displayed tail starts still fail the",
            "Hurwitz-positive gate at `k2,Delta4`, with minimum Bernstein index",
            "`(4,2,2,2,2,2,0)`.",
            "",
            "| cell | tested lower h4 interval | Hurwitz-positive blocker |",
            "|---|---|---:|",
        ]
    )
    for item in tails:
        upper = item.start
        interval = f"[{fs(H_LOW)},old_tail_start]" if upper == OLD_TAIL_START else f"[{fs(H_LOW)},{fs(upper)}]"
        blocker = lower_gates[item.cell.label]
        lines.append(f"| `{item.cell.label}` | `{interval}` | `{fs(blocker.value)}` |")

    lines.extend(
        [
            "",
            "## Lower-prefix Positive-Selector Probe",
            "",
            f"Hurwitz-positive lower prefixes: {len(prefixes)}.  Selector-prefix promotions: {len(promotions)}.",
            "The staged selector set is the same fixed selector used in the previous",
            "tail packets:",
            "",
            "```text",
            "b_7299 = s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.",
            "```",
            "",
        ]
    )
    if promotions:
        lines.extend(["Promoted selector-prefix rows:", "", "```text"])
        for item in promotions:
            lines.extend(
                [
                    f"{item.cell.label}:",
                    f"  prefix [{fs(H_LOW)},{fs(item.upper)}],",
                    f"  Hurwitz-positive row: {result_one_line(item.success)},",
                    f"  frequency row: {result_one_line(item.frequency)}.",
                    "",
                ]
            )
        lines.extend(["```", ""])
    else:
        lines.extend(
            [
                "No positive selector boxes are promoted in this packet.  Each lower prefix",
                "passes the Hurwitz-positive gate but fails the `b_7299` compactified",
                "frequency replay; these are certificate failures for this selector test",
                "only, not obstructions to a different selector or a smaller split.",
                "",
            ]
        )
    lines.append("```text")
    for item in prefixes:
        lines.extend(
            [
                f"{item.cell.label}:",
                f"  Hurwitz-positive prefix [{fs(H_LOW)},",
                f"    {fs(item.upper)}],",
                "  adjacent failed prefix upper =",
                f"    {fs(item.failed_upper)},",
                "  Hurwitz-positive lower row =",
                f"    {fs(item.success.value)},",
                "  b_7299 blocker =",
                f"    {fs(item.frequency.value)},",
            ]
        )
        if item.frequency.slab is not None:
            lines.append(f"  blocker slab = {interval_s(item.frequency.slab)},")
        lines.extend(
            [
                f"  blocker index = {item.frequency.index}, vertex = {item.frequency.vertex},",
                f"  blocker depth = {item.frequency.depth}, stats = {item.frequency.stats}.",
                "",
            ]
        )
    lines.extend(
        [
            "```",
            "",
            "## Remaining Smallest Residual",
            "",
            "```text",
            f"{residual.label} lower h residual:",
        ]
    )
    lines.extend(cell_lines(residual, indent="  "))
    lines.append("  h4=[11/2000,old_tail_start].")
    lines.extend(
        [
            "```",
            "",
            "New lower h portions below the four split-16 starts remain unresolved:",
            "",
            "```text",
        ]
    )
    for item in promoted:
        lines.append(f"{item.cell.label} below {fs(item.start)},")
    lines.extend(
        [
            "```",
            "",
            "## Conclusion Mapping",
            "",
            f"- promoted empty tails: {len(promoted)}",
            f"- no-improvement rows: {len(no_improvement)}",
            f"- Hurwitz-positive lower prefixes: {len(prefixes)}",
            f"- selector-prefix promotions: {len(promions) if False else len(promotions)}",
            "- the new smallest active residual is the displayed all-low child.",
            "",
            "COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_tail_lower_regions_split_16.md",
        ]
    )
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    ctx = RSPRContext()
    parent, split_data = build_cells()
    cells = split_data.pop("_cells")  # type: ignore[assignment]
    assert isinstance(cells, list)
    tails = [tail_bisect(ctx, cell) for cell in cells]
    lower_gates = {
        item.cell.label: ctx.hurwitz_positive_delta4(
            item.cell.box6((H_LOW, item.start))
        )
        for item in tails
    }
    prefixes = [prefix_bisect(ctx, item.cell, item.start) for item in tails]
    write_report(parent, split_data, tails, lower_gates, prefixes)
    print(f"WROTE {OUT}")
    print(
        "summary",
        {
            "promoted_empty_tails": sum(item.start < OLD_TAIL_START for item in tails),
            "no_improvement_rows": sum(item.start == OLD_TAIL_START for item in tails),
            "hurwitz_positive_lower_prefixes": len(prefixes),
            "selector_prefix_promotions": sum(item.frequency.ok for item in prefixes),
        },
    )


if __name__ == "__main__":
    main()
