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
    slabs = [(F(0), F(1, 8)), (F(31, 64), F(1, 2))]
    rows = support_rows(slabs)
    print("support_rows", len(rows), "slabs", slabs, flush=True)

    starts = [
        ("b_7299", [7520.0, 10010.0, 10010.0, 7299.0, 0.09]),
        ("b_001", [7520.0, 10010.0, 10010.0, 7299.0, 0.01]),
        ("r2_boundary_new", [37599629 / 5000, 200199547 / 20000, 100100999 / 10000, 729900183 / 100000, 89999101 / 1000000000]),
        ("r2_mixed_d", [9399837 / 1250, 50049899 / 5000, 50050499 / 5000, 364948701 / 50000, 450991 / 5000000]),
    ]
    bounds = [
        (6500.0, 8500.0),
        (9000.0, 11000.0),
        (9000.0, 11500.0),
        (6500.0, 8000.0),
        (1e-6, 1.0),
    ]

    candidates = []
    for name, start in starts:
        print("START", name, "initial", min_row(rows, start), flush=True)
        best_value, best_x, best_meta = project(rows, start, bounds, epochs=160, target=1e-10)
        print("BEST", name, best_value, best_meta, best_x, flush=True)
        candidates.append((f"{name}_best", best_x))

    for name, x in candidates:
        for den in [1000, 1000000]:
            if exact_try(f"{name}_den{den}", x, den=den):
                print("R2_CLOSURE15_SELECTOR_SEARCH_2_DONE", flush=True)
                return

    print("NO_SELECTOR_FOUND", flush=True)
    print("R2_CLOSURE15_SELECTOR_SEARCH_2_DONE", flush=True)


if __name__ == "__main__":
    main()
