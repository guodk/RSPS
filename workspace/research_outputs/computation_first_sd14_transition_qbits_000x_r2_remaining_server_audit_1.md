# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/research_outputs/run_r2_remaining_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_mixed_direction_closure_all.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_depth30.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_remaining_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md`

## Finite Universe
- Parameters: closure-17 R2 `k2,Delta4` q1-shard carried residual children from the three cited packets, represented by the runner as boxes in `(alpha,q1,q2,q3,q5,h4)` with the fixed exact `ALPHA` interval and per-row rational intervals for `q1,q2,q3,q5,h4`.
- Constraints: the runner parses only ledger rows whose raw row kind is `hurwitz_mixed` or `frequency_residual`; `MIXED` and `FREQ` prefixes override the raw kind. The default input list in the runner is exactly the three cited packets. The bundle Bernstein helper is byte-for-byte identical by `git diff --no-index` to `/home/gdk/guodk/RSPR/workspace/tools/rspr_bernstein.py`.
- Boundary cases: selected-leaf constrained certificates prove positivity of `hatF - lambda*Delta4(k2)` on the reported selected leaf and are usable only under the side condition `Delta4(k2)>0`. They are not ambient rectangular frequency-positive certificates for boxes that cross the `Delta4(k2)=0` boundary.

The parsed finite universe is exactly 56 carried residual children:

```text
shard closure 19: 21 MIXED + 1 FREQ = 22
shard closure 20: 31 MIXED + 0 FREQ = 31
server rows 41..140: 0 MIXED + 3 frequency_residual = 3
total: 52 mixed + 4 frequency = 56
```

## Exhaustiveness
- Argument: code inspection shows `selected_inputs` selects all parsed rows of the requested residual kind, `selected_directions("all")` returns `q1,q2,q3,q5,h4`, and `build_split_tasks` creates exactly two midpoint children for every selected row and direction. Therefore the returned task counts should be `52*5*2=520` for `mixed-direction-closure/all`, `4` for `frequency-depth`, and `4*5*2=40` for `frequency-split/all`. The returned ledgers report and line-count to exactly those task totals.
- Symmetry or quotient reductions: none. The reports are direct finite replay/splitting packets over the carried residual children.
- Missing cases: NONE inside the declared 56-child remaining universe. Other R2 queues, global RSPR coverage, proof assembly, and obstruction claims are outside this computation packet.

## Evidence
- Runner/code checks: the parser accepts only `hurwitz_mixed` and `frequency_residual` residual rows, constructs rational intervals with `Fraction`, and dispatches exact Bernstein checks through `hurwitz_positive_delta4`, `hurwitz_empty_delta4`, `frequency_positive`, and the selected-leaf `lambda_audit`. The local helper and bundled helper have no `git diff --no-index` differences.
- Input universe checks: literal residual-line scans found exactly 21 `MIXED` rows and 1 `FREQ` row in shard 19, 31 `MIXED` rows in shard 20, and 3 unprefixed `frequency_residual` rows in rows 41..140.
- `mixed-direction-closure/all`: summary and ledger line counts agree on `input residual children parsed=56`, selected mixed children `52`, selected frequency children `0`, directions `q1,q2,q3,q5,h4`, and `tasks checked=520`. Counts are `selector_positive=103`, `selected_leaf_frequency_positive=0`, `selected_leaf_constrained_positive=411`, `frequency_residual=6`, `hurwitz_empty=0`, `hurwitz_mixed=0`, `closed_or_empty_children=514`, `residual_children=6`.
- `mixed-direction-closure/all` q1 direction: the direction row and ledger counts give 104/104 closed children: `selector_positive=21`, `selected_leaf_constrained_positive=83`, `frequency_residual=0`, `hurwitz_mixed=0`, `closed=104`, `residual=0`.
- Lambda certificate hygiene: the mixed-direction output contains 411 `selected_leaf_constrained_positive` ledger lines, all 411 contain `lambda_feasible=1` and `min_residual=...`. No line contains `lambda_feasible=0`, `min_residual=Fraction(-...)`, `min_residual=-...`, or `min_residual=None`. All 411 constrained lines also have `H=CheckResult(ok=False, ... row='Delta4' ...)`, confirming these are conditional selected-leaf certificates under `Delta4(k2)>0`, not ordinary ambient Hurwitz-positive selector certificates.
- `frequency-depth30`: summary and ledger line counts agree on selected frequency children `4`, `tasks checked=4`, `max frequency depth=30`, `selector_positive=0`, `selected_leaf_constrained_positive=0`, `frequency_residual=4`, `hurwitz_empty=0`, `hurwitz_mixed=0`, `closed_or_empty_children=0`, `residual_children=4`. All four remain `frequency_residual`; this is a replay at deeper frequency depth, not a closure.
- `frequency-split/all/depth28`: summary and ledger line counts agree on selected frequency children `4`, directions `q1,q2,q3,q5,h4`, `tasks checked=40`, `selector_positive=20`, `selected_leaf_frequency_positive=0`, `selected_leaf_constrained_positive=0`, `frequency_residual=20`, `hurwitz_empty=0`, `hurwitz_mixed=0`, `closed_or_empty_children=20`, `residual_children=20`.
- `frequency-split/all/depth28` q1 direction: the direction row gives `selector_positive=4`, `frequency_residual=4`, `closed=4`, `residual=4`. Ledger lines show q1 side 0 closes for all four frequency residual parents and q1 side 1 remains frequency-residual for all four.

The four remaining q1 side-1 frequency residual children are:

```text
frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10
source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md:81
q1=[11075581/2147483648,5537791/1073741824]; q2=[1605629/1073741824,802815/536870912]; q3=[2162687/2147483648,33/32768]; q5=[139263/134217728,278527/268435456]; h4=[8071189/1280000000,2017799/320000000]

frequency054:row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10
source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md:269
q1=[11075581/2147483648,5537791/1073741824]; q2=[802815/536870912,1605631/1073741824]; q3=[540671/536870912,4325371/4294967296]; q5=[278527/268435456,17/16384]; h4=[8071189/1280000000,2017799/320000000]

frequency055:row76:c11_C_H_111_q3H_h4L_q31_h40_q51_q51_q21_q10
source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md:270
q1=[11075581/2147483648,5537791/1073741824]; q2=[1605631/1073741824,49/32768]; q3=[4325375/4294967296,33/32768]; q5=[278527/268435456,17/16384]; h4=[3941/625000,322847/51200000]

frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10
source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md:271
q1=[22151165/4294967296,11075583/2147483648]; q2=[1605631/1073741824,3211263/2147483648]; q3=[4325375/4294967296,33/32768]; q5=[278523/268435456,69631/67108864]; h4=[8071189/1280000000,3228477/512000000]
```

- Reproducibility notes: this audit used code inspection, exact text/ledger line counts, no-difference comparison of the Bernstein helper, and no full high-core rerun. It does not verify a full mathematical proof and does not replace a Verifier review of any proof text.

## Conclusion Mapping
- Computation result: the three returned high-core server outputs are internally consistent with the runner and with the cited residual-input packets. The mixed residual lane is fully closed if the q1 split direction is selected for all 52 mixed residual children. The four frequency residual parents are not closed by depth-30 replay; under the q1 split, side 0 closes for all four and side 1 leaves exactly the four smaller frequency residual children listed above.
- Mathematical claim supported: local finite computation evidence for the closure-17 R2 q1-shard remaining-residual lane, with selected-leaf constrained positives usable only under `Delta4(k2)>0`.
- Remaining proof obligations: selecting q1 for mixed residuals and q1 side-0/side-1 split for the four frequency residuals leaves no mixed residual children in this closure-17 q1-shard lane and leaves 4 smaller frequency residual children. This is still not full R2 closure, not a global proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_server_audit_1.md
