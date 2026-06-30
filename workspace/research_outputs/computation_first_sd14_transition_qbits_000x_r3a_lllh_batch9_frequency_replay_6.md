# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_4.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_6.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_5.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_5.md`
- Raw runner report initially generated at `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_6.md` before this audit rewrite.

## Finite Universe
- Parameters: batch9 parent indices 22-28, namely 7 sixth-level parents, each split into the 16 seventh-level child labels in `{L,H}^4`. Total Hurwitz gate universe: `7 * 16 = 112` children.
- Parameters: the ordinary-frequency target is the 45-child Hurwitz-positive lane from the parents22-28 Hurwitz PASS_AUDIT. The runner sets `PARENT_START = 22`, `PARENT_STOP = 28`, and `EXPECTED_POSITIVE = 45`.
- Parameters: the fixed selector is imported as `SEL`, the fixed `b_7299` selector used by the prior ordinary-lane replays. The compactified frequency replay uses `ctx.frequency_positive(box6, SEL, max_depth=16)`.
- Constraints: the runner first recomputes `hurwitz_empty_delta4(box6, "k2")` and then `hurwitz_positive_delta4(box6)` over all 112 children. Only rows classified `hurwitz_positive` are sent to compactified frequency positivity.
- Boundary cases: rows classified `hurwitz_mixed` are not frequency-replayed in this packet. They remain assigned to the selected-leaf constrained-boundary lane under downstream `Delta4(k2)>0`.

## Exhaustiveness
- Argument: `hurwitz_positive_children()` slices `residual_inputs_from_batch9()[21:28]`, loops over all 16 length-4 child labels for each selected parent, counts every Hurwitz outcome, appends only `hurwitz_positive` children to the replay list, and raises unless the selected ordinary lane has exactly 45 children. The completed run therefore passed the 45-row assertion.
- Argument: the recomputed Hurwitz counts match the parents22-28 Hurwitz PASS_AUDIT:

```text
parent22 LLLH/HHHH/HHHH/HHHL/HHHH/HHHL: positive=0, empty=0, mixed=16
parent23 LLLH/HHHH/HHHH/HHHL/HHHH/HHHH: positive=0, empty=0, mixed=16
parent24 LLLH/HHHH/HHHH/HHHH/LHHL/LHHL: positive=12, empty=0, mixed=4
parent25 LLLH/HHHH/HHHH/HHHH/LHHL/LHHH: positive=11, empty=0, mixed=5
parent26 LLLH/HHHH/HHHH/HHHH/LHHL/HLHH: positive=14, empty=0, mixed=2
parent27 LLLH/HHHH/HHHH/HHHH/LHHL/HHHL: positive=4, empty=0, mixed=12
parent28 LLLH/HHHH/HHHH/HHHH/LHHL/HHHH: positive=4, empty=0, mixed=12
```

- Argument: ordinary-frequency lane labels matched the Hurwitz PASS_AUDIT:

```text
parent22: NONE
parent23: NONE
parent24: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH
parent25: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HLHL, HHLL, HHLH
parent26: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH
parent27: LLLL, LLLH, HLLL, HLLH
parent28: LLLL, LLLH, HLLL, HLLH
```

- Symmetry or quotient reductions: NONE. The script enumerates all listed parents and all 16 children per parent directly.
- Missing cases: NONE for this local ordinary-frequency lane. The 67 `hurwitz_mixed` children are deliberately outside this replay packet and remain for the boundary-lane audit.

Exact replay counts:

```text
seventh-level children checked by Hurwitz gate: 112
Hurwitz-positive children sent to frequency replay: 45
Hurwitz-empty children: 0
Hurwitz-mixed children carried: 67
frequency-positive children: 45
frequency-residual children: 0
```

## Evidence
- Scripts/tables: audited script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_6.py`.
- Scripts/tables: prior template `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_5.py`; the audited script changes the parent range, expected positive count, report label, and assigned output path.
- Scripts/tables: successful command from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary uv run python research_outputs/run_r3a_lllh_batch9_frequency_replay_6.py
```

- Scripts/tables: terminal result:

```text
FREQUENCY_TASKS 45 parents 22-28 workers 4
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_6.md
SUMMARY {'frequency_positive': 45} HURWITZ {'parent22:hurwitz_mixed': 16, 'hurwitz_mixed': 67, 'parent23:hurwitz_mixed': 16, 'parent24:hurwitz_positive': 12, 'hurwitz_positive': 45, 'parent24:hurwitz_mixed': 4, 'parent25:hurwitz_positive': 11, 'parent25:hurwitz_mixed': 5, 'parent26:hurwitz_positive': 14, 'parent26:hurwitz_mixed': 2, 'parent27:hurwitz_positive': 4, 'parent27:hurwitz_mixed': 12, 'parent28:hurwitz_positive': 4, 'parent28:hurwitz_mixed': 12}
```

- Scripts/tables: raw runner report count checks before this audit rewrite:

```text
frequency_positive ledger rows: 45
frequency_residual ledger rows: 0
hurwitz_mixed carry rows: 67
```

- Representative checks: first ordinary-lane child:

```text
LLLH/HHHH/HHHH/HHHH/LHHL/LHHL/LLLL: frequency_positive;
F=CheckResult(ok=True,
  value=Fraction(5301771738530607200106346852922463, 30223145490365729367654400000000000000),
  index=(1, 1, 1, 1, 1, 1, 3),
  vertex='k2', row='hatF',
  slab=(Fraction(503, 1024), Fraction(2013, 4096)),
  depth=12, stats=(44, 24, 20, 12))
```

- Representative checks: depth-14 ordinary-lane child:

```text
LLLH/HHHH/HHHH/HHHH/LHHL/LHHL/HLHH: frequency_positive;
F=CheckResult(ok=True,
  value=Fraction(25975828283295133322316725123591134041, 1237940039285380274899124224000000000000000),
  index=(1, 1, 1, 1, 1, 1, 4),
  vertex='k2', row='hatF',
  slab=(Fraction(4025, 8192), Fraction(8051, 16384)),
  depth=14, stats=(48, 26, 22, 14))
```

- Representative checks: final ordinary-lane child:

```text
LLLH/HHHH/HHHH/HHHH/LHHL/HHHH/HLLH: frequency_positive;
F=CheckResult(ok=True,
  value=Fraction(5569899673955819018870172233128579309, 7922816251426433759354395033600000000000000),
  index=(1, 1, 1, 1, 1, 1, 3),
  vertex='k2', row='hatF',
  slab=(Fraction(32203, 65536), Fraction(8051, 16384)),
  depth=16, stats=(52, 28, 24, 16))
```

- Reproducibility notes: `PYTHONDONTWRITEBYTECODE=1` avoided bytecode writes, and `UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary` isolated the runtime cache under `/tmp`. Parallel workers only affect completion order; the script sorts results by task index before writing. The command required workspace write permission because the assigned output path is under the RSPR workspace.
- Reproducibility notes: no downstream boundary audit was run in this packet. The only non-temporary file written was the assigned output path.

## Conclusion Mapping
- Computation result: for batch9 parents 22-28, the replay recomputed the Hurwitz split over all 112 seventh-level children, selected exactly the 45-child ordinary-frequency lane recorded in the parents22-28 Hurwitz PASS_AUDIT, and certified all 45 selected children as fixed-`b_7299` compactified `frequency_positive`. There were 0 frequency residuals in this lane.
- Mathematical claim supported: local finite-computation evidence for the ordinary-frequency lane of parents22-28 only. This supports only the lane-local closure of the 45 Hurwitz-positive children under the fixed `b_7299` compactified frequency test.
- Remaining proof obligations: audit the 67 Hurwitz-mixed children in the selected-leaf constrained-boundary lane, and later have any use of these finite computations integrated into proof text by the appropriate proof owner and checked by a fresh verifier. This packet does not claim a global proof, a global counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_6.md
