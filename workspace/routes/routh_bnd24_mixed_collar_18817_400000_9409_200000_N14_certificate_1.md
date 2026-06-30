# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-180 local dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N14_certificate_1.md`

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
cell N14 closed box:
  h1 in [G,E], h2,h3 in [H,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h1 > G, h4 < H, h2 > H, h3 > H
```

Normalized replay coordinates:
```text
h1 = 18817/400000 + (1/400000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = 23/1000 + (4809/200000) x3
h4 = (23/1000) x4
h5 = (9409/200000) x5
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
This is a fixed exact-order-five numerator. The exact rank-106 all-large
selector `s^5+255s^4+1000s^3+1000s^2+326s+9` and subdivision were not
needed. No WSPR, sampled-frequency, edge-only, pairwise, or obstruction
evidence is used.

## Exhaustiveness
This packet certifies the single rank-180 cell `N14` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N14 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

Missing cases:
- NONE inside the declared closed `N14` box and overlap convention.
- Other mixed cells in the shell `[18817/400000,9409/200000]`, higher shells,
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
- A replay sanity check reproduced the prior `N14` `S_24` range and the
  all-frequency minimum from
  `routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`
  before the new bands were substituted.
- The computation was run with `uv run python -B -`; no script, table, route,
  proof, status, or log file was written by the replay.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N14` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 1281183/200000]` |
| `S_12` | `[6394716593/100000000, 2566935650847/40000000000]` |
| `S_13` | `[286521017394101/400000000000, 5763808497778369123/8000000000000000]` |
| `S_14` | `[36152739203061924451/20000000000000000, 2990198998246244281651007/1600000000000000000000]` |
| `S_15` | `[901374318721817540174241/2000000000000000000000, 17664151131234452019/32000000000000000]` |
| `S_21` | `[2318817/200000, 1159409/100000]` |
| `S_22` | `[2904484250847/40000000000, 7296305593/100000000]` |
| `S_23` | `[268981101466212329/4000000000000000, 117340370107539/1600000000000]` |
| `S_24` | `[-35698070285016180013561/800000000000000000000, 6086080912917/6400000000000]` |

Owned strict selected witness:
```text
h=(7527/160000, 9409/200000, 9409/200000, 0, 0)
```
has `h1>18817/400000`, `h2>23/1000`, `h3>23/1000`, `h4<23/1000`, and
```text
S_24(k2) = -103448468188025967/6400000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N14` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6765012093/200000000, 300060659580101/800000000000, 43664047265760680951/40000000000000000, 3122000365682517055274241/4000000000000000000000` |
| `k2` | `2518817/400000, 3156365950847/80000000000, 426895653538112329/8000000000000000, 7228490654415052886439/1600000000000000000000, 1875135532171154454218254551/320000000000000000000000000` |
| `k3` | `2518817/400000, 28552345291/400000000, 15654043199926553/40000000000000, 530430561250927551286439/1600000000000000000000, 137598461463541865151663854551/320000000000000000000000000` |
| `k4` | `740591/200000, 602036479281/40000000000, 16859536088149/160000000000, 19013307667813329787/32000000000000000, 134369521104647621711370776049/320000000000000000000000000` |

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
| `k1` | `385071/800000, 31836937/25600000, 40639810527/26214400000, 2359061/1310720, 51231526183/26214400000, 1668150068339/838860800000, 6374853/3200000, 14154029/12800000, 7496341/16000000` |
| `k2` | `9667103/12800000, 5887879749/13107200000, 2044423/10240000, 28765213/655360000, 943484167/104857600000, 2039148439/671088640000, 42531501/16384000000, 1941/400000, 22805371/25600000` |
| `k3` | `510569/3200000, 10206153/64000000, 1476643687/6553600000, 6623893/16384000, 8670142319/13107200000, 338502090043/419430400000, 11834799670643/13421772800000, 1530973/1600000, 1` |
| `k4` | `140591/200000, 46508995277/26214400000, 261354463/163840000, 7008370013/5242880000, 998693761589/838860800000, 5988916905593/5368709120000, 665687/640000, 875087/3200000, 2161477/8000000` |

Global strict compactified lower bound:
```text
42531501/16384000000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N14` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 3/4]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[5/4, 259409/200000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h1=G=18817/400000` belongs to the prior closed
  mixed shell `[1881/40000,18817/400000]` or adjacent lower-priority coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The threshold faces `h2=H=23/1000`, `h3=H=23/1000`, and
  `h4=H=23/1000` belong to all-large coverage or adjacent deterministic
  mixed cells under the first-high/first-low convention. This packet certifies
  those faces but does not claim raw ownership there.
- The raw owned part is `h1>18817/400000`, `h2>23/1000`,
  `h3>23/1000`, and `h4<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so any future
  adjacent-cell overlap at `h1=E`, free-coordinate faces, or `h5` threshold
  faces is harmless under the stated priority convention.

Checksum:
```text
rank_180_cell: N14 only
newly_certified_cells: N14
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
BND24_MIXED_COLLAR_18817_400000_9409_200000_N14_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [18817/400000,9409/200000],
h2,h3 in [23/1000,9409/200000],
h4 in [0,23/1000],
h5 in [0,9409/200000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 180 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the other deterministic mixed cells in the shell
`[18817/400000,9409/200000]`, respecting the active queue and overlap
priorities.

## Recommendation
PASS_AUDIT for the declared local `N14` mixed-collar cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N14_certificate_1.md
