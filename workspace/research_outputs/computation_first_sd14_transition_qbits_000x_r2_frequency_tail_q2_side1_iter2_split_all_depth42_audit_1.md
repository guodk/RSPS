# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/run_default.sh`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/run_aggressive.sh`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`

## Finite Universe
- Parameters: the returned report is from the q2-side1 iter2 bundle `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613` and is classified as `server-r2-frequency-tail-q2-side1-iter2-probe`. It ends with `SERVER_R2_TAIL_Q2_SIDE1_ITER2_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`.
- Constraints: mode `frequency-split`; directions `q1,q2,q3,q5,h4`; selected frequency residual children `4096`; tasks checked `40960`; max frequency depth `42`; selected-leaf constrained audit `enabled`; workers `120`.
- Boundary cases: the finite input universe is exactly the `4096` `frequency_residual` rows with `direction=q2; side=1` in the copied depth40 q2-side1 split report. An independent scan of that depth40 input report found `24573` total `frequency_residual` rows and `0` `hurwitz_mixed` rows, but only `4096` `frequency_residual` rows with `direction=q2; side=1`. The iter2 runner filters to those rows using `--source-direction q2 --source-side 1`; this is not the all-`24573` residual universe and not a global universe.

## Exhaustiveness
- Argument: the runner's `load_residual_inputs` parses `frequency_residual` and `hurwitz_mixed` ledger rows from the copied depth40 report, records the source row's `direction` and `side` as upstream fields, and applies the `source_direction=q2` and `source_side=1` filters before task selection. In `frequency-split` mode, `selected_inputs` keeps only frequency residual rows; `selected_directions("all")` expands to `q1,q2,q3,q5,h4`; and `build_split_tasks` creates two bisection children per selected input and direction. Therefore the declared packet universe is `4096 * 5 * 2 = 40960` children.
- Symmetry or quotient reductions: none. This is a direct one-step split of the audited q2 side-1 residual tail from the depth40 q2-side1 packet.
- Missing cases: NONE inside the declared q2-side1 iter2 split universe. Other residual rows from the depth40 report are intentionally outside this packet.

## Evidence
- Scripts/tables: returned report `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`; runner `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`; helper `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py`; copied input report `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`; prior audit `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`.
- Representative checks: report header records `source direction filter: q2`, `source side filter: 1`, `input residual children parsed: 4096`, `input mixed residual children: 0`, `input frequency residual children: 4096`, `mode: frequency-split`, `selected mixed residual children: 0`, `selected frequency residual children: 4096`, `directions: q1,q2,q3,q5,h4`, `tasks checked: 40960`, `max frequency depth: 42`, `selected-leaf constrained audit: enabled`, and `workers: 120`.
- Reproducibility notes: this audit used code inspection and exact text/ledger scans. It did not rerun the high-core computation and does not verify a mathematical proof.

Independent scan of result ledger rows in the returned report:

```text
ledger rows with source fields: 40960
ledger row span: lines 82..41054
rows with upstream_direction=q2 and upstream_side=1: 40960
rows with other upstream tags: 0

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
b_001: 6833
b_7299: 2390
r2_boundary_new: 7161
r2_mixed_d_1_50000: 3
```

The selector counts sum to `16387`, matching the aggregate `selector_positive` count.

## Conclusion Mapping
- Computation result: `PASS_AUDIT` for the returned finite q2-side1 iter2 directional split packet. The report is internally consistent with the declared bundle, completion marker, input filter, task count, upstream tags, aggregate counts, direction counts, side-pattern counts, and selector counts.
- Mathematical claim supported: local finite bookkeeping only. This repeats the same high-side residual pattern already seen in the adaptive split and the q2-side1 depth40 packet: for `q2,q3,q5,h4`, side `0` closes for all `4096` source leaves and side `1` remains frequency-residual for all `4096`; for `q1`, only three side-0 children close and the rest remain frequency-residual.
- Remaining proof obligations: this does not close the tail and is not full R2 closure, not a global proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Recommendation
PASS_AUDIT

Recommended next owner/action: route to Regulator for strategy reclassification, with Synthesis as the natural queued owner if a ranked alternative branch is needed. I do not recommend preparing another same-style q2-side1 high-side refinement bundle as the default next step, because this packet repeats the same high-side residual pattern after the adaptive split and q2-side1 depth40 refinement. A further same-style bundle should be prepared only after Regulator or Synthesis records why continued finite bisection is still the selected strategy.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md
