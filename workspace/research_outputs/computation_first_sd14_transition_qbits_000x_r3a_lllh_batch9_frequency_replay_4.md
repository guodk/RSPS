# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_2.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_4.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_3.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_3.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_4.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_5.py`

## Finite Universe
- Parameters: batch9 parents 8-14, using `residual_inputs_from_batch9()[7:14]`; 7 parents times 16 binary seventh-level children gives 112 children. The runner fixes `PARENT_START = 8`, `PARENT_STOP = 14`, and `EXPECTED_POSITIVE = 61`.
- Parameters: the carried fifth-order box has `alpha=[47045479961/1000000000000,23522739981/500000000000]` and `h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]` in the emitted replay rows.
- Parameters: the frequency selector is the fixed `b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100`, represented in the helper as `SEL = selector(7520, 10010, 10010, 7299, F(9, 100))`.
- Constraints: the script first recomputes the exact Hurwitz gate over every one of the 112 children, using `hurwitz_empty_delta4(box6, "k2")` and then `hurwitz_positive_delta4(box6)`. Only the Hurwitz-positive children are sent to `ctx.frequency_positive(box6, SEL, max_depth=16)`.
- Boundary cases: the 51 Hurwitz-mixed children are not part of this ordinary-frequency replay. They are carried to the constrained-boundary lane using the selected-leaf constraint `Delta4(k2)>0`.

## Exhaustiveness
- Argument: the runner enumerates all 16 child labels for each parent in the seven-parent slice. The successful run passed the internal `EXPECTED_POSITIVE = 61` gate, so the frequency replay was run on exactly the 61 children selected by the recomputed Hurwitz gate.
- Argument: parent Hurwitz counts from the successful run match the Rank 1 PASS_AUDIT lane split:
  - parent8 `LLLH/HHHH/HHHH/HHHL/HHHL/HHLL`: positive=12, empty=0, mixed=4
  - parent9 `LLLH/HHHH/HHHH/HHHL/HHHL/HHLH`: positive=10, empty=0, mixed=6
  - parent10 `LLLH/HHHH/HHHH/HHHL/HHHL/HHHL`: positive=0, empty=0, mixed=16
  - parent11 `LLLH/HHHH/HHHH/HHHL/HHHL/HHHH`: positive=0, empty=0, mixed=16
  - parent12 `LLLH/HHHH/HHHH/HHHL/HHHH/LLHL`: positive=13, empty=0, mixed=3
  - parent13 `LLLH/HHHH/HHHH/HHHL/HHHH/LLHH`: positive=12, empty=0, mixed=4
  - parent14 `LLLH/HHHH/HHHH/HHHL/HHHH/LHLL`: positive=14, empty=0, mixed=2
- Argument: child coverage is 112/112 at the Hurwitz gate, split as Hurwitz-positive=61, Hurwitz-empty=0, Hurwitz-mixed=51. The ordinary-frequency replay then reports frequency-positive=61 and frequency-residual=0.
- Argument: the selected ordinary-frequency lane is the same 61-child lane recorded by Rank 1:
  - parent8: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH`
  - parent9: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HHLL, HHLH`
  - parent10: none
  - parent11: none
  - parent12: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH`
  - parent13: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH`
  - parent14: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH`
- Symmetry or quotient reductions: none used; the script enumerates explicit children.
- Missing cases: NONE for this Rank 2 ordinary-frequency lane. The 51 Hurwitz-mixed children are outside this replay and remain the downstream constrained-boundary lane obligation.

## Evidence
- Scripts/tables: audited script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_frequency_replay_4.py`.
- Scripts/tables: successful command from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/home/gdk/guodk/RSPR/workspace/.uv-cache uv run python research_outputs/run_r3a_lllh_batch9_frequency_replay_4.py
```

- Scripts/tables: the successful run printed:

```text
FREQUENCY_TASKS 61 parents 8-14 workers 4
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_4.md
SUMMARY {'frequency_positive': 61} HURWITZ {'parent8:hurwitz_positive': 12, 'hurwitz_positive': 61, 'parent8:hurwitz_mixed': 4, 'hurwitz_mixed': 51, 'parent9:hurwitz_positive': 10, 'parent9:hurwitz_mixed': 6, 'parent10:hurwitz_mixed': 16, 'parent11:hurwitz_mixed': 16, 'parent12:hurwitz_positive': 13, 'parent12:hurwitz_mixed': 3, 'parent13:hurwitz_positive': 12, 'parent13:hurwitz_mixed': 4, 'parent14:hurwitz_positive': 14, 'parent14:hurwitz_mixed': 2}
```

- Scripts/tables: before this audit packet rewrote the assigned path, the raw runner ledger contained 61 rows matching `^- .*: frequency_positive` and no rows containing `frequency_residual`.
- Representative checks: first replay row:

```text
LLLH/HHHH/HHHH/HHHL/HHHL/HHLL/LLLL: frequency_positive;
F=CheckResult(ok=True, value=Fraction(24197955311229636071002147501288923, 151115727451828646838272000000000000000), index=(1, 1, 1, 1, 1, 1, 3), vertex='k2', row='hatF', slab=(Fraction(503, 1024), Fraction(2013, 4096)), depth=12, stats=(44, 24, 20, 12))
```

- Representative checks: a depth-16 near-edge replay row:

```text
LLLH/HHHH/HHHH/HHHL/HHHL/HHLH/HHLH: frequency_positive;
F=CheckResult(ok=True, value=Fraction(9504020466081910239568833548628231269, 39614081257132168796771975168000000000000000), index=(1, 1, 1, 1, 1, 1, 3), vertex='k2', row='hatF', slab=(Fraction(32203, 65536), Fraction(8051, 16384)), depth=16, stats=(52, 28, 24, 16))
```

- Representative checks: parent14 lane replay row:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHLL/HHLH: frequency_positive;
F=CheckResult(ok=True, value=Fraction(3787183590031909389809573809692723, 151115727451828646838272000000000000000), index=(1, 1, 1, 1, 1, 1, 3), vertex='k2', row='hatF', slab=(Fraction(503, 1024), Fraction(2013, 4096)), depth=12, stats=(44, 24, 20, 12))
```

- Reproducibility notes: an initial sandboxed run failed before useful computation because the runtime could not create the `uv` cache temporary file under the RSPR workspace. The same command then completed with the required workspace write permission. This is a sandbox/runtime-permission issue, not a residual computation case.
- Reproducibility notes: the parallel worker count affects only scheduling of the 61 deterministic tasks. The gate counts and final frequency-status counts are checked by explicit script counters.

## Conclusion Mapping
- Computation result: for batch9 parents 8-14, the script recomputed the Hurwitz gate over all 112 children, selected exactly the same 61 Hurwitz-positive children recorded in Rank 1, and verified fixed-`b_7299` compactified frequency positivity for all 61 selected children. There are no frequency-residual children in this local ordinary lane.
- Mathematical claim supported: local finite-computation evidence for compactified frequency positivity on the ordinary Hurwitz-positive lane for batch9 parents 8-14 in the first-SD14 transition branch.
- Remaining proof obligations: the 51 Hurwitz-mixed children remain for the constrained-boundary lane with the selected-leaf Hurwitz constraint `Delta4(k2)>0`; downstream proof work must still connect this finite evidence to the intended analytic statement. This packet does not claim a global proof, a counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_4.md
