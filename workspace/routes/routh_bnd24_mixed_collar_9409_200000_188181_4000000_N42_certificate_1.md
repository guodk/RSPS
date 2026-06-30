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
- Same-shell context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N32_certificate_1.md`
- Prior same-role and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N42_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/STATUS.md`, active rank-212 dispatch, plus the user-specified single-cell task.
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N42_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The replay itself wrote no script or table file; this assigned artifact is the
only write.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N42 closed box:
  h1 in [H,G], h2 in [0,H], h3 in [0,G], h4 in [G,E], h5 in [0,E]
closed box pattern:
  (Mid,Lo,NotHi,Hi,Free)
raw ownership:
  h4 > G, h2 < H, H < h1 < G, h3 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = (23/1000) x2
h3 = (9409/200000) x3
h4 = 9409/200000 + (1/4000000) x4
   = (188180+x4)/4000000
h5 = (188181/4000000) x5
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
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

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
  - Other cells in the shell `[9409/200000,188181/4000000]`, higher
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
    `routh_bnd24_mixed_collar_18817_400000_9409_200000_N42_certificate_1.md`
    selected `S_24` range and global all-frequency lower bound before
    applying the same code path to this `N42` box.
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`, with an exact strict selected
    witness.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Bernstein coefficient lower bounds are exact rational lower bounds.
  - For fixed `b`, the all-frequency polynomial is affine in the height
    variables, so the slab table is exhausted by the 32 height corners and
    exact univariate Bernstein coefficients in the slab coordinate.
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
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6377683/100000, 32309721/500000]` |
| `S_13` | `[2858174408040044929/4000000000000000, 1449915310437429/2000000000000]` |
| `S_14` | `[570855220112028289261989159/320000000000000000000000, 1478216190653428543/800000000000000]` |
| `S_15` | `[570366185082789026272444722670221/1280000000000000000000000000000, 8757545837471972179/16000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[36266721/500000, 915659/12500]` |
| `S_23` | `[5395510513313724139/80000000000000000, 7435362593289/100000000000]` |
| `S_24` | `[-14406293819490679453998841/320000000000000000000000, 219622952544260351/20000000000000000]` |

Owned strict selected witness:

```text
h=(7/200, 23/2000, 9409/400000, 376361/8000000,
   188181/8000000)
```

has `23/1000<h1<9409/200000`, `h2<23/1000`,
`h3<9409/200000`, and `9409/200000<h4<188181/4000000`, with

```text
S_24(k2) = -21751499218315165733/1280000000000000000 < 0.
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
| `k1` | `740591/200000, 13495957/400000, 2993322158040044929/8000000000000000, 690643853592568544983989159/640000000000000000000000, 1975522223763305314441223040670221/2560000000000000000000000000000` |
| `k2` | `6273/1000, 39403221/1000000, 8565914550513724139/160000000000000000, 2820334019548368824001159/640000000000000000000000, 14632403373874475713675157101779/2560000000000000000000000000000` |
| `k3` | `6273/1000, 5673/80, 9774657689807/25000000000, 208575461014825836472801159/640000000000000000000000, 1082127243903360123097293989901779/2560000000000000000000000000000` |
| `k4` | `740591/200000, 3027989907/200000000, 16975382327495672139/160000000000000000, 961520095282473976623039/1600000000000000000000, 2718091306734594828244369519941/6400000000000000000000000000` |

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
| `k1` | `3793001/8000000, 311306371/256000000, 15976718099/10485760000, 29103627/16384000, 25362977333/13107200000, 33077765433/16777216000, 3164009/1600000, 283118199/256000000, 304277919/640000000` |
| `k2` | `193354573/256000000, 117318965591/262144000000, 16182253/81920000, 1392813089/32768000000, 4331101207/524288000000, 11176274773/4194304000000, 97428888093/41943040000000, 77639/16000000, 226435457/256000000` |
| `k3` | `49333969/320000000, 9922831/64000000, 29151986783/131072000000, 26404739/65536000, 173326160269/262144000000, 6770135990737/8388608000000, 236721368498233/268435456000000, 30623639/32000000, 1` |
| `k4` | `2811819/4000000, 916865889/524288000, 514777857/327680000, 345075891103/262144000000, 393521773803/335544320000, 295071356303419/268435456000000, 32811819/32000000, 17790279/64000000, 88286497/320000000` |

Global strict compactified lower bound:

```text
97428888093/41943040000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 1
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 97428888093/41943040000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N42`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[2811819/4000000, 3/4]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[5/4, 5188181/4000000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h4=G=9409/200000` belongs first to the prior
  mixed-shell summary through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N42` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by adjacent-cell and prior-shell priority conventions, not
  claimed as new raw interior by this packet.
- The high-threshold face `h3=G=9409/200000` is a certificate face only,
  assigned to adjacent cells or prior coverage by the deterministic overlap
  convention.
- The raw owned part is `h4>9409/200000`, `h2<23/1000`,
  `23/1000<h1<9409/200000`, and `h3<9409/200000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E`, free-coordinate faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:

```text
rank_212_cell: N42 only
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
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N42_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,9409/200000],
h2 in [0,23/1000],
h3 in [0,9409/200000],
h4 in [9409/200000,188181/4000000],
h5 in [0,188181/4000000],
closed-box pattern (Mid,Lo,NotHi,Hi,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices.

- Remaining proof obligations:
  - Other mixed-collar cells in `[9409/200000,188181/4000000]`.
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

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N42_certificate_1.md
