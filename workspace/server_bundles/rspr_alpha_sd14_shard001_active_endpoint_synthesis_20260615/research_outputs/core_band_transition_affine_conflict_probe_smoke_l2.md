# Alpha SD14 Transition-Band Affine Conflict Probe

classification: exploratory-diagnostic-not-proof-evidence

This local diagnostic reproduces the affine active-LP terminal active set on the transition band and then searches for an exact Farkas-style contradiction among those active cuts and the affine endpoint-variable bounds.  A found certificate only concerns the tested active set; failure to find one is not a feasibility theorem.

## Parameters

```text
rows: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614/research_outputs/selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl
limit: 2
serial_filter: []
transition_slab: [4041/8192,4043/8192]
vertices: k1,k2,k3,k4
max_cycles: 1
active_lp_max_combos: 1000
farkas_max_combos: 1000
deterministic_combos: 300
min_cut_vertices: 1
```

## Reproduced Active Set

```text
rows_loaded: 2
full_affine_cuts: 3584
terminal_active_cuts: 6
left_edge_selector: -
right_edge_selector: -
cycle=1 status=active_lp_failed active_cuts=6 t=- global_min=- attempted=1000 feasible_float=0 added=0
```

## Active Cut Shapes

```text
k2 (1, 1, 1, 1, 1, 1, 0): 1
k2 (0, 1, 1, 1, 1, 1, 0): 1
k2 (1, 1, 1, 1, 1, 1, 6): 1
k2 (0, 1, 1, 1, 1, 1, 6): 1
k1 (1, 1, 1, 1, 1, 1, 6): 1
k1 (0, 1, 1, 1, 1, 1, 6): 1
serial_counts:
  serial 15999970: 6
inequality_categories:
  bound: 20
  k2: 4
  k1: 2
```

## Farkas Probe Result

No exact eleven-inequality Farkas certificate was found under the configured search.

```text
farkas_max_combos: 1000
attempted_combos: 858
float_candidates: 0
exact_rejections: 0
stopped_by_limit: False
status: no_certificate_found
```

## Active Cut Ledger

```text
1: serial=15999970 window=w2 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 0) signs=+--++-00000
2: serial=15999970 window=w2 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 0) signs=+--++-00000
3: serial=15999970 window=w2 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 6) signs=-00000++--+
4: serial=15999970 window=w2 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 6) signs=-00000++--+
5: serial=15999970 window=w2 slab=[4041/8192,4043/8192] vertex=k1 index=(1, 1, 1, 1, 1, 1, 6) signs=-00000-++--
6: serial=15999970 window=w2 slab=[4041/8192,4043/8192] vertex=k1 index=(0, 1, 1, 1, 1, 1, 6) signs=-00000-++--
```
