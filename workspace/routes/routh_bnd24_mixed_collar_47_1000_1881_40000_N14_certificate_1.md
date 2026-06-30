PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md` (no `memory.md` was present at the RSPR workspace root)
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_23_500_47_1000_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-138 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`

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
cell N14 closed box:
  h1 in [G,E], h2,h3 in [H,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h1 > G, h4 < H, h2 > H, h3 > H
```

Normalized replay coordinates:
```text
h1 = 47/1000 + x1/40000
h2 = 23/1000 + (961/40000) x2
h3 = 23/1000 + (961/40000) x3
h4 = (23/1000) x4
h5 = (1881/40000) x5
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
This is a fixed exact-order-five numerator. The adaptive selector
`s^5+255s^4+1000s^3+1000s^2+326s+8` was read from the all-large context but
was not needed for this cell. No WSPR, sampled-frequency, edge-only, pairwise,
or obstruction evidence is used.

## Exhaustiveness
This packet certifies the single rank-138 cell `N14` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N14 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

Missing cases:
- NONE inside the declared closed `N14` box and overlap convention.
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
- A replay sanity check reproduced the rank-136 `N12` selected-leaf, Hurwitz,
  and all-frequency ledgers exactly before the `N14` bands were substituted.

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
| `S_11` | `[128119/20000, 3203/500]` |
| `S_12` | `[1278953737/20000000, 1283485343/20000000]` |
| `S_13` | `[57304610511529/80000000000, 576387175080383/800000000000]` |
| `S_14` | `[1446119315354491411/800000000000000, 59804104065285413223/32000000000000000]` |
| `S_15` | `[7211702411156393322649/16000000000000000000, 1766434017447549/3200000000000]` |
| `S_21` | `[5797/500, 231881/20000]` |
| `S_22` | `[1452235343/20000000, 1459254737/20000000]` |
| `S_23` | `[2151979680352721/32000000000000, 9167453197/125000000]` |
| `S_24` | `[-57077682225059788601/1280000000000000000, 483381071/500000000]` |

Owned strict selected witness:
```text
h=(3761/80000, 1881/40000, 1881/40000, 0, 0)
```
has `h1>47/1000`, `h2>23/1000`, `h3>23/1000`, `h4<23/1000`, and
```text
S_24(k2) = -2065649081045811/128000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N14` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 1353013237/40000000, 60012558985529/160000000000, 1746573717440487911/1600000000000000, 24976704039820990742649/32000000000000000000` |
| `k2` | `6297/1000, 1578175343/40000000, 3415294717132721/64000000000000, 11607242646394631399/2560000000000000000, 602195355737599871611519/102400000000000000000000` |
| `k3` | `6297/1000, 71380331/1000000, 3913503464091/10000000000, 848747776614587751399/2560000000000000000, 44033883398541427130331519/102400000000000000000000` |
| `k4` | `148119/40000, 24081848161/1600000000, 674393943269/6400000000, 152109121575145523/256000000000000, 43000126805782537580863401/102400000000000000000000` |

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
| `k1` | `192057/400000, 3129997/2560000, 160454361/104857600, 729897/409600, 25416383/13107200, 828387891/419430400, 15843/8000, 2833827/2560000, 3041863/6400000` |
| `k2` | `1919401/2560000, 1168796071/2621440000, 1621213/8192000, 56394293/1310720000, 360435701/41943040000, 3825678677/1342177280000, 259646997/104857600000, 389/80000, 2269991/2560000` |
| `k3` | `201359/1280000, 1005793/6400000, 9135339/40960000, 1316287/3276800, 1726014277/2621440000, 67446982777/83886080000, 2359025705281/2684354560000, 305277/320000, 1` |
| `k4` | `28119/40000, 22977467/13107200, 25856871/16384000, 3470050909/2621440000, 3958058673/3355443200, 2967857269633/2684354560000, 329999/320000, 352929/1280000, 1753277/6400000` |

Global strict compactified lower bound:
```text
259646997/104857600000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N14` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[28119/40000, 3/4]` | `F_i(0) >= 28119/40000 > 0` |
| `k2,k3` | `[5/4, 51881/40000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared face `h1=G=47/1000` belongs to prior mixed/all-large
  packets. This packet certifies the face but does not claim new raw ownership
  there.
- The threshold faces `h2=H=23/1000`, `h3=H=23/1000`, and
  `h4=H=23/1000` belong to all-large coverage or adjacent deterministic
  mixed cells under the first-high/first-low convention. This packet certifies
  those faces but does not claim raw ownership there.
- The raw owned part is `h1>47/1000`, `h2>23/1000`, `h3>23/1000`, and
  `h4<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so any future
  adjacent-cell overlap at `h1=E`, free-coordinate faces, or `h5` threshold
  faces is harmless under the stated priority convention.

Checksum:
```text
rank_138_cell: N14 only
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N14_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [47/1000,1881/40000],
h2,h3 in [23/1000,1881/40000],
h4 in [0,23/1000],
h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 138 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the other deterministic mixed cells in the shell
`[47/1000,1881/40000]`, respecting the active queue and overlap priorities.

## Recommendation
PASS_AUDIT for the declared local `N14` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md
