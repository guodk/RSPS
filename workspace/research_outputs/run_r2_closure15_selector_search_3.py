from __future__ import annotations

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_outputs.run_r2_closure15_selector_search_1 import (  # noqa: E402
    F,
    exact_try,
    min_row,
    project,
    support_rows,
)


def main() -> None:
    slabs = [(F(i, 16), F(i + 1, 16)) for i in range(16)]
    rows = support_rows(slabs)
    print("support_rows", len(rows), "slab_count", len(slabs), flush=True)

    starts = [
        ("b_7299", [7520.0, 10010.0, 10010.0, 7299.0, 0.09]),
        ("b_001", [7520.0, 10010.0, 10010.0, 7299.0, 0.01]),
        ("r2_boundary_new", [37599629 / 5000, 200199547 / 20000, 100100999 / 10000, 729900183 / 100000, 89999101 / 1000000000]),
        ("r2_mixed_d", [9399837 / 1250, 50049899 / 5000, 50050499 / 5000, 364948701 / 50000, 450991 / 5000000]),
        ("lp_old", [2172.0, 9880.0, 11832.0, 3107.0, 2203.0]),
    ]
    bounds = [
        (1000.0, 12000.0),
        (1000.0, 16000.0),
        (1000.0, 18000.0),
        (100.0, 12000.0),
        (1e-8, 5000.0),
    ]

    candidates = []
    for name, start in starts:
        print("START", name, "initial", min_row(rows, start), flush=True)
        best_value, best_x, best_meta = project(rows, start, bounds, epochs=60, target=1e-10)
        print("BEST", name, best_value, best_meta, best_x, flush=True)
        candidates.append((f"{name}_best", best_x))

    for name, x in candidates:
        for den in [1, 1000, 1000000]:
            if exact_try(f"{name}_den{den}", x, den=den):
                print("R2_CLOSURE15_SELECTOR_SEARCH_3_DONE", flush=True)
                return

    print("NO_SELECTOR_FOUND", flush=True)
    print("R2_CLOSURE15_SELECTOR_SEARCH_3_DONE", flush=True)


if __name__ == "__main__":
    main()
