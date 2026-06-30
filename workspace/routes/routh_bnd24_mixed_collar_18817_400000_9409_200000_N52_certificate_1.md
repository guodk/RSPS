# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no workspace-local
  `memory.md` was present in `/home/gdk/guodk/RSPR/workspace`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- Same-shell context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N41_certificate_1.md`
  and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`
- Prior same-role calibration packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N52_certificate_1.md`
  and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N52_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected
  `BND_(2,4)` mixed-collar `N52`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N52_certificate_1.md`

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
cell N52 closed box:
  h1 in [H,G], h2 in [0,H], h3,h4 in [0,G], h5 in [G,E]
closed box pattern:
  (Mid,Lo,NotHi,NotHi,Hi)
raw ownership:
  h5 > G, h2 < H, H < h1 < G, h3 < G, h4 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = (23/1000) x2
h3 = (18817/400000) x3
h4 = (18817/400000) x4
h5 = 18817/400000 + (1/400000) x5
   = (18817+x5)/400000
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
  - This packet certifies the full closed ambient `N52` box. Therefore it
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
  - Other cells in the shell `[18817/400000,9409/200000]`, higher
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
    `routh_bnd24_mixed_collar_47_1000_1881_40000_N52_certificate_1.md`
    selected-leaf ranges, all four Hurwitz lower-bound rows, all-frequency
    slab lower bounds, and global lower bound
    `393092073/167772160000` exactly before substituting the requested
    endpoints.
  - No numerical root finder, sampled-frequency check, floating SDP,
    WSPR-only evidence, adaptive selector, or no-common-selector claim is used.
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
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[12755379/200000, 32309721/500000]` |
| `S_13` | `[228241301800889/320000000000, 57968545090411/80000000000]` |
| `S_14` | `[23313820367408638034498879/12800000000000000000000, 93973156562933981/50000000000000]` |
| `S_15` | `[1140735571375583727753381397489/2560000000000000000000000000, 73330141415614545875571/160000000000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[36266721/500000, 1831317/25000]` |
| `S_23` | `[2177179215263054287/32000000000000000, 7805611407/100000000]` |
| `S_24` | `[-576213565379811950821521/12800000000000000000000, 411078644811/80000000000]` |

Owned strict selected witness:

```text
h=(7/200, 23/4000, 18817/1600000, 18817/1600000, 7527/160000)
x=(4800/9617, 1/4, 1/4, 1/4, 1/2)
```

It has `h5>18817/400000`, `h2<23/1000`,
`23/1000<h1<18817/400000`, and `h3,h4<18817/400000`, with

```text
S_24(k2) = -3892435933815369999/409600000000000000 < 0.
```

At the same witness, all earlier priority tests are strictly positive:

```text
S_11=643/100,
S_12=51343361/800000,
S_13=918486134709257/1280000000000,
S_14=3799577201838756395031/2048000000000000000,
S_15=148373291616602818464641663/327680000000000000000000,
S_21=1157/100,
S_22=11670599/160000,
S_23=19266909531153/256000000000.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N52` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 26991941/800000, 239053131800889/640000000000, 28103139656770406937098879/25600000000000000000000, 3951052073495718062343269297489/5120000000000000000000000000` |
| `k2` | `6273/1000, 39403221/1000000, 3445340151983054287/64000000000000000, 112854666522158906578479/25600000000000000000000, 29275516187846719796616658911/5120000000000000000000000000` |
| `k3` | `6273/1000, 5673/80, 62308850931911/160000000000, 8343059354932777761778479/25600000000000000000000, 2164264684203756946405193458911/5120000000000000000000000000` |
| `k4` | `1481183/400000, 6055988291/400000000, 6790163008353155487/64000000000000000, 96493603129741242819/160000000000000000, 6783068009746550754341483/16000000000000000000000` |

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
| `k1` | `237063/500000, 15819353/12800000, 5052207711/3276800000, 2344849/1310720, 50869221067/26214400000, 1655965392391/838860800000, 6328017/3200000, 14127689/12800000, 3803481/8000000` |
| `k2` | `1916611/2560000, 5837495679/13107200000, 6472931/32768000, 1114277869/26214400000, 6930638441/838860800000, 71555750593/26843545600000, 19494362387/8388608000000, 15531/3200000, 11331183/12800000` |
| `k3` | `19733717/128000000, 3969157/25600000, 5830419933/26214400000, 6572971/16384000, 8607634349/13107200000, 336263765833/419430400000, 2352032439661/2684354560000, 760887/800000, 1` |
| `k4` | `140591/200000, 46262233113/26214400000, 25974107/16384000, 17384115119/13107200000, 495184249583/419430400000, 14845200947471/13421772800000, 33/32, 7116127/25600000, 7062939/25600000` |

Global strict compactified lower bound:

```text
19494362387/8388608000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 1
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 19494362387/8388608000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed
`N52` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 281183/400000]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[518817/400000, 259409/200000]` | `F_i(0) >= 518817/400000 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

### Overlap Priority And Checksum

Overlap priority:
- The lower shared face `h5=G=18817/400000` is certified but is not claimed as
  new raw ownership by this packet.
- The low-threshold face `h2=H=23/1000` is certified but is not raw `N52`
  ownership under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only.
- The threshold faces `h3=G` and `h4=G` are certified faces only because raw
  `N52` ownership has `h3,h4<G`.
- The raw owned part is
  `h5>18817/400000`, `h2<23/1000`,
  `23/1000<h1<18817/400000`, and `h3,h4<18817/400000`
  inside the displayed closed box.

Single-cell checksum:

```text
cell label: N52
closed pattern: (Mid,Lo,NotHi,NotHi,Hi)
closed box:
  [H,G] x [0,H] x [0,G] x [0,G] x [G,E]
normalization:
  [0,1]^5 by the coordinate map displayed above
subdivision used:
  NONE
selector used:
  (s+1)^5
selected-leaf priority:
  S_11,...,S_15,S_21,S_22,S_23 have positive exact lower bounds,
  S_24 has a negative strict raw-owned witness
```

This checksum is local to `N52`. It does not close the current shell, the
full top-level `BND_(2,4)` cover, or any atlas-level cover.

## Conclusion Mapping
- Computation result:

```text
BND_2_4_MIXED_COLLAR_N52_FIXED_SELECTOR_CERT_FOUND_LOCAL
```

- Mathematical claim supported:
  - Locally, on `r=1/4`, `H=23/1000`, `G=18817/400000`,
    `E=9409/200000`, and the closed ambient `N52` box with pattern
    `(Mid,Lo,NotHi,NotHi,Hi)`, the selected `BND_(2,4)` contribution is
    nonempty and is certified by the displayed exact ledgers.
  - The four accepted Kharitonov vertices are Hurwitz on the closed cell.
  - The fixed exact-order-five numerator `(s+1)^5` gives strict all-frequency
    `SPR5` positivity on all four vertices on the closed cell.
  - With the fixed-`b` Kharitonov bridge packet, this supports the local
    interval-family step for this single cell and this supplied numerator.

- Local/non-terminal status:
  - This is a local single-cell certificate only.
  - It does not claim a full top-level `BND_(2,4)` cover, a 46-leaf atlas
    cover, theorem proof, counterexample, obstruction, or branch exhaustion.

- Remaining proof obligations:
  - Other mixed-collar cells in the shell `[18817/400000,9409/200000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, shell summaries, final
    assembly, and any terminal proof or obstruction for the original
    fifth-order interval-family target remain open outside this packet.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N52_certificate_1.md
