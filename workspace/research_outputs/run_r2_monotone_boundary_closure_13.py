from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.rspr_bernstein import RSPRContext, selector


ctx = RSPRContext()

alpha = (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000))

selectors = [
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


def parse_interval(left: str, right: str) -> tuple[F, F]:
    return F(left), F(right)


def bisect(interval: tuple[F, F]) -> list[tuple[F, F]]:
    left, right = interval
    mid = (left + right) / 2
    return [(left, mid), (mid, right)]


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


def frequency_residuals() -> list[tuple[str, tuple[F, F], tuple[F, F], tuple[F, F], tuple[F, F], tuple[F, F]]]:
    return [
        (
            "closure10_C_L_02_q3low_h4high",
            parse_interval("692223/134217728", "1384447/268435456"),
            parse_interval("401407/268435456", "49/32768"),
            parse_interval("1081343/1073741824", "4325373/4294967296"),
            parse_interval("69631/67108864", "17/16384"),
            parse_interval("4035591/640000000", "2017799/320000000"),
        ),
        (
            "closure10_M_L_03_q3low_h4high",
            parse_interval("1384447/268435456", "2768895/536870912"),
            parse_interval("802815/536870912", "49/32768"),
            parse_interval("4325375/4294967296", "8650751/8589934592"),
            parse_interval("34815/33554432", "69631/67108864"),
            parse_interval("8071189/1280000000", "2017799/320000000"),
        ),
        (
            "closure10_C_H_101_q3low_h4high",
            parse_interval("2768895/536870912", "169/32768"),
            parse_interval("401407/268435456", "802815/536870912"),
            parse_interval("540671/536870912", "1081343/1073741824"),
            parse_interval("69631/67108864", "17/16384"),
            parse_interval("4035591/640000000", "2017799/320000000"),
        ),
    ]


def mixed_parents() -> list[tuple[str, tuple[F, F], tuple[F, F], tuple[F, F], tuple[F, F], tuple[F, F]]]:
    boxes: list[tuple[str, tuple[F, F], tuple[F, F], tuple[F, F], tuple[F, F], tuple[F, F]]] = []

    def add(label: str, q1: tuple[F, F], q2: tuple[F, F], q3: tuple[F, F], q5: tuple[F, F], h4: tuple[F, F]) -> None:
        boxes.append((label, q1, q2, q3, q5, h4))

    add("c10_C_L_02_q3H_h4H", parse_interval("692223/134217728", "1384447/268435456"), parse_interval("401407/268435456", "49/32768"), parse_interval("4325373/4294967296", "2162687/2147483648"), parse_interval("69631/67108864", "17/16384"), parse_interval("4035591/640000000", "2017799/320000000"))
    add("c10_M_L_03_q3H_h4H", parse_interval("1384447/268435456", "2768895/536870912"), parse_interval("802815/536870912", "49/32768"), parse_interval("8650751/8589934592", "33/32768"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("8071189/1280000000", "2017799/320000000"))
    add("c10_C_H_101_q3H_h4H", parse_interval("2768895/536870912", "169/32768"), parse_interval("401407/268435456", "802815/536870912"), parse_interval("1081343/1073741824", "33/32768"), parse_interval("69631/67108864", "17/16384"), parse_interval("4035591/640000000", "2017799/320000000"))

    add("c11_C_L_03_q3L_h4H", parse_interval("692223/134217728", "1384447/268435456"), parse_interval("401407/268435456", "49/32768"), parse_interval("2162687/2147483648", "4325375/4294967296"), parse_interval("69631/67108864", "17/16384"), parse_interval("4035591/640000000", "2017799/320000000"))
    add("c11_C_L_03_q3H_h4H", parse_interval("692223/134217728", "1384447/268435456"), parse_interval("401407/268435456", "49/32768"), parse_interval("4325375/4294967296", "33/32768"), parse_interval("69631/67108864", "17/16384"), parse_interval("4035591/640000000", "2017799/320000000"))
    add("c11_C_H_011_q3L_h4H", parse_interval("1384447/268435456", "2768895/536870912"), parse_interval("802815/536870912", "49/32768"), parse_interval("540671/536870912", "2162687/2147483648"), parse_interval("69631/67108864", "17/16384"), parse_interval("4035591/640000000", "2017799/320000000"))
    add("c11_C_H_011_q3H_h4L", parse_interval("1384447/268435456", "2768895/536870912"), parse_interval("802815/536870912", "49/32768"), parse_interval("2162687/2147483648", "33/32768"), parse_interval("69631/67108864", "17/16384"), parse_interval("3941/625000", "4035591/640000000"))
    add("c11_C_H_011_q3H_h4H", parse_interval("1384447/268435456", "2768895/536870912"), parse_interval("802815/536870912", "49/32768"), parse_interval("2162687/2147483648", "33/32768"), parse_interval("69631/67108864", "17/16384"), parse_interval("4035591/640000000", "2017799/320000000"))
    add("c11_C_H_110_q3H_h4H", parse_interval("2768895/536870912", "169/32768"), parse_interval("802815/536870912", "49/32768"), parse_interval("1081341/1073741824", "540671/536870912"), parse_interval("69631/67108864", "17/16384"), parse_interval("4035591/640000000", "2017799/320000000"))

    for qtag, q3 in [
        ("q3L", parse_interval("540671/536870912", "2162687/2147483648")),
        ("q3H", parse_interval("2162687/2147483648", "33/32768")),
    ]:
        for htag, h4 in [
            ("h4L", parse_interval("3941/625000", "4035591/640000000")),
            ("h4H", parse_interval("4035591/640000000", "2017799/320000000")),
        ]:
            add(f"c11_C_H_111_{qtag}_{htag}", parse_interval("2768895/536870912", "169/32768"), parse_interval("802815/536870912", "49/32768"), q3, parse_interval("69631/67108864", "17/16384"), h4)

    add("c11_M_H_011_q3L_h4H", parse_interval("2768895/536870912", "5537791/1073741824"), parse_interval("1605631/1073741824", "49/32768"), parse_interval("1081343/1073741824", "4325375/4294967296"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("8071189/1280000000", "2017799/320000000"))
    add("c11_M_H_011_q3H_h4H", parse_interval("2768895/536870912", "5537791/1073741824"), parse_interval("1605631/1073741824", "49/32768"), parse_interval("4325375/4294967296", "33/32768"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("8071189/1280000000", "2017799/320000000"))

    add("c12_M_H_101_q3H_h4H", parse_interval("5537791/1073741824", "169/32768"), parse_interval("802815/536870912", "1605631/1073741824"), parse_interval("2162687/2147483648", "33/32768"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("8071189/1280000000", "2017799/320000000"))
    add("c12_M_H_110_q3H_h4H", parse_interval("5537791/1073741824", "169/32768"), parse_interval("1605631/1073741824", "49/32768"), parse_interval("2162685/2147483648", "1081343/1073741824"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("8071189/1280000000", "2017799/320000000"))
    add("c12_M_H_111_q3L_h4H", parse_interval("5537791/1073741824", "169/32768"), parse_interval("1605631/1073741824", "49/32768"), parse_interval("1081343/1073741824", "2162687/2147483648"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("8071189/1280000000", "2017799/320000000"))
    add("c12_M_H_111_q3H_h4L", parse_interval("5537791/1073741824", "169/32768"), parse_interval("1605631/1073741824", "49/32768"), parse_interval("2162687/2147483648", "33/32768"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("4035591/640000000", "8071189/1280000000"))
    add("c12_M_H_111_q3H_h4H", parse_interval("5537791/1073741824", "169/32768"), parse_interval("1605631/1073741824", "49/32768"), parse_interval("2162687/2147483648", "33/32768"), parse_interval("34815/33554432", "69631/67108864"), parse_interval("8071189/1280000000", "2017799/320000000"))

    return boxes


def first_frequency_certificate(box: list[tuple[F, F]]):
    failures = []
    for name, sel in selectors:
        result = ctx.frequency_positive(box, sel, max_depth=24)
        if result.ok:
            return name, result
        failures.append((name, result))
    return None, max(failures, key=lambda item: item[1].value)[1]


def main() -> None:
    for name, sel in selectors:
        hside = selector_hurwitz_side(sel)
        print(name, "selector_hurwitz_side =", hside)
        print(name, "selector_hurwitz_positive =", all(value > 0 for value in hside))

    counts = {"frequency_promoted": 0, "positive": 0, "empty": 0, "freq": 0, "mixed": 0}
    residuals = []

    print("frequency_residuals =", len(frequency_residuals()))
    for label, q1, q2, q3, q5, h4 in frequency_residuals():
        box = [alpha, q1, q2, q3, q5, h4]
        hurwitz = ctx.hurwitz_positive_delta4(box)
        selector_name, frequency = first_frequency_certificate(box)
        print("FREQUENCY_PARENT", label, "H", hurwitz, "selector", selector_name, "F", frequency)
        if hurwitz.ok and selector_name is not None:
            counts["frequency_promoted"] += 1
        else:
            residuals.append((label, "freq_parent", q1, q2, q3, q5, h4, hurwitz, frequency, selector_name))

    print("mixed_parents =", len(mixed_parents()))
    for label, q1, q2, q3, q5, h4 in mixed_parents():
        for qi, q3_child in enumerate(bisect(q3)):
            for hi, h4_child in enumerate(bisect(h4)):
                child = f"{label}_q3{qi}_h4{hi}"
                box = [alpha, q1, q2, q3_child, q5, h4_child]
                hurwitz = ctx.hurwitz_positive_delta4(box)
                if hurwitz.ok:
                    selector_name, frequency = first_frequency_certificate(box)
                    if selector_name is not None:
                        counts["positive"] += 1
                        print("POS", child, "selector", selector_name, "H", hurwitz, "F", frequency)
                    else:
                        counts["freq"] += 1
                        residuals.append((child, "freq", q1, q2, q3_child, q5, h4_child, hurwitz, frequency, selector_name))
                        print("FREQ", child, "H", hurwitz, "best", frequency)
                else:
                    empty = ctx.hurwitz_empty_delta4(box)
                    if empty.ok:
                        counts["empty"] += 1
                        print("EMPTY", child, "E", empty)
                    else:
                        counts["mixed"] += 1
                        residuals.append((child, "mixed", q1, q2, q3_child, q5, h4_child, hurwitz, empty, None))
                        print("MIXED", child, "H", hurwitz, "E", empty)

    print("SUMMARY", counts, "residual_count", len(residuals))
    for item in residuals:
        child, kind, q1, q2, q3, q5, h4, a, b, sel = item
        print("RES", kind, child, "q1", q1, "q2", q2, "q3", q3, "q5", q5, "h4", h4, "A", a, "B", b, "sel", sel)

    print("FINAL_SUMMARY", counts, "residual_count", len(residuals))
    print(
        "R2_MONOTONE_BOUNDARY_CLOSURE_13_DONE "
        "output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md"
    )


if __name__ == "__main__":
    main()
