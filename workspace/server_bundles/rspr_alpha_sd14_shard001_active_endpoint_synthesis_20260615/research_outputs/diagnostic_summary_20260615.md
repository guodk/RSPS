# SD14 Shard001 Active-Endpoint LP Diagnostic Summary

classification: exploratory-diagnostic-not-proof-evidence

This note summarizes the local follow-up after the returned SD15 selector-probe
packet for `sd14_shard001`.  It is a strategy note only.  None of the results
below is audited computation evidence, a proof certificate, or a closure claim.

## Inputs

- Source probe sidecar:
  `server_bundles/rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614/research_outputs/selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl`.
- Local diagnostic bundle:
  `server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/`.
- Main scripts:
  `research_outputs/run_alpha_sd14_shard001_active_endpoint_synthesis.py`
  and `research_outputs/run_alpha_sd14_endpoint_lp_diagnostic.py`.

## What Was Tested

The test converted active Bernstein failures into linear endpoint inequalities
for a normalized selector

```text
p = (1,p1,p2,p3,p4,p5).
```

The purpose was to see whether a finite set of active endpoint cuts could
replace continued blind SD15/SD16 subdivision.

## Main Results

1. The original active-endpoint synthesis smokes on the first `8` middle-window
   residual rows did not close any row.  The active failure moved among:

```text
k2 (1, 1, 1, 1, 1, 1, 5)
k1 (0, 0, 1, 0, 0, 1, 5)
k2 (1, 1, 0, 1, 1, 0, 5)
```

2. The endpoint LP using `32` cuts from the initial probe plus three smoke
   sidecars found an exact feasible selector with positive endpoint margin.
   Report:

```text
research_outputs/lp8_alpha_sd14_endpoint_cuts_from_smokes.md
```

3. Replaying that selector with the exact Bernstein frequency routine did not
   close the rows:

```text
research_outputs/lp8_alpha_sd14_endpoint_selector_replay_depth20.md
selector_positive_rows: 0
frequency_residual_rows: 8
```

   All `8` rows failed at:

```text
vertex = k1
index  = (0, 0, 1, 0, 0, 1, 5)
```

4. Adding the new replay failures as additional cuts and forcing the same
   active boundary pattern found another exact endpoint-LP selector, but replay
   again remained:

```text
research_outputs/lp8_iter2_forced_p2upper_p5lower_replay_depth20.md
selector_positive_rows: 0
frequency_residual_rows: 8
```

   The failures again stayed on the same `k1` index, with new frequency slabs.

5. A single-row test for `serial15999969` also failed after a row-specific LP
   selector, and failed again after adding that new row-specific cut:

```text
research_outputs/lp_serial15999969_replay_depth20.md
research_outputs/lp_serial15999969_iter2_replay_depth20.md
```

   The same row keeps moving to a new `k1 (0,0,1,0,0,1,5)` slab.

## Representative Moving Failure Chain

For `serial15999969`, the selected residual failure chain includes:

```text
smoke2:        k1 [0,0,1,0,0,1,5] slab [8415/16384,263/512]
smoke3:        k2 [1,1,0,1,1,0,5] slab [8083/16384,2021/4096]
smoke4:        k1 [0,0,1,0,0,1,5] slab [7731/16384,1933/4096]
lp8 replay:    k1 [0,0,1,0,0,1,5] slab [494851/1048576,123713/262144]
lp8 iter2:     k1 [0,0,1,0,0,1,5] slab [61857/131072,494857/1048576]
single-row:    k1 [0,0,1,0,0,1,5] slab [494913/1048576,247457/524288]
single-row i2: k1 [0,0,1,0,0,1,5] slab [247485/524288,494971/1048576]
```

## Interpretation

The finite endpoint-LP cuts are useful diagnostically, but they do not produce
a closing selector.  Even a row-specific selector can be defeated by a new
subslab on the same `k1` active face.  This points away from:

```text
more blind SD15/SD16 subdivision
more one-parameter p5 tuning
single global selector endpoint replay
finite endpoint-cut chasing as the main strategy
```

The first structural `k1` face diagnostic is:

```text
research_outputs/k1_face_tradeoff_diagnostic_depth20.md
```

It records `50` collected cuts, including `34` cuts on the persistent target
face.  The sign patterns for affine coefficients
`c0+c1*p1+...+c5*p5` are stable:

```text
k1 (0,0,1,0,0,1,5): --++--  (34 cuts)
k2 (1,1,1,1,1,1,5): +--++-  (8 cuts)
k2 (1,1,0,1,1,0,5): ++--++  (8 cuts)
```

Thus the persistent `k1` face wants `p1,p4,p5` small and `p2,p3`
large, while the competing `k2` faces impose different directions.  This is
the concrete tradeoff that the finite LP/replay loop is chasing.

The next useful route is a structural `k1` active-face analysis.  The immediate
computation target should be the affine coefficient family for

```text
vertex = k1
index  = (0,0,1,0,0,1,5)
```

under the same SD15 rows, together with the competing `k2` endpoint cuts.  The
goal is to decide whether this face needs a coordinate-dependent selector, a
two-chart atlas, or a different certificate not based on fixed selector replay.

## 2026-06-15 Frequency Localization Update

Additional local diagnostics tested whether the failure is global across the
frequency line or concentrated in a small core band.

New scripts:

```text
research_outputs/run_alpha_sd14_fixed_slab_cutting_plane.py
research_outputs/run_alpha_sd14_fixed_slab_common_selector_check.py
research_outputs/run_alpha_sd14_frequency_split_scan.py
research_outputs/run_alpha_sd14_frequency_grid_atlas_scan.py
```

Important outputs:

```text
research_outputs/frequency_grid_atlas_scan_d16.md
research_outputs/frequency_grid_atlas_scan_d32.md
research_outputs/frequency_grid_atlas_scan_d64.md
research_outputs/frequency_grid_atlas_gap31_64_parts8.md
research_outputs/frequency_grid_atlas_gap63_128_parts8.md
research_outputs/fixed_slab_gap505_1024_serial15999969.md
research_outputs/fixed_slab_gap505_1024_serial15999969_wide_bounds.md
research_outputs/fixed_slab_gap505_1024_left_half_serial15999969_wide_bounds.md
research_outputs/common_b7299_gap505_1024_depth12.md
research_outputs/common_mid_gap505_1024_depth12.md
```

The dyadic grid scan with the existing selector atlas plus two local probes
found the following pattern on the first `8` middle-window rows:

```text
d16: 15/16 frequency segments have a common b_7299 certificate at max_depth=0.
d32: 31/32 frequency segments have a common b_7299 certificate at max_depth=0.
d64: 63/64 frequency segments have a common b_7299 certificate at max_depth=0.
```

The only `d64` max-depth-zero gap is:

```text
[31/64,1/2].
```

Focused subdivision of that gap showed:

```text
[31/64,125/256]       common b_7299 at max_depth=0
[125/256,63/128]      common local_mid_p4_17808 at max_depth=0
[63/128,127/256]      residual for the current atlas
[127/256,1/2]         common b_7299 at max_depth=0
```

Further focused subdivision showed that `local_mid_p4_17808` covers the first
two eighths of `[63/128,127/256]`, leaving a persistent core band:

```text
[505/1024,127/256].
```

This localization is useful, but it is not a closure certificate.  A frequency
segment-by-segment selector atlas is only a diagnostic unless a proof-level
bridge allows such a frequency-local certificate to be assembled into an
allowed row certificate.

The core band resisted the current fixed-selector LP approach:

```text
[31/64,1/2]                         no LP vertex after 7 cuts
[505/1024,1011/2048]                repeated-cut stop after 10 cuts
[505/1024,1011/2048] with wider bounds
                                      repeated-cut stop after 8 cuts
[505/1024,2021/4096] with wider bounds
                                      repeated-cut stop after 7 cuts
```

The existing `b_7299` and `local_mid_p4_17808` selectors also remain residual
on `[505/1024,1011/2048]` even with recursive frequency depth `12`.

Thus the current evidence says:

```text
not a broad frequency failure;
not worth launching a server-scale blind subdivision;
not fixed by simply widening the coefficient box in the current LP;
core obstruction sits near u in [505/1024,127/256];
active failures cycle among k1/k2/k3 faces in the core band.
```

The next useful computation should target the core band directly.  A good next
diagnostic is an exact active-face feasibility/obstruction packet for
`[505/1024,127/256]`, recording the small set of recurring active faces and
deciding whether a fixed selector is infeasible for that core band or whether
the LP search is missing a different selector parameterization.

## 2026-06-15 Core-Band Active-Face Follow-Up

The core-band follow-up added two more local diagnostics:

```text
research_outputs/run_alpha_sd14_core_band_farkas_probe.py
research_outputs/run_alpha_sd14_core_band_unit_slice_map.py
```

The Farkas-style probe searches for a small exact positive linear-combination
certificate of contradiction from active cuts and coefficient bounds.  On the
`limit=8`, two-piece band `[505/1024,127/256]`, it collected `34` terminal
active cuts and tried `300000` six-inequality combinations:

```text
research_outputs/core_band_farkas_probe_l8_p2.md
status: no_certificate_found
float_candidates: 0
```

This is not a feasibility proof and not an infeasibility proof.  It only says
that the configured small Farkas search did not immediately explain the
two-piece fixed-selector failure.

The more useful outcome came from frequency localization with the same exact
max-depth-zero fixed-selector LP, run one slab at a time.  The right half
closes:

```text
research_outputs/core_band_unified_selector_lp_l8_right_half_p1.md
[1013/2048,127/256]
selector_positive_rows: 8
frequency_residual_rows: 0
```

The left half remains residual, so the obstruction is not on the right half of
the old core band:

```text
research_outputs/core_band_unified_selector_lp_l8_left_half_p1.md
[505/1024,1013/2048]
selector_positive_rows: 0
frequency_residual_rows: 8
```

A unit-slice map then localized the current fixed-selector obstruction:

```text
research_outputs/core_band_unit_slice_map_l8_2020_2026.md
```

At denominator `4096`, only the first two unit slices remain residual:

```text
[505/1024,2021/4096]       residual, replay face k2(1,1,1,1,1,1,4)
[2021/4096,1011/2048]      residual, replay face k1(1,1,0,1,1,0,0)
[1011/2048,1013/2048]      locally closes in four unit slices
```

Refining just the two residual unit slices to denominator `8192` gives:

```text
research_outputs/core_band_unit_slice_map_l8_4040_4044_d8192.md

[505/1024,4041/8192]       locally closes
[4041/8192,2021/4096]      residual, replay face k1(0,0,0,0,0,0,0)
[2021/4096,4043/8192]      residual, replay face k1(1,1,0,1,1,0,0)
[4043/8192,1011/2048]      locally closes
```

Refining the remaining center band to denominator `16384` does not shrink it
away:

```text
research_outputs/core_band_unit_slice_map_l8_8082_8086_d16384.md

[4041/8192,4043/8192] split into four 1/16384 slices:
all four remain residual for the configured fixed-selector LP/replay.
```

The current strategy conclusion is therefore sharper than before:

```text
not a broad frequency failure;
right half [1013/2048,127/256] locally closes;
most of [505/1024,1013/2048] locally closes after slicing;
the stubborn band is [4041/8192,4043/8192];
the two sides of this band show different k1/k2 active-face behavior;
continued blind frequency or SD15 subdivision is unlikely to be the right next move.
```

The next useful route should be a new certificate-format diagnostic on the
finite transition band `[4041/8192,4043/8192]`: either a proof-level bridge for
frequency-local selector charts, a coordinate/frequency-dependent selector
ansatz, or an exact obstruction certificate for the fixed-selector format.  It
should not be a server-scale enumeration of more SD15 children.

## Recommended Next Step

Prepare a small local diagnostic, not a server-scale run, that:

1. freezes the persistent `k1` active face above;
2. derives its exact affine coefficient in `p=(1,p1,p2,p3,p4,p5)` on the
   relevant frequency subslabs;
3. compares it against the `k2` cuts to identify the parameter tradeoff
   forcing the moving negative subslab;
4. tests a two-chart or coordinate-dependent selector rule only on the `8`
   representative rows before considering the full `128` residual samples.
5. for the newly isolated core band `[505/1024,127/256]`, audit the exact
   feasibility of a fixed selector or explicitly hand off to a different
   certificate type.

If this becomes load-bearing evidence, it must later be sent through a fresh
Computation Auditor packet.

## Core-Band Unified Selector LP Update

A follow-up diagnostic script was added:

```text
research_outputs/run_alpha_sd14_core_band_unified_selector_lp.py
```

Unlike the frequency-atlas scan, this script does not allow a different
selector on different frequency pieces.  It collects the exact max-depth-zero
Bernstein coefficient inequalities on a chosen dyadic partition of the core
band and searches, by a small exact cutting-plane LP, for one fixed selector

```text
p = (1,p1,p2,p3,p4,p5)
```

valid on all chosen pieces.

The smoke run

```text
research_outputs/core_band_unified_selector_lp_smoke_l2_p2.md
```

processed `2` representative rows and `2` frequency pieces.  It did not close;
the exact replay of the last selector remained residual on
`k1 (0,0,1,0,0,1,5)`.

The more representative local run

```text
research_outputs/core_band_unified_selector_lp_l8_p2.md
```

processed the first `8` middle-window rows and split the core band into:

```text
[505/1024,1013/2048]
[1013/2048,127/256]
```

It collected `24576` coefficient cuts.  The configured exact LP search did not
find a closing selector; the last replayed selector left all `8` rows residual,
all on the right half `[1013/2048,127/256]` and all at:

```text
vertex = k1
index  = (0,0,1,0,0,1,5)
```

This is still not an infeasibility proof: the local LP search used a bounded
active-cut queue and a configured vertex-enumeration cap.  But it strengthens
the route-strategy conclusion.  The blocker is not merely that different
frequency pieces were allowed to use different selectors; even a unified
selector attempt on the two-piece core band is pulled back to the same
persistent `k1` right-half face.

The next useful move is therefore not a larger blind subdivision.  The next
diagnostic should either produce an exact conflict certificate for the fixed
selector LP on the two-piece core band, or change certificate type in a way that
comes with a proof-level bridge, for example a rigorously justified two-chart
or coordinate-dependent certificate.

## 2026-06-15 Affine Selector Probe

The next certificate-format test allowed the selector coefficients to vary
affinely with frequency on the finite transition band.  Two scripts were added:

```text
research_outputs/run_alpha_sd14_transition_affine_selector_probe.py
research_outputs/run_alpha_sd14_transition_affine_active_lp.py
```

The first script recovered fixed selectors on the two adjacent closed slices,

```text
[505/1024,4041/8192]
[4043/8192,1011/2048],
```

then tested constant and affine interpolations across
`[4041/8192,4043/8192]` using exact Bernstein coefficients of degree
`(1,1,1,1,1,1,6)`.  Output:

```text
research_outputs/core_band_transition_affine_selector_probe_l8_d8.md
```

Result: no tested interpolation closed any of the `8` representative rows.
The failures stayed systematic, mostly on `k2` endpoint faces, with some seed
selectors failing on `k1`.

The second script tried an active LP in the affine-selector variables
`p1L..p5L,p1R..p5R,t`, then checked each candidate against all `14336` exact
affine Bernstein cuts for the loaded rows.  Outputs:

```text
research_outputs/core_band_transition_affine_active_lp_l8_c6_200k.md
research_outputs/core_band_transition_affine_active_lp_l8_left_half_c4_100k.md
research_outputs/core_band_transition_affine_active_lp_l8_right_half_c4_100k.md
```

The whole transition-band run reached two residual cutting-plane cycles and
then the active LP search failed under the `200000`-combination budget; it did
not produce a positive affine certificate.  The full-band residual moved to
`k4` faces, especially indices with frequency Bernstein coordinates `1` and
`4`.  Splitting the transition band into the two halves

```text
[4041/8192,2021/4096]
[2021/4096,4043/8192]
```

also did not produce a certificate under the tested `100000`-combination
budgets.  The left half cycles through `k1` and `k2` active faces before LP
failure; the right half is again dominated by `k4`.

Current interpretation:

```text
fixed selector on unit slices: insufficient inside [4041/8192,4043/8192];
direct affine interpolation between neighboring selectors: insufficient;
active affine selector LP: no certificate under tested budgets;
newly exposed conflict includes k4, not only the earlier k1/k2 tradeoff.
```

The next useful move is no longer another affine-selector replay.  It should be
an exact active-face conflict/obstruction diagnostic for the small set of
recurring `k1/k2/k4` affine cuts, or a proof-level certificate bridge that
permits a genuinely piecewise/frequency-local chart rather than forcing one
selector formula across the transition band.

## 2026-06-15 Affine Active-Face Conflict And Replay Follow-Up

Two follow-up scripts were added:

```text
research_outputs/run_alpha_sd14_transition_affine_conflict_probe.py
research_outputs/run_alpha_sd14_transition_affine_active_replay.py
```

The conflict probe reproduced the whole-band affine active-LP terminal active
set and searched for a small exact Farkas-style contradiction in the affine
endpoint variables:

```text
research_outputs/core_band_transition_affine_conflict_probe_l8.md
rows_loaded: 8
full_affine_cuts: 14336
terminal_active_cuts: 28
attempted_combos: 229167
float_candidates: 0
status: no_certificate_found
```

The active set is dominated by `k4`:

```text
bound inequalities: 20
k4 active cuts:     18
k2 active cuts:      6
k3 active cuts:      2
k1 active cuts:      2
```

The same diagnostic restricted to the dominant row `serial15999976` still did
not close:

```text
research_outputs/core_band_transition_affine_conflict_probe_serial15999976.md
rows_loaded: 1
terminal_active_cuts: 20
k4 active cuts: 10
attempted_combos: 110000
float_candidates: 0
status: no_certificate_found
```

Thus the current obstruction is not just an artifact of forcing one affine
selector across the first `8` representative rows.  The difficult pattern is
already visible on a single representative row.

The active-replay probe tested whether the affine active-LP cycle candidates,
although rejected at max-depth-zero on the whole transition slab, might still
certify positivity after recursive frequency subdivision:

```text
research_outputs/core_band_transition_affine_active_replay_l8_d10.md
cycle 1 replay: 0/8 positive, 8/8 residual
cycle 2 replay: 0/8 positive, 8/8 residual
common replay failure face: k1 (1,1,0,1,1,0,6)
failure location: near the left edge of [4041/8192,4043/8192]
```

This is not an infeasibility theorem and not audited computation evidence.
However, it changes the strategy reading.  The transition-band failure is not
explained by a small discovered Farkas contradiction, but the tested affine
active-LP candidates also do not become valid after frequency subdivision.
The obstruction keeps moving among `k4` active cuts in the max-depth-zero LP
and a left-edge `k1` face under recursive replay.

Practical next direction:

```text
stop increasing SD15/SD16 depth in this lane;
stop rerunning single fixed/affine selector searches as the default;
either build a proof-level bridge for frequency-local/piecewise charts, or
switch to a genuinely different certificate family for this transition band.
```

## 2026-06-15 Active-Face Barrier Sidecar

The next branch changed the data format again, following the specialist
recommendation to preserve the exact active-face matrix before trying another
selector search.  New script and outputs:

```text
research_outputs/run_alpha_sd14_transition_active_face_barrier_diagnostic.py
research_outputs/core_band_transition_active_face_barrier_l8.md
research_outputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl
```

The sidecar exports exact rational coefficient vectors for:

```text
28 terminal active cuts from the affine active-LP cycles
8 left-edge replay cuts on k1 (1,1,0,1,1,0,6)
36 total frozen face records
```

Each face record stores both coordinate systems:

```text
affine endpoint variables:
  c0,p1L,p2L,p3L,p4L,p5L,p1R,p2R,p3R,p4R,p5R

fixed-spine projection:
  d0,p1,p2,p3,p4,p5
```

The representative `limit=8` frozen minimax run did not find an exact feasible
vertex under the configured finite searches:

```text
fixed_projection_status: no_feasible_vertex_found
fixed_projection_attempted: 299988
fixed_projection_feasible_float: 7635
fixed_projection_checked_exact: 30

affine_endpoint_status: no_feasible_vertex_found
affine_endpoint_attempted: 200000
affine_endpoint_feasible_float: 54
affine_endpoint_checked_exact: 30
```

This is not proof of infeasibility.  The main progress is that the transition
band now has a compact exact matrix sidecar suitable for the next certificate
format: a stronger exact dual/projection obstruction test, or a local
fixed-spine candidate that can later be sent to Markov-Lukacs/Sturm
certification.  Continuing blind SD15 subdivision, fixed-selector endpoint-cut
chasing, or another single affine-selector LP is lower value.

## 2026-06-15 Face-Matrix Dual Probe

The exact sidecar was then used directly, without recomputing Bernstein cuts,
by:

```text
research_outputs/run_alpha_sd14_transition_face_matrix_dual_probe.py
```

The script formulates the frozen face matrix as inequalities
`a*x+b >= 0` with `t >= 0` and searches for an exact finite-support Farkas dual
that cancels the declared variables and leaves a negative constant.

Fixed-spine targeted run:

```text
research_outputs/core_band_transition_face_matrix_dual_probe_fixed_l8.md
template: fixed
require_t_lower: True
require_replay: True
require_terminal: True
attempted_combos: 195983
float_candidates: 62
exact_rejections: 62
status: no_certificate_found
```

Fixed-spine broader run:

```text
research_outputs/core_band_transition_face_matrix_dual_probe_fixed_broad_l8.md
template: fixed
require_t_lower: True
require_replay: False
require_terminal: True
attempted_combos: 297422
float_candidates: 134
exact_rejections: 134
status: no_certificate_found
```

Affine endpoint smoke:

```text
research_outputs/core_band_transition_face_matrix_dual_probe_affine_smoke_l8.md
template: affine
attempted_combos: 3524
float_candidates: 0
status: no_certificate_found
```

This is still not a feasibility theorem.  It says that the current compact
sidecar did not immediately yield either a fixed-spine positive candidate or a
small exact dual obstruction under the tested pure-Python searches.  The best
next step is therefore not more subdivision and not another selector LP, but
either:

```text
1. use a stronger exact LP/projection backend on this same sidecar matrix; or
2. move to the synthesis rank-2 piecewise-chart bridge, where the certificate
   format allows multiple local positivity charts while preserving one fixed
   numerator spine.
```
