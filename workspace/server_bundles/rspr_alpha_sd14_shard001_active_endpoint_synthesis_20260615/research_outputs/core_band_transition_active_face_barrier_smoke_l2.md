# Alpha SD14 Transition Active-Face Barrier Diagnostic

classification: exploratory-diagnostic-not-proof-evidence

This diagnostic exports exact affine active-face coefficient vectors for the isolated transition band and runs a finite frozen-face minimax check. It is a local strategy artifact only: a positive point is just a candidate `p_*` for later Markov-Lukacs/Sturm certification, and a failed or nonpositive result is only a local barrier for the declared frozen matrix.

## Parameters

```text
rows: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614/research_outputs/selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl
limit: 2
serial_filter: []
transition_slab: [4041/8192,4043/8192]
replay_slab: [4041/8192,2068993/4194304]
replay_vertex: k1
replay_index: (1, 1, 0, 1, 1, 0, 6)
degree: (1, 1, 1, 1, 1, 1, 6)
sidecar: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_smoke_l2.sidecar.jsonl
```

## Reproduced Active Set

```text
rows_loaded: 2
terminal_active_cuts: 6
replay_left_edge_cuts: 2
total_frozen_face_records: 8
left_edge_selector: -
right_edge_selector: -
cycle=1 status=active_lp_failed active_cuts=6 t=- global_min=- attempted=1000 feasible_float=0 added=0
```

## Face Counts

```text
terminal_active_shapes:
  k2 (1, 1, 1, 1, 1, 1, 0): 1
  k2 (0, 1, 1, 1, 1, 1, 0): 1
  k2 (1, 1, 1, 1, 1, 1, 6): 1
  k2 (0, 1, 1, 1, 1, 1, 6): 1
  k1 (1, 1, 1, 1, 1, 1, 6): 1
  k1 (0, 1, 1, 1, 1, 1, 6): 1
replay_shapes:
  k1 (1, 1, 0, 1, 1, 0, 6): 2
serial_counts:
  serial 15999969: 1
  serial 15999970: 7
```

## Frozen Minimax Results

Fixed projection imposes `p_iL=p_iR=p_i` on the exported affine cuts.

```text
fixed_projection_status: no_feasible_vertex_found
fixed_projection_margin_t: -
fixed_projection_attempted: 2000
fixed_projection_feasible_float: 0
fixed_projection_checked_exact: 0
affine_endpoint_status: no_feasible_vertex_found
affine_endpoint_margin_t: -
affine_endpoint_attempted: 1000
affine_endpoint_feasible_float: 0
affine_endpoint_checked_exact: 0
```

## Interpretation

No feasible exact fixed-projection vertex was found under the configured finite vertex-sampling budget. This is not an infeasibility certificate. The sidecar preserves the exact matrix needed for a stronger solver or exact dual attempt.

## Active Face Ledger

```text
1: source=affine_active_lp_terminal cycle_added=0 serial=15999970 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 0) fixed_signs=+--++-
2: source=affine_active_lp_terminal cycle_added=0 serial=15999970 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 0) fixed_signs=+--++-
3: source=affine_active_lp_terminal cycle_added=0 serial=15999970 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+
4: source=affine_active_lp_terminal cycle_added=0 serial=15999970 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+
5: source=affine_active_lp_terminal cycle_added=0 serial=15999970 slab=[4041/8192,4043/8192] vertex=k1 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=--++--
6: source=affine_active_lp_terminal cycle_added=0 serial=15999970 slab=[4041/8192,4043/8192] vertex=k1 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=--++--
7: source=affine_active_replay_left_edge cycle_added=None serial=15999969 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
8: source=affine_active_replay_left_edge cycle_added=None serial=15999970 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
```
