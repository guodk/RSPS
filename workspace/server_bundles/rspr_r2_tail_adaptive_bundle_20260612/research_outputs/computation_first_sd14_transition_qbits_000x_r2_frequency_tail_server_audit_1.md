# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_server_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612.tar.gz`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612/rspr_r2_frequency_tail_bundle_20260612/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612/rspr_r2_frequency_tail_bundle_20260612/research_outputs/run_r2_frequency_tail_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612/rspr_r2_frequency_tail_bundle_20260612/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_bundle_20260612/research_outputs/run_r2_frequency_tail_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612/rspr_r2_frequency_tail_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612/rspr_r2_frequency_tail_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels10_depth32.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612/rspr_r2_frequency_tail_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels14_depth36.md`

## Finite Universe
- Parameters: the returned frequency-tail bundle targets only q1 subdivisions of the four q1 side-1 `frequency_residual` children left by the previously audited split report `computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md`. The runner records fixed `ALPHA`, parses rational intervals as `Fraction`, and subdivides only the q1 interval.
- Constraints: `parse_tail_line` accepts only ledger rows matching `frequency_residual; direction=q1; side=1` from the input seed report. This is not a fresh global universe and does not select all R2 cases, all closure-17 cases, all q1-shard cases, or all frequency residuals from any other source.
- Boundary cases: both returned reports have `hurwitz_empty=0`, `hurwitz_mixed=0`, `selected_leaf_frequency_positive=0`, and `selected_leaf_constrained_positive=0`. All closed children in these two reports are ordinary `selector_positive`; all unclosed children are `frequency_residual`.

The seed report inside the returned bundle contains exactly four matching q1 side-1 frequency residual parents:

```text
line 112: frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10
line 117: frequency054:row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10
line 122: frequency055:row76:c11_C_H_111_q3H_h4L_q31_h40_q51_q51_q21_q10
line 127: frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10
```

This agrees with the prior accepted audit `computation_first_sd14_transition_qbits_000x_r2_remaining_server_audit_1.md`, which recorded exactly four q1 side-1 frequency residual children remaining after selecting the q1 split direction in the previous frequency split packet.

## Exhaustiveness
- Argument: the returned runner loads only the four parsed q1 side-1 seed parents, builds `2^levels` q1 subboxes for each parent, and classifies every built task. Therefore the finite task totals are exactly `4 * 2^10 = 4096` for `levels10_depth32` and `4 * 2^14 = 65536` for `levels14_depth36`. The report summaries and independent ledger-line counts match these totals.
- Symmetry or quotient reductions: none. This is direct q1 subdivision of four already-carried residual parents.
- Missing cases: NONE inside the declared returned finite universe. The aggressive run still leaves 4096 smaller `frequency_residual` leaves, so the frequency tail is not closed.

## Evidence
- Tarball/extraction: `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612.tar.gz` exists, size `7264644` bytes, timestamp `2026-06-12 12:43:54 +0000`. `tar -tzf` lists exactly the frequency-tail bundle root with `README.md`, `run_default.sh`, `run_aggressive.sh`, `tools/rspr_bernstein.py`, `research_outputs/run_r2_frequency_tail_server_parallel.py`, the seed split report, and the two returned frequency-tail reports.
- Extracted contents: `find` on the extracted bundle found the same files under `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_frequency_tail_audit_20260612/rspr_r2_frequency_tail_bundle_20260612/`.
- Bundle provenance: the returned reports are inside the extracted `rspr_r2_frequency_tail_bundle_20260612/research_outputs/` directory and end with `SERVER_R2_FREQUENCY_TAIL_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels10_depth32.md` and `...levels14_depth36.md`.
- Code comparison: `git diff --no-index` reported no differences between the returned frequency-tail runner and the original local frequency-tail runner, and no differences between the returned `tools/rspr_bernstein.py` and `/home/gdk/guodk/RSPR/workspace/tools/rspr_bernstein.py`.
- Reproducibility notes: this audit used code inspection, tar/listing checks, exact text counts, ledger classification counts, source-line checks against the seed report, and no full high-core rerun. It does not verify a mathematical proof and does not convert the computation into a global proof or counterexample.

For `levels10_depth32`, the report summary and ledger scan agree:

```text
q1 side-1 frequency residual parents parsed: 4
q1 subdivision levels: 10
q1 leaves per parent: 1024
tasks checked: 4096
max frequency depth: 32
ledger lines: 4096

selector_positive: 3838
selected_leaf_frequency_positive: 0
selected_leaf_constrained_positive: 0
frequency_residual: 258
hurwitz_empty: 0
hurwitz_mixed: 0
closed_or_empty_children: 3838
residual_children: 258

selector counts:
b_0001: 222
b_001: 973
r2_boundary_new: 2380
r2_mixed_d_1_50000: 263

parent selector/residual counts:
parent 1: 1000 closed, 24 residual
parent 2: 982 closed, 42 residual
parent 3: 980 closed, 44 residual
parent 4: 876 closed, 148 residual
```

For `levels14_depth36`, the report summary and ledger scan agree:

```text
q1 side-1 frequency residual parents parsed: 4
q1 subdivision levels: 14
q1 leaves per parent: 16384
tasks checked: 65536
max frequency depth: 36
ledger lines: 65536

selector_positive: 61440
selected_leaf_frequency_positive: 0
selected_leaf_constrained_positive: 0
frequency_residual: 4096
hurwitz_empty: 0
hurwitz_mixed: 0
closed_or_empty_children: 61440
residual_children: 4096

selector counts:
b_0001: 3546
b_001: 15589
r2_boundary_new: 38098
r2_mixed_d_1_50000: 4207

parent selector/residual counts:
parent 1: 16014 closed, 370 residual
parent 2: 15723 closed, 661 residual
parent 3: 15686 closed, 698 residual
parent 4: 14017 closed, 2367 residual
```

Additional ledger hygiene:

```text
levels10_depth32 ledger classification count:
total=4096
selector_positive=3838
frequency_residual=258
selected_leaf_frequency_positive=0
selected_leaf_constrained_positive=0
hurwitz_empty=0
hurwitz_mixed=0

levels14_depth36 ledger classification count:
total=65536
selector_positive=61440
frequency_residual=4096
selected_leaf_frequency_positive=0
selected_leaf_constrained_positive=0
hurwitz_empty=0
hurwitz_mixed=0
```

## Conclusion Mapping
- Computation result: the returned packet is internally consistent for the declared finite universe of four q1 side-1 frequency residual parents. The default run closes 3838 of 4096 q1 leaves and leaves 258 frequency residual leaves. The aggressive run refines the same frequency tail, closes 61440 of 65536 q1 leaves, and leaves 4096 smaller frequency residual leaves.
- Mathematical claim supported: local finite computation evidence for ordinary selector-positive closure on the listed q1 leaves of the four carried parents. The packet supports only this scoped finite bookkeeping update.
- Remaining proof obligations: after `levels14_depth36`, the frequency tail remains open with 4096 smaller `frequency_residual` leaves. This is not a proof, not global R2 closure, not a counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion. Any proof use still needs the Orchestrator to record the local scope and route the remaining residual leaves or select another owner.

## Recommendation
PASS_AUDIT

Recommended next owner/action: Orchestrator may update `STATUS.md` with this local `PASS_AUDIT`, preserving the scope limitation and the 4096 remaining `frequency_residual` leaves after `levels14_depth36`. The next owner should be the finite-computation route owner / Computation Auditor lane to prepare or audit a further refinement packet for those 4096 leaves, or Regulator/Synthesis if the Orchestrator wants to change route. Do not dispatch a Verifier as if this were a closed proof, global R2 closure, counterexample, no-common-`P^5` obstruction, or exhausted branch.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_server_audit_1.md
