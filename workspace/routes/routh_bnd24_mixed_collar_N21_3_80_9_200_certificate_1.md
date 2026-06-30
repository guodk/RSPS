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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_N14_3_80_9_200_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_N15_3_80_9_200_certificate_1.md`
- Relevant all-large/lower-window packets were read only as needed through the rank-116 atlas plan, `STATUS.md`, overlap ledgers, and selector context.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- Computation artifacts: exact `SPR5` encoding, fixed-`b` Kharitonov bridge, lower/all-large `BND_(2,4)` packets, rank-116 residual atlas plan, rank-117 `M12`, rank-118 first-shell continuation, rank-120 `N12`, rank-121 `N13`, rank-122 `N14`, rank-123 `N15`, and the all-large shell through `9/200`
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_N21_3_80_9_200_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, orchestration log,
problem file, sketch file, verifier artifact, or unrelated route artifact was
edited. This complete artifact is staged at
`/tmp/routh_bnd24_mixed_collar_N21_3_80_9_200_certificate_1.md` because the
direct route-path write was not available during this turn.

## Finite Universe
- Parameters:
  - Local mixed shell id: `N21_3_80_9_200`.
  - Top-level leaf under test: `BND_(2,4)`.
  - `r=1/4`, `H=23/1000`, `G=3/80`, `E=9/200`.
  - Closed ambient certification box:
    ```text
    h1 in [0,H], h2 in [G,E], h3,h4,h5 in [0,E].
    ```
  - Raw ownership:
    ```text
    h1<H, h2>G.
    ```
  - Normalized replay coordinates:
    ```text
    h1=(23/1000)x1,
    h2=3/80+(3/400)x2=(15+3*x2)/400,
    h3=(9/200)x3, h4=(9/200)x4, h5=(9/200)x5,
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
    u1-l1 >= 5/2,    u2-l2 >= 203/40, u3-l3 >= 5,
    u4-l4 >= 5/2,    u5-l5 >= 1/2.
    ```
  - Overlap priority assigns `h1=H` to prior lower/all-large or adjacent-cell boundary packets before this cell.
  - Overlap priority assigns `h2=G` to first-shell/lower-window packets.
  - No other boundary face is assigned away. The faces `h1=0`, `h2=E`, and
    `h3,h4,h5 in {0,E}` are included by this closed certificate except where
    they meet the named `h1=H` or `h2=G` overlap faces.
  - Frequency endpoints `t=0` and compactified infinity are certified below.

## Exhaustiveness
- Argument:
  - The requested selected-cell emptiness attempt does not close the cell:
    exact Bernstein/corner evidence gives `S_24(k2)` with both signs on the
    closed ambient box.
  - The selected intersection is nonempty in the raw owned part. A strict owned
    witness is
    ```text
    x=(0,1,0,1,1),
    h=(0,9/200,0,9/200,9/200),
    S_24(k2)=-9104361/640000<0.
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
    `N21_3_80_9_200`.
  - This packet does not cover other same-shell deterministic mixed cells,
    later mixed-below-alpha shells, alpha-exterior pieces, full top-level
    `BND_(2,4)` outside this local chart, residual `INF_(1,1)`, the other
    44 top-level leaves, or final 46-leaf atlas assembly.

## Evidence
- Scripts/tables:
  - Replay command:
    ```text
    uv run python /tmp/rspr_n21_3_80_9_200_audit.py
    ```
  - The script is an exact rational adaptation of
    `/tmp/rspr_n15_3_80_9_200_audit.py`. The only cell-definition changes are
    the normalized height substitutions displayed in the finite-universe
    section and the strict raw-owned witness test for `N21`. The replay uses
    `Fraction` arithmetic and sparse polynomial dictionaries, implements the
    Hurwitz determinant formulas and `F_SPR5(t)` from
    `routes/computation_spr5_encoding_1.md`, and computes exact tensor-Bernstein
    control bounds.

### Selected-Leaf Ledger
Exact Bernstein bounds on the closed ambient box:

| polynomial | lower bound | upper bound |
|---|---:|---:|
| `k1 S1` | `3227/500` | `13/2` |
| `k1 S2` | `2585501/40000` | `5227/80` |
| `k1 S3` | `289012161/400000` | `58599741/80000` |
| `k1 S4` | `72255657586977/40000000000` | `30338078719/16000000` |
| `k1 S5` | `7287601291369389/16000000000000` | `5605689/10000` |
| `k2 S1` | `23/2` | `5773/500` |
| `k2 S2` | `1151/16` | `2897661/40000` |
| `k2 S3` | `3353221527/50000000` | `607/8` |
| `k2 S4=S_24` | `-807706222249/20000000000` | `45915/2048` |

Corner check for the selected slot:

```text
S_24 corner min = -807706222249/20000000000 at x=(1,1,1,1,1),
S_24 corner max = 45915/2048 at x=(0,0,0,0,0).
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
| `k1` | `3727/1000, 2734581/80000, 151351533/400000, 87422522439177/80000000000, 25062238587392289/32000000000000` |
| `k2` | `25/4, 1251/32, 5318732277/100000000, 261685933151/40000000000, 67776656686109/8000000000000` |
| `k3` | `25/4, 4535/64, 124774477/320000, 13148209135151/40000000000, 3405386166004109/8000000000000` |
| `k4` | `3727/1000, 3047957/200000, 21249293489/200000000, 96070737589/160000000, 680791778446053/1600000000000` |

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
| `k1` | `1901/4000, 7771/6400, 398841/262144, 58095/32768, 10120853/5242880, 142401/128000, 1931/4000` |
| `k2` | `96347/128000, 11775943/26214400, 16447/81920, 2943493/65536000, 427/320000, 47/8000, 5621/6400` |
| `k3` | `49569/320000, 10021/64000, 2950559/13107200, 66461/163840, 86943731/131072000, 15349/16000, 1` |
| `k4` | `141/200, 1830357/1048576, 64227/40960, 8598229/6553600, 51/50, 88947/320000, 17823/64000` |

Global lower bound:

```text
427/320000 > 0.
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
local_mixed_shell_id: N21_3_80_9_200
height_shell_bounds:
  H=23/1000, G=3/80, E=9/200
  closed box h1 in [0,H], h2 in [G,E], h3,h4,h5 in [0,E]
  raw owned part h1<H, h2>G
ambient_cells_processed: 1
selected_BND24_empty: 0
selected_BND24_certified: 1
selected_BND24_subdivided: 0
pending_cells: 0 inside this cell
new_selector_count: 0
frequency_slab_count: 7
overlap_faces_assigned:
  - h1=H assigned to prior lower/all-large or adjacent-cell boundary before this cell
  - h2=G assigned to first-shell/lower-window packets
  - no other boundary face is assigned away; h1=0, h2=E, and h3,h4,h5 in {0,E}
    are included by this closed certificate except where they meet named overlap faces
remaining_current_height_shell_cells:
  not NONE; N12_3_80_9_200, N13_3_80_9_200, N14_3_80_9_200,
  N15_3_80_9_200, and N21_3_80_9_200 are certified, but this packet processes
  only the single q=1 cell N21 and other same-shell deterministic mixed cells
  remain outside this artifact
remaining_mixed_below_alpha_cells:
  not NONE; later mixed-below-alpha shells and unprocessed same-shell cells remain
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  N21_3_80_9_200_FIXED_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported:
  - The selected `BND_(2,4)` intersection in `N21_3_80_9_200` is nonempty.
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
`N21_3_80_9_200` only.

Recommended next owner/action:
- Computation Auditor should continue with the remaining next-shell
  deterministic mixed cells, reusing `(s+1)^5` only after re-establishing
  selected-leaf, Hurwitz, all-frequency, endpoint, overlap, and checksum
  ledgers on each cell.
- Do not route this local packet to Generator or Verifier for the original
  target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_N21_3_80_9_200_certificate_1.md
