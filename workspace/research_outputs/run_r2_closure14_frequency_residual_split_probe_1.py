from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_monotone_boundary_closure_13 import bisect  # noqa: E402
from research_outputs.run_r2_monotone_boundary_closure_14 import classify  # noqa: E402


box = [
    (F(23522739980647, 500000000000000), F(9409095992259, 200000000000000)),
    (F(5537791, 1073741824), F(169, 32768)),
    (F(1605631, 1073741824), F(49, 32768)),
    (F(2162687, 2147483648), F(4325375, 4294967296)),
    (F(34815, 33554432), F(139261, 134217728)),
    (F(3228477, 512000000), F(2017799, 320000000)),
]


def main() -> None:
    names = ["alpha", "q1", "q2", "q3", "q5", "h4"]
    for dim, name in enumerate(names):
        counts = {"positive": 0, "empty": 0, "frequency": 0, "mixed": 0}
        print("DIM", name, flush=True)
        for side, interval in enumerate(bisect(box[dim])):
            child = list(box)
            child[dim] = interval
            kind, hurwitz, blocker, selector_name = classify(child)
            counts[kind] += 1
            print(
                " ",
                side,
                kind,
                "selector",
                selector_name,
                "interval",
                interval,
                "H",
                hurwitz,
                "B",
                blocker,
                flush=True,
            )
        print("COUNTS", name, counts, flush=True)
    print("R2_CLOSURE14_FREQUENCY_RESIDUAL_SPLIT_PROBE_1_DONE", flush=True)


if __name__ == "__main__":
    main()
