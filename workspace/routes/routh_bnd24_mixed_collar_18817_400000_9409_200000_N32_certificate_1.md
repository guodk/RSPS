# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no workspace-local `memory.md` was present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md` active-dispatch excerpts
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N21_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the current single-cell dispatch for selected `BND_(2,4)` mixed collar `N32`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N32_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000
cell N32 closed box:
  h1 in [H,G], h2 in [0,H], h3 in [G,E], h4,h5 in [0,E]
closed box pattern:
  (Mid,Lo,Hi,Free,Free)
raw ownership:
  h3 > G, h2 < H, H < h1 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = (23/1000) x2
h3 = 18817/400000 + (1/400000) x3
h4 = (9409/200000) x4
h5 = (9409/200000) x5
0 <= x1,x2,x3,x4,x5 <= 1.
```

Endpoints and accepted Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Selected `BND_(2,4)` convention:

```text
Delta_0=1,
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
S_11,...,S_15,S_21,S_22,S_23 > 0,  S_24 <= 0.
```

Primary selector tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
b0=1,b1=5,b2=10,b3=10,b4=5,b5=1.
```

The fixed exact-order-five selector passed on the full closed ambient `N32`
box. The rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

- Constraints:
  - All four accepted Kharitonov vertices are checked for Hurwitz positivity
    on the closed cell.
  - The fixed selector is checked by the audited `F_SPR5(t)` polynomial on
    every frequency `t>=0`.
  - The selected contribution is the subset of the closed cell satisfying the
    selected `BND_(2,4)` priority inequalities above.
- Boundary cases:
  - All height faces of the closed `N32` box are included.
  - The overlap faces `h3=G`, `h2=H`, `h1=H`, and `h1=G` are certified but not
    newly owned raw interiors.
  - The endpoint `t=0` and compactified infinity are included in the
    endpoint/infinity ledger.

## Exhaustiveness
- Argument:
  - This packet certifies the full closed ambient `N32` box. Therefore it
    certifies the selected contribution `N32 cap {S_24<=0}` as a subset.
  - The selected contribution is nonempty by the strict witness in the
    selected-leaf ledger.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency tensor-Bernstein check exhausts the
    height box and the declared compactified-frequency slabs.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N32` box and overlap convention.
  - Other cells in the shell `[18817/400000,9409/200000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
    final assembly, and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - No script, table, route, proof, status, or log file was written by the
    replay.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`.
- Reproducibility notes:
  - Bernstein coefficient lower bounds are exact rational lower bounds.
  - Numerical roots, sampled plots, floating SDP, or solver status are not
    used as evidence.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N32` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[6377689/100000, 64525357/1000000]` |
| `S_13` | `[228895830108483/320000000000, 14499152965469/20000000000]` |
| `S_14` | `[5731862181223255857082591/3200000000000000000000, 23493294074189079/12500000000000]` |
| `S_15` | `[286252237637580511602292951281/640000000000000000000000000, 11102297317137/20000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[72627527/1000000, 14650537/200000]` |
| `S_23` | `[1079104505348245599/16000000000000000, 5999156523111/80000000000]` |
| `S_24` | `[-144059216908035491669009/3200000000000000000000, 2546286342753/320000000000]` |

Owned strict selected witness:

```text
h=(7/200, 0, 9409/200000, 0, 9409/200000)
```

has `h3>18817/400000`, `h2<23/1000`,
`23/1000<h1<18817/400000`, and

```text
S_24(k2) = -1410925412517/80000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N32` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 26991939/800000, 239692606508483/640000000000, 6932946915207042057182591/6400000000000000000000, 991463337727700271160552051281/1280000000000000000000000000` |
| `k2` | `6273/1000, 78900527/2000000, 1713185013708245599/32000000000000000, 28207266428909068230991/6400000000000000000000, 7317218777056872480733144319/1280000000000000000000000000` |
| `k3` | `6273/1000, 28383817/400000, 15565402478219/40000000000, 2085756712298656491430991/6400000000000000000000, 541064062980682181785621944319/1280000000000000000000000000` |
| `k4` | `1481183/400000, 6055987291/400000000, 3399054513559387399/32000000000000000, 15382842566178761/25600000000000, 1698644753334988824702777/4000000000000000000000` |

All entries are strictly positive, so all four accepted vertices are Hurwitz
throughout the closed cell.

### All-Frequency `SPR5` Ledger

For fixed `b=(s+1)^5`, the audited quintic formula is

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

The table lists exact compactified tensor-Bernstein lower bounds for
`hat F_i` on the nine frequency slabs in the order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `1896501/4000000, 31299991/25600000, 8031619393/5242880000, 11686611/6553600, 50811302341/26214400000, 331038636069/167772160000, 6328017/3200000, 226043/204800, 15213921/32000000` |
| `k2` | `19166101/25600000, 11674979863/26214400000, 6472913/32768000, 1114260859/26214400000, 6930092231/838860800000, 71538533503/26843545600000, 19489004111/8388608000000, 15529/3200000, 22699997/25600000` |
| `k3` | `3946723/25600000, 3969139/25600000, 5830405413/26214400000, 13145927/32768000, 688610317/1048576000, 672527223881/838860800000, 23520315247921/26843545600000, 3043547/3200000, 1` |
| `k4` | `140591/200000, 9200534283/5242880000, 51760041/32768000, 1388412211/1048576000, 197919209739/167772160000, 5935857463619/5368709120000, 3299999/3200000, 7116121/25600000, 35314669/128000000` |

Global strict compactified lower bound:

```text
19489004111/8388608000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N32` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 3/4]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[5/4, 259409/200000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h3=G=18817/400000` belongs first to the prior
  mixed-shell summary through `[1881/40000,18817/400000]`, all-large coverage,
  or adjacent lower-priority coverage. This packet certifies the face but does
  not claim new raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N32` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by adjacent-cell and prior-shell priority conventions, not
  claimed as new raw interior by this packet.
- The raw owned part is `h3>18817/400000`, `h2<23/1000`, and
  `23/1000<h1<18817/400000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, free-coordinate faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:

```text
local_packet_cell: N32 only
newly_certified_cells: N32
selector: (s+1)^5
selected_BND24_whole_closed_cell: no
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping

- Computation result:

```text
BND24_MIXED_COLLAR_18817_400000_9409_200000_N32_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,18817/400000],
h2 in [0,23/1000],
h3 in [18817/400000,9409/200000],
h4,h5 in [0,9409/200000],
closed-box pattern (Mid,Lo,Hi,Free,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices.

- Remaining proof obligations:
  - Other mixed-collar cells in `[18817/400000,9409/200000]`.
  - Higher mixed-below-alpha shells.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N32` mixed-collar cell in the declared shell. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

## Recommendation

PASS_AUDIT for the declared local `N32` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N32_certificate_1.md
