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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_N13_3_80_9_200_certificate_1.md`
- Relevant all-large/lower-window packets were read only as needed through the rank-116 atlas plan, `STATUS.md`, and overlap/selector context.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- Computation artifacts: exact `SPR5` encoding, fixed-`b` Kharitonov bridge, lower/all-large `BND_(2,4)` packets, rank-116 residual atlas plan, rank-117 `M12`, rank-118 first-shell continuation, rank-120 `N12`, rank-121 `N13`, and the all-large shell through `9/200`
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_N14_3_80_9_200_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, orchestration log,
problem file, sketch file, verifier artifact, or unrelated route artifact was
edited. This complete artifact is staged at
`/tmp/routh_bnd24_mixed_collar_N14_3_80_9_200_certificate_1.md` because the
direct route-path write was not available during this turn.

## Finite Universe
- Parameters:
  - Local mixed shell id: `N14_3_80_9_200`.
  - Top-level leaf under test: `BND_(2,4)`.
  - `r=1/4`, `H=23/1000`, `G=3/80`, `E=9/200`.
  - Closed ambient certification box:
    ```text
    h1 in [G,E], h2 in [H,E], h3 in [H,E], h4 in [0,H], h5 in [0,E].
    ```
  - Raw ownership:
    ```text
    h1>G, h2>H, h3>H, h4<H.
    ```
  - Normalized replay coordinates:
    ```text
    h1=3/80+(3/400)x1=(15+3*x1)/400,
    h2=23/1000+(11/500)x2,
    h3=23/1000+(11/500)x3,
    h4=(23/1000)x4,
    h5=(9/200)x5,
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
    u1-l1 >= 103/40, u2-l2 >= 2523/500, u3-l3 >= 2523/500,
    u4-l4 >= 5/2,    u5-l5 >= 1/2.
    ```
  - Overlap priority assigns `h1=G` to prior first-shell/lower-window packets.
  - Overlap priority assigns `h2=H` to `N12`/prior lower-threshold boundary packets before this cell.
  - Overlap priority assigns `h3=H` to `N13`/adjacent-cell boundary packets before this cell.
  - Overlap priority assigns `h4=H` to prior lower/all-large or adjacent-cell boundary packets before this cell.
  - No other boundary face is assigned away. The faces `h1=E`, `h2=E`,
    `h3=E`, `h4=0`, and `h5 in {0,E}` are included by this closed certificate
    except where they meet the named overlap faces.
  - Frequency endpoints `t=0` and compactified infinity are certified below.

## Exhaustiveness
- Argument:
  - The selected-cell emptiness attempt does not close the cell: exact
    Bernstein/corner evidence gives `S_24(k2)` with both signs on the closed
    ambient box.
  - The selected intersection is nonempty in the raw owned part. A strict owned
    witness is
    ```text
    x=(1,1,1,0,0),
    h=(9/200,9/200,9/200,0,0),
    S_24(k2)=-27888591/2000000<0.
    ```
    At this witness the earlier selected-leaf inequalities are positive.
  - The fixed selector `(s+1)^5` is certified on the entire closed ambient box,
    not only on the semialgebraic subset `S_24<=0`. Hence it certifies the
    selected `BND_(2,4)` intersection without subdividing by `S_24=0`.
  - All-frequency positivity uses `t=omega^2`, `u=t/(1+t)`, and
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
    ```
    Exact tensor-Bernstein lower bounds are computed on the full height box
    times seven frequency slabs covering `u in [0,1]`.
- Symmetry or quotient reductions:
  - Only `omega -> t=omega^2` and `u=t/(1+t)` are used.
  - No WSPR, lower-order numerator, sampled-frequency, floating solver,
    monic-only normalization, no-common-selector argument, or adaptive selector
    is used.
- Missing cases:
  - NONE inside the selected `BND_(2,4)` intersection of
    `N14_3_80_9_200`.
  - This packet does not cover the other next-shell mixed cells, later
    mixed-below-alpha shells, alpha-exterior pieces, full top-level
    `BND_(2,4)` outside this local chart, residual `INF_(1,1)`, the other
    44 top-level leaves, or final 46-leaf atlas assembly.

## Evidence
- Scripts/tables:
  - Replay command:
    ```text
    uv run python -
    ```
  - The inline replay is an exact rational adaptation of
    `/tmp/rspr_n13_3_80_9_200_audit.py`. The only cell-definition changes are
    the normalized height substitutions displayed in the finite-universe
    section. The replay uses `Fraction` arithmetic and sparse polynomial
    dictionaries, implements the Hurwitz determinant formulas and `F_SPR5(t)`
    from `routes/computation_spr5_encoding_1.md`, and computes exact
    tensor-Bernstein control bounds.

### Selected-Leaf Ledger
Exact Bernstein bounds on the closed ambient box:

| polynomial | lower bound | upper bound |
|---|---:|---:|
| `k1 S1` | `641/100` | `257/40` |
| `k1 S2` | `6400043/100000` | `103021/1600` |
| `k1 S3` | `71682275939/100000000` | `2312239611/3200000` |
| `k1 S4` | `11305516741463/6250000000` | `599213326943/320000000` |
| `k1 S5` | `9104207649670433/20000000000000` | `14171612799/25600000` |
| `k2 S1` | `463/40` | `1159/100` |
| `k2 S2` | `580041/8000` | `7293043/100000` |
| `k2 S3` | `676633141/10000000` | `1475855071/20000000` |
| `k2 S4=S_24` | `-829782753539/20000000000` | `719150931/160000000` |

Corner check for the selected slot:

```text
S_24 corner min = -829782753539/20000000000 at x=(1,1,1,1,1),
S_24 corner max = 719150931/160000000 at x=(0,0,0,0,0).
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- The selected part `S_24<=0` is nonempty, but the whole ambient box is not
  selected.
- No selected-cell emptiness certificate is available for this cell.

### Hurwitz Certificates
Exact Bernstein lower bounds for `Delta1,...,Delta5` on the closed ambient box:

| vertex | lower bounds |
|---|---:|
| `k1` | `741/200, 6770543/200000, 75069747439/200000000, 27308923280051/25000000000, 31309592161061733/40000000000000` |
| `k2` | `503/80, 630341/16000, 1071375391/20000000, 247258137461/40000000000, 64039857602399/8000000000000` |
| `k3` | `503/80, 5700909/80000, 782058763/2000000, 13354762891461/40000000000, 3458883588888399/8000000000000` |
| `k4` | `741/200, 603031/40000, 211143667/2000000, 1190457007/2000000, 134970804370569/320000000000` |

All listed bounds are strictly positive, so all four accepted vertices are
Hurwitz on the full closed ambient box and therefore on the selected
intersection.

### All-Frequency `SPR5` Positivity
Frequency slabs in compactified variable `u=t/(1+t)`:

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,1/2], [1/2,3/4], [3/4,1].
```

Exact Bernstein lower bounds for `hat F_i` on the height box times each slab:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `1923/4000, 31291/25600, 40094849/26214400, 1458939/819200, 254004629/131072000, 8859/8000, 38081/80000` |
| `k2` | `751/1000, 2930497/6553600, 3263/16384, 2896369/65536000, 383/320000, 47/8000, 22673/25600` |
| `k3` | `10153/64000, 50723/320000, 2940879/13107200, 20629/51200, 10804297/16384000, 3819/4000, 1` |
| `k4` | `141/200, 45935079/26214400, 51681/32768, 173362991/131072000, 3297/3200, 17691/64000, 87919/320000` |

Global lower bound:

```text
383/320000 > 0.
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
local_mixed_shell_id: N14_3_80_9_200
height_shell_bounds:
  H=23/1000, G=3/80, E=9/200
  closed box h1 in [G,E], h2 in [H,E], h3 in [H,E],
    h4 in [0,H], h5 in [0,E]
  raw owned part h1>G, h2>H, h3>H, h4<H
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
  - h3=H assigned to N13/adjacent-cell boundary before this cell
  - h4=H assigned to prior lower/all-large or adjacent-cell boundary before this cell
  - no other boundary face is assigned away; h1=E, h2=E, h3=E, h4=0,
    and h5 in {0,E} are included by this closed certificate except where
    they meet named overlap faces
remaining_current_height_shell_cells:
  not NONE; N12_3_80_9_200, N13_3_80_9_200, and N14_3_80_9_200 are certified,
  but other next-shell deterministic mixed cells remain
remaining_mixed_below_alpha_cells:
  not NONE; later mixed-below-alpha shells and unprocessed same-shell cells remain
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  N14_3_80_9_200_FIXED_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported:
  - The selected `BND_(2,4)` intersection in `N14_3_80_9_200` is nonempty.
  - On that selected intersection, all four accepted Kharitonov vertices are
    Hurwitz.
  - The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency
    `SPR5` positivity for all four accepted vertices.
  - With the fixed-`b` Kharitonov bridge, this is a local interval-family
    certificate for the selected part of this single next-shell mixed-collar
    cell.
- Remaining proof obligations:
  - This is not a full current-height-shell certificate.
  - This is not a complete mixed-below-alpha atlas.
  - This is not a full top-level `BND_(2,4)` certificate.
  - This is not a 46-leaf boundary-sector cover.
  - This is not a proof, counterexample, obstruction, or branch exhaustion for
    the original fifth-order target.
  - Later packets must cover the remaining same-shell mixed cells, later
    mixed-below-alpha shells, alpha-exterior pieces, off-chart `BND_(2,4)`
    residuals, other top-level leaves, and final overlap/assembly ledgers.

## Recommendation
PASS_AUDIT for the selected `BND_(2,4)` intersection in
`N14_3_80_9_200` only.

Recommended next owner/action:
- Computation Auditor should continue with the remaining next-shell
  deterministic mixed cells, reusing `(s+1)^5` only after re-establishing
  selected-leaf, Hurwitz, all-frequency, endpoint, overlap, and checksum
  ledgers on each cell.
- Do not route this local packet to Generator or Verifier for the original
  target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_N14_3_80_9_200_certificate_1.md
