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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N15_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_summary_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-202 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N15_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N15 closed box:
  h1 in [G,E], h2,h3,h4 in [H,E], h5 in [0,H]
raw ownership:
  h1 > G, h5 < H, h2,h3,h4 > H
```

Normalized replay coordinates:
```text
h1 = 9409/200000 + (1/4000000) x1
h2 = 23/1000 + (96181/4000000) x2
h3 = 23/1000 + (96181/4000000) x3
h4 = 23/1000 + (96181/4000000) x4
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
so the exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

## Exhaustiveness
This packet certifies the single rank-202 cell `N15` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N15 cap {S_24<=0}` and all threshold faces used for overlap closure.

The selected-leaf ledger below has `S_24<0` throughout the full closed box and
strictly positive lower bounds for all earlier priority tests. Thus the whole
closed cell is in the selected `BND_(2,4)` leaf under this convention.

Missing cases:
- NONE inside the declared closed `N15` box and overlap convention.
- Other mixed cells in the shell `[9409/200000,188181/4000000]`, higher
  mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
  final assembly, and the original fifth-order target remain open.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check using the same formulas reproduced the previous
  `[18817/400000,9409/200000]` `N15` selected-leaf, Hurwitz, all-frequency,
  endpoint, and witness values exactly.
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
| `S_11` | `[12811819/2000000, 640591/100000]` |
| `S_12` | `[127894318837/2000000000, 25669333154971/400000000000]` |
| `S_13` | `[5736890424242191753/8000000000000000, 1153815815849035954971/1600000000000000000]` |
| `S_14` | `[229318935919050687813139484879/128000000000000000000000000, 1173866464010124640983/640000000000000000]` |
| `S_15` | `[63509290269948705758653077067533/128000000000000000000000000000, 3508645937232507587184727/6400000000000000000000]` |
| `S_21` | `[1159409/100000, 23188181/2000000]` |
| `S_22` | `[29044855154971/400000000000, 145926119837/2000000000]` |
| `S_23` | `[130676604566173/2000000000000, 1424215049892487/20000000000000]` |
| `S_24` | `[-1346985611786362415870793/32000000000000000000000, -132678718344222549/20000000000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(376361/8000000, 280181/8000000, 280181/8000000, 280181/8000000, 23/2000),
S_24(k2) = -2494597685718141813463781889/102400000000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N15` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `14811819/4000000, 135300228337/4000000000, 6007683242916191753/16000000000000000, 277433505656898780080621484879/256000000000000000000000000, 203397594829307088486963819507033/256000000000000000000000000000` |
| `k2` | `1259409/200000, 31563673154971/800000000000, 1677071053440623/32000000000000, 334720066958260584129207/64000000000000000000000, 426098645237865723596480511/64000000000000000000000000` |
| `k3` | `1259409/200000, 14276178907/200000000, 313810556992658043/800000000000000, 22138591105291738311841207/64000000000000000000000, 28182426477036382870973856511/64000000000000000000000000` |
| `k4` | `14811819/4000000, 240814543088761/16000000000000, 6728410187179745878259/64000000000000000000, 152239639890771615701223/256000000000000000000, 27741653020661027686260996989/64000000000000000000000000` |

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
| `k1` | `19205457/40000000, 9754199/8000000, 4008457841/2621440000, 29209761/16384000, 25445148611/13107200000, 33179483607/16777216000, 3173209/1600000, 70938457/64000000, 152042751/320000000` |
| `k2` | `48840457/64000000, 1494835321/3276800000, 20925121/102400000, 18762679/409600000, 516331919/52428800000, 5768553973/1677721600000, 37071509/13107200000, 38819/8000000, 28338931/32000000` |
| `k3` | `6515401/40000000, 5249957/32000000, 378775183/1638400000, 16788157/40960000, 10906547593/16384000000, 10625169281/13107200000, 7424354285279/8388608000000, 15357819/16000000, 1` |
| `k4` | `727/1000, 919657161/524288000, 646062939/409600000, 86601581323/65536000000, 98722465707/83886080000, 74002658278723/67108864000000, 16451909/16000000, 8798957/32000000, 10951651/40000000` |

Global strict compactified lower bound:
```text
37071509/13107200000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, Bernstein coefficient, adaptive selector,
rank-106 selector, or subdivision ledger to record.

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
- The lower shared high face `h1=G=9409/200000` belongs to the prior mixed
  shell `[18817/400000,9409/200000]`. This packet certifies the face but does
  not claim new raw ownership there.
- The threshold faces `h2=H`, `h3=H`, `h4=H`, and `h5=H` belong to adjacent
  mixed cells or all-large/lower-priority coverage under the first-high /
  first-low convention. This packet certifies those faces but does not claim
  them as new raw interiors.
- The raw owned part is `h1>9409/200000`, `h2,h3,h4>23/1000`, and
  `h5<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h1=E`, `h2=E`, `h3=E`, `h4=E`, or the `h5=0` boundary is
  harmless under the stated priority convention.

Checksum:
```text
rank_202_cell: N15 only
newly_certified_cells: N15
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
Computation result:
```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N15_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [9409/200000,188181/4000000],
h2,h3,h4 in [23/1000,188181/4000000],
h5 in [0,23/1000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 202 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[9409/200000,188181/4000000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, global atlas assembly, and the final bridge to the
original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N15` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N15_certificate_1.md
