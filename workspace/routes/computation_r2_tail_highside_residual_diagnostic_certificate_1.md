# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/README.md`
- `/home/gdk/guodk/RSPR/workspace/memory/index.md`

This packet is a diagnostic/certificate-format audit of existing ledgers. It does not rerun the 128-core computation, does not prepare another q2-side1 side-1 bisection bundle, does not edit `proof.tex`, and is not a proof, counterexample, no-common-`P^5` obstruction, full R2 closure, or branch exhaustion.

## Finite Universe
- Parameters: the latest local universe audited here is the `4096` depth42 output rows with `kind=frequency_residual`, `direction=q2`, and `side=1` in `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`.
- Constraints: these rows come from a depth42 report with `source direction filter: q2`, `source side filter: 1`, `mode: frequency-split`, `directions: q1,q2,q3,q5,h4`, `tasks checked: 40960`, `max frequency depth: 42`, and `selected-leaf constrained audit: enabled`.
- Boundary cases: the universe is the latest q2 high-side residual tail only. Other depth42 residual children are intentionally outside this diagnostic universe unless listed as side-sibling evidence.

Exact source spans and ancestry:

```text
depth42 report rows:
  all ledger rows: 40960, line span 82..41054
  selector-positive ledger heading: line 79
  frequency-residual ledger heading: line 16479
  latest q2 side-1 residual rows: 4096, line span 16483..41051
  latest q2 side-1 upstream tags: upstream_direction=q2, upstream_side=1 on all 4096 rows
  latest q2 side-1 source field: research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md:16483..41051

depth40 matched ancestors:
  matched rows: 4096, no missing source lines
  kind/direction/side: frequency_residual/q2/1 on all 4096 rows
  line span: 16483..41051
  source field to depth38: research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md:16480..41048

depth38 matched ancestors:
  matched rows: 4096, no missing source lines
  kind/direction/side: frequency_residual/q2/1 on all 4096 rows
  line span: 16480..41048
  source field to depth36 input: research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels14_depth36.md:61562..65657
```

Representative ancestry chains:

```text
depth42 line 16483:
  frequency001:frequency001:frequency001:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384
depth40 line 16483:
  frequency001:frequency001:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384
depth38 line 16480:
  frequency001:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384

depth42 line 28769:
  frequency2049:frequency2049:frequency2049:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14336_of_16384
depth40 line 28769:
  frequency2049:frequency2049:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14336_of_16384
depth38 line 28766:
  frequency2049:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14336_of_16384

depth42 line 41051:
  frequency4096:frequency4096:frequency4096:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16383_of_16384
depth40 line 41051:
  frequency4096:frequency4096:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16383_of_16384
depth38 line 41048:
  frequency4096:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16383_of_16384
```

## Exhaustiveness
- Argument: the depth42 runner's `load_residual_inputs` parses residual ledger rows from the copied depth40 report and filters to `source_direction=q2`, `source_side=1`. Its `selected_inputs` keeps frequency residual rows in `frequency-split` mode. Its `selected_directions("all")` expands to `q1,q2,q3,q5,h4`. Its `build_split_tasks` creates two children per selected residual input and direction, so the declared split packet is `4096 * 5 * 2 = 40960` children.
- Symmetry or quotient reductions: none. The reports use direct directional bisection of explicitly listed residual boxes.
- Missing cases: NONE inside the declared depth42 split universe. For this diagnostic's narrower latest-tail universe, there are exactly `4096` q2 side-1 output residual rows and every row has a matched depth40 and depth38 ancestor. Other residual rows from the depth42 report are not claimed to be part of the latest q2-side1 parent universe.

## Evidence
- Scripts/tables: the evidence is the three audited reports, the three large server reports, and the iter2 runner/helper paths listed above.
- Representative checks: local read-only extraction found the same row counts, line spans, upstream tags, source fields, direction counts, side-pattern counts, selector counts, q1 exception labels, and failure fields recorded below.
- Reproducibility notes: the extraction method is mechanical text parsing of report ledger rows. It identifies rows beginning with `- \`...\`: \`...\``; reads `kind`, `direction`, `side`, `selector`, `upstream_direction`, `upstream_side`, `source`, and `CheckResult` fields; filters latest rows by `kind=frequency_residual; direction=q2; side=1`; then follows `source=...:<line>` into the depth40 and depth38 reports. No high-core computation was rerun.

Depth38/depth40/depth42 aggregate counts:

```text
packet                         depth  selected parents  tasks  selector_positive  frequency_residual  selected_leaf_frequency_positive  selected_leaf_constrained_positive  hurwitz_empty  hurwitz_mixed
adaptive split                 38     4096              40960  16387              24573               0                                 0                                   0              0
q2-side1 split                 40     4096              40960  16387              24573               0                                 0                                   0              0
q2-side1 iter2 split           42     4096              40960  16387              24573               0                                 0                                   0              0
```

Selector-count evolution:

```text
packet                         b_001  b_7299  r2_boundary_new  r2_mixed_d_1_50000  b_0001
adaptive split depth38         9200   4119    3065             3                    0
q2-side1 depth40               8562   2390    5432             3                    0
q2-side1 iter2 depth42         6833   2390    7161             3                    0
```

The runner defines `b_0001`, but no `selector=b_0001` ledger row appears in the three reports.

Side-sibling summary in the depth42 report:

```text
direction side  result summary                         selector summary                                  row span       source span
q2        0     4096 selector_positive                 r2_boundary_new:4096                              83..16465     16483..41051
q2        1     4096 frequency_residual                none                                              16483..41051  16483..41051
q3        0     4096 selector_positive                 r2_boundary_new:3065, b_7299:661, b_001:370      84..16466     16483..41051
q3        1     4096 frequency_residual                none                                              16484..41052  16483..41051
q5        0     4096 selector_positive                 b_001:4096                                       85..16467     16483..41051
q5        1     4096 frequency_residual                none                                              16485..41053  16483..41051
h4        0     4096 selector_positive                 b_001:2367, b_7299:1729                          86..16468     16483..41051
h4        1     4096 frequency_residual                none                                              16486..41054  16483..41051
```

Worst side-0 selector-positive certificates by smallest positive `B.value`:

```text
q2 side=0:
  line 16465, selector=r2_boundary_new
  label=frequency4096:frequency4096:frequency4096:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16383_of_16384
  B=Fraction(33547614265287580011717631922918163710342779519247767, 4253529586511730793292182592897102643200000000000000000000000)
  B vertex/row/index/slab/depth/stats = k2/hatF/(1, 1, 1, 1, 1, 1, 3)/(Fraction(128813, 262144), Fraction(257627, 524288))/19/(58, 31, 27, 19)

q3 side=0:
  line 4205, selector=b_7299
  label=frequency1031:frequency1031:frequency1031:tail02:frequency054:row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10:q1leaf16383_of_16384
  B=Fraction(1556670095506941182517536542580156353812655033, 265845599156983174580761412056068915200000000000000000)
  B vertex/row/index/slab/depth/stats = k2/hatF/(1, 1, 1, 1, 1, 1, 4)/(Fraction(32203, 65536), Fraction(128813, 262144))/18/(56, 30, 26, 18)

q5 side=0:
  line 16467, selector=b_001
  label=frequency4096:frequency4096:frequency4096:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16383_of_16384
  B=Fraction(5446553838890359802284850537569481453420939, 5316911983139663491615228241121378304000000000000000)
  B vertex/row/index/slab/depth/stats = k2/hatF/(1, 1, 1, 1, 1, 1, 1)/(Fraction(128813, 262144), Fraction(64407, 131072))/18/(56, 30, 26, 18)

h4 side=0:
  line 13944, selector=b_001
  label=frequency3465:frequency3465:frequency3465:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf15752_of_16384
  B=Fraction(56024440460039407223645064939639207927036814101, 17422457186352049329324779900506532426547200000000000000000)
  B vertex/row/index/slab/depth/stats = k2/hatF/(1, 1, 1, 1, 1, 1, 1)/(Fraction(128813, 262144), Fraction(257627, 524288))/19/(58, 31, 27, 19)
```

Side-1 blocker summary for `q2,q3,q5,h4`:

```text
count per direction: 4096
B.ok: False on all rows
B vertex/row/index: k2/hatF/(1, 1, 1, 1, 1, 1, 5) on all rows
B depth: 42 on all rows
B slab count: 4096 distinct slabs per direction
H.ok: True on all latest q2-side1 rows
H vertex/row/index: k2/Delta4/(4, 2, 2, 2, 2, 2, 0) on all latest q2-side1 rows
```

The top `B.stats` frequencies for the latest q2 side-1 residual rows are:

```text
(67, 24, 42, 42): 702
(68, 25, 42, 42): 663
(66, 23, 42, 42): 603
(69, 26, 42, 42): 548
(65, 22, 42, 42): 393
(70, 27, 42, 42): 388
(64, 21, 42, 42): 259
(71, 28, 42, 42): 226
(63, 20, 42, 42): 113
(72, 29, 42, 42): 95
(62, 19, 42, 42): 45
(73, 30, 42, 42): 31
(61, 18, 42, 42): 21
(74, 31, 42, 42): 4
(59, 16, 42, 42): 2
(60, 17, 42, 42): 1
(76, 33, 42, 42): 1
(75, 32, 42, 42): 1
```

Representative latest q2 side-1 frequency failures:

```text
first row:
  line 16483
  label=frequency001:frequency001:frequency001:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384
  source depth40 line=16483
  B=Fraction(-137542912624113004865712987148938661847367613216595233762408223554207564329929, 1766847064778384329583297500742918515827483896875618958121606201292619776000000000000000000000)
  B slab/depth/stats=(Fraction(2161129920039, 4398046511104), Fraction(270141240005, 549755813888))/42/(67, 24, 42, 42)

median-order row:
  line 28769
  label=frequency2049:frequency2049:frequency2049:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14336_of_16384
  source depth40 line=28769
  B=Fraction(-341839151941139144206554630919739292092470638773299036544231407779821792046455934313, 144740111546645244279463731260859884816587480832050705049321980009891412049920000000000000000000000)
  B slab/depth/stats=(Fraction(2161127008041, 4398046511104), Fraction(1080563504021, 2199023255552))/42/(67, 24, 42, 42)

most negative row:
  line 40157
  label=frequency3947:frequency3947:frequency3947:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16234_of_16384
  source depth40 line=40157
  B=Fraction(-901981841135208618918331361581210351725658518156194119840193700069431765522079, 110427941548649020598956093796432407239217743554726184882600387580788736000000000000000000000)
  B slab/depth/stats=(Fraction(2161127616367, 4398046511104), Fraction(135070476023, 274877906944))/42/(73, 30, 42, 42)

least negative row:
  line 29963
  label=frequency2248:frequency2248:frequency2248:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14535_of_16384
  source depth40 line=29963
  B=Fraction(-12179611795831740745338930234512901263589354862935309139911860879660637037, 57896044618658097711785492504343953926634992332820282019728792003956564819968000000000000000)
  B slab/depth/stats=(Fraction(540277777983, 1099511627776), Fraction(2161111111933, 4398046511104))/42/(66, 23, 42, 42)
```

q1 exception summary in depth42:

```text
q1 side=0: 3 selector_positive, 4093 frequency_residual
q1 side=1: 4096 frequency_residual
q1 total residual children: 8189
q1 side=0 selectors: r2_mixed_d_1_50000 on all 3 closures
```

The three q1 side-0 closures are label-specific. After removing generation-added leading `frequencyNNN:` prefixes, the same three base labels recur in the depth38, depth40, and depth42 reports:

```text
depth42 line 82:
  label=frequency001:frequency001:frequency001:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384
  stable base=tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384
  source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md:16483
  selector=r2_mixed_d_1_50000
  B slab/depth/stats=(Fraction(1030507, 2097152), Fraction(16488113, 33554432))/25/(70, 37, 33, 25)

depth42 line 1563:
  label=frequency371:frequency371:frequency371:tail02:frequency054:row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10:q1leaf15723_of_16384
  stable base=tail02:frequency054:row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10:q1leaf15723_of_16384
  source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md:18702
  selector=r2_mixed_d_1_50000
  B slab/depth/stats=(Fraction(1030507, 2097152), Fraction(16488113, 33554432))/25/(70, 37, 33, 25)

depth42 line 7000:
  label=frequency1730:frequency1730:frequency1730:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14017_of_16384
  stable base=tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14017_of_16384
  source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md:26855
  selector=r2_mixed_d_1_50000
  B slab/depth/stats=(Fraction(16488113, 33554432), Fraction(8244057, 16777216))/25/(70, 37, 33, 25)
```

## Conclusion Mapping
- Computation result: `PASS_AUDIT` for this diagnostic extraction. The existing ledgers support the declared finite-universe bookkeeping, source-line ancestry, side-sibling counts, q1 exception ledger, selector-count evolution, and latest q2 high-side blocker summaries above.
- Mathematical claim supported: local diagnostic evidence only. The data show a stable split-signature and ancestry recurrence candidate: across depth38, depth40, and depth42, `q2,q3,q5,h4` close all side-0 children and leave all side-1 children frequency-residual, while q1 contributes only the same three label-specific side-0 closures and otherwise remains residual. The latest q2 side-1 blockers all fail at the same `k2/hatF` coefficient index `(1, 1, 1, 1, 1, 1, 5)` at max depth `42`.
- Selector-family/certificate-format diagnosis: the data indicate a certificate-family gap for the high-side residuals, not a completed closure. `b_0001` is absent from all selector-positive ledgers, no selected-leaf frequency or constrained certificates occur in any of the three packets, and the high-side blockers hit max depth with negative `hatF` Bernstein values. The rise of `r2_boundary_new` from `3065` to `5432` to `7161`, together with the fall of `b_001`, is diagnostic evidence for changing selector coverage, not proof of an invariant.
- Remaining proof obligations: a specialist must turn the recurrence/certificate-gap evidence into a proof-plan obligation or redesign route. This packet does not justify proof text, a terminal obstruction, full R2 closure, no-common-`P^5`, or branch exhaustion.

Predeclared decision map:

```text
1. If a stable invariant/recurrence ledger is present:
   route to Sketcher to write a structural R2 frequency-tail recurrence or escape bridge plan.
   Current packet status: yes, a stable finite split-signature and ancestry ledger is present.

2. If Sketcher cannot formulate a non-speculative bridge from this ledger:
   route to constrained Brainstormer with constraints forbidding another same-style q2-side1 high-side bisection as the default route.

3. Permit at most one non-default computation packet only if it changes split policy or stopping rule:
   acceptable examples include depth-only replay of the latest 4096 q2-side1 residual rows, cross-direction high-side comparison, or a selector/certificate-family repair probe with a declared abandon criterion.
   not acceptable: another q2-side1 side-1 bisection that only extends the same chain.
```

## Recommendation
PASS_AUDIT

Recommended next owner/action: route to Sketcher for `/home/gdk/guodk/RSPR/workspace/sketch/r2_frequency_tail_recursion_bridge_plan_1.md`, using this packet as finite diagnostic evidence only. Keep constrained Brainstormer as the fallback if Sketcher cannot state a recurrence/certificate-gap bridge without guessing. Do not prepare another same-style q2-side1 high-side bisection bundle from this packet.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md
