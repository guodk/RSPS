# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, including the active rank-196 `N53` dispatch.
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Current-shell context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`.
- Prior same-role calibration packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N53_certificate_1.md`.
- Prior mixed-shell checksum context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_summary_1.md`.
- All-large selector context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch, consistent with `STATUS.md` rank 196 and scoped by `sketch/target_contract.md`.
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N53_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000
cell N53 closed box:
  h1,h2 in [H,G], h3 in [0,H], h4 in [0,G], h5 in [G,E]
closed box pattern:
  (Mid,Mid,Lo,NotHi,Hi)
raw ownership:
  h5 > G, h3 < H, H < h1 < G, H < h2 < G, h4 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = 23/1000 + (9617/400000) x2
h3 = (23/1000) x3
h4 = (18817/400000) x4
h5 = 18817/400000 + (1/400000) x5
   = (18817+x5)/400000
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

The requested fixed exact-order-five selector passes on the full closed
ambient `N53` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Boundary cases:
- All height faces of the closed `N53` box are included in the certificate.
- The overlap faces `h5=G`, `h3=H`, `h1=H`, `h1=G`, `h2=H`, `h2=G`, and
  `h4=G` are certified but not newly owned.
- The frequency endpoint `t=0` and compactified infinity are included in the
  endpoint/infinity ledger below.

## Exhaustiveness
Argument:
- This packet certifies the single rank-196 cell `N53` only.
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and a strict negative upper bound for `S_24`; hence the full
  closed ambient `N53` box lies in the selected `BND_(2,4)` leaf under the
  accepted deterministic first-high/first-low convention.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Thus the all-frequency replay is exhausted by the 32 height
  corners and exact univariate Bernstein coefficients on the listed
  compactified-frequency slabs.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N53` box and overlap convention.
- Other cells in the shell `[18817/400000,9409/200000]`, higher
  mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
  `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the original
  fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- No numerical root finder, floating SDP, sampled-frequency check,
  adaptive selector, no-common-selector claim, or subdivision evidence is
  used.

Representative checks:
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and a strict negative upper bound for `S_24`.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified
  Bernstein lower bounds on every vertex and slab.

Reproducibility notes:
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

The table gives exact tensor-Bernstein ranges on the full closed `N53` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[12799063209/200000000, 12959730959/200000000]` |
| `S_13` | `[228895392213689/320000000000, 580558926181/800000000]` |
| `S_14` | `[23367935061390440085538879/12800000000000000000000, 30083563142063686977727/16000000000000000000]` |
| `S_15` | `[1143485274540709362139455957489/2560000000000000000000000000, 5869950373477946243612322033/12800000000000000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[14446360959/200000000, 14582986209/200000000]` |
| `S_23` | `[2159820243676454287/32000000000000000, 7603620807/100000000]` |
| `S_24` | `[-110886099596088443905431/2560000000000000000000, -429517752480189/200000000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is

```text
h=(7/200, 7/200, 23/2000, 18817/800000, 9409/200000)
```

which has `23/1000<h1,h2<18817/400000`, `h3<23/1000`,
`h4<18817/400000`, `h5>18817/400000`, and

```text
S_24(k2) = -288691522732093761/12800000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N53` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 13539654709/400000000, 239734475980889/640000000000, 28170881234352208988138879/25600000000000000000000, 3960575946218444234745343857489/5120000000000000000000000000` |
| `k2` | `6273/1000, 15700960959/400000000, 3422367127778654287/64000000000000000, 26008625816129727574569/5120000000000000000000, 6746871614336396500391369721/1024000000000000000000000000` |
| `k3` | `6273/1000, 71056779/1000000, 784070742871/2000000000, 1697201135241933869334569/5120000000000000000000, 440269249291974823110211209721/1024000000000000000000000000` |
| `k4` | `1481183/400000, 2411997579489/160000000000, 6718940323798155487/64000000000000000, 15279431228186682670898879/25600000000000000000000, 1074075562223525741490640985153/2560000000000000000000000000` |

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
| `k1` | `30421/64000, 6321971/5120000, 40404438313/26214400000, 11727557/6553600, 50913850267/26214400000, 1657900842391/838860800000, 6337217/3200000, 28367029/25600000, 30456699/64000000` |
| `k2` | `19280263/25600000, 11798188773/26214400000, 32999377/163840000, 1171229743/26214400000, 7867430411/838860800000, 86647535587/26843545600000, 2841222739/1048576000000, 15531/3200000, 22575813/25600000` |
| `k3` | `3973671/25600000, 4026859/25600000, 5927743973/26214400000, 13306757/32768000, 17363501839/26214400000, 677422950011/838860800000, 23678037883123/26843545600000, 612473/640000, 1` |
| `k4` | `140591/200000, 46274883113/26214400000, 259654517/163840000, 34721578171/26214400000, 988345322791/838860800000, 29617510737823/26843545600000, 3290383/3200000, 282337/1024000, 35180057/128000000` |

Global strict compactified lower bound:

```text
2841222739/1048576000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 2841222739/1048576000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N53`
box:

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

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h5=G=18817/400000` belongs first to the prior
  mixed-shell summary through `[1881/40000,18817/400000]`, same-shell adjacent
  coverage, or lower-priority closure under the accepted deterministic
  first-high/first-low convention. This packet certifies the face but does
  not claim new raw ownership there.
- The low-threshold face `h3=H=23/1000` is not raw `N53` ownership. It
  belongs to adjacent first-low cells, all-large packets, or lower-priority
  coverage under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority,
  not claimed as new raw interior by this packet.
- The high-excluded face `h4=G=18817/400000` is certified but not raw `N53`
  ownership. It is assigned by adjacent-cell and prior-shell priority.
- The raw owned part is `h5>18817/400000`, `h3<23/1000`,
  `23/1000<h1<18817/400000`, `23/1000<h2<18817/400000`, and
  `h4<18817/400000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E=9409/200000`, `h4=0`, or other threshold faces is harmless
  under the stated priority convention.

Checksum:

```text
rank_196_cell: N53 only
newly_certified_cells: N53
selected_BND24_whole_closed_cell: yes
selector: (s+1)^5
rank_106_all_large_selector_used: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:

```text
BND24_MIXED_COLLAR_18817_400000_9409_200000_N53_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2 in [23/1000,18817/400000],
h3 in [0,23/1000],
h4 in [0,18817/400000],
h5 in [18817/400000,9409/200000],
closed-box pattern (Mid,Mid,Lo,NotHi,Hi),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 196 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

Remaining proof obligations: other active deterministic mixed cells in the
shell `[18817/400000,9409/200000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, global atlas assembly, and the final bridge to the
original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N53` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, final
assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N53_certificate_1.md
