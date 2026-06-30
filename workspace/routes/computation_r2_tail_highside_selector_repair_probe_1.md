# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/r2_frequency_tail_recursion_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py`

This selector/certificate-repair probe is local finite computation evidence only.
It does not modify `proof.tex` or lemma proof files. It is not a proof, not a
counterexample, not a no-common-`P^5` obstruction, not full R2 closure, and not
branch exhaustion.

## Finite Universe
- Parameters: the finite universe for this stage is the latest `4096` depth42
  q2-side1 high-side residual parents, i.e. rows in
  `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`
  with `kind=frequency_residual`, `direction=q2`, `side=1`,
  `upstream_direction=q2`, and `upstream_side=1`.
- Constraints: these are not the all-`24573` residual rows from the depth42
  report. They are the q2 high-side children selected by the Sketcher handoff
  as the local R2 frequency-tail parents for selector/certificate repair.
- Boundary cases: side siblings, q1 exceptions, and ancestors are reused only
  as ledgers from the prior diagnostic packet. The repair probe below samples
  latest depth42 parents and does not add another q2-side1 bisection generation.

Source paths, spans, and checksums:

```text
depth38 adaptive split report:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md
  sha256=836370cdd834cb56cfd1c225a5f6e5922c34b4fe3e433234e4aaa51a7fe34904
  lines=41062
  reused diagnostic span: latest matched q2-side1 ancestors line 16480..41048

depth40 q2-side1 split report:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md
  sha256=1cb0cd124240ac34493186bd048e8c6ac76eed00fcce14e8637ec711bf2b5026
  lines=41065
  reused diagnostic span: matched q2-side1 ancestors line 16483..41051

depth42 q2-side1 iter2 split report:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md
  sha256=8db0340504b5a38d4d5cfb088f99b76a1e0197b53e61e25ea6203bcad11ac92f
  lines=41065
  selector-positive ledger heading: line 79
  frequency-residual ledger heading: line 16479
  finite-universe row span: line 16483..41051

prior diagnostic packet:
  path=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md
  sha256=1b5b5965e98947b0cf1be0f54d6562b9936d56b1d3774128ac6b68e4cf20f606

runner:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py
  sha256=7fac8ce74a1fa96ddecc64b7bb6a1b0b9052f7f7c384c9cbe9ff342c53a8c793

exact helper:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py
  sha256=668f5c80a1b41d172f4082ec5b238ae13eed484fe764176d2624947ed8ba8db2
```

## Exhaustiveness
- Argument: the finite-universe bookkeeping and ancestry are accepted from the
  prior diagnostic packet, which audited all `4096` latest depth42 q2-side1
  residual parents and matched each to its depth40 and depth38 source lines.
  This packet preserves that universe and adds a local selector/certificate
  repair probe on a representative/stratified subset.
- Symmetry or quotient reductions: none. The subset is diagnostic only:
  serials `1`, `2049`, `2248`, `3947`, and `4096`, corresponding to first,
  median-order, least-negative diagnostic blocker, most-negative diagnostic
  blocker, and last latest-parent rows.
- Missing cases: full `4096`-row selector-perturbation testing was not run
  locally. This packet does not claim repair closure, selector impossibility,
  or no-common-`P^5`.

## Reused Ledgers

### endpoint_transform_ledger

Accepted/reused:
- The q2 high-side child map on an exact q2 interval `[L,U]` is
  `T_q2^+([L,U])=[(L+U)/2,U]`; all other coordinates are unchanged.
- The latest depth42 universe consists of q2 high-side descendants. Relative
  to the depth40 matched source row, each latest parent is one application of
  `T_q2^+`; relative to the depth38 matched source row, it is two more
  applications after the depth38 q2-side1 ancestor; relative to the preceding
  q1-tail input, the q2 coordinate has been restricted by three successive q2
  high-side halvings.
- This transform ledger is only coordinate bookkeeping. It is not a recurrence
  proof and does not imply eventual escape.

Representative latest endpoint from depth42 line `16483`:

```text
q2=[12845039/8589934592,802815/536870912]
label=frequency001:frequency001:frequency001:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384
source=...depth40.md:16483
```

Representative latest endpoint from depth42 line `41051`:

```text
q2=[25690103/17179869184,3211263/2147483648]
label=frequency4096:frequency4096:frequency4096:tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16383_of_16384
source=...depth40.md:41051
```

### side_sibling_certificate_ledger

Accepted/reused from
`routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`:

```text
q2 side=0: 4096 selector_positive, selector r2_boundary_new on all rows
q2 side=1: 4096 frequency_residual
q3 side=0: 4096 selector_positive, selectors r2_boundary_new:3065, b_7299:661, b_001:370
q3 side=1: 4096 frequency_residual
q5 side=0: 4096 selector_positive, selector b_001 on all rows
q5 side=1: 4096 frequency_residual
h4 side=0: 4096 selector_positive, selectors b_001:2367, b_7299:1729
h4 side=1: 4096 frequency_residual
```

Use limit: this ledger supports side-sibling bookkeeping only. It does not close
the q2 high-side descendants.

### high_side_blocker_ledger

Accepted/reused from the diagnostic packet:

```text
latest q2-side1 count: 4096
B.ok: False on all latest q2-side1 rows
B vertex/row/index: k2/hatF/(1,1,1,1,1,1,5) on all latest q2-side1 rows
B depth in report: 42 on all latest q2-side1 rows
H.ok: True on latest q2-side1 rows
H vertex/row/index: k2/Delta4/(4,2,2,2,2,2,0)
```

Representative blockers selected for the local repair probe:

```text
serial 1, line 16483, first row:
  B depth42 value < 0, index=(1,1,1,1,1,1,5), stats=(67,24,42,42)

serial 2049, line 28769, median-order row:
  B depth42 value < 0, index=(1,1,1,1,1,1,5), stats=(67,24,42,42)

serial 2248, line 29963, least-negative diagnostic row:
  B depth42 value < 0, index=(1,1,1,1,1,1,5), stats=(66,23,42,42)

serial 3947, line 40157, most-negative diagnostic row:
  B depth42 value < 0, index=(1,1,1,1,1,1,5), stats=(73,30,42,42)

serial 4096, line 41051, last row:
  B depth42 value < 0, index=(1,1,1,1,1,1,5), stats=(68,25,42,42)
```

### q1_exception_ledger

Accepted/reused from the diagnostic packet:

```text
q1 side=0: 3 selector_positive, all selector r2_mixed_d_1_50000
q1 side=0 residual: 4093 frequency_residual
q1 side=1 residual: 4096 frequency_residual
stable base labels:
  tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384
  tail02:frequency054:row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10:q1leaf15723_of_16384
  tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14017_of_16384
```

Use limit: these are label-specific exceptions, not generic q1 progress.

## Evidence

### selector_repair_ledger

Local exact command:

```text
cd /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613
uv run python - <<'PY'
  # imported the iter2 runner/helper, loaded the depth42 report,
  # filtered kind=frequency_residual, direction=q2, side=1,
  # selected serials 1, 2049, 2248, 3947, 4096,
  # tested current selectors plus six exact perturbations at max_depth=46.
PY
```

The exact selector list tested was:

```text
existing selectors from the runner:
  b_7299=(1,7520,10010,10010,7299,9/100)
  b_001=(1,7520,10010,10010,7299,1/100)
  b_0001=(1,7520,10010,10010,7299,1/10000)
  r2_boundary_new=(1,37599629/5000,200199547/20000,100100999/10000,729900183/100000,89999101/1000000000)
  r2_mixed_d_1_50000=(1,9399837/1250,50049899/5000,50050499/5000,364948701/50000,450991/5000000)

strict positive-coefficient perturbations:
  (1,37599629/5000,200199547/20000,100100999/10000,729900183/100000,88999101/1000000000)
  (1,37599629/5000,200199547/20000,100100999/10000,729900183/100000,90999101/1000000000)
  (1,37599629/5000,200199547/20000,100100999/10000,729900183/100000-1/10000,89999101/1000000000)
  (1,37599629/5000,200199547/20000,100100999/10000,729900183/100000+1/10000,89999101/1000000000)
  (1,7520,10010,10010,7299,1/20)
  (1,7520,10010,10010,7299,3/20)
```

All tested selectors have strictly positive entries, so they satisfy the local
strict positive-coefficient `P^5` selector check used by this probe. The replay
used `RSPRContext.frequency_positive` with exact rational Bernstein arithmetic
and did not split q2-side1 parents into another generation.

Local results:

```text
input rows after filter: 4096
sampled rows: 5
max frequency depth: 46
strict positive-coefficient selectors tested per sampled row: 11
passes: 0/55
```

Best failures after depth46 replay:

```text
serial 1, source line 16483:
  best selector: r2_mixed_d_1_50000
  value: negative
  blocker: k2/hatF/(1,1,1,1,1,1,5)
  slab: [17289039360313/35184372088832,34578078720627/70368744177664]
  depth/stats: 46/(72,25,46,46)

serial 2049, source line 28769:
  best selector: r2_mixed_d_1_50000
  value: negative
  blocker: k2/hatF/(1,1,1,1,1,1,5)
  slab: [34578065008017/70368744177664,17289032504009/35184372088832]
  depth/stats: 46/(70,23,46,46)

serial 2248, source line 29963:
  best selector: b_7299
  value: negative
  blocker: k2/hatF/(1,1,1,1,1,1,5)
  slab: [34577777790927/70368744177664,2161111111933/4398046511104]
  depth/stats: 46/(74,27,46,46)

serial 3947, source line 40157:
  best selector: r2_boundary_new
  value: negative
  blocker: k2/hatF/(1,1,1,1,1,1,5)
  slab: [2161126131565/4398046511104,34578018105041/70368744177664]
  depth/stats: 46/(74,27,46,46)

serial 4096, source line 41051:
  best selector: (1,7520,10010,10010,7299,3/20)
  value: negative
  blocker: k2/hatF/(1,1,1,1,1,1,5)
  slab: [8644424698917/17592186044416,34577698795669/70368744177664]
  depth/stats: 46/(73,26,46,46)
```

Interpretation:
- The sampled failures are not explained by the previous depth42 cutoff alone:
  the exact no-bisection replay to depth46 still reaches the same common
  `k2/hatF/(1,1,1,1,1,1,5)` blocker on all sampled rows.
- The small exact perturbation family did not repair the common blocker on the
  sampled first, median, least-negative, most-negative, or last rows.
- This is not evidence that no common `P^5` exists. It only rejects this small
  local selector perturbation/depth-replay repair attempt as a closure route.

### Full-run feasibility note

Full `4096`-row testing of the 11-selector depth46 repair family was not run on
this local machine. The five-row exact run took long enough that full local
execution would be an inefficient use of this session.

If the Orchestrator later reactivates Computation Auditor rather than routing
to Brainstormer, the only concrete non-default server packet I would specify is:

```text
packet kind: no-bisection selector-repair depth replay
input: depth42 iter2 report above
filter: kind=frequency_residual, direction=q2, side=1, upstream_direction=q2, upstream_side=1
tasks: 4096 parent boxes, no child bisection
selectors: the 11 exact selectors listed in selector_repair_ledger
max frequency depth: 46 first; optional 48 only if depth46 has near-zero best failures
required output:
  - per-selector pass counts and failure counts;
  - per-parent best selector, best lower Bernstein value, vertex, row, index, slab, depth, stats;
  - strict positive-coefficient flag for every selector formula;
  - Hurwitz `Delta4` check result for every parent;
  - counts by original depth42 `B.stats` bucket;
  - no q2-side1 child rows and no same-style bisection continuation.
bounded resource expectation:
  - exact arithmetic, embarrassingly parallel over 4096 parents;
  - expected order 25--60 core-hours from the local five-row timing, depending on row difficulty;
  - on a 120-worker host, expected wall time roughly tens of minutes rather than days;
  - output expected below 200 MB if restricted to one summary row per parent/selector and one best-failure row per parent.
abandon criterion:
  - if no selector passes on the full 4096 depth46 replay and all best failures remain at k2/hatF/(1,1,1,1,1,1,5), do not prepare another q2-side1 side-1 bisection; route to constrained Brainstormer.
```

This server packet is not requested as the active next step here, because the
local sample already failed to expose a usable selector repair and the Sketcher
handoff asked for route repair if this stage fails.

## Conclusion Mapping
- Computation result: `ROUTE_REPAIR_NEEDED` for this selector-repair stage.
  The packet preserves the finite 4096-parent universe and existing ledgers,
  adds an endpoint transform ledger, and performs a non-default local exact
  selector/depth replay on a stratified subset. The local repair attempt found
  no passing strict positive-coefficient selector among the 11 tested formulas.
- Mathematical claim supported: only local route evidence. The latest tail
  remains a q2 high-side frequency-residual lane with the same `k2/hatF`
  blocker on the sampled rows after deeper no-bisection replay.
- Remaining proof obligations: no proof-side text follows from this packet.
  No no-common-`P^5` obstruction is established. No full R2 closure is
  established. A future computation route would need the non-default full
  selector-replay packet specified above or a materially new certificate format.

### decision_and_abandon_ledger

Accepted/reused decisions:
- Do not prepare another same-style q2-side1 high-side bisection bundle.
- Do not claim closure from aggregate counts.
- Do not treat fixed-selector or small perturbation failure as no-common-`P^5`.
- Preserve side-sibling closures, q1 exceptions, and high-side blockers as
  local finite ledgers only.

Current decision:
- The local selector/certificate repair stage fails to supply a usable repair.
- Next owner/action: constrained Brainstormer at
  `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_r2_tail_structural_escape_1.md`.
- Brainstormer constraints should forbid another same-style q2-side1 side-1
  bisection as the default route and should request structural escape
  mechanisms, alternative positivity formats, or a new selector construction
  principle with exact replay requirements.

## Recommendation
ROUTE_REPAIR_NEEDED

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_selector_repair_probe_1.md
