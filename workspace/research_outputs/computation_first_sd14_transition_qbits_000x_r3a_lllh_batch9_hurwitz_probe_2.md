# Computation Audit

Classification: `r3a-lllh-batch9-hurwitz-only-probe-audited`.

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_2.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_4.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_5.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5_hurwitz_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_3.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent57_boundary_audit_1.md`
- The requested prior artifact
  `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_1.md`
  was not present.  The adjacent first-seven-parent evidence is represented by
  `computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5_hurwitz_probe_1.md`,
  `computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_3.md`,
  and the parent4/parent57 boundary audit packets cited in queue 44.

## Finite Universe
- Parameters:
  `run_r3a_lllh_sixth_batch_5.py` now exposes
  `residual_inputs_from_batch9()` as a mechanical alias for `extract_inputs()`.
  That provider asserts `EXPECTED_INPUTS = 28` batch9 sixth-level `LLLH`
  residual parents parsed from
  `computation_first_sd14_transition_qbits_000x_r3a_residual_batch_9.md`.
  The audited shard is `PARENT_START = 8`, `PARENT_STOP = 14`, hence seven
  sixth-level parents.
- Common intervals:
  `alpha=[47045479961/1000000000000,23522739981/500000000000]`;
  `h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]`.
- Child split:
  Each selected parent is split once in each of `q1,q2,q3,q5`.  The child labels
  are all words in `{L,H}^4`, in product order, so the finite universe is
  `7 * 16 = 112` seventh-level children.
- Constraints:
  For each child, the helper first evaluates `ctx.hurwitz_empty_delta4(box6,
  "k2")`.  Non-empty children are then evaluated by
  `ctx.hurwitz_positive_delta4(box6)`.  This packet does not run compactified
  frequency positivity.
- Boundary cases:
  Hurwitz-mixed children are not closed here.  They are the constrained
  boundary lane for the selected leaf and must be audited later using
  `Delta4(k2)>0` in the `hatF - lambda*Delta4(k2)` certificate form.

## Exhaustiveness
- Argument:
  The helper was run from `/home/gdk/guodk/RSPR/workspace` after the mechanical
  alias patch.  It parsed 28 batch9 residuals, selected parents 8-14 by
  zero-based slice `all_inputs[7:14]`, and iterated over all 16 labels from
  `product("LH", repeat=4)` for each selected parent.  The run printed
  `PARENT_DONE` for parents 8, 9, 10, 11, 12, 13, and 14, then wrote the assigned
  output path and printed `SUMMARY {'hurwitz_positive': 61, 'hurwitz_mixed': 51}`.
- Parent coverage:

```text
parent8  LLLH/HHHH/HHHH/HHHL/HHHL/HHLL: positive=12, empty=0, mixed=4
parent9  LLLH/HHHH/HHHH/HHHL/HHHL/HHLH: positive=10, empty=0, mixed=6
parent10 LLLH/HHHH/HHHH/HHHL/HHHL/HHHL: positive=0,  empty=0, mixed=16
parent11 LLLH/HHHH/HHHH/HHHL/HHHL/HHHH: positive=0,  empty=0, mixed=16
parent12 LLLH/HHHH/HHHH/HHHL/HHHH/LLHL: positive=13, empty=0, mixed=3
parent13 LLLH/HHHH/HHHH/HHHL/HHHH/LLHH: positive=12, empty=0, mixed=4
parent14 LLLH/HHHH/HHHH/HHHL/HHHH/LHLL: positive=14, empty=0, mixed=2
```

- Child coverage:

```text
parents covered: 7/7
children checked: 112/112
hurwitz_positive: 61
hurwitz_empty: 0
hurwitz_mixed: 51
ordinary-frequency lane size: 61
selected-leaf constrained-boundary lane size: 51
```

- Symmetry or quotient reductions:
  None.  The run used direct enumeration of every child label; no symmetry,
  quotient, or representative reduction was used.
- Missing cases:
  NONE for the finite Hurwitz classification of batch9 parents 8-14.  The
  frequency and constrained-boundary certificates are not part of this packet
  and remain open downstream obligations.

## Evidence
- Scripts/tables:
  The audited command was:

```text
cwd=/home/gdk/guodk/RSPR/workspace
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/home/gdk/guodk/RSPR/workspace/.uv-cache uv run python research_outputs/run_r3a_lllh_batch9_hurwitz_probe_2.py
```

- Script result:

```text
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_2.md
SUMMARY {'hurwitz_positive': 61, 'hurwitz_mixed': 51}
```

- Lane split:

```text
Ordinary frequency-positive lane: 61 children.

parent8  LLLH/HHHH/HHHH/HHHL/HHHL/HHLL:
  LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH,
  HLHL, HLHH, HHLL, HHLH
parent9  LLLH/HHHH/HHHH/HHHL/HHHL/HHLH:
  LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH,
  HHLL, HHLH
parent10 LLLH/HHHH/HHHH/HHHL/HHHL/HHHL:
  none
parent11 LLLH/HHHH/HHHH/HHHL/HHHL/HHHH:
  none
parent12 LLLH/HHHH/HHHH/HHHL/HHHH/LLHL:
  LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, HLLL,
  HLLH, HLHL, HLHH, HHLL, HHLH
parent13 LLLH/HHHH/HHHH/HHHL/HHHH/LLHH:
  LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH,
  HLHL, HLHH, HHLL, HHLH
parent14 LLLH/HHHH/HHHH/HHHL/HHHH/LHLL:
  LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
  HLLL, HLLH, HLHL, HLHH, HHLL, HHLH
```

```text
Selected-leaf constrained-boundary lane: 51 children.

parent8  LLLH/HHHH/HHHH/HHHL/HHHL/HHLL:
  LHHL, LHHH, HHHL, HHHH
parent9  LLLH/HHHH/HHHH/HHHL/HHHL/HHLH:
  LHHL, LHHH, HLHL, HLHH, HHHL, HHHH
parent10 LLLH/HHHH/HHHH/HHHL/HHHL/HHHL:
  LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
  HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
parent11 LLLH/HHHH/HHHH/HHHL/HHHL/HHHH:
  LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
  HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
parent12 LLLH/HHHH/HHHH/HHHL/HHHH/LLHL:
  LHHH, HHHL, HHHH
parent13 LLLH/HHHH/HHHH/HHHL/HHHH/LLHH:
  LHHL, LHHH, HHHL, HHHH
parent14 LLLH/HHHH/HHHH/HHHL/HHHH/LHLL:
  HHHL, HHHH
```

- Representative checks:
  The raw helper ledger recorded exact `Fraction` arithmetic
  `CheckResult` witnesses for every child.  For Hurwitz-positive children the
  displayed witness had `ok=True`, `vertex='k2'`, `row='Delta4'`, and
  `index=(4, 2, 2, 2, 2, 2, 0)`.  For Hurwitz-mixed children the ledger recorded
  both a negative lower-row blocker and a nonnegative empty upper failure, so
  these children are neither certified empty nor certified all-vertex positive
  by this gate.
- Reproducibility notes:
  The run requires the mechanical compatibility alias
  `residual_inputs_from_batch9() -> extract_inputs()` in
  `run_r3a_lllh_sixth_batch_5.py`.  `PYTHONDONTWRITEBYTECODE=1` was used to
  avoid bytecode writes.  The command above uses the local RSPR workspace as
  its current directory so the helper imports `tools/rspr_bernstein.py` and
  writes the relative output path intended by queue 44.

## Conclusion Mapping
- Computation result:
  Batch9 parents 8-14 are fully classified by the exact Hurwitz gate:
  61 children are Hurwitz-positive and move to the ordinary fixed-`b_7299`
  frequency replay lane; 51 children are Hurwitz-mixed and move to the
  selected-leaf constrained boundary audit using `Delta4(k2)>0`; no
  Hurwitz-empty child was found.
- Mathematical claim supported:
  This supports only the local finite split of the next batch9 shard into the
  two lanes specified in queue 44.  It does not assert frequency positivity,
  constrained boundary closure, global proof, global counterexample,
  no-common-`P^5` obstruction, or branch exhaustion.
- Remaining proof obligations:
  Run the fixed-`b_7299` frequency replay on the 61 Hurwitz-positive children.
  Run the selected-leaf constrained `hatF - lambda*Delta4(k2)` audit on the 51
  Hurwitz-mixed children.  Any downstream certificate must record its exact
  inputs, closure counts, failures if any, and remaining carry boxes.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_2.md
