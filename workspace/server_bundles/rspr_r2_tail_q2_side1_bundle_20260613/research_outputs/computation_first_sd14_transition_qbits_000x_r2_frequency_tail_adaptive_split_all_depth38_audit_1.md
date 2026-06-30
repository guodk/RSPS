# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_server_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/run_default.sh`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/run_r2_tail_adaptive_probe_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels14_depth36.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`

## Finite Universe
- Parameters: the returned report is in the tail adaptive bundle `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612` and is classified by the runner as `server-r2-frequency-tail-adaptive-probe`. It ends with `SERVER_R2_TAIL_ADAPTIVE_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`.
- Constraints: the report uses mode `frequency-split`, directions `q1,q2,q3,q5,h4`, selected frequency residual children `4096`, tasks checked `40960`, max frequency depth `38`, selected-leaf constrained audit `enabled`, and workers `120`.
- Boundary cases: the finite input universe is exactly the `4096` `frequency_residual` leaves left by the previously audited levels14 q1 frequency-tail run. The input report inside the bundle has `tasks checked: 65536`, `selector_positive: 61440`, and `frequency_residual: 4096`; an independent ledger scan of that input report found `4096` `frequency_residual` ledger rows and no `hurwitz_mixed` rows. This is not a fresh global universe.

## Exhaustiveness
- Argument: the runner loads residual rows from `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels14_depth36.md`; `selected_inputs` keeps frequency residual inputs for mode `frequency-split`; `selected_directions("all")` expands to `q1,q2,q3,q5,h4`; and `build_split_tasks` creates two bisection children per selected residual input and direction. Thus the declared split universe is `4096 * 5 * 2 = 40960` children.
- Symmetry or quotient reductions: none. This is a direct one-step directional split probe of already-carried residual leaves.
- Missing cases: NONE inside the declared split universe. The returned bundle outputs include the split report and smoke report, but no returned `*depth42*` adaptive replay report was present in `research_outputs/`; `README.md` and `run_default.sh` describe a depth42 replay output, but that report was not returned in the bundle outputs inspected here.

## Evidence
- Scripts/tables: returned report `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`; runner `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/run_r2_tail_adaptive_probe_server_parallel.py`; local tool `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/tools/rspr_bernstein.py`; input report `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels14_depth36.md`.
- Representative checks: report header lines record `input residual children parsed: 4096`, `input mixed residual children: 0`, `input frequency residual children: 4096`, `mode: frequency-split`, `directions: q1,q2,q3,q5,h4`, `tasks checked: 40960`, `max frequency depth: 38`, `selected-leaf constrained audit: enabled`, and `workers: 120`. The completion marker is at the end of the returned report.
- Reproducibility notes: this audit used code inspection and exact text/ledger scans. It did not rerun the high-core computation and does not verify a mathematical proof.

Independent ledger checks on the returned split report:

```text
ledger lines beginning with returned frequency labels: 40960
selector_positive: 16387
selected_leaf_frequency_positive: 0
selected_leaf_constrained_positive: 0
frequency_residual: 24573
hurwitz_empty: 0
hurwitz_mixed: 0
closed_or_empty_children: 16387
residual_children: 24573
```

Direction counts agree with the returned table:

```text
direction selector selected_leaf_freq selected_leaf_constrained freq_residual empty mixed closed residual
q1             3                  0                         0          8189     0     0      3     8189
q2          4096                  0                         0          4096     0     0   4096     4096
q3          4096                  0                         0          4096     0     0   4096     4096
q5          4096                  0                         0          4096     0     0   4096     4096
h4          4096                  0                         0          4096     0     0   4096     4096
```

Side-pattern checks for the high-yield directions found `4096` selector-positive side-0 children and `4096` frequency-residual side-1 children for each of `q2`, `q3`, `q5`, and `h4`. For `q1`, only `3` side-0 children are selector-positive; the remaining `8189` q1 split children are frequency residual.

Selector counts agree with the returned table:

```text
b_001: 9200
b_7299: 4119
r2_boundary_new: 3065
r2_mixed_d_1_50000: 3
```

The selector counts sum to `16387`, matching the aggregate `selector_positive` count.

## Conclusion Mapping
- Computation result: `PASS_AUDIT` for the returned finite directional split packet. The packet is internally consistent for the declared universe of the `4096` previously audited frequency-tail residual leaves and the `40960` one-step split children checked at depth `38`.
- Mathematical claim supported: local finite bookkeeping only. The computation shows that, for this residual-tail universe, `q2`, `q3`, `q5`, and `h4` each close one child side for every residual parent and leave one child side residual; `q1` closes only `3` of its `8192` q1 split children. This identifies a better refinement direction than q1 in this packet, with `q2` reported as the tie-selected best direction by closed-child count.
- Remaining proof obligations: this does not close the 4096-parent tail by itself. It is not proof, not global R2 closure, not a counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion. Any proof use still needs the Orchestrator to preserve the local scope and route the remaining residual children to the next finite-computation refinement or to a strategy owner if the route changes.

## Recommendation
PASS_AUDIT

Recommended next owner/action: Orchestrator may update `STATUS.md` with this local audit result and the precise counts above. The next owner should be the finite-computation route owner / Computation Auditor lane to prepare or audit a follow-up adaptive refinement using one of the tied high-yield directions, with `q2` as the bundle-reported first tie winner, on the residual child side of the 4096 tail parents. Do not route this packet as a verified proof, global R2 closure, counterexample, no-common-`P^5` obstruction, or exhausted branch.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md
