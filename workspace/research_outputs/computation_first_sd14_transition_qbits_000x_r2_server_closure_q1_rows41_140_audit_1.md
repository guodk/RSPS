# Computation Audit

## Inputs Read
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_server_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_server_bundle_20260612/research_outputs/run_r2_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_server_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_server_bundle_20260612/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/tools/rspr_bernstein.py`

## Finite Universe
- Parameters: closure-17 R2 `k2,Delta4` mixed residual rows 41 through 140 from the 140-row closure-17 mixed ledger; one `q1` bisection per source row; 100 source rows and 200 child boxes.
- Constraints: server run uses `--mode closure --direction q1 --start-row 41 --count 100 --max-depth 24 --constrained`; selected-leaf constrained audit is enabled.
- Boundary cases: selected-leaf certificates have the form `hatF - lambda*Delta4(k2)>0` and are only usable on the selected leaf where `Delta4(k2)>0`. They are not rectangular Hurwitz-positive certificates for ambient boxes that cross the `k2,Delta4` boundary.

## Exhaustiveness
- Argument: the server runner parses exactly 140 `- MIXED` closure-17 rows from the ledger input. Its `choose_rows` and `build_closure_tasks` logic selects rows 41..140 and creates exactly two `q1` children for each selected source row, hence 200 child tasks.
- Symmetry or quotient reductions: none used in this packet. The checked universe is a direct finite row range and direct two-child `q1` split.
- Missing cases: NONE inside rows 41..140 under the declared `q1` split. Rows 1..40 are outside this server packet and are carried from the prior local shard packets.

## Evidence
- Scripts/tables: the server packet reports `closure-17 mixed residuals parsed: 140`, `source row range: 41..140`, `source rows selected: 100`, `split direction: q1`, `children checked: 200`, `max frequency depth: 24`, and `selected-leaf constrained audit: enabled`.
- Reported counts are internally consistent with the ledger sections:
  - `selector_positive=34`;
  - `selected_leaf_frequency_positive=0`;
  - `selected_leaf_constrained_positive=163`;
  - `frequency_residual=3`;
  - `hurwitz_empty=0`;
  - `hurwitz_mixed=0`;
  - `closed_or_empty_children=197`;
  - `residual_children=3`.
- Mechanical line counts matched the packet ledgers: 34 selector-positive rows, 163 selected-leaf constrained-positive rows, zero selected-leaf frequency-positive rows, three frequency-residual rows, zero Hurwitz-empty rows, and zero Hurwitz-mixed rows.
- The three residual rows are precisely:
  - `row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10`
  - `row76:c11_C_H_111_q3H_h4L_q31_h40_q51_q51_q21_q10`
  - `row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10`
- Each residual row is a `frequency_residual` with `H=CheckResult(ok=True, ... row='Delta4' ...)` and `B=CheckResult(ok=False, ... row='hatF' ..., depth=24, ...)`; thus these are frequency failures at the declared maximum depth, not Hurwitz-mixed carries.
- For the 163 selected-leaf constrained-positive rows, every constrained ledger line includes `lambda_feasible=1` and a `min_residual=` entry; no `lambda_feasible=0`, negative `min_residual`, or `min_residual=Fraction(-...)` line was found. The runner code computes the certificate by Bernstein coefficients of `hatF - lambda*Delta4(k2)` and only emits `selected_leaf_constrained_positive` when the lambda audit is feasible.
- Reproducibility notes: this audit used light mechanical text/count checks and code inspection. It did not rerun the full high-core server computation and does not verify a full mathematical proof.

## Conclusion Mapping
- Computation result: the server packet locally closes 197 of the 200 `q1` children from closure-17 mixed residual rows 41..140, with 3 remaining frequency residuals and no Hurwitz-mixed residuals in this row range.
- Mathematical claim supported: local finite computation evidence for the declared rows 41..140 `q1` split, with selected-leaf constrained-positive entries usable only under the condition `Delta4(k2)>0`.
- Remaining proof obligations:
  - This is not full R2 closure and not global proof evidence.
  - Prior packet `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md` auditably carries 1 frequency residual and 21 mixed residuals for rows 1..20.
  - Prior packet `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md` auditably carries 0 frequency residuals and 31 mixed residuals for rows 21..40.
  - This server packet carries 3 frequency residuals and 0 mixed residuals for rows 41..140.
  - Combining only these cited q1 shard packets gives 4 frequency residual children and 52 mixed residual children still carried across the 140 closure-17 rows. This does not include any separate R2 residual obligations from other queues unless separately audited.

## Recommendation
PASS_AUDIT

This is `PASS_AUDIT` only for the local finite computation in the server packet and the cited row-range bookkeeping. It is not a full R2 closure, not a global proof, not a global counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140_audit_1.md
