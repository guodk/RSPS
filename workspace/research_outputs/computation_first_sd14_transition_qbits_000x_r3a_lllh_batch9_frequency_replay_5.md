# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_3.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_5.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_4.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_4.md`

## Finite Universe
- Parameters: batch9 parent indices 15-21, namely 7 sixth-level parents, each split into the 16 seventh-level child labels in `product("LH", repeat=4)`. Total Hurwitz gate universe: `7 * 16 = 112` children. The fixed selector is the imported `SEL` used for `b_7299`, and the frequency replay uses `max_depth=16`.
- Constraints: the runner recomputes the exact Hurwitz gate for every one of the 112 children using `hurwitz_empty_delta4(box6, "k2")` first and then `hurwitz_positive_delta4(box6)`. Only rows classified `hurwitz_positive` are sent to compactified frequency positivity.
- Boundary cases: rows classified `hurwitz_mixed` are not frequency-replayed in this packet. They remain assigned to the selected-leaf constrained-boundary lane using the downstream constraint `Delta4(k2)>0`.

## Exhaustiveness
- Argument: `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_5.py` sets `PARENT_START = 15`, `PARENT_STOP = 21`, and `EXPECTED_POSITIVE = 42`. Its `hurwitz_positive_children()` slices `residual_inputs_from_batch9()[14:21]`, loops over all 16 length-4 child labels for each parent, counts every Hurwitz outcome, appends only `hurwitz_positive` children to the replay list, and raises `RuntimeError` unless the selected ordinary lane has exactly 42 children. The run completed, so this assertion passed.
- Symmetry or quotient reductions: NONE. The script enumerates all listed parents and all 16 children per parent directly.
- Missing cases: NONE for this local ordinary-frequency lane. The 70 `hurwitz_mixed` children are deliberately outside this replay packet and remain for the boundary-lane audit.

Parent Hurwitz counts recomputed by the replay:

```text
parent15 LLLH/HHHH/HHHH/HHHL/HHHH/LHLH: positive=14, empty=0, mixed=2
parent16 LLLH/HHHH/HHHH/HHHL/HHHH/LHHL: positive=2, empty=0, mixed=14
parent17 LLLH/HHHH/HHHH/HHHL/HHHH/LHHH: positive=1, empty=0, mixed=15
parent18 LLLH/HHHH/HHHH/HHHL/HHHH/HLHL: positive=6, empty=0, mixed=10
parent19 LLLH/HHHH/HHHH/HHHL/HHHH/HLHH: positive=4, empty=0, mixed=12
parent20 LLLH/HHHH/HHHH/HHHL/HHHH/HHLL: positive=8, empty=0, mixed=8
parent21 LLLH/HHHH/HHHH/HHHL/HHHH/HHLH: positive=7, empty=0, mixed=9
```

Ordinary-frequency lane labels matched the Rank 4 Hurwitz PASS_AUDIT:

```text
parent15 LLLH/HHHH/HHHH/HHHL/HHHH/LHLH: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH
parent16 LLLH/HHHH/HHHH/HHHL/HHHH/LHHL: LLLL, LLLH
parent17 LLLH/HHHH/HHHH/HHHL/HHHH/LHHH: LLLL
parent18 LLLH/HHHH/HHHH/HHHL/HHHH/HLHL: LLLL, LLLH, LHLL, LHLH, HLLL, HLLH
parent19 LLLH/HHHH/HHHH/HHHL/HHHH/HLHH: LLLL, LLLH, HLLL, HLLH
parent20 LLLH/HHHH/HHHH/HHHL/HHHH/HHLL: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH
parent21 LLLH/HHHH/HHHH/HHHL/HHHH/HHLH: LLLL, LLLH, LLHL, LHLL, LHLH, HLLL, HLLH
```

## Evidence
- Scripts/tables: ran from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache-rspr-frequency uv run python research_outputs/run_r3a_lllh_batch9_frequency_replay_5.py
```

Observed terminal summary:

```text
FREQUENCY_TASKS 42 parents 15-21 workers 4
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_5.md
SUMMARY {'frequency_positive': 42} HURWITZ {'parent15:hurwitz_positive': 14, 'hurwitz_positive': 42, 'parent15:hurwitz_mixed': 2, 'hurwitz_mixed': 70, 'parent16:hurwitz_positive': 2, 'parent16:hurwitz_mixed': 14, 'parent17:hurwitz_positive': 1, 'parent17:hurwitz_mixed': 15, 'parent18:hurwitz_positive': 6, 'parent18:hurwitz_mixed': 10, 'parent19:hurwitz_positive': 4, 'parent19:hurwitz_mixed': 12, 'parent20:hurwitz_positive': 8, 'parent20:hurwitz_mixed': 8, 'parent21:hurwitz_positive': 7, 'parent21:hurwitz_mixed': 9}
```

Raw output count checks before replacing the runner report with this audit packet:

```text
parents replayed: 15-21
seventh-level children checked by Hurwitz gate: 112
Hurwitz-positive children sent to frequency replay: 42
Hurwitz-empty children: 0
Hurwitz-mixed children carried: 70
frequency-positive children: 42
frequency-residual children: 0
frequency_positive ledger rows: 42
```

- Representative checks: first ordinary-lane child:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHLH/LLLL: frequency_positive;
F=CheckResult(ok=True,
  value=Fraction(32960129448008123335609165901552643, 151115727451828646838272000000000000000),
  index=(1, 1, 1, 1, 1, 1, 3),
  vertex='k2', row='hatF',
  slab=(Fraction(503, 1024), Fraction(2013, 4096)),
  depth=12, stats=(44, 24, 20, 12))
```

Depth-15 ordinary-lane child:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHHH/LLLL: frequency_positive;
F=CheckResult(ok=True,
  value=Fraction(5665750841878999510646873724637566671, 4951760157141521099596496896000000000000000),
  index=(1, 1, 1, 1, 1, 1, 4),
  vertex='k2', row='hatF',
  slab=(Fraction(16101, 32768), Fraction(8051, 16384)),
  depth=15, stats=(50, 27, 23, 15))
```

Final ordinary-lane ledger row:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/HHLH/HLLH: frequency_positive;
F=CheckResult(ok=True,
  value=Fraction(846257502843992623794018448262078287, 19342813113834066795298816000000000000000),
  index=(1, 1, 1, 1, 1, 1, 2),
  vertex='k2', row='hatF',
  slab=(Fraction(4025, 8192), Fraction(2013, 4096)),
  depth=13, stats=(46, 25, 21, 13))
```

- Reproducibility notes: the script imports `RSPRContext`, `SEL`, `child_box`, and interval formatting from `run_r3a_lllh_sixth_batch_4.py`, and imports `residual_inputs_from_batch9()` from `run_r3a_lllh_sixth_batch_5.py`. The replay was run under `uv run python` with bytecode writes disabled and `UV_CACHE_DIR` redirected to `/tmp`. Parallel workers only affect completion order; the script sorts results by task index before writing. No downstream boundary audit was run in this packet.

## Conclusion Mapping
- Computation result: for batch9 parents 15-21, the replay recomputed the Hurwitz split over all 112 seventh-level children, selected exactly the 42-child ordinary-frequency lane recorded in the Rank 4 Hurwitz PASS_AUDIT, and certified all 42 selected children as fixed-`b_7299` compactified `frequency_positive`. There were 0 frequency residuals in this lane.
- Mathematical claim supported: local finite-computation evidence for the ordinary-frequency lane of parents 15-21 in the first-SD14 transition-band branch queue. This supports only the lane-local closure of the 42 Hurwitz-positive children under the fixed `b_7299` compactified frequency test.
- Remaining proof obligations: audit the 70 Hurwitz-mixed children in the selected-leaf constrained-boundary lane, and later have any use of these finite computations integrated into proof text by the appropriate proof owner and checked by a fresh verifier. This packet does not claim a global proof, a global counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_5.md
