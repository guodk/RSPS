# Alpha SD14 Shard001 Active-Endpoint Synthesis

This is a local exploratory packet, not proof evidence.

It reads the returned selector probe sidecar for `sd14_shard001` SD15 samples,
extracts the `frequency_residual` rows with active `k2/hatF` top-endpoint
failures, synthesizes rational selector candidates from the resulting linear
constraints, and replays the candidates with exact Bernstein frequency checks.

Default local run:

```bash
uv run python research_outputs/run_alpha_sd14_shard001_active_endpoint_synthesis.py
```

Faster smoke:

```bash
uv run python research_outputs/run_alpha_sd14_shard001_active_endpoint_synthesis.py \
  --limit 8 --top-candidates 8 --max-depth 14 \
  --output research_outputs/smoke_alpha_sd14_shard001_active_endpoint_synthesis.md
```

The packet intentionally avoids SD15/SD16 subdivision.  It tests whether the
structured residual endpoint can be handled by new selectors before any larger
server computation is launched.

LP endpoint-cut diagnostic:

```bash
uv run python research_outputs/run_alpha_sd14_endpoint_lp_diagnostic.py \
  --limit 8 \
  --extra-cut-rows research_outputs/smoke2_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl \
  --extra-cut-rows research_outputs/smoke3_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl \
  --extra-cut-rows research_outputs/smoke4_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl \
  --max-combos 1000000 \
  --output research_outputs/lp8_alpha_sd14_endpoint_cuts_from_smokes.md \
  --replay-output research_outputs/lp8_alpha_sd14_endpoint_selector_replay_depth20.md
```

Current local conclusion is summarized in:

```text
research_outputs/diagnostic_summary_20260615.md
research_outputs/k1_face_tradeoff_diagnostic_depth20.md
```

The short version: finite endpoint LP cuts can be made positive, but exact
replay keeps moving to a new `k1 (0,0,1,0,0,1,5)` frequency subslab.  The next
route should be a structural `k1` active-face diagnostic, not more blind
subdivision and not scaling this selector replay to the server.

Later same-day frequency localization scripts narrowed the representative
middle-window failure to a small frequency core band:

```text
research_outputs/run_alpha_sd14_frequency_grid_atlas_scan.py
research_outputs/frequency_grid_atlas_scan_d64.md
research_outputs/frequency_grid_atlas_gap31_64_parts8.md
research_outputs/frequency_grid_atlas_gap63_128_parts8.md
```

On the first `8` middle-window rows, `b_7299` has a common max-depth-zero
certificate on `63/64` dyadic frequency segments.  Focused scans localize the
remaining current-atlas gap to:

```text
[505/1024,127/256].
```

This is diagnostic only.  Segment-wise frequency selectors are not row closure
certificates without an additional bridge.  The core band should be attacked by
an exact active-face feasibility or new certificate diagnostic, not by launching
blind SD15/SD16 subdivision.

Core-band unified selector diagnostic:

```bash
uv run python research_outputs/run_alpha_sd14_core_band_unified_selector_lp.py \
  --limit 8 --parts 2 --max-cycles 8 \
  --seed-cuts-per-selector 2 --add-cuts-per-cycle 4 \
  --max-combos 200000 \
  --output research_outputs/core_band_unified_selector_lp_l8_p2.md
```

This script collects all max-depth-zero Bernstein coefficient inequalities on
the requested partition of `[505/1024,127/256]`, but it still searches for one
fixed selector `p=(1,p1,p2,p3,p4,p5)` across every segment.  The first local run
on the `8` representative middle-window rows and `2` core-band segments did not
close: exact replay of the last available selector left all `8` rows residual
on the right half `[1013/2048,127/256]`, again at
`k1 (0,0,1,0,0,1,5)`.  This remains exploratory and unaudited.

Core-band localization update:

```text
research_outputs/core_band_unified_selector_lp_l8_right_half_p1.md
research_outputs/core_band_unified_selector_lp_l8_left_half_p1.md
research_outputs/core_band_unit_slice_map_l8_2020_2026.md
research_outputs/core_band_unit_slice_map_l8_4040_4044_d8192.md
research_outputs/core_band_unit_slice_map_l8_8082_8086_d16384.md
```

The right half `[1013/2048,127/256]` closes for the `8` representative rows
with one fixed selector at max-depth zero.  The obstruction is concentrated to
the left of that.  Unit-slice sweeps show:

```text
[2022/4096,1013/2048]      locally closes in 1/4096 slices
[505/1024,2022/4096]       remains residual
[4040/8192,4041/8192]      locally closes
[4041/8192,4043/8192]      remains residual
[4043/8192,4044/8192]      locally closes
```

Splitting `[4041/8192,4043/8192]` into four `1/16384` slices did not make the
residual disappear.  This suggests a finite-width active-face transition band,
not a reason to continue blind SD15 subdivision.

Transition-band affine selector probes:

```text
research_outputs/run_alpha_sd14_transition_affine_selector_probe.py
research_outputs/run_alpha_sd14_transition_affine_active_lp.py
research_outputs/run_alpha_sd14_transition_affine_conflict_probe.py
research_outputs/run_alpha_sd14_transition_affine_active_replay.py
research_outputs/core_band_transition_affine_selector_probe_l8_d8.md
research_outputs/core_band_transition_affine_active_lp_l8_c6_200k.md
research_outputs/core_band_transition_affine_active_lp_l8_left_half_c4_100k.md
research_outputs/core_band_transition_affine_active_lp_l8_right_half_c4_100k.md
research_outputs/core_band_transition_affine_conflict_probe_l8.md
research_outputs/core_band_transition_affine_conflict_probe_serial15999976.md
research_outputs/core_band_transition_affine_active_replay_l8_d10.md
```

These tests allow the selector coefficients to vary affinely with frequency on
the isolated transition band.  Direct interpolation between the adjacent
closed-slice selectors did not close any of the `8` representative rows.  The
active affine LP also did not find a positive certificate for the whole band or
for either half under the tested budgets.  Its failures move to `k4` as well as
`k1/k2`, so the next route should be an obstruction/face-conflict diagnostic or
a more substantial certificate bridge, not another single affine selector pass.

The active-face conflict follow-up reproduced the whole-band affine active-LP
terminal set (`14336` affine cuts, `28` terminal active cuts) and searched for
an exact eleven-inequality Farkas-style contradiction among those cuts plus the
ten affine endpoint-variable bounds.  No certificate was found in the configured
search (`229167` attempted combinations, `0` float candidates).  The terminal
active set is dominated by `k4` cuts (`18` of `28`), with smaller `k2/k3/k1`
contributions.  Running the same probe only on the dominant row
`serial15999976` still failed locally (`20` terminal active cuts, `10` `k4`
cuts, no Farkas certificate in `110000` attempted combinations), so the
blocker is not merely caused by sharing one affine selector across the `8`
rows.

The affine active-replay follow-up then replayed the active-LP cycle candidates
with recursive exact Bernstein frequency subdivision to check whether a
max-depth-zero residual was only a coarse Bernstein artifact.  Both cycle
candidates remained `0/8` at depth `10`; every row failed at

```text
k1 (1,1,0,1,1,0,6)
```

near the left edge of the transition band.  This is still exploratory and not
an impossibility theorem, but it strongly suggests that the current fixed or
affine selector family is not the right certificate format for this transition
band.

Active-face barrier sidecar:

```text
research_outputs/run_alpha_sd14_transition_active_face_barrier_diagnostic.py
research_outputs/core_band_transition_active_face_barrier_l8.md
research_outputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl
```

This diagnostic changes the certificate-search data format.  Instead of
returning only the failed selector candidate, it exports exact affine
coefficient vectors for the `28` terminal affine active-LP cuts and the `8`
left-edge replay `k1 (1,1,0,1,1,0,6)` cuts.  The sidecar records both the full
affine endpoint variables

```text
c0,p1L,p2L,p3L,p4L,p5L,p1R,p2R,p3R,p4R,p5R
```

and the fixed-spine projection

```text
d0,p1,p2,p3,p4,p5.
```

The representative `limit=8` run found no exact feasible vertex in the finite
frozen minimax searches:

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

This is not an infeasibility certificate.  Its value is that the exact face
matrix is now preserved for a stronger exact dual/projection obstruction test
or for constructing a local fixed-spine candidate before Markov-Lukacs/Sturm
certification.

Face-matrix dual probe:

```text
research_outputs/run_alpha_sd14_transition_face_matrix_dual_probe.py
research_outputs/core_band_transition_face_matrix_dual_probe_fixed_l8.md
research_outputs/core_band_transition_face_matrix_dual_probe_fixed_broad_l8.md
research_outputs/core_band_transition_face_matrix_dual_probe_affine_smoke_l8.md
```

This script reads only the active-face sidecar.  It searches for an exact
finite-support Farkas dual for the frozen matrix in either the fixed-spine
projection or the affine endpoint variables.  The representative fixed-spine
targeted run required `t >= 0`, at least one replay `k1` row, and at least one
terminal active row; it found no exact dual in `195983` tested combinations.
The broader fixed-spine run removed the replay requirement and also found no
dual in `297422` tested combinations.  The affine endpoint smoke confirmed
that the high-dimensional sidecar path runs, but did not find a dual in its
small budget.

This leaves the transition band in a precise non-terminal state: we have an
auditable exact face matrix, but no fixed-spine candidate and no small exact
dual obstruction from the current pure-Python searches.
