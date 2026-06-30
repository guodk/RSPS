PASS_AUDIT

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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_summary_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-181 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N15_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000
cell N15 closed box:
  h1 in [G,E], h2,h3,h4 in [H,E], h5 in [0,H]
raw ownership:
  h1 > G, h5 < H, h2,h3,h4 > H
```

Normalized replay coordinates:
```text
h1 = 18817/400000 + (1/400000) x1
h2 = 23/1000 + (4809/200000) x2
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

Primary selector tested and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This is a fixed exact-order-five numerator. The fixed selector did not fail,
so the rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

## Exhaustiveness
This packet certifies the single rank-181 cell `N15` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N15 cap {S_24<=0}` and all threshold faces used for overlap closure.

The selected-leaf ledger below has `S_24<0` throughout the full closed box and
strictly positive lower bounds for all earlier priority tests. Thus the whole
closed cell is in the selected `BND_(2,4)` leaf under this convention.

Missing cases:
- NONE inside the declared closed `N15` box and overlap convention.
- Other mixed cells in the shell `[18817/400000,9409/200000]`, higher
  mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
  final assembly, and the original fifth-order target remain open.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- No numerical root finder, floating SDP, sampled-frequency check, WSPR-only
  evidence, or pairwise segment evidence is used.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N15` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 1281183/200000]` |
| `S_12` | `[6394716593/100000000, 2566935650847/40000000000]` |
| `S_13` | `[14342227297497513/20000000000000, 11538167475466000847/16000000000000000]` |
| `S_14` | `[1433243604206921285683039/800000000000000000000, 73366712520278788697/40000000000000000]` |
| `S_15` | `[396933127589950478410349853/800000000000000000000000, 17543243733769194054171/32000000000000000000]` |
| `S_21` | `[2318817/200000, 1159409/100000]` |
| `S_22` | `[2904484250847/40000000000, 7296305593/100000000]` |
| `S_23` | `[81672966727/1250000000, 5696870424642703/80000000000000]` |
| `S_24` | `[-168371762367639701117/4000000000000000000, -530639607599975581/80000000000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(7527/160000, 14009/400000, 14009/400000, 14009/400000, 23/2000),
S_24(k2) = -249453056419875805428279/10240000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N15` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6765012093/200000000, 15019209406797513/40000000000000, 1733959688356452778583039/1600000000000000000000, 1271235170739621135701869353/1600000000000000000000000` |
| `k2` | `2518817/400000, 3156365950847/80000000000, 4192680455983/80000000000, 41841588571510298883/8000000000000000000, 53264342251532610478059/8000000000000000000000` |
| `k3` | `2518817/400000, 28552345291/400000000, 62762094898534459/160000000000000, 2767324976755308426883/8000000000000000000, 3522804695409507627422059/8000000000000000000000` |
| `k4` | `740591/200000, 602036479281/40000000000, 841051488415437671/8000000000000000, 19029959151872729787/32000000000000000, 3467707387532120888119441/8000000000000000000000` |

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
| `k1` | `960273/2000000, 6242687/5120000, 320676589/209715200, 58419513/32768000, 50890288843/26214400000, 66358956351/33554432000, 6346417/3200000, 3546923/3200000, 7602139/16000000` |
| `k2` | `2442023/3200000, 149483553/327680000, 2092513/10240000, 15010181/327680000, 103267669/10485760000, 1153752533/335544320000, 7414629/2621440000, 1941/400000, 22671137/25600000` |
| `k3` | `1303081/8000000, 131249/800000, 75755063/327680000, 52463/128000, 1090654879/1638400000, 8500136149/10485760000, 1484870967949/1677721600000, 767891/800000, 1` |
| `k4` | `727/1000, 1839314113/1048576000, 258425133/163840000, 34640625259/26214400000, 7897795443/6710886400, 29601056282047/26843545600000, 3290381/3200000, 109987/400000, 2190331/8000000` |

Global strict compactified lower bound:
```text
7414629/2621440000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, Bernstein coefficient, adaptive selector,
or subdivision ledger to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N15` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[727/1000, 3/4]` | `F_i(0) >= 727/1000 > 0` |
| `k2,k3` | `[5/4, 1273/1000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h1=G=18817/400000` belongs to the prior mixed
  shell `[1881/40000,18817/400000]`. This packet certifies the face but does
  not claim new raw ownership there.
- The threshold faces `h2=H`, `h3=H`, `h4=H`, and `h5=H` belong to adjacent
  mixed cells or all-large/lower-priority coverage under the first-high /
  first-low convention. This packet certifies those faces but does not claim
  them as new raw interiors.
- The raw owned part is `h1>18817/400000`, `h2,h3,h4>23/1000`, and
  `h5<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h1=E`, `h2=E`, `h3=E`, `h4=E`, or the `h5=0` boundary is
  harmless under the stated priority convention.

Checksum:
```text
rank_181_cell: N15 only
newly_certified_cells: N15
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
BND24_MIXED_COLLAR_18817_400000_9409_200000_N15_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [18817/400000,9409/200000],
h2,h3,h4 in [23/1000,9409/200000],
h5 in [0,23/1000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 181 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[18817/400000,9409/200000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, global atlas assembly, and the final bridge to the
original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N15` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N15_certificate_1.md
