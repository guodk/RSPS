# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Prior format and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_summary_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N32_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/STATUS.md`, active rank-191 dispatch, plus the user-specified single-cell task.
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N42_certificate_1.md`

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
cell N42 closed box:
  h1 in [H,G], h2 in [0,H], h3 in [0,G], h4 in [G,E], h5 in [0,E]
closed box pattern:
  (Mid,Lo,NotHi,Hi,Free)
raw ownership:
  h4 > G, h2 < H, H < h1 < G, h3 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = (23/1000) x2
h3 = (18817/400000) x3
h4 = 18817/400000 + (1/400000) x4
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

The requested first test succeeds on the full closed ambient `N42` box. The
rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and subdivision were not used.

- Constraints:
  - All four accepted Kharitonov vertices are checked for Hurwitz positivity
    on the closed cell.
  - The fixed selector is checked by the audited `F_SPR5(t)` polynomial on
    every frequency `t>=0`.
  - The selected contribution is the subset of the closed cell satisfying the
    selected `BND_(2,4)` priority inequalities above.
- Boundary cases:
  - All height-box faces are included in the certificate.
  - The overlap faces `h4=G`, `h2=H`, `h1=H`, `h1=G`, and `h3=G` are
    certified but not newly owned raw interiors.
  - The frequency endpoint `t=0` and compactified infinity are included below.

## Exhaustiveness
- Argument:
  - This packet certifies the single local cell `N42` only.
  - The certificate is on the full closed ambient `N42` box. Therefore it
    certifies the selected contribution `N42 cap {S_24<=0}` as a subset of
    that box.
  - The selected contribution is nonempty by the strict raw-owned selected
    witness in the selected-leaf ledger.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency tensor-Bernstein check exhausts the
    height box and the declared compactified-frequency slabs.
- Symmetry or quotient reductions:
  - No height-variable symmetry or quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N42` box and overlap convention.
  - Other cells in the shell `[18817/400000,9409/200000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
    final assembly, and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run through `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - No script, table, route, proof, status, or log file was written by the
    replay.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - A replay sanity check reproduced the prior
    `routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md`
    selected-leaf, Hurwitz, and all-frequency ledgers before applying the
    same code path to this `N42` box.
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`, with an exact strict selected
    witness.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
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
The table gives exact tensor-Bernstein ranges on the full closed `N42` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[12755379/200000, 32309721/500000]` |
| `S_13` | `[22865412854335644513/32000000000000000, 289983015151113/400000000000]` |
| `S_14` | `[5708557544102638454382591/3200000000000000000000, 59128682709752052453/32000000000000000]` |
| `S_15` | `[285183681125107213339297251281/640000000000000000000000000, 70060405356137275013/128000000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[36266721/500000, 1831317/25000]` |
| `S_23` | `[1079107119514187399/16000000000000000, 14870763909807/200000000000]` |
| `S_24` | `[-144056077228787635272809/3200000000000000000000, 878557258173400319/80000000000000000]` |

Owned strict selected witness:

```text
h=(7/200, 23/2000, 18817/800000, 7527/160000, 9409/400000)
```

has `23/1000<h1<18817/400000`, `h2<23/1000`,
`h3<18817/400000`, and `18817/400000<h4<9409/200000`, with

```text
S_24(k2) = -174001745932082581/10240000000000000 < 0.
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- The selected part `S_24<=0` is nonempty.
- No selected-cell emptiness certificate is claimed.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N42` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 26991941/800000, 23946595854335644513/64000000000000000, 6906444904548454654482591/6400000000000000000000, 987762285064668232627556351281/1280000000000000000000000000` |
| `k2` | `6273/1000, 39403221/1000000, 1713187587874187399/32000000000000000, 28210663524751104627191/6400000000000000000000, 7318100014292159300234990119/1280000000000000000000000000` |
| `k3` | `6273/1000, 5673/80, 312789094385941/800000000000, 2085760761164100349827191/6400000000000000000000, 541065113292818107648321790119/1280000000000000000000000000` |
| `k4` | `1481183/400000, 6055988291/400000000, 3395080407225037999/32000000000000000, 15384336864404124443498879/25600000000000000000000, 2174475935362913947963371057489/5120000000000000000000000000` |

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
| `k1` | `3793003/8000000, 15565319/12800000, 798835911/524288000, 58207251/32768000, 50725948429/26214400000, 66155521329/33554432000, 6328017/3200000, 28311829/25600000, 30427847/64000000` |
| `k2` | `19335463/25600000, 11731912783/26214400000, 202279/1024000, 69641977/1638400000, 433150001/52428800000, 4471730137/1677721600000, 1218238583/524288000000, 1553/320000, 11321773/12800000` |
| `k3` | `1233353/8000000, 992287/6400000, 1457604227/6553600000, 13202393/32768000, 17332630327/26214400000, 677013974891/838860800000, 23672147498227/26843545600000, 612473/640000, 1` |
| `k4` | `140591/200000, 1833731657/1048576000, 25738893/16384000, 17253794867/13107200000, 19676089167/16777216000, 14753568218591/13421772800000, 1640591/1600000, 1779031/6400000, 34487/125000` |

Global strict compactified lower bound:

```text
1218238583/524288000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 1
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 1218238583/524288000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N42`
box:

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
- The lower shared high face `h4=G=18817/400000` belongs first to the prior
  mixed-shell summary through `[1881/40000,18817/400000]`, all-large coverage,
  or adjacent lower-priority coverage. This packet certifies the face but does
  not claim new raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N42` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by adjacent-cell and prior-shell priority conventions, not
  claimed as new raw interior by this packet.
- The high-threshold face `h3=G=18817/400000` is a certificate face only,
  assigned to adjacent cells or prior coverage by the deterministic overlap
  convention.
- The raw owned part is `h4>18817/400000`, `h2<23/1000`,
  `23/1000<h1<18817/400000`, and `h3<18817/400000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E`, free-coordinate faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:

```text
local_packet_cell: N42 only
newly_certified_cells: N42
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
BND24_MIXED_COLLAR_18817_400000_9409_200000_N42_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,18817/400000],
h2 in [0,23/1000],
h3 in [0,18817/400000],
h4 in [18817/400000,9409/200000],
h5 in [0,9409/200000],
closed-box pattern (Mid,Lo,NotHi,Hi,Free),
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
`N42` mixed-collar cell in the declared shell. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

## Recommendation
PASS_AUDIT for the declared local `N42` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N42_certificate_1.md
