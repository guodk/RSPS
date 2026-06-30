# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/run_default.sh`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/run_r2_tail_q2_side1_probe_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`

## Finite Universe
- Parameters: the returned report is in the q2-side1 bundle `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613` and is classified as `server-r2-frequency-tail-q2-side1-probe`. It ends with `SERVER_R2_TAIL_Q2_SIDE1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`.
- Constraints: the runner/report use mode `frequency-split`, directions `q1,q2,q3,q5,h4`, selected frequency residual children `4096`, tasks checked `40960`, max frequency depth `40`, selected-leaf constrained audit `enabled`, and workers `120`.
- Boundary cases: the finite input universe is exactly the `4096` `frequency_residual` rows with `direction=q2; side=1` in the copied, previously audited adaptive split report. An independent scan of that copied input report found `24573` total `frequency_residual` rows, but only `4096` with `direction=q2; side=1`; the q2-side1 runner filters to those rows by `--source-direction q2 --source-side 1`. This is not the all-`24573` residual universe and not a global universe.

## Exhaustiveness
- Argument: the runner's `load_residual_inputs` parses residual ledger rows from the copied adaptive split report, records the source row's `direction` and `side` as upstream fields, and applies the `source_direction=q2` and `source_side=1` filters before task selection. In mode `frequency-split`, `selected_inputs` keeps frequency residual rows; `selected_directions("all")` expands to `q1,q2,q3,q5,h4`; and `build_split_tasks` creates two bisection children per selected input and direction. Thus the declared packet universe is `4096 * 5 * 2 = 40960` split children.
- Symmetry or quotient reductions: none. This is a direct one-step split of the audited q2 side-1 residual tail.
- Missing cases: NONE inside the declared q2-side1 split universe. Other residual rows from the adaptive report are intentionally outside this packet.

## Evidence
- Scripts/tables: returned report `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`; runner `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/run_r2_tail_q2_side1_probe_server_parallel.py`; helper `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/tools/rspr_bernstein.py`; copied input report `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`; prior audit `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`.
- Representative checks: report header records `source direction filter: q2`, `source side filter: 1`, `input residual children parsed: 4096`, `input mixed residual children: 0`, `input frequency residual children: 4096`, `mode: frequency-split`, `directions: q1,q2,q3,q5,h4`, `tasks checked: 40960`, `max frequency depth: 40`, `selected-leaf constrained audit: enabled`, and `workers: 120`.
- Reproducibility notes: this audit used code inspection and exact text/ledger scans. It did not rerun the high-core computation and does not verify a mathematical proof.

Independent ledger scan of the returned q2-side1 report:

```text
ledger rows: 40960
upstream_direction=q2; upstream_side=1 rows: 40960

selector_positive: 16387
selected_leaf_frequency_positive: 0
selected_leaf_constrained_positive: 0
frequency_residual: 24573
hurwitz_empty: 0
hurwitz_mixed: 0
closed_or_empty_children: 16387
residual_children: 24573
```

Direction counts:

```text
direction selector selected_leaf_freq selected_leaf_constrained freq_residual empty mixed closed residual
q1             3                  0                         0          8189     0     0      3     8189
q2          4096                  0                         0          4096     0     0   4096     4096
q3          4096                  0                         0          4096     0     0   4096     4096
q5          4096                  0                         0          4096     0     0   4096     4096
h4          4096                  0                         0          4096     0     0   4096     4096
```

Side-pattern counts supported by the returned ledger:

```text
q2 side=0: selector_positive 4096
q2 side=1: frequency_residual 4096
q3 side=0: selector_positive 4096
q3 side=1: frequency_residual 4096
q5 side=0: selector_positive 4096
q5 side=1: frequency_residual 4096
h4 side=0: selector_positive 4096
h4 side=1: frequency_residual 4096
q1 side=0: selector_positive 3, frequency_residual 4093
q1 side=1: frequency_residual 4096
```

Selector counts:

```text
b_001: 8562
b_7299: 2390
r2_boundary_new: 5432
r2_mixed_d_1_50000: 3
```

The selector counts sum to `16387`, matching the aggregate `selector_positive` count.

## Conclusion Mapping
- Computation result: `PASS_AUDIT` for the returned finite q2-side1 directional split packet. The report is internally consistent with the declared q2-side1 bundle, completion marker, input filter, task count, upstream tags, aggregate counts, direction counts, side-pattern counts, and selector counts.
- Mathematical claim supported: local finite bookkeeping only. This repeats the high-side residual pattern on the q2-side1 tail: for `q2,q3,q5,h4`, side `0` closes for all 4096 source leaves and side `1` remains frequency-residual for all 4096; for `q1`, only three side-0 children close and the rest remain frequency-residual.
- Remaining proof obligations: this does not close the q2-side1 tail. It is not full R2 closure, not a global proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Recommendation
PASS_AUDIT

Recommended next owner/action: Orchestrator may record this as local finite-computation evidence only and route a finite-computation continuation for the remaining q2-side1 high-side residuals. If following the bundle's tie-selected direction, prepare or audit the next filtered packet on the `direction=q2; side=1` residual children from this returned report, preserving the upstream q2-side1 scope.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md
