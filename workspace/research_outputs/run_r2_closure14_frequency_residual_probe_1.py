from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_monotone_boundary_closure_13 import selectors  # noqa: E402
from tools.rspr_bernstein import RSPRContext  # noqa: E402


ctx = RSPRContext()

box = [
    (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000)),
    (F(5537791, 1073741824), F(169, 32768)),
    (F(1605631, 1073741824), F(49, 32768)),
    (F(2162687, 2147483648), F(4325375, 4294967296)),
    (F(34815, 33554432), F(139261, 134217728)),
    (F(3228477, 512000000), F(2017799, 320000000)),
]


def main() -> None:
    hurwitz = ctx.hurwitz_positive_delta4(box)
    print("HURWITZ", hurwitz, flush=True)
    for depth in [24, 26, 28, 30, 32]:
        print("DEPTH", depth, flush=True)
        for name, sel in selectors:
            result = ctx.frequency_positive(box, sel, max_depth=depth)
            print(name, result, flush=True)
            if result.ok:
                print("CLOSED", name, "depth", depth, flush=True)
                print("R2_CLOSURE14_FREQUENCY_RESIDUAL_PROBE_1_DONE", flush=True)
                return
    print("UNCLOSED", flush=True)
    print("R2_CLOSURE14_FREQUENCY_RESIDUAL_PROBE_1_DONE", flush=True)


if __name__ == "__main__":
    main()
