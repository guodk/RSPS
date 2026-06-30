# Alpha SD14 Transition Face-Matrix Dual Probe

classification: exploratory-diagnostic-not-proof-evidence

This diagnostic reads the active-face barrier sidecar and searches for an exact finite-support Farkas dual for the frozen face matrix. It does not recompute Bernstein cuts and does not prove the original RSPR statement. A found certificate only concerns the declared frozen matrix, template, and coefficient bounds; failure to find one is not a feasibility theorem.

## Parameters

```text
sidecar: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl
template: affine
variables: p1L,p2L,p3L,p4L,p5L,p1R,p2R,p3R,p4R,p5R,t
lower: 1/1000000
max_main_coeff: 20000
max_p5: 10
max_t: 1000
include_t_upper: False
require_t_lower: True
require_replay: True
require_terminal: True
dual_max_combos: 5000
deterministic_limit: 1000
```

## Sidecar Summary

```text
transition_slab: ['4041/8192', '4043/8192']
replay_slab: ['4041/8192', '2068993/4194304']
face_cuts: 36
lp_rows_with_bounds: 57
row_categories:
  bound: 20
  k4: 18
  replay_k1: 8
  k2: 6
  k3: 2
  k1: 2
  t_lower: 1
serial_counts:
  serial 15999969: 1
  serial 15999970: 1
  serial 15999971: 1
  serial 15999972: 3
  serial 15999973: 1
  serial 15999974: 1
  serial 15999975: 5
  serial 15999976: 23
face_counts:
  affine_active_replay_left_edge k1 (1, 1, 0, 1, 1, 0, 6): 8
  affine_active_lp_terminal k4 (1, 1, 1, 1, 1, 1, 1): 3
  affine_active_lp_terminal k4 (1, 1, 1, 1, 1, 1, 4): 3
  affine_active_lp_terminal k4 (0, 1, 1, 1, 1, 1, 1): 2
  affine_active_lp_terminal k4 (0, 1, 1, 1, 1, 1, 4): 2
  affine_active_lp_terminal k2 (1, 1, 1, 1, 1, 1, 3): 1
  affine_active_lp_terminal k2 (0, 1, 1, 1, 1, 1, 3): 1
  affine_active_lp_terminal k4 (1, 1, 1, 1, 1, 1, 0): 1
  affine_active_lp_terminal k4 (0, 1, 1, 1, 1, 1, 0): 1
  affine_active_lp_terminal k3 (1, 1, 1, 1, 1, 1, 6): 1
  affine_active_lp_terminal k3 (0, 1, 1, 1, 1, 1, 6): 1
  affine_active_lp_terminal k2 (1, 1, 1, 1, 1, 1, 0): 1
  affine_active_lp_terminal k2 (0, 1, 1, 1, 1, 1, 0): 1
  affine_active_lp_terminal k2 (1, 1, 1, 1, 1, 1, 6): 1
  affine_active_lp_terminal k2 (0, 1, 1, 1, 1, 1, 6): 1
  affine_active_lp_terminal k1 (1, 1, 1, 1, 1, 1, 6): 1
  affine_active_lp_terminal k1 (0, 1, 1, 1, 1, 1, 6): 1
  affine_active_lp_terminal k4 (1, 1, 1, 1, 1, 0, 1): 1
  affine_active_lp_terminal k4 (0, 1, 1, 1, 1, 0, 1): 1
  affine_active_lp_terminal k4 (1, 1, 0, 1, 1, 1, 1): 1
  affine_active_lp_terminal k4 (1, 1, 1, 1, 1, 0, 4): 1
  affine_active_lp_terminal k4 (0, 1, 1, 1, 1, 0, 4): 1
  affine_active_lp_terminal k4 (1, 1, 0, 1, 1, 1, 4): 1
prior_minimax_rows:
  template=fixed_projection status=no_feasible_vertex_found attempted=299988 feasible_float=7635 checked_exact=30
  template=affine_endpoint status=no_feasible_vertex_found attempted=200000 feasible_float=54 checked_exact=30
```

## Dual Search Result

No exact finite-support Farkas dual was found under the configured search.

```text
attempted_combos: 3524
float_candidates: 0
exact_rejections: 0
deterministic_done: 1000
random_done: 5000
stopped_by_limit: False
status: no_certificate_found
```

## Face Ledger

```text
1: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 3) fixed_signs=++--++ affine_signs=++--+++--++
2: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 3) fixed_signs=++--++ affine_signs=++--+++--++
3: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 0) fixed_signs=+--++- affine_signs=+--++-00000
4: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 0) fixed_signs=+--++- affine_signs=+--++-00000
5: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k3 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+ affine_signs=-00000++--+
6: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k3 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+ affine_signs=-00000++--+
7: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 0) fixed_signs=+--++- affine_signs=+--++-00000
8: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 0) fixed_signs=+--++- affine_signs=+--++-00000
9: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+ affine_signs=-00000++--+
10: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+ affine_signs=-00000++--+
11: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k1 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=--++-- affine_signs=-00000-++--
12: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k1 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=--++-- affine_signs=-00000-++--
13: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 1) fixed_signs=+--++- affine_signs=+--++---++-
14: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 1) fixed_signs=+--++- affine_signs=+--++---++-
15: source=affine_active_lp_terminal cycle_added=1 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 1) fixed_signs=+--++- affine_signs=+--++---++-
16: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 0, 1) fixed_signs=+--++- affine_signs=+--++---++-
17: source=affine_active_lp_terminal cycle_added=1 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 1) fixed_signs=+--++- affine_signs=+--++---++-
18: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 0, 1) fixed_signs=+--++- affine_signs=+--++---++-
19: source=affine_active_lp_terminal cycle_added=1 serial=15999972 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 1) fixed_signs=+--++- affine_signs=+--++---++-
20: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 0, 1, 1, 1, 1) fixed_signs=+--++- affine_signs=+--++---++-
21: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 4) fixed_signs=+--++- affine_signs=+--++---++-
22: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 4) fixed_signs=+--++- affine_signs=+--++---++-
23: source=affine_active_lp_terminal cycle_added=2 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 4) fixed_signs=+--++- affine_signs=+--++---++-
24: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 0, 4) fixed_signs=+--++- affine_signs=+--++---++-
25: source=affine_active_lp_terminal cycle_added=2 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 4) fixed_signs=+--++- affine_signs=+--++---++-
26: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 0, 4) fixed_signs=+--++- affine_signs=+--++---++-
27: source=affine_active_lp_terminal cycle_added=2 serial=15999972 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 4) fixed_signs=+--++- affine_signs=+--++---++-
28: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 0, 1, 1, 1, 4) fixed_signs=+--++- affine_signs=+--++---++-
29: source=affine_active_replay_left_edge cycle_added=None serial=15999969 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
30: source=affine_active_replay_left_edge cycle_added=None serial=15999970 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
31: source=affine_active_replay_left_edge cycle_added=None serial=15999971 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
32: source=affine_active_replay_left_edge cycle_added=None serial=15999972 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
33: source=affine_active_replay_left_edge cycle_added=None serial=15999973 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
34: source=affine_active_replay_left_edge cycle_added=None serial=15999974 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
35: source=affine_active_replay_left_edge cycle_added=None serial=15999975 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
36: source=affine_active_replay_left_edge cycle_added=None serial=15999976 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++-- affine_signs=--++---++--
```
