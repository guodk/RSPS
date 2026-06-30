# Exact Matrix LP Fixed-Projection Run

classification: local-non-terminal-exact-matrix-lp

This run reads the compact active-face sidecar and solves the fixed-projection matrix LP by vertex enumeration. It is local to the declared `limit=8` transition-band face matrix. A positive candidate is only a candidate for later full positivity certification; a negative or undecided run is not a theorem about the original interval-family problem.

## Parameters

```text
status: undecided_no_candidate_found
sidecar_path: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_transition_exact_matrix_lp_bundle_20260615/inputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl
sidecar_sha256: 07578a015afb06eb6d4607347e102612d44467ea0bbed0c05fe21505dec5cbb8
template: fixed_projection
variables: ['p1', 'p2', 'p3', 'p4', 'p5', 't']
prefilter: float
max_combos: 200000
workers: 8
chunk_size: 1000
stop_on_positive: True
stopped_on_positive: False
exhaustive_all_combinations: False
elapsed_seconds: 6.315100431442261
```

## Matrix

```text
face_cuts: 36
rows_with_bounds: 47
dimension: 6
total_vertex_combinations: 10737573
prior_minimax template=fixed_projection status=no_feasible_vertex_found attempted=299988 checked_exact=30
prior_minimax template=affine_endpoint status=no_feasible_vertex_found attempted=200000 checked_exact=30
```

## Search Counts

```text
attempted: 200000
float_singular: 161936
float_rejected: 34842
float_survivors: 3222
exact_checked: 3222
exact_singular: 0
exact_rejected: 3222
exact_feasible: 0
```

## Result

No exact feasible vertex candidate was recorded in this run.

If `exhaustive_all_combinations` is false, this is only an undecided bounded run. If it is true with `prefilter=none`, it is an exhaustive result for this frozen finite matrix, still local and non-terminal.
