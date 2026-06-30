# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_4.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_6.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent2228_boundary_audit_1.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent1521_boundary_audit_1.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1521_boundary_audit_1.md`
- The raw runner report written at `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent2228_boundary_audit_1.md` before this audit packet replaced it.

## Finite Universe
- Parameters: this audit covers batch9 parents 22-28, namely 7 parents with 16 seventh-level children each, for 112 children before the Hurwitz gate. The target boundary lane is the 67-child Hurwitz-mixed lane recorded by the parents22-28 Hurwitz PASS_AUDIT.
- Parameters: the runner sets `PARENT_START = 22`, `PARENT_STOP = 28`, `EXPECTED_MIXED = 67`, `COMMON_DEGREE = (4, 2, 2, 2, 2, 2, 5)`, and uses `max_depth = 18` for the boundary frequency/constrained checks.
- Constraints: the script slices `residual_inputs_from_batch9()[21:28]`, loops over all 16 length-4 child labels for each selected parent, recomputes `hurwitz_empty_delta4(box6, "k2")`, then recomputes `hurwitz_positive_delta4(box6)`. A row enters this packet only when it is not Hurwitz-empty and is not Hurwitz-positive on the ambient rectangle.
- Constraints: each selected row is classified first by fixed `b_7299` ordinary compactified frequency positivity. If that fails, the script tests the selected-leaf constrained certificate `hatF - lambda*Delta4(k2)>0`. Only if fixed `b_7299` fails does it try the R2-perturb selector.
- Boundary cases: these 67 rows are not ambient-rectangle Hurwitz-positive rows. Their boundary certificate is conditional on the downstream selected-leaf condition `Delta4(k2)>0`.

## Exhaustiveness
- Argument: the runner completed without exception and therefore passed its internal assertion that exactly 67 Hurwitz-mixed children were selected after recomputing the Hurwitz gate over the 112 children.
- Argument: the parent-by-parent mixed counts in the raw boundary report are `16, 16, 4, 5, 2, 12, 12`, matching the parents22-28 Hurwitz PASS_AUDIT exactly:
  - parent22 `LLLH/HHHH/HHHH/HHHL/HHHH/HHHL`: 16 mixed children.
  - parent23 `LLLH/HHHH/HHHH/HHHL/HHHH/HHHH`: 16 mixed children.
  - parent24 `LLLH/HHHH/HHHH/HHHH/LHHL/LHHL`: 4 mixed children.
  - parent25 `LLLH/HHHH/HHHH/HHHH/LHHL/LHHH`: 5 mixed children.
  - parent26 `LLLH/HHHH/HHHH/HHHH/LHHL/HLHH`: 2 mixed children.
  - parent27 `LLLH/HHHH/HHHH/HHHH/LHHL/HHHL`: 12 mixed children.
  - parent28 `LLLH/HHHH/HHHH/HHHH/LHHL/HHHH`: 12 mixed children.
- Argument: the selected-leaf constrained-boundary labels matched the Hurwitz PASS_AUDIT:
  - parent22: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent23: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent24: `LHHL, LHHH, HHHL, HHHH`
  - parent25: `LHHL, LHHH, HLHH, HHHL, HHHH`
  - parent26: `HHHL, HHHH`
  - parent27: `LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent28: `LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
- Symmetry or quotient reductions: NONE. The runner directly enumerated the 7 selected parents and all 16 child labels for each parent.
- Missing cases: NONE for this local 67-row selected-leaf constrained-boundary lane.

## Evidence
- Scripts/tables: command run from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary uv run python research_outputs/run_r3a_lllh_batch9_parent2228_boundary_audit_1.py
```

- Scripts/tables: the command exited with status 0 and printed:

```text
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent2228_boundary_audit_1.md
SUMMARY {'b_7299_constrained_positive': 67}
```

- Scripts/tables: direct text checks on the raw report gave:

```text
b_7299 ordinary frequency positives: 0
b_7299 constrained closures: 67
R2-perturb ordinary frequency positives: 0
R2-perturb constrained closures: 0
blocked rows: 0
lambda certificate rows: 67
```

- Representative checks: the first row `LLLH/HHHH/HHHH/HHHL/HHHH/HHHL/LLLL` was classified as `b_7299_constrained_positive`; its raw ledger showed failed ordinary `Delta4`/`hatF` checks on the active slab, a feasible positive lambda interval, and positive `min_residual` at `min_index=(4, 2, 2, 2, 2, 2, 5)`.
- Representative checks: an interior short-parent row `LLLH/HHHH/HHHH/HHHH/LHHL/LHHH/HLHH` was classified as `b_7299_constrained_positive`; this is one of the five parent25 mixed labels and confirms the non-full-parent mixed set was actually audited.
- Representative checks: the final row `LLLH/HHHH/HHHH/HHHH/LHHL/HHHH/HHHH` was classified as `b_7299_constrained_positive`; its raw ledger also showed feasible lambda bounds and positive `min_residual` for the selected-leaf certificate.
- Reproducibility notes: the computation used the prepared runner without source edits. Bytecode writes were disabled with `PYTHONDONTWRITEBYTECODE=1`; `UV_CACHE_DIR` was placed under `/tmp` to avoid persistent project writes. The only persistent output written for this task is the assigned audit path.
- Reproducibility notes: rerunning the command above regenerates the full rational ledger for all 67 rows, including each lambda interval, chosen lambda, minimum residual, and Bernstein index.

## Conclusion Mapping
- Computation result: for batch9 parents 22-28, the constrained boundary runner recomputed the Hurwitz gate over all 112 seventh-level children, selected exactly the 67-child Hurwitz-mixed lane from the parents22-28 Hurwitz PASS_AUDIT, and classified all 67 selected rows as fixed-`b_7299` selected-leaf constrained positives.
- Computation result: exact counts for this lane are 67 fixed-`b_7299` constrained closures, 0 fixed-`b_7299` ordinary positives, 0 R2-perturb closures, and 0 blocked rows.
- Mathematical claim supported: local finite-computation evidence for the selected-leaf constrained-boundary lane of batch9 parents 22-28 under the downstream condition `Delta4(k2)>0`.
- Remaining proof obligations: any use of this finite computation still needs integration by the appropriate proof owner and fresh verification. This packet does not claim a global proof, a global counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent2228_boundary_audit_1.md
