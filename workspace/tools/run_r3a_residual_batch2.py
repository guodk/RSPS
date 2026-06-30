from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from rspr_bernstein import CheckResult, RSPRContext, bernstein_bounds, selector, substitute_box


BITS = ("L", "H")
ALL_QBITS = ["".join(bits) for bits in product(BITS, repeat=4)]

ALPHA = (F(47045479961, 1000000000000), F(23522739981, 500000000000))
H4 = (
    F(69603195299230093, 10995116277760000000),
    F(71262362730359, 10737418240000000),
)

Q_INTERVALS = {
    "q1": {
        "LL": (F(21, 4096), F(673, 131072)),
        "LH": (F(673, 131072), F(337, 65536)),
        "HL": (F(337, 65536), F(675, 131072)),
        "HH": (F(675, 131072), F(169, 32768)),
    },
    "q2": {
        "LL": (F(3, 2048), F(193, 131072)),
        "LH": (F(193, 131072), F(97, 65536)),
        "HL": (F(97, 65536), F(195, 131072)),
        "HH": (F(195, 131072), F(49, 32768)),
    },
    "q3": {
        "LL": (F(1, 1024), F(129, 131072)),
        "LH": (F(129, 131072), F(65, 65536)),
        "HL": (F(65, 65536), F(131, 131072)),
        "HH": (F(131, 131072), F(33, 32768)),
    },
    "q5": {
        "LL": (F(1, 1024), F(129, 131072)),
        "LH": (F(129, 131072), F(65, 65536)),
        "HL": (F(65, 65536), F(131, 131072)),
        "HH": (F(131, 131072), F(33, 32768)),
    },
}

R3A_BATCH1_RESIDUALS = {
    "LLLH": {
        "HHHL": ["HHHH"],
        "HHHH": ["HHHL", "HHHH"],
    },
    "HLLL": {
        "LHHL": ["LHHL", "LHHH", "HHHL", "HHHH"],
        "LHHH": ["LHHL", "LHHH", "HHHL", "HHHH"],
        "HLHH": ["HHHH"],
        "HHHL": [
            "LLHL",
            "LLHH",
            "LHLL",
            "LHLH",
            "LHHL",
            "LHHH",
            "HLHL",
            "HLHH",
            "HHLL",
            "HHLH",
            "HHHL",
            "HHHH",
        ],
        "HHHH": [
            "LLHL",
            "LLHH",
            "LHLL",
            "LHLH",
            "LHHL",
            "LHHH",
            "HLHL",
            "HLHH",
            "HHLL",
            "HHLH",
            "HHHL",
            "HHHH",
        ],
    },
    "HLLH": {
        "LHHL": ["LHHL", "LHHH", "HLHL", "HLHH", "HHLH", "HHHL", "HHHH"],
        "LHHH": ["LHHL", "LHHH", "HLHL", "HLHH", "HHLL", "HHLH", "HHHL", "HHHH"],
        "HLHL": ["HHHL", "HHHH"],
        "HLHH": ["HHHL", "HHHH"],
        "HHLH": ["HHHL", "HHHH"],
        "HHHL": [
            "LLHL",
            "LLHH",
            "LHLL",
            "LHLH",
            "LHHL",
            "LHHH",
            "HLLL",
            "HLLH",
            "HLHL",
            "HLHH",
            "HHLL",
            "HHLH",
            "HHHL",
            "HHHH",
        ],
        "HHHH": [
            "LLHL",
            "LLHH",
            "LHLL",
            "LHLH",
            "LHHL",
            "LHHH",
            "HLLL",
            "HLLH",
            "HLHL",
            "HLHH",
            "HHLL",
            "HHLH",
            "HHHL",
            "HHHH",
        ],
    },
}

B7299 = selector(7520, 10010, 10010, 7299, F(9, 100))
H_DEGREE = (4, 2, 2, 2, 2, 2, 0)
F_DEGREE = (1, 1, 1, 1, 1, 1, 5)


@dataclass
class ClassifiedBox:
    parent: str
    child: str
    grandchild: str
    great_grandchild: str
    status: str
    h_row: CheckResult | None
    f_row: CheckResult | None
    empty_row: CheckResult

    @property
    def label(self) -> str:
        return f"{self.parent}/{self.child}/{self.grandchild}/{self.great_grandchild}"


def bisect(interval: tuple[F, F], bit: str) -> tuple[F, F]:
    left, right = interval
    mid = (left + right) / 2
    if bit == "L":
        return left, mid
    if bit == "H":
        return mid, right
    raise ValueError(bit)


def q_interval(qname: str, bits4: str) -> tuple[F, F]:
    interval = Q_INTERVALS[qname][bits4[:2]]
    interval = bisect(interval, bits4[2])
    interval = bisect(interval, bits4[3])
    return interval


def box_for(parent: str, child: str, grandchild: str, great_grandchild: str) -> list[tuple[F, F]]:
    q_bits = [parent[i] + child[i] + grandchild[i] + great_grandchild[i] for i in range(4)]
    return [
        ALPHA,
        q_interval("q1", q_bits[0]),
        q_interval("q2", q_bits[1]),
        q_interval("q3", q_bits[2]),
        q_interval("q5", q_bits[3]),
        H4,
    ]


def fmt_fraction(value: F) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def fmt_interval(interval: tuple[F, F]) -> str:
    return f"[{fmt_fraction(interval[0])},{fmt_fraction(interval[1])}]"


def fmt_idx(index: tuple[int, ...]) -> str:
    return "(" + ",".join(str(i) for i in index) + ")"


def make_result(ok: bool, value: F, index: tuple[int, ...], vertex: str, row: str) -> CheckResult:
    return CheckResult(ok, value, index, vertex, row)


class ExactRunner:
    def __init__(self) -> None:
        self.ctx = RSPRContext()
        self.delta_rows = {vertex: self.ctx.delta4(coeffs) for vertex, coeffs in self.ctx.vertices.items()}
        self.frequency_rows = {
            vertex: self.ctx.frequency_poly(coeffs, B7299) for vertex, coeffs in self.ctx.vertices.items()
        }

    def hurwitz_empty_delta4(self, box6: list[tuple[F, F]], vertex: str = "k2") -> CheckResult:
        intervals = box6 + [(F(0), F(1))]
        power = substitute_box(self.delta_rows[vertex], intervals)
        _lower, _lower_index, upper, upper_index = bernstein_bounds(power, H_DEGREE)
        return make_result(upper < 0, upper, upper_index, vertex, "Delta4")

    def hurwitz_positive_delta4(self, box6: list[tuple[F, F]]) -> CheckResult:
        intervals = box6 + [(F(0), F(1))]
        worst: CheckResult | None = None
        for vertex, row in self.delta_rows.items():
            power = substitute_box(row, intervals)
            lower, lower_index, _upper, _upper_index = bernstein_bounds(power, H_DEGREE)
            current = make_result(lower > 0, lower, lower_index, vertex, "Delta4")
            if worst is None or current.value < worst.value:
                worst = current
            if lower <= 0:
                return current
        assert worst is not None
        return worst

    def frequency_positive(
        self,
        box6: list[tuple[F, F]],
        max_depth: int = 16,
        initial_slabs: list[tuple[F, F]] | None = None,
    ) -> CheckResult:
        terminal_worst: CheckResult | None = None
        total = accepted = splits = max_seen_depth = 0
        slabs = initial_slabs or [(F(0), F(1))]
        for vertex, row in self.frequency_rows.items():
            stack = [(left, right, 0) for left, right in slabs]
            while stack:
                left, right, depth = stack.pop()
                total += 1
                max_seen_depth = max(max_seen_depth, depth)
                intervals = box6 + [(left, right)]
                power = substitute_box(row, intervals)
                lower, lower_index, _upper, _upper_index = bernstein_bounds(power, F_DEGREE)
                if lower > 0:
                    accepted += 1
                    current = CheckResult(True, lower, lower_index, vertex, "hatF", (left, right), depth)
                    if terminal_worst is None or current.value < terminal_worst.value:
                        terminal_worst = current
                    continue
                if depth >= max_depth:
                    return CheckResult(
                        False,
                        lower,
                        lower_index,
                        vertex,
                        "hatF",
                        (left, right),
                        depth,
                        (total, accepted, splits, max_seen_depth),
                    )
                mid = (left + right) / 2
                splits += 1
                stack.append((mid, right, depth + 1))
                stack.append((left, mid, depth + 1))
        assert terminal_worst is not None
        return CheckResult(
            True,
            terminal_worst.value,
            terminal_worst.index,
            terminal_worst.vertex,
            terminal_worst.row,
            terminal_worst.slab,
            terminal_worst.depth,
            (total, accepted, splits, max_seen_depth),
        )

    def classify(self, parent: str, child: str, grandchild: str, great_grandchild: str) -> ClassifiedBox:
        box6 = box_for(parent, child, grandchild, great_grandchild)
        empty = self.hurwitz_empty_delta4(box6)
        if empty.ok:
            return ClassifiedBox(parent, child, grandchild, great_grandchild, "empty", None, None, empty)
        h_row = self.hurwitz_positive_delta4(box6)
        if not h_row.ok:
            return ClassifiedBox(parent, child, grandchild, great_grandchild, "residual", h_row, None, empty)
        f_row = self.frequency_positive(box6, max_depth=16)
        if f_row.ok:
            return ClassifiedBox(parent, child, grandchild, great_grandchild, "positive", h_row, f_row, empty)
        return ClassifiedBox(parent, child, grandchild, great_grandchild, "frequency_residual", h_row, f_row, empty)


def grouped_labels(results: list[ClassifiedBox], status: str) -> dict[str, list[str]]:
    grouped: dict[str, list[str]] = {}
    for item in results:
        if item.status == status:
            grouped.setdefault(f"{item.parent}/{item.child}/{item.grandchild}", []).append(item.great_grandchild)
    return grouped


def compress_children(children: list[str]) -> str:
    if children == ALL_QBITS:
        return "all 16 children"
    if len(children) >= 12:
        missing = [child for child in ALL_QBITS if child not in children]
        return "all except " + ", ".join(missing)
    return ", ".join(children)


def format_grouped(title: str, grouped: dict[str, list[str]]) -> list[str]:
    lines = [f"## {title}", "", "```text"]
    if not grouped:
        lines.append("none")
    else:
        for label in sorted(grouped):
            lines.append(f"{label}: {compress_children(grouped[label])}.")
    lines.extend(["```", ""])
    return lines


def worst_item(results: list[ClassifiedBox], status: str, row_name: str) -> ClassifiedBox | None:
    candidates = []
    for item in results:
        if item.status != status:
            continue
        row = item.f_row if row_name == "F" else item.h_row if row_name == "H" else item.empty_row
        if row is None:
            continue
        candidates.append((row.value, item))
    if not candidates:
        return None
    return min(candidates, key=lambda pair: pair[0])[1]


def format_check_row(item: ClassifiedBox, row: CheckResult, prefix: str) -> list[str]:
    lines = [
        f"{item.label}:",
        f"  {prefix}: {row.vertex},{row.row}, idx {fmt_idx(row.index)},",
        f"  {fmt_fraction(row.value)}",
    ]
    if row.slab is not None:
        lines[-2] += f", slab {fmt_interval(row.slab)}, depth {row.depth}"
    if row.stats is not None:
        lines.append(f"  stats {row.stats}")
    return lines


def representative_rows(results: list[ClassifiedBox]) -> list[str]:
    lines = ["## Representative Exact Rows", "", "```text"]
    for parent in sorted(R3A_BATCH1_RESIDUALS):
        subset = [item for item in results if item.parent == parent]
        worst_positive_h = worst_item(subset, "positive", "H")
        worst_positive_f = worst_item(subset, "positive", "F")
        worst_empty = worst_item(subset, "empty", "E")
        worst_residual = worst_item(subset, "residual", "H")
        worst_frequency = worst_item(subset, "frequency_residual", "F")

        lines.append(f"{parent}:")
        if worst_positive_h and worst_positive_f:
            lines.extend("  " + line for line in format_check_row(worst_positive_h, worst_positive_h.h_row, "worst promoted H row"))
            lines.extend("  " + line for line in format_check_row(worst_positive_f, worst_positive_f.f_row, "worst promoted F row"))
        else:
            lines.append("  no promoted positive children")
        if worst_empty:
            lines.extend("  " + line for line in format_check_row(worst_empty, worst_empty.empty_row, "representative empty upper row"))
        else:
            lines.append("  no Hurwitz-empty children")
        if worst_residual:
            assert worst_residual.h_row is not None
            lines.extend("  " + line for line in format_check_row(worst_residual, worst_residual.h_row, "representative blocker lower row"))
            lines.extend("  " + line for line in format_check_row(worst_residual, worst_residual.empty_row, "same box empty upper row"))
        else:
            lines.append("  no mixed Hurwitz residual children")
        if worst_frequency:
            assert worst_frequency.f_row is not None
            lines.extend("  " + line for line in format_check_row(worst_frequency, worst_frequency.f_row, "representative frequency blocker row"))
        else:
            lines.append("  no frequency residual children")
        lines.append("")
    lines.extend(["```", ""])
    return lines


def count_by_parent(results: list[ClassifiedBox]) -> dict[str, dict[str, int]]:
    counts: dict[str, dict[str, int]] = {}
    for item in results:
        parent_counts = counts.setdefault(
            item.parent,
            {"input_residuals": 0, "children": 0, "positive": 0, "empty": 0, "residual": 0, "frequency_residual": 0},
        )
        parent_counts["children"] += 1
        parent_counts[item.status] += 1
    for parent, children in R3A_BATCH1_RESIDUALS.items():
        counts[parent]["input_residuals"] = sum(len(grands) for grands in children.values())
    return counts


def endpoint_lines() -> list[str]:
    lines = [
        "```text",
        f"alpha={fmt_interval(ALPHA)}",
        f"h4={fmt_interval(H4)}",
    ]
    for qname in ("q1", "q2", "q3", "q5"):
        parts = [f"{name}={fmt_interval(interval)}" for name, interval in Q_INTERVALS[qname].items()]
        lines.append(f"{qname}: " + ", ".join(parts))
    lines.extend(["```", ""])
    return lines


def build_markdown(results: list[ClassifiedBox]) -> str:
    counts = count_by_parent(results)
    total_inputs = sum(parent_counts["input_residuals"] for parent_counts in counts.values())
    total_children = sum(parent_counts["children"] for parent_counts in counts.values())
    total_positive = sum(parent_counts["positive"] for parent_counts in counts.values())
    total_empty = sum(parent_counts["empty"] for parent_counts in counts.values())
    total_residual = sum(parent_counts["residual"] for parent_counts in counts.values())
    total_frequency_residual = sum(parent_counts["frequency_residual"] for parent_counts in counts.values())

    lines = [
        "# Computation Audit",
        "",
        "Classification: `restartable-local-computation-packet`.",
        "",
        "This is the `000x` `R3_A` residual batch 2 packet.  It continues only",
        "from the 85 third-level residual boxes recorded in",
        "`research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_1.md`,",
        "using the `R3_A` endpoint convention from",
        "`research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md`.",
        "It does not process `R2`, `R2_mid_*`, `R2_top_*`, `R3_B*`, or `R3_C*`.",
        "",
        "This is a local computation packet.  It is not a global proof, not a",
        "counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.",
        "",
        "## Checker",
        "",
        "Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.",
        "The selector for promoted positive boxes was",
        "",
        "```text",
        "b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.",
        "```",
        "",
        "Hurwitz-empty rows used the `k2,Delta4` Bernstein upper row with degree",
        "`(4,2,2,2,2,2,0)`.  Hurwitz-positive rows used all four vertices with",
        "`Delta4` and the same degree.  Frequency rows used the compactified",
        "`hat F(u)` with degree `(1,1,1,1,1,1,5)` and a `max_depth=16` exact",
        "dyadic slab replay.",
        "",
        "## Endpoint Convention",
        "",
        "The following split-4 endpoints are inherited from the previous packet.",
        "A label `P/C/G/D` starts from the second-level box `P/C`; `G` is the",
        "third-level residual bit string from batch 1; `D` is the new q-first",
        "halving in this batch.",
        "",
    ]
    lines.extend(endpoint_lines())
    lines.extend(
        [
            "## Completed Counts",
            "",
            "Only the batch-1 parents `LLLH`, `HLLL`, and `HLLH` were processed here.",
            "",
            "```text",
        ]
    )
    for parent in ("LLLH", "HLLL", "HLLH"):
        parent_counts = counts[parent]
        lines.append(
            f"{parent}: {parent_counts['input_residuals']} third-level residual boxes -> "
            f"{parent_counts['children']} fourth-level q-children:"
        )
        lines.append(
            f"      {parent_counts['positive']} promoted positive, "
            f"{parent_counts['empty']} empty, "
            f"{parent_counts['residual']} mixed Hurwitz residual, "
            f"{parent_counts['frequency_residual']} frequency residual."
        )
        lines.append("")
    lines.append(
        f"Batch subtotal: {total_inputs} third-level residual boxes split into {total_children} q-children:"
    )
    lines.append(
        f"      {total_positive} promoted positive, {total_empty} empty, "
        f"{total_residual} mixed Hurwitz residual, {total_frequency_residual} frequency residual."
    )
    lines.extend(["```", ""])

    lines.extend(format_grouped("Promoted Positive Pattern", grouped_labels(results, "positive")))
    lines.extend(format_grouped("Hurwitz-Empty Pattern", grouped_labels(results, "empty")))
    lines.extend(format_grouped("Mixed Hurwitz Residual Pattern", grouped_labels(results, "residual")))
    lines.extend(format_grouped("Frequency Residual Pattern", grouped_labels(results, "frequency_residual")))
    lines.extend(representative_rows(results))
    lines.extend(
        [
            "## Carry Forward",
            "",
            "The remaining local residuals from this packet are the mixed Hurwitz",
            "residual and frequency-residual labels listed above.  The unprocessed",
            "second-level `R3_A` parents from split 4, and all `R2`, `R2_mid/top`,",
            "and `R3_B/C` material, are unchanged by this packet.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    runner = ExactRunner()
    results: list[ClassifiedBox] = []
    total_inputs = sum(len(grands) for children in R3A_BATCH1_RESIDUALS.values() for grands in children.values())
    processed_inputs = 0
    for parent, children in R3A_BATCH1_RESIDUALS.items():
        for child, grandchildren in children.items():
            for grandchild in grandchildren:
                processed_inputs += 1
                print(f"[{processed_inputs}/{total_inputs}] {parent}/{child}/{grandchild}", flush=True)
                for great_grandchild in ALL_QBITS:
                    results.append(runner.classify(parent, child, grandchild, great_grandchild))

    output = Path("research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_2.md")
    output.write_text(build_markdown(results), encoding="utf-8")
    print(f"Wrote {output} with {len(results)} checked children.", flush=True)


if __name__ == "__main__":
    main()
