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
- Same-shell context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N42_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N43_certificate_1.md`
- Prior same-role calibration packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N52_certificate_1.md`
- Replay implementation calibration only:
  `/tmp/rspr_n13_3_80_9_200_audit.py` and `/tmp/rspr_bnd24_cert.py`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected
  `BND_(2,4)` mixed-collar cell `N52`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N52_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The exact replay itself wrote no script or table file; this assigned artifact
is the only write.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N52 closed box:
  h1 in [H,G], h2 in [0,H], h3,h4 in [0,G], h5 in [G,E]
closed box pattern:
  (Mid,Lo,NotHi,NotHi,Hi)
raw ownership:
  h5 > G, h2 < H, H < h1 < G, h3 < G, h4 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = (23/1000) x2
h3 = (9409/200000) x3
h4 = (9409/200000) x4
h5 = 9409/200000 + (1/4000000) x5
   = (188180+x5)/4000000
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

The requested fixed exact-order-five selector passes on the full closed
ambient `N52` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

- Constraints:
  - The selected contribution is the subset of the closed `N52` box satisfying
    the selected `BND_(2,4)` priority inequalities above.
  - All four accepted Kharitonov vertices are checked for Hurwitz positivity
    on the closed cell.
  - The fixed selector is checked by the audited `F_SPR5(t)` polynomial on
    every frequency `t>=0`.
- Boundary cases:
  - All height faces of the closed `N52` box are included.
  - The overlap faces `h5=G`, `h2=H`, `h1=H`, `h1=G`, `h3=G`, and `h4=G` are
    certified but not newly owned raw interiors.
  - The upper face `h5=E`, the zero faces of `h2,h3,h4`, the frequency
    endpoint `t=0`, and compactified infinity are included.

## Exhaustiveness
- Argument:
  - This packet certifies the single local `N52` cell only.
  - The certificate is on the full closed ambient `N52` box. Therefore it
    certifies the selected contribution `N52 cap {S_24<=0}` as a subset of
    that box.
  - The selected contribution is nonempty by the strict raw-owned selected
    witness in the selected-leaf ledger.
  - The selected-leaf priority inequalities are checked by exact
    tensor-Bernstein ranges on the closed height box.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified all-frequency polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency replay is exhausted by the 32 height
    corners and exact univariate Bernstein coefficients on each declared
    compactified-frequency slab.
- Symmetry or quotient reductions:
  - No height-variable symmetry or quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N52` box and overlap convention.
  - Other cells in the shell `[9409/200000,188181/4000000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
    `BND_(2,4)` cover, the 46-leaf atlas, final assembly, and the original
    fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The replay code reproduced the prior
    `routh_bnd24_mixed_collar_18817_400000_9409_200000_N52_certificate_1.md`
    selected-leaf ranges, all four Hurwitz lower-bound rows, all-frequency
    slab lower bounds, and global lower bound
    `19494362387/8388608000000` exactly before substituting the requested
    endpoints.
  - No numerical root finder, sampled-frequency check, floating SDP,
    WSPR-only evidence, adaptive selector, rank-106 selector, exact
    subdivision, or no-common-selector claim is used.
- Representative checks:
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Bernstein coefficient lower bounds are exact rational lower bounds.
  - For fixed `b`, the all-frequency check is affine in height variables, so
    checking all height corners and univariate Bernstein coefficients on each
    slab exhausts the closed height-frequency box.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N52` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6377683/100000, 32309721/500000]` |
| `S_13` | `[142650690324477/200000000000, 14492139496869/20000000000]` |
| `S_14` | `[1457112803676028728123039/800000000000000000000, 1879463727274632219/1000000000000000]` |
| `S_15` | `[1425915568566164709065859717941/3200000000000000000000000000, 1145770590500763752189/2500000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[36266721/500000, 915659/12500]` |
| `S_23` | `[272145560827437671/4000000000000000, 156112234413/2000000000]` |
| `S_24` | `[-36015667401462302565561/800000000000000000000, 102747268769/20000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -36015667401462302565561/800000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 102747268769/20000000000
  at x=(0,0,0,0,0).
```

Owned strict selected witness:

```text
x=(1/2, 1/4, 1/4, 1/4, 1/2)
h=(14009/400000, 23/4000, 9409/800000,
   9409/800000, 376361/8000000)
```

It has `h5>9409/200000`, `h2<23/1000`,
`23/1000<h1<9409/200000`, and `h3,h4<9409/200000`, with

```text
S_24(k2) = -487040669176669293729061/51200000000000000000000 < 0.
```

At the same witness, all earlier priority tests are strictly positive:

```text
S_11=1285991/200000,
S_12=51342927793/800000000,
S_13=45923954285804023829/64000000000000000,
S_14=94988751843480827392110939/51200000000000000000000,
S_15=185464016232599138516377105287021/409600000000000000000000000000,
S_21=2314009/200000,
S_22=58353247793/800000000,
S_23=4816650598399496171/64000000000000000.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N52` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 13495957/400000, 149408077824477/400000000000, 1756445020220624221023039/1600000000000000000000, 4938805926062514779871937717941/6400000000000000000000000000` |
| `k2` | `6273/1000, 39403221/1000000, 430665762687437671/8000000000000000, 7050910126690464534439/1600000000000000000000, 36581397952003060978750265459/6400000000000000000000000000` |
| `k3` | `6273/1000, 5673/80, 15577207009619/40000000000, 521438754476275525694439/1600000000000000000000, 2705318638637477633172900225459/6400000000000000000000000000` |
| `k4` | `740591/200000, 3027989907/200000000, 848769143798535071/8000000000000000, 24123381216156042851/40000000000000000, 1356611671575333564265934721/3200000000000000000000000` |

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
| `k1` | `7586003/16000000, 7909681/6400000, 2526105247/1638400000, 234485/131072, 25434617459/13107200000, 827982870607/419430400000, 3164009/1600000, 282553659/256000000, 1901737/4000000` |
| `k2` | `191660953/256000000, 116749721091/262144000000, 12945803/65536000, 11142510949/262144000000, 69297857737/8388608000000, 715289653873/268435456000000, 38972064249/16777216000000, 155279/32000000, 5665591/6400000` |
| `k3` | `39467189/256000000, 39691333/256000000, 58303976591/262144000000, 26291831/65536000, 172152481609/262144000000, 6725269174237/8388608000000, 235203056798053/268435456000000, 30435459/32000000, 1` |
| `k4` | `2811819/4000000, 23131129201/13107200000, 12987059/8192000, 8692059463/6553600000, 247592152391/209715200000, 7422600891367/6710886400000, 33/32, 71161119/256000000, 70629199/256000000` |

Global strict compactified lower bound:

```text
38972064249/16777216000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient multi-index: (1,1,1,1,1,1)
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
frequency-slab coefficient index: 1
value: 38972064249/16777216000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, Bernstein coefficient,
rank-106 selector replay, or subdivision to record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed
`N52` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[2811819/4000000, 140591/200000]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[259409/200000, 5188181/4000000]` | `F_i(0) >= 259409/200000 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

### Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h5=G=9409/200000` belongs first to the prior
  mixed-shell closure through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N52` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by adjacent-cell and prior-shell priority conventions, not
  claimed as new raw interior by this packet.
- The high-threshold faces `h3=G=9409/200000` and
  `h4=G=9409/200000` are certificate faces only because raw `N52` ownership
  has `h3,h4<G`.
- The upper face `h5=E=188181/4000000` is certified by this closed-box
  calculation but is not used to claim any shell-level closure.
- The raw owned part is `h5>9409/200000`, `h2<23/1000`,
  `23/1000<h1<9409/200000`, and `h3,h4<9409/200000` inside the displayed
  closed box.

Checksum:

```text
cell: N52 only
shell: [9409/200000,188181/4000000]
closed pattern: (Mid,Lo,NotHi,NotHi,Hi)
closed box:
  [H,G] x [0,H] x [0,G] x [0,G] x [G,E]
newly_certified_cells: N52
selector: (s+1)^5
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
selected_BND24_whole_closed_cell: no
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
shell_closed_by_this_packet: no
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N52_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,9409/200000],
h2 in [0,23/1000],
h3,h4 in [0,9409/200000],
h5 in [9409/200000,188181/4000000],
closed-box pattern (Mid,Lo,NotHi,NotHi,Hi),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices, including `t=0` and infinity.

- Local/non-terminal status:
  - This certificate covers only the single selected `N52` mixed-collar cell
    in the declared shell.
  - It is not a full `[9409/200000,188181/4000000]` mixed-shell batch, not a
    full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem
    proof, not a counterexample, not an obstruction, and not branch
    exhaustion.

- Remaining proof obligations:
  - Other active deterministic mixed-collar cells in the shell
    `[9409/200000,188181/4000000]`.
  - Higher mixed-below-alpha shells.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete top-level `BND_(2,4)` coverage.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

## Recommendation

PASS_AUDIT for the declared local `N52` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N52_certificate_1.md
