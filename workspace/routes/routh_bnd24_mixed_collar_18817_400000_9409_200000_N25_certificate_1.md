# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- Prior format and convention packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N15_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N21_certificate_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-185 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N25_certificate_1.md`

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
cell N25 closed box:
  h1 in [H,G], h2 in [G,E], h3,h4 in [H,E], h5 in [0,H]
raw ownership:
  h2 > G, h5 < H, h1 in (H,G), h3,h4 > H
closed box pattern:
  (Mid,Hi,NotLo,NotLo,Lo)
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = 18817/400000 + (1/400000) x2
   = (18817+x2)/400000
h3 = 23/1000 + (4809/200000) x3
h4 = 23/1000 + (4809/200000) x4
h5 = (23/1000) x5
0 <= x1,x2,x3,x4,x5 <= 1.
```

Endpoints and accepted Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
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

The requested first test succeeds. The rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

- Constraints:
  - The selected-leaf priority inequalities and four-vertex Hurwitz
    inequalities are checked on the full closed height box by exact
    tensor-Bernstein bounds.
  - All-frequency positivity is checked for the same fixed numerator on all
    four accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
  - The fixed-`b` Kharitonov bridge remains the local interval-family bridge
    for this supplied numerator after the four vertex checks.
- Boundary cases:
  - All closed height-box faces are included.
  - The lower shared high face `h2=G`, the upper shell face `h2=E`, the
    threshold faces `h1=H`, `h1=G`, `h3=H`, `h4=H`, `h5=H`, and the zero face
    `h5=0` are included.
  - The frequency endpoint `t=0` and compactified infinity are included below.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-185 cell `N25` only.
  - The selected-leaf ledger has strictly positive lower bounds for all
    earlier priority tests and a strictly negative upper bound for `S_24`.
    Hence the whole closed cell lies in the selected `BND_(2,4)` leaf under
    the accepted deterministic first-high/first-low convention.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Positivity on each height/frequency slab is certified by exact
    height-corner and univariate Bernstein coefficients on the declared
    compactified frequency intervals.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N25` box and overlap convention.
  - Other active deterministic mixed cells in the shell
    `[18817/400000,9409/200000]`, higher mixed-below-alpha shells,
    non-`BND_(2,4)` leaves, the full top-level `BND_(2,4)` cover, the 46-leaf
    atlas, final assembly, and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and
    height-corner plus univariate Bernstein bounds on the unit height box times
    each compactified frequency slab.
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The replay code path was checked against the prior
    `[1881/40000,18817/400000]` `N25` packet before applying it here.
  - No script, table, route other than this assigned output, proof, status, or
    log file was written.
- Representative checks:
  - The selected-leaf ledger certifies the whole closed cell as selected
    `BND_(2,4)`.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has strict positive compactified
    Bernstein lower bounds on every accepted vertex and every frequency slab.
- Reproducibility notes:
  - The exact frequency compactification is
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)`.
  - Since the fixed selector passed, there is no fixed-selector failing
    vertex, frequency slab, Bernstein coefficient, rank-106 selector replay,
    or subdivision ledger to record.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N25` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[5130022620511/80000000000, 6475267343/100000000]` |
| `S_13` | `[230160882931793/320000000000, 14542337147521487/20000000000000]` |
| `S_14` | `[5746565399203110980562191/3200000000000000000000, 14792310983271831/8000000000000]` |
| `S_15` | `[1591692295623662947890080057/3200000000000000000000000, 44214946794964187399/80000000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[7227777343/100000000, 5812818220511/80000000000]` |
| `S_23` | `[1045416072943599153/16000000000000000, 14065657244143/200000000000]` |
| `S_24` | `[-134694321143004554827823/3200000000000000000000, -8747504961534113/1600000000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict selected witness is

```text
h=(28017/800000, 7527/160000, 14009/400000, 14009/400000, 23/2000),
S_24(k2) = -606627385316785946833757/25600000000000000000000 < 0.
```

The witness has
`23/1000<h1<18817/400000`, `h2>18817/400000`,
`h3,h4>23/1000`, and `h5<23/1000`.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N25` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 5426259220511/160000000000, 48204219154563/128000000000, 6952998463730112240662191/6400000000000000000000, 5097622462195607767031225557/6400000000000000000000000` |
| `k2` | `6273/1000, 7855077343/200000000, 1677073983112999153/32000000000000000, 33476539496295360472177/6400000000000000000000, 42615634778783993881081321/6400000000000000000000000` |
| `k3` | `6273/1000, 28492239041/400000000, 31379157861961231/80000000000000, 2213860259713138518872177/6400000000000000000000, 2818244110614825334524281321/6400000000000000000000000` |
| `k4` | `1481183/400000, 1204074449153/80000000000, 3364209747661045599/32000000000000000, 190299800961255742041/320000000000000000, 6935422417060630712962333/16000000000000000000000` |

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
| `k1` | `960273/2000000, 3898073/3200000, 25021453/16384000, 291751353/163840000, 50856360067/26214400000, 13267082787/6710886400, 6346417/3200000, 14230973/12800000, 15204303/32000000` |
| `k2` | `9782519/12800000, 299297821/655360000, 33480253/163840000, 1200822859/26214400000, 1652337019/167772160000, 92308796863/26843545600000, 593236951/209715200000, 15529/3200000, 2823073/3200000` |
| `k3` | `20849303/128000000, 4199971/25600000, 1212082053/5242880000, 33619619/81920000, 1749713851/2621440000, 68203433987/83886080000, 11915417619263/13421772800000, 1540591/1600000, 1` |
| `k4` | `727/1000, 367566619/209715200, 16124523/10240000, 270000347/204800000, 1230765867/1048576000, 922450176233/838860800000, 820191/800000, 7039177/25600000, 7009073/25600000` |

Global strict compactified lower bound:

```text
593236951/209715200000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient multi-index: (2,1,1,1,1,1)
value: 593236951/209715200000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N25` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[727/1000, 3/4]` | `F_i(0) >= 727/1000 > 0` |
| `k2,k3` | `[5/4, 1273/1000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h2=G=18817/400000` belongs first to the prior
  mixed-shell closure through `[1881/40000,18817/400000]`, all-large coverage,
  or adjacent lower-priority coverage. This packet certifies the face but does
  not claim new raw ownership there.
- The threshold faces `h1=H`, `h1=G`, `h3=H`, `h4=H`, and `h5=H` belong to
  adjacent mixed cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention. This packet certifies those
  faces but does not claim them as new raw interiors.
- The raw owned part is `h2>18817/400000`, `h5<23/1000`,
  `23/1000<h1<18817/400000`, and `h3,h4>23/1000` inside the displayed closed
  box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h2=E`, `h3=E`, `h4=E`, or the `h5=0` boundary is harmless under
  the stated priority convention.

Checksum:

```text
rank_185_cell: N25 only
newly_certified_cells: N25
selector: (s+1)^5
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_18817_400000_9409_200000_N25_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,18817/400000],
h2 in [18817/400000,9409/200000],
h3,h4 in [23/1000,9409/200000],
h5 in [0,23/1000],
closed-box pattern (Mid,Hi,NotLo,NotLo,Lo),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact-order-five numerator `(s+1)^5` satisfies strict
all-frequency `F_SPR5(t)>0`, including `t=0` and infinity.

- Remaining proof obligations:
  - Other active deterministic mixed cells in the shell
    `[18817/400000,9409/200000]`.
  - Higher mixed-below-alpha shells.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N25` mixed-collar cell in the declared shell. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

## Recommendation

PASS_AUDIT for the declared local `N25` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N25_certificate_1.md
