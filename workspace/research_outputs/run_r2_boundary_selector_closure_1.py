from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.rspr_bernstein import RSPRContext


ctx = RSPRContext()

alpha = (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000))
q1 = (F(1384447, 268435456), F(2768895, 536870912))
q2 = (F(401407, 268435456), F(802815, 536870912))
q5 = (F(69631, 67108864), F(17, 16384))

selector_q = (
    F(1),
    F(37599629, 5000),
    F(200199547, 20000),
    F(100100999, 10000),
    F(729900183, 100000),
    F(89999101, 1000000000),
)


def bisect(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


def split_n(interval: tuple[F, F], parts: int) -> list[tuple[F, F]]:
    left, right = interval
    width = right - left
    return [
        (left + width * i / parts, left + width * (i + 1) / parts)
        for i in range(parts)
    ]


def selector_hurwitz_side(sel: tuple[F, F, F, F, F, F]) -> tuple[F, F, F, F, F, F, F]:
    _lead, a1, a2, a3, a4, a5 = sel
    delta2 = a1 * a2 - a3
    delta4 = (
        a1 * a2 * a3 * a4
        - a1 * a1 * a4 * a4
        - a1 * a3 * a3 * a5
        + 2 * a1 * a4 * a5
        - a2 * a2 * a3
        + a2 * a4 * a5
        - a5 * a5
    )
    return a1, a2, a3, a4, a5, delta2, delta4


def residual_boxes() -> list[tuple[str, tuple[F, F], tuple[F, F]]]:
    boxes: list[tuple[str, tuple[F, F], tuple[F, F]]] = []

    # Four peel-2 residuals outside the P11 hard-core parents processed by peel_3.
    boxes.extend(
        [
            (
                "P01_q3_0_h4_1_q30_h41",
                (F(17301503, 17179869184), F(69206013, 68719476736)),
                (F(51655653, 8192000000), F(2017799, 320000000)),
            ),
            (
                "P01_q3_0_h4_1_q31_h40",
                (F(69206013, 68719476736), F(34603007, 34359738368)),
                (F(129139129, 20480000000), F(51655653, 8192000000)),
            ),
            (
                "P01_q3_0_h4_1_q31_h41",
                (F(69206013, 68719476736), F(34603007, 34359738368)),
                (F(51655653, 8192000000), F(2017799, 320000000)),
            ),
            (
                "P10_q3_1_h4_0_q31_h41",
                (F(69206015, 68719476736), F(33, 32768)),
                (F(258278251, 40960000000), F(129139129, 20480000000)),
            ),
        ]
    )

    parents = {
        "P11_q30_h40": (
            (F(34603007, 34359738368), F(69206015, 68719476736)),
            (F(129139129, 20480000000), F(51655653, 8192000000)),
        ),
        "P11_q30_h41": (
            (F(34603007, 34359738368), F(69206015, 68719476736)),
            (F(51655653, 8192000000), F(2017799, 320000000)),
        ),
        "P11_q31_h40": (
            (F(69206015, 68719476736), F(33, 32768)),
            (F(129139129, 20480000000), F(51655653, 8192000000)),
        ),
        "P11_q31_h41": (
            (F(69206015, 68719476736), F(33, 32768)),
            (F(51655653, 8192000000), F(2017799, 320000000)),
        ),
    }
    for parent_name, (q3_interval, h4_interval) in parents.items():
        for qi, q3_child in enumerate(bisect(q3_interval)):
            for hi, h4_child in enumerate(bisect(h4_interval)):
                label = f"{parent_name}_q3{qi}_h4{hi}"
                if label == "P11_q30_h40_q30_h40":
                    continue
                if label == "P11_q31_h41_q31_h41":
                    continue
                boxes.append((label, q3_child, h4_child))

    hardbox_q3 = (F(138412031, 137438953472), F(33, 32768))
    hardbox_h4 = (F(516556537, 81920000000), F(2017799, 320000000))
    for qi, q3_child in enumerate(split_n(hardbox_q3, 4)):
        for hi, h4_child in enumerate(split_n(hardbox_h4, 4)):
            boxes.append((f"hardbox_Q3_{qi}_{qi + 1}_H4_{hi}_{hi + 1}", q3_child, h4_child))

    return boxes


def main() -> None:
    hside = selector_hurwitz_side(selector_q)
    print("selector =", selector_q)
    print("selector_hurwitz_side =", hside)
    print("selector_hurwitz_positive =", all(value > 0 for value in hside))

    boxes = residual_boxes()
    print("box_count =", len(boxes))

    ok_count = 0
    worst_h = None
    worst_f = None
    for label, q3_interval, h4_interval in boxes:
        box = [alpha, q1, q2, q3_interval, q5, h4_interval]
        hurwitz = ctx.hurwitz_positive_delta4(box)
        frequency = ctx.frequency_positive(box, selector_q, max_depth=24)
        if hurwitz.ok and frequency.ok:
            ok_count += 1
        if worst_h is None or hurwitz.value < worst_h[1].value:
            worst_h = (label, hurwitz)
        if worst_f is None or frequency.value < worst_f[1].value:
            worst_f = (label, frequency)
        print(label)
        print("  q3 =", q3_interval)
        print("  h4 =", h4_interval)
        print("  hurwitz =", hurwitz)
        print("  frequency =", frequency)

    print("ok_count =", ok_count)
    print("fail_count =", len(boxes) - ok_count)
    print("worst_hurwitz =", worst_h)
    print("worst_frequency =", worst_f)
    print(
        "R2_BOUNDARY_SELECTOR_CLOSURE_DONE "
        "output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_closure_1.md"
    )


if __name__ == "__main__":
    main()
