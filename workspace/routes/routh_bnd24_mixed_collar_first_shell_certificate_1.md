# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_transition_collar_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_leaf_certification_batch_2.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_residual_outside_height_window_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_bnd24_algebraic_residual_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_M12_3_80_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- Computation artifacts: exact `SPR5` encoding, fixed-`b` Kharitonov bridge, local lower-window/all-large `BND_(2,4)` packets, rank-116 residual atlas plan, and rank-117 `M12_first_shell` packet
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_first_shell_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, orchestration log,
problem file, sketch file, verifier artifact, or unrelated route artifact was
edited. This artifact is staged at
`/tmp/routh_bnd24_mixed_collar_first_shell_certificate_1.md` because the active
sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace`.

## Finite Universe
- Parameters:
  - Local mixed shell id: `first_shell_after_M12`.
  - Top-level leaf under test: `BND_(2,4)`.
  - `r=1/4`, `H=23/1000`, `G=3/80`.
  - Ambient first shell:
    ```text
    0 <= h_j <= G,  j=1,...,5,
    at least one h_j >= H and at least one h_j <= H,
    with raw ownership h_j > H and h_k < H.
    ```
- Deterministic first-high/first-low cells:
  ```text
  M_pq:
    h_i <= H      for i<p,
    H <= h_p <= G,
    h_i >= H      for i<q,
    0 <= h_q <= H,
    0 <= h_i <= G for all i.
  ```
  Raw ownership is the open part `h_p>H`, `h_q<H`, with the displayed closed
  cells used only for exact certification and boundary overlap assignment.
- Processed cell list in this packet:
  ```text
  M13, M14, M15, M21, M31, M41, M51.
  ```
- Explicit exclusions:
  - `M12_first_shell` was certified by
    `routes/routh_bnd24_mixed_collar_M12_3_80_certificate_1.md`.
  - `M11` is only the face `h1=H`.
  - Every `M_pq` with `p>1` and `q>1` forces `h1=H`; these are overlap faces
    assigned to prior lower-window/all-large packets.
  - In the seven processed closed cells, faces where a selected high or low
    coordinate equals `H` are assigned by the same prior-overlap rule and are
    not counted as new owned interiors.
- Cell boxes:
  ```text
  M13: h1,h2 in [H,G], h3 in [0,H], h4,h5 in [0,G]
  M14: h1,h2,h3 in [H,G], h4 in [0,H], h5 in [0,G]
  M15: h1,h2,h3,h4 in [H,G], h5 in [0,H]
  M21: h1 in [0,H], h2 in [H,G], h3,h4,h5 in [0,G]
  M31: h1,h2 in [0,H], h3 in [H,G], h4,h5 in [0,G]
  M41: h1,h2,h3 in [0,H], h4 in [H,G], h5 in [0,G]
  M51: h1,h2,h3,h4 in [0,H], h5 in [H,G]
  ```
- Endpoint and vertex definitions:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),  k4=(l1,l2,u3,u4,l5).
  ```
- Selected `BND_(2,4)` constraints:
  ```text
  S_11,...,S_15,S_21,S_22,S_23 > 0,  S_24 <= 0,
  S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i),  Delta_0=1.
  ```
- Fixed exact `P^5` selector tested first and used throughout:
  ```text
  b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
  ```
- Boundary cases:
  - Endpoint ordering is strict on every processed cell:
    ```text
    u1-l1 >= 5/2,  u2-l2 >= 5,  u3-l3 >= 5,
    u4-l4 >= 5/2,  u5-l5 >= 1/2.
    ```
  - Frequency endpoints `t=0` and `t=infinity` are certified below.

## Exhaustiveness
- Argument:
  - For any raw first-shell point with some `h_j>H` and some `h_k<H`, let
    `p` be the least index with `h_p>H` and `q` the least index with
    `h_q<H`.
  - If `h1>H`, then `p=1` and `q in {2,3,4,5}`. These are `M12,M13,M14,M15`.
  - If `h1<H`, then `q=1` and `p in {2,3,4,5}`. These are `M21,M31,M41,M51`.
  - If `h1=H`, the point lies on an overlap face assigned to prior
    lower-window/all-large packets. Thus no new full-dimensional owned cell has
    both `p>1` and `q>1`, and `M11` is only an overlap face.
  - Rank 117 already certified `M12`. This packet processes the other seven
    full-dimensional deterministic first-high/first-low cells.
- Symmetry or quotient reductions:
  - Only the accepted even-frequency reduction `omega -> t=omega^2` and the
    compactification `u=t/(1+t)` are used.
  - No WSPR, lower-order numerator, sampled-frequency, floating solver,
    monic-only normalization, or no-common-selector argument is used.
- Missing cases:
  - NONE for the rational first mixed shell `0<=h_j<=3/80` after combining the
    prior `M12` packet with this packet and applying the stated overlap rule.
  - Remaining cases outside this shell are not covered: later mixed-below-alpha
    shells, alpha-exterior pieces, full top-level `BND_(2,4)` outside this
    local chart, residual `INF_(1,1)`, the other 44 top-level leaves, and final
    46-leaf atlas assembly.

## Evidence
- Scripts/tables:
  - Exact replay used the sparse polynomial and tensor-Bernstein machinery from
    `/tmp/rspr_m12_audit.py`, replacing the single `M12` bounds with the
    displayed `M_pq` cell-bounds function and looping over the seven processed
    cells.
  - Arithmetic is exact rational `Fraction` arithmetic. The replay implements
    the Hurwitz determinant formulas and `F_SPR5(t)` from
    `routes/computation_spr5_encoding_1.md`.
  - For all-frequency positivity, it uses
    ```text
    u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
    ```
    Exact tensor-Bernstein lower bounds are computed on each height cell times
    each frequency slab.
- Frequency slabs:
  ```text
  [0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
  [7/16,1/2], [1/2,3/4], [3/4,1].
  ```

### Selected-Leaf Ledger
In the table, `earlier_min` is the exact minimum of the Bernstein lower bounds
over `S_11,...,S_15,S_21,S_22,S_23` on the closed cell. Hence the earlier
selected-leaf inequalities hold strictly on the full closed ambient cell.
The displayed strict witness lies in the owned raw cell and has `S_24<0`, so
the selected `BND_(2,4)` intersection is nonempty.

| cell | `earlier_min` | `S_24` Bernstein range | strict selected witness `h` | witness `S_24` |
|---|---:|---:|---|---:|
| `M13` | `257/40` | `[-4668075223/160000000, 7491532333/400000000]` | `(3/80,3/80,0,0,3/80)` | `-162346281/20480000` |
| `M14` | `257/40` | `[-384047352119/12800000000, 4927208939/500000000]` | `(3/80,3/80,3/80,0,0)` | `-2976687/512000` |
| `M15` | `257/40` | `[-7272954939/256000000, 4746042627/2000000000]` | `(3/80,3/80,3/80,3/80,0)` | `-18679173/1024000` |
| `M21` | `3227/500` | `[-93712437781/3200000000, 1735871/64000]` | `(0,3/80,0,3/80,3/80)` | `-1248231/204800` |
| `M31` | `3227/500` | `[-492975089413/20000000000, 51404083/2000000]` | `(0,0,3/80,3/80,3/80)` | `-1104681/128000` |
| `M41` | `3227/500` | `[-304077935357/16000000000, 349051/12800]` | `(0,0,69/4000,3/80,3/80)` | `-483269343/640000000` |
| `M51` | `3227/500` | `[-570367536711/40000000000, 48639759/2000000]` | `(23/4000,23/2000,69/4000,69/4000,3/80)` | `-7521376509631/128000000000000` |

Consequences:
- No processed cell has empty selected `BND_(2,4)` intersection.
- No subdivision by the `S_24=0` boundary is needed, because the fixed selector
  is certified on each full closed ambient cell.

### Hurwitz Certificates
For each cell and vertex, the table gives a lower bound that is not larger than
any exact Bernstein lower bound for `Delta1,...,Delta5` on that closed cell.
Thus all five Hurwitz determinants are strictly positive for every accepted
vertex on every processed selected intersection.

| cell | `k1` | `k2` | `k3` | `k4` |
|---|---:|---:|---:|---:|
| `M13` | `297/80` | `6273/1000` | `6273/1000` | `297/80` |
| `M14` | `297/80` | `6273/1000` | `6273/1000` | `297/80` |
| `M15` | `297/80` | `6273/1000` | `6273/1000` | `297/80` |
| `M21` | `3727/1000` | `25/4` | `25/4` | `3727/1000` |
| `M31` | `3727/1000` | `25/4` | `25/4` | `3727/1000` |
| `M41` | `3727/1000` | `25/4` | `25/4` | `3727/1000` |
| `M51` | `3727/1000` | `25/4` | `25/4` | `3727/1000` |

### All-Frequency `SPR5` Positivity
For each cell and vertex, the table gives a lower bound that is not larger than
any exact compactified Bernstein lower bound for `hat F_i` over the seven
frequency slabs. Hence `F_i(t)>0` for all `t>=0`, all height points in the
closed ambient cell, and all four accepted vertices.

| cell | `k1` | `k2` | `k3` | `k4` | global lower bound |
|---|---:|---:|---:|---:|---:|
| `M13` | `30659/64000` | `843/160000` | `25933/160000` | `44519/160000` | `843/160000` |
| `M14` | `153179/320000` | `407/80000` | `6541/40000` | `2777/10000` | `407/80000` |
| `M15` | `3063/6400` | `343/64000` | `10669/64000` | `17767/64000` | `343/64000` |
| `M21` | `767/1600` | `1657/320000` | `51489/320000` | `89667/320000` | `1657/320000` |
| `M31` | `767/1600` | `4387/640000` | `103529/640000` | `180483/640000` | `4387/640000` |
| `M41` | `4801/10000` | `2817/320000` | `52243/320000` | `90517/320000` | `2817/320000` |
| `M51` | `19349/40000` | `1353/128000` | `106487/640000` | `181237/640000` | `1353/128000` |

Global lower bound over all processed cells, vertices, and slabs:

```text
843/160000 > 0.
```

Endpoint and infinity ledgers:

```text
t=0: F_i(0)=a_{i5} b5=a_{i5}; all displayed a5 ranges below are positive.
infinity: b0=1, so hat F_i(1)=1 for all four vertices.
```

| cell | `k1 a5` | `k2 a5` | `k3 a5` | `k4 a5` |
|---|---:|---:|---:|---:|
| `M13` | `[57/80,3/4]` | `[5/4,103/80]` | `[5/4,103/80]` | `[57/80,3/4]` |
| `M14` | `[57/80,3/4]` | `[5/4,103/80]` | `[5/4,103/80]` | `[57/80,3/4]` |
| `M15` | `[727/1000,3/4]` | `[5/4,1273/1000]` | `[5/4,1273/1000]` | `[727/1000,3/4]` |
| `M21` | `[57/80,3/4]` | `[5/4,103/80]` | `[5/4,103/80]` | `[57/80,3/4]` |
| `M31` | `[57/80,3/4]` | `[5/4,103/80]` | `[5/4,103/80]` | `[57/80,3/4]` |
| `M41` | `[57/80,3/4]` | `[5/4,103/80]` | `[5/4,103/80]` | `[57/80,3/4]` |
| `M51` | `[57/80,727/1000]` | `[1273/1000,103/80]` | `[1273/1000,103/80]` | `[57/80,727/1000]` |

The numerator has exact order five because `b0=1`.

### Overlap And Checksum Ledger
```text
local_mixed_shell_id: first_shell_after_M12
ambient_cells_processed: 7
selected_BND24_empty: 0
selected_BND24_certified: 7
selected_BND24_subdivided: 0
pending_cells: 0
new_selector_count: 0
frequency_slab_count: 7 per processed cell
overlap_faces_assigned:
  - M12_first_shell excluded, certified by rank 117
  - M11 assigned to h1=H prior-overlap face
  - all M_pq with p>1 and q>1 assigned to h1=H prior-overlap faces
  - within processed closed cells, selector-threshold faces h_p=H or h_q=H
    assigned to prior lower-window/all-large packets before this packet
remaining_first_shell_cells:
  0 full-dimensional deterministic first-high/first-low cells after combining
  rank 117 M12 with this packet; overlap-only faces are assigned prior
remaining_mixed_below_alpha_cells:
  not NONE; higher mixed shells with max h_j>3/80 and min h_j<23/1000 below
  the algebraic all-large boundary remain
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  BND24_FIRST_MIXED_SHELL_AFTER_M12_FIXED_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported:
  - The seven processed remaining first-shell cells have nonempty selected
    `BND_(2,4)` intersections.
  - On those selected intersections, all four accepted Kharitonov vertices are
    Hurwitz.
  - The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency
    `SPR5` positivity for all four accepted vertices.
  - Together with the prior `M12_first_shell` packet and the fixed-`b`
    Kharitonov bridge, this closes the local rational first mixed shell
    `0<=h_j<=3/80`, `min h_j<23/1000<max h_j`, inside selected `BND_(2,4)`.
- Remaining proof obligations:
  - This is not a full top-level `BND_(2,4)` certificate.
  - This is not a complete mixed-below-alpha atlas; mixed shells above
    `G=3/80` remain.
  - This is not a 46-leaf boundary-sector cover.
  - This is not a proof, counterexample, obstruction, or branch exhaustion for
    the original fifth-order target.
  - The next smallest local computation target is the remaining mixed-collar
    height-shell packet named by the atlas plan,
    `routes/routh_bnd24_mixed_collar_remaining_height_shells_1.md`, beginning
    with the first deterministic first-high/first-low cell in the shell above
    `G=3/80` if the Orchestrator continues this lane.

## Recommendation
PASS_AUDIT for the remaining rational first mixed shell cells listed above.

Do not route this local packet to Generator or Verifier for the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_first_shell_certificate_1.md
