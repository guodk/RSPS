PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_23_500_47_1000_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

The file `memory.md` was not present at the RSPR workspace root; the
project-level memory file above was read.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-139 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 47/1000
E = 1881/40000
cell N15 closed box:
  h1 in [G,E], h2,h3,h4 in [H,E], h5 in [0,H]
raw ownership:
  h1 > G, h5 < H, h2,h3,h4 > H
```

Normalized replay coordinates:
```text
h1 = 47/1000 + x1/40000
h2 = 23/1000 + (961/40000) x2
h3 = 23/1000 + (961/40000) x3
h4 = 23/1000 + (961/40000) x4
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
so no adaptive selector, WSPR selector, subdivision, sampled-frequency
evidence, or pairwise segment evidence is used.

## Exhaustiveness
This packet certifies the single rank-139 cell `N15` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N15 cap {S_24<=0}` and all threshold faces used for overlap closure.

The selected-leaf ledger below has `S_24<0` throughout the full closed box
and strictly positive lower bounds for all earlier priority tests. Thus the
whole closed cell is in the selected `BND_(2,4)` leaf under this convention.

Missing cases:
- NONE inside the declared closed `N15` box and overlap convention.
- Other mixed cells in the shell `[47/1000,1881/40000]`, higher shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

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
- A replay sanity check using the same formulas reproduced the prior `N12`
  values `S_11=[128119/20000,3203/500]`,
  `S_12=[1275547/20000,32021169/500000]`, and the recorded mixed-sign
  `S_24` range from `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`.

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
| `S_11` | `[128119/20000, 3203/500]` |
| `S_12` | `[1278953737/20000000, 1283485343/20000000]` |
| `S_13` | `[573693049951993/800000000000, 576914272394343/800000000000]` |
| `S_14` | `[2293222370061059988479/1280000000000000000, 14673498737860599/8000000000000]` |
| `S_15` | `[635101119716506147268733/1280000000000000000000, 1754343165664920191/3200000000000000]` |
| `S_21` | `[5797/500, 231881/20000]` |
| `S_22` | `[1452235343/20000000, 1459254737/20000000]` |
| `S_23` | `[1633601531/25000000, 8901631639/125000000]` |
| `S_24` | `[-1346053078911069093/32000000000000000, -1654250313981/250000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(3761/80000, 2801/80000, 2801/80000, 2801/80000, 0),
S_24(k2) = -2462644423751957041/128000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N15` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 1353013237/40000000, 600772534691993/1600000000000, 2774371085556108808479/2560000000000000000, 2034002264466519687508233/2560000000000000000000` |
| `k2` | `6297/1000, 1578175343/40000000, 167716249823/3200000000, 335744029718930907/64000000000000000, 427402149832199044611/64000000000000000000` |
| `k3` | `6297/1000, 71380331/1000000, 3922623472161/10000000000, 22139296510832322907/64000000000000000, 28183324458289547060611/64000000000000000000` |
| `k4` | `148119/40000, 24081848161/1600000000, 6728549519177279/64000000000000, 152242339154417523/256000000000000, 27742145468415985012889/64000000000000000000` |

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
| `k1` | `192057/400000, 780337/640000, 1002113/655360, 365121/204800, 63612683/32768000, 414742323/209715200, 7933/4000, 709387/640000, 1520451/3200000` |
| `k2` | `488407/640000, 5979409/13107200, 418517/2048000, 3002641/65536000, 20674097/2097152000, 231418321/67108864000, 1488161/524288000, 389/80000, 566777/640000` |
| `k3` | `260629/1600000, 26251/160000, 3030287/13107200, 41971/102400, 218132891/327680000, 1700038817/2097152000, 296975967881/335544320000, 153579/160000, 1` |
| `k4` | `727/1000, 11495691/6553600, 3230307/2048000, 54125893/40960000, 246805851/209715200, 185006471017/167772160000, 164519/160000, 10999/40000, 438079/1600000` |

Global strict compactified lower bound:
```text
1488161/524288000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or Bernstein coefficient to record.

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
- The lower shared face `h1=G=47/1000` belongs to prior mixed/all-large
  packets. This packet certifies the face but does not claim new raw
  ownership there.
- The threshold faces `h2=H`, `h3=H`, `h4=H`, and `h5=H` belong to adjacent
  mixed cells or all-large/lower-priority coverage under the first-high /
  first-low convention. This packet certifies those faces but does not claim
  them as new raw interiors.
- The raw owned part is `h1>47/1000`, `h2,h3,h4>23/1000`, and
  `h5<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h1=E`, `h2=E`, `h3=E`, `h4=E`, or the `h5=0` boundary is
  harmless under the stated priority convention.

Checksum:
```text
rank_139_cell: N15 only
newly_certified_cells: N15
selector: (s+1)^5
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N15_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [47/1000,1881/40000],
h2,h3,h4 in [23/1000,1881/40000],
h5 in [0,23/1000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 139 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the other active deterministic mixed cells in the
shell `[47/1000,1881/40000]`, such as `N13`, `N14`, `N21`, and later cells
if the orchestration queue continues in first-high / first-low order.

## Recommendation
PASS_AUDIT for the declared local `N15` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md
