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
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_bnd24_algebraic_residual_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_transition_collar_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_leaf_certification_batch_2.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_residual_outside_height_window_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- Computation artifacts: exact `SPR5` encoding, fixed-`b` Kharitonov bridge, lower-window `BND_(2,4)` packets, all-large `BND_(2,4)` packets through rank 115, and the rank-116 residual atlas plan
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_M12_3_80_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, orchestration log, problem file, sketch file, verifier artifact, or unrelated route artifact was edited. This artifact is staged at `/tmp/routh_bnd24_mixed_collar_M12_3_80_certificate_1.md` because the active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace`.

## Finite Universe
- Parameters:
  - Local mixed shell id: `M12_first_shell`.
  - Top-level leaf under test: `BND_(2,4)`.
  - `r=1/4`, `H=23/1000`, `G=3/80`.
  - Ambient height box:
    ```text
    h1 in [H,G],  h2 in [0,H],  h3,h4,h5 in [0,G].
    ```
  - Normalized replay coordinates:
    ```text
    h1=(46+29 x1)/2000,
    h2=23 x2/1000,
    h3=3 x3/80, h4=3 x4/80, h5=3 x5/80,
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
    k1=(l1,u2,u3,l4,l5),  k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5),  k4=(l1,l2,u3,u4,l5).
    ```
  - Selected `BND_(2,4)` means
    ```text
    S_11,...,S_15,S_21,S_22,S_23>0,  S_24<=0,
    S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i),  Delta_0=1.
    ```
  - Fixed exact `P^5` selector tested first:
    ```text
    b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
    ```
- Boundary cases:
  - Closed faces are included in the exact certificate, but raw residual ownership is
    ```text
    h1>H, h2<H.
    ```
  - Overlap priority assigns `h1=H` to prior lower-window packets and `h2=H` to prior lower-window/all-large packets before this cell.
  - Frequency endpoints `t=0` and `t=infinity` are certified separately below.
  - Endpoint ordering is strict throughout the ambient box:
    ```text
    u1-l1 >= 1273/500,  u2-l2 >= 5,  u3-l3 >= 5,
    u4-l4 >= 5/2,      u5-l5 >= 1/2.
    ```

## Exhaustiveness
- Argument:
  - The first requested emptiness attempt does not close the cell: exact Bernstein/corner evidence gives `S_24(k2)` with both signs on the ambient box.
  - The selected intersection is nonempty in the raw residual. A strict owned witness is
    ```text
    x=(1,0,0,1,1),
    h=(3/80,0,0,3/80,3/80),
    S_24(k2)=-166311081/20480000<0.
    ```
    The earlier selected-leaf inequalities are positive everywhere on the ambient box, so this witness is in the selected `BND_(2,4)` part.
  - The fixed selector `(s+1)^5` is certified on the full ambient box, not only on the semialgebraic subset `S_24<=0`. Therefore it certifies the selected intersection without needing subdivision by the `S_24` boundary.
  - All-frequency positivity uses `u=t/(1+t)` and
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
    ```
    Positivity is checked by exact tensor-Bernstein lower bounds over the full height box and seven frequency slabs covering `u in [0,1]`.
- Symmetry or quotient reductions:
  - Only the accepted even-frequency reduction `omega -> t=omega^2` and compactification `u=t/(1+t)` are used.
  - No WSPR, lower-order numerator, sampled-frequency, floating solver, monic-only normalization, or no-common-selector argument is used.
- Missing cases:
  - NONE inside `M12_first_shell` for the selected `BND_(2,4)` intersection.
  - Remaining local/global cases outside this cell are not covered by this packet: other first-shell mixed cells, later mixed-below-alpha shells, alpha-exterior pieces, full top-level `BND_(2,4)` outside this local chart, residual `INF_(1,1)`, the other 44 top-level leaves, and the final 46-leaf atlas assembly.

## Evidence
- Scripts/tables:
  - Replay command:
    ```text
    uv run python /tmp/rspr_m12_audit.py
    ```
  - The script uses exact `Fraction` arithmetic and sparse polynomial dictionaries. It implements the Hurwitz determinant formulas and `F_SPR5(t)` from `routes/computation_spr5_encoding_1.md`, then computes exact tensor-Bernstein control bounds.

### Selected-Leaf Ledger
Exact Bernstein bounds on the ambient box:

| polynomial | lower bound | upper bound |
|---|---:|---:|
| `k1 S1` | `257/40` | `3227/500` |
| `k1 S2` | `2561/40` | `32309721/500000` |
| `k1 S3` | `9160581/12800` | `2897083221/4000000` |
| `k1 S4` | `36782837639/20480000` | `74810658112019/40000000000` |
| `k1 S5` | `766408361583/1638400000` | `8874938744127/16000000000` |
| `k2 S1` | `5773/500` | `463/40` |
| `k2 S2` | `36266721/500000` | `731/10` |
| `k2 S3` | `443630959/6400000` | `6234909/80000` |
| `k2 S4=S_24` | `-386243223419/12800000000` | `8384633/320000` |

Consequences:
- The earlier priority inequalities `S_11,...,S_15,S_21,S_22,S_23>0` hold on the whole ambient box.
- The selected part `S_24<=0` is not empty, but the whole ambient box is not selected because the exact upper bound is positive.
- The packet certifies the selected intersection, not the nonselected complement.

### Hurwitz Certificates
Exact Bernstein lower bounds for `Delta1,...,Delta5` on the ambient box:

| vertex | lower bounds |
|---|---:|
| `k1` | `297/80, 5419/160, 9594581/25600, 44471938719/40960000, 2569722153543/3276800000` |
| `k2` | `6273/1000, 39403221/1000000, 696745439/12800000, 313520215581/25600000000, 32292582204843/2048000000000` |
| `k3` | `6273/1000, 5673/80, 311792913/800000, 8679466459581/25600000000, 893985045336843/2048000000000` |
| `k4` | `297/80, 1217669/80000, 54638713/512000, 48188133259/80000000, 220683764262363/512000000000` |

All lower bounds are strictly positive, so all four accepted vertices are Hurwitz on the full ambient box and hence on the selected intersection.

### All-Frequency `SPR5` Positivity
Frequency slabs in compactified variable `u=t/(1+t)`:

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,1/2], [1/2,3/4], [3/4,1].
```

Exact Bernstein lower bounds for `hat F_i` on the height box times each slab:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `767/1600, 6233/5120, 7990669/5242880, 145377/81920, 126521467/65536000, 5661/5120, 19151/40000` |
| `k2` | `3863/5120, 2367073/5242880, 83393/409600, 3160177/65536000, 1599/320000, 77/8000, 4531/5120` |
| `k3` | `51663/320000, 10381/64000, 300117/1310720, 13333/32768, 3468251/5242880, 611/640, 1` |
| `k4` | `57/80, 4578637/2621440, 1287231/819200, 172657013/131072000, 657/640, 17943/64000, 89241/320000` |

Global lower bound:

```text
1599/320000 > 0.
```

Therefore `F_i(t)>0` for every `t>=0`, every height point in the ambient box, and all four accepted vertices.

Endpoint and infinity ledgers:

```text
t=0:
  F_i(0)=a_{i5} b5=a_{i5};
  k1,k4 have a5 in [57/80,3/4],
  k2,k3 have a5 in [5/4,103/80].

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

The numerator has exact order five because `b0=1`.

### Overlap And Checksum Ledger
```text
local_mixed_shell_id: M12_first_shell
ambient_cells_processed: 1
selected_BND24_empty: 0
selected_BND24_certified: 1
selected_BND24_subdivided: 0
new_selector_count: 0
frequency_slab_count: 7
overlap_faces_assigned: 2 named faces
  h1=H -> prior lower-window packets
  h2=H -> prior lower-window/all-large priority before this cell
remaining_first_shell_cells: 0 inside M12_first_shell; broader first-shell atlas outside this packet remains not NONE
remaining_mixed_below_alpha_cells: not NONE; other deterministic first-shell cells and later mixed-below-alpha shells remain
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  M12_FIRST_SHELL_FIXED_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported:
  - The selected `BND_(2,4)` intersection in `M12_first_shell` is nonempty.
  - On that selected intersection, all four accepted Kharitonov vertices are Hurwitz.
  - The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency `SPR5` positivity for all four accepted vertices.
  - With the previously recorded fixed-`b` Kharitonov bridge, this is a local interval-family certificate for the selected part of this single mixed-collar cell.
- Remaining proof obligations:
  - This is not a full top-level `BND_(2,4)` certificate.
  - This is not a complete mixed-below-alpha atlas.
  - This is not a 46-leaf boundary-sector cover.
  - This is not a proof, counterexample, obstruction, or branch exhaustion for the original fifth-order target.
  - Later packets must cover the remaining first-shell cells, later mixed shells below `alpha`, alpha-exterior pieces, off-chart `BND_(2,4)` residuals, other top-level leaves, and final overlap/assembly ledgers.

## Recommendation
PASS_AUDIT for the selected `BND_(2,4)` intersection in `M12_first_shell` only.

Recommended next owner/action:
- Computation Auditor should continue the rational first mixed shell with the next deterministic first-high/first-low cells, reusing the same fixed selector only after re-establishing selected-leaf, Hurwitz, and all-frequency ledgers on each cell.
- Do not route this local packet to Generator or Verifier for the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_M12_3_80_certificate_1.md
