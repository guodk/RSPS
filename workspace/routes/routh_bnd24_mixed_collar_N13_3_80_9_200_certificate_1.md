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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_M12_3_80_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_first_shell_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_N12_3_80_9_200_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_residual_outside_height_window_certificate_1.md`
- Relevant ranks 95-114 all-large packets were read only as needed through the rank-116 atlas plan, `STATUS.md`, and overlap/selector context.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- Computation artifacts: exact `SPR5` encoding, fixed-`b` Kharitonov bridge, lower/all-large `BND_(2,4)` packets, rank-116 residual atlas plan, rank-117 `M12`, rank-118 first-shell continuation, rank-120 `N12`, and the all-large shell through `9/200`
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_N13_3_80_9_200_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, orchestration log,
problem file, sketch file, verifier artifact, or unrelated route artifact was
edited. This complete artifact is staged at
`/tmp/routh_bnd24_mixed_collar_N13_3_80_9_200_certificate_1.md` because the
direct route-path write was not available during this turn.

## Finite Universe
- Parameters:
  - Local mixed shell id: `N13_3_80_9_200`.
  - Top-level leaf under test: `BND_(2,4)`.
  - `r=1/4`, `H=23/1000`, `G=3/80`, `E=9/200`.
  - Closed ambient certification box:
    ```text
    h1 in [G,E], h2 in [H,E], h3 in [0,H], h4,h5 in [0,E].
    ```
  - Raw ownership:
    ```text
    h1>G, h2>H, h3<H.
    ```
  - Normalized replay coordinates:
    ```text
    h1=3/80+(3/400)x1=(15+3*x1)/400,
    h2=23/1000+(11/500)x2,
    h3=(23/1000)x3,
    h4=(9/200)x4, h5=(9/200)x5,
    0<=x1,...,x5<=1.
    ```
- Constraints:
  - Endpoints:
    ```text
    l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
    u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
    ```
  - Accepted Kharitonov vertices:
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Selected `BND_(2,4)` means
    ```text
    S_11,...,S_15,S_21,S_22,S_23>0, S_24<=0,
    S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i), Delta_0=1.
    ```
  - Fixed exact `P^5` selector tested first and used:
    ```text
    b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
    ```
- Boundary cases:
  - Endpoint ordering is strict on the closed box:
    ```text
    u1-l1 >= 103/40, u2-l2 >= 2523/500, u3-l3 >= 5,
    u4-l4 >= 5/2,    u5-l5 >= 1/2.
    ```
  - Overlap priority assigns `h1=G` to prior first-shell/lower-window packets.
  - Overlap priority assigns `h2=H` to `N12`/prior lower-threshold boundary packets before this cell.
  - Overlap priority assigns `h3=H` to prior lower/all-large or adjacent-cell boundary packets before this cell.
  - No other boundary face is assigned away. The faces `h1=E`, `h2=E`, `h3=0`, and `h4,h5 in {0,E}` are included by this closed certificate except where they meet the named overlap faces.
  - Frequency endpoints `t=0` and compactified infinity are certified below.

## Exhaustiveness
- Argument:
  - The selected-cell emptiness attempt does not close the cell: exact Bernstein/corner evidence gives `S_24(k2)` with both signs on the closed ambient box.
  - The selected intersection is nonempty in the raw owned part. A strict owned witness is
    ```text
    x=(1,1,0,0,1),
    h=(9/200,9/200,0,0,9/200),
    S_24(k2)=-13155548061/800000000<0.
    ```
    At this witness the earlier selected-leaf inequalities are positive.
  - The fixed selector `(s+1)^5` is certified on the entire closed ambient box, not only on the semialgebraic subset `S_24<=0`. Hence it certifies the selected `BND_(2,4)` intersection without subdividing by `S_24=0`.
  - All-frequency positivity uses `t=omega^2`, `u=t/(1+t)`, and
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
    ```
    Exact tensor-Bernstein lower bounds are computed on the full height box times seven frequency slabs covering `u in [0,1]`.
- Symmetry or quotient reductions:
  - Only `omega -> t=omega^2` and `u=t/(1+t)` are used.
  - No WSPR, lower-order numerator, sampled-frequency, floating solver, monic-only normalization, no-common-selector argument, or adaptive selector is used.
- Missing cases:
  - NONE inside the selected `BND_(2,4)` intersection of `N13_3_80_9_200`.
  - This packet does not cover the other next-shell mixed cells, later mixed-below-alpha shells, alpha-exterior pieces, full top-level `BND_(2,4)` outside this local chart, residual `INF_(1,1)`, the other 44 top-level leaves, or final 46-leaf atlas assembly.

## Evidence
- Scripts/tables:
  - Replay command:
    ```text
    uv run python /tmp/rspr_n13_3_80_9_200_audit.py
    ```
  - The script is an exact rational adaptation of `/tmp/rspr_n12_3_80_9_200_audit.py`. It uses `Fraction` arithmetic and sparse polynomial dictionaries, implements the Hurwitz determinant formulas and `F_SPR5(t)` from `routes/computation_spr5_encoding_1.md`, and computes exact tensor-Bernstein control bounds.

### Selected-Leaf Ledger
Exact Bernstein bounds on the closed ambient box:

| polynomial | lower bound | upper bound |
|---|---:|---:|
| `k1 S1` | `641/100` | `257/40` |
| `k1 S2` | `6404443/100000` | `515473/8000` |
| `k1 S3` | `286326609/400000` | `2311081861/3200000` |
| `k1 S4` | `286492209421/160000000` | `119620943431/64000000` |
| `k1 S5` | `902854051279533/2000000000000` | `2829250737/5120000` |
| `k2 S1` | `463/40` | `1159/100` |
| `k2 S2` | `579673/8000` | `7288643/100000` |
| `k2 S3` | `673496029/10000000` | `24092591/320000` |
| `k2 S4=S_24` | `-161126476483/4000000000` | `214364519/16000000` |

Corner check for the selected slot:

```text
S_24 corner min = -161126476483/4000000000 at x=(1,1,1,1,1),
S_24 corner max = 214364519/16000000 at x=(0,0,0,0,0).
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- The selected part `S_24<=0` is nonempty, but the whole ambient box is not selected.
- No selected-cell emptiness certificate is available for this cell.

### Hurwitz Certificates
Exact Bernstein lower bounds for `Delta1,...,Delta5` on the closed ambient box:

| vertex | lower bounds |
|---|---:|
| `k1` | `741/200, 6774943/200000, 59977139/160000, 346594859001/320000000, 3104937103180833/4000000000000` |
| `k2` | `503/80, 629973/16000, 1068018279/20000000, 53610279317/8000000000, 13885062343103/1600000000000` |
| `k3` | `503/80, 5699069/80000, 15697324859/40000000, 2670699724997/8000000000, 691711228774223/1600000000000` |
| `k4` | `741/200, 603911/40000, 841680721/8000000, 19031247187/32000000, 134859287361999/320000000000` |

All listed bounds are strictly positive, so all four accepted vertices are Hurwitz on the full closed ambient box and therefore on the selected intersection.

### All-Frequency `SPR5` Positivity
Frequency slabs in compactified variable `u=t/(1+t)`:

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,1/2], [1/2,3/4], [3/4,1].
```

Exact Bernstein lower bounds for `hat F_i` on the height box times each slab:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `9527/20000, 31129/25600, 1598499/1048576, 1455489/819200, 253509071/131072000, 35469/32000, 61/128` |
| `k2` | `24131/32000, 1477893/3276800, 16579/81920, 2996161/65536000, 471/320000, 47/8000, 22619/25600` |
| `k3` | `50141/320000, 10153/64000, 2978147/13107200, 83341/204800, 21727097/32768000, 383/400, 1` |
| `k4` | `141/200, 1833173/1048576, 257583/163840, 34518601/26214400, 3279/3200, 17691/64000, 88183/320000` |

Global lower bound:

```text
471/320000 > 0.
```

Endpoint and infinity ledgers:

```text
t=0:
  F_i(0)=a_{i5} b5=a_{i5};
  k1,k4 have a5 in [141/200,3/4],
  k2,k3 have a5 in [5/4,259/200].

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

The numerator has exact order five because `b0=1`.

### Overlap And Checksum Ledger

```text
local_mixed_shell_id: N13_3_80_9_200
height_shell_bounds:
  H=23/1000, G=3/80, E=9/200
  closed box h1 in [G,E], h2 in [H,E], h3 in [0,H], h4,h5 in [0,E]
  raw owned part h1>G, h2>H, h3<H
ambient_cells_processed: 1
selected_BND24_empty: 0
selected_BND24_certified: 1
selected_BND24_subdivided: 0
pending_cells: 0 inside this cell
new_selector_count: 0
frequency_slab_count: 7
overlap_faces_assigned:
  - h1=G assigned to prior first-shell/lower-window packets
  - h2=H assigned to N12/prior lower-threshold boundary before this cell
  - h3=H assigned to prior lower/all-large or adjacent-cell boundary before this cell
  - no other boundary face is assigned away; h1=E, h2=E, h3=0, and h4,h5 faces are included by this closed certificate except where they meet named overlap faces
remaining_current_height_shell_cells:
  not NONE; N12_3_80_9_200 and N13_3_80_9_200 are certified, but other next-shell deterministic mixed cells remain
remaining_mixed_below_alpha_cells:
  not NONE; later mixed-below-alpha shells and unprocessed same-shell cells remain
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  N13_3_80_9_200_FIXED_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported:
  - The selected `BND_(2,4)` intersection in `N13_3_80_9_200` is nonempty.
  - On that selected intersection, all four accepted Kharitonov vertices are Hurwitz.
  - The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency `SPR5` positivity for all four accepted vertices.
  - With the fixed-`b` Kharitonov bridge, this is a local interval-family certificate for the selected part of this single next-shell mixed-collar cell.
- Remaining proof obligations:
  - This is not a full current-height-shell certificate.
  - This is not a complete mixed-below-alpha atlas.
  - This is not a full top-level `BND_(2,4)` certificate.
  - This is not a 46-leaf boundary-sector cover.
  - This is not a proof, counterexample, obstruction, or branch exhaustion for the original fifth-order target.
  - Later packets must cover the remaining same-shell mixed cells, later mixed-below-alpha shells, alpha-exterior pieces, off-chart `BND_(2,4)` residuals, other top-level leaves, and final overlap/assembly ledgers.

## Recommendation
PASS_AUDIT for the selected `BND_(2,4)` intersection in `N13_3_80_9_200` only.

Recommended next owner/action:
- Computation Auditor should continue with the remaining next-shell deterministic mixed cells, reusing `(s+1)^5` only after re-establishing selected-leaf, Hurwitz, all-frequency, endpoint, overlap, and checksum ledgers on each cell.
- Do not route this local packet to Generator or Verifier for the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_N13_3_80_9_200_certificate_1.md
