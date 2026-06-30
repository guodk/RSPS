# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Prior format and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_summary_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-201 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N14_certificate_1.md`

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
cell N14 closed box:
  h1 in [G,E], h2,h3 in [H,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h1 > G, h2 > H, h3 > H, h4 < H
closed box pattern:
  (Hi,NotLo,NotLo,Lo,Free)
```

Normalized replay coordinates:
```text
h1 = 9409/200000 + x1/4000000
h2 = 23/1000 + (96181/4000000) x2
h3 = 23/1000 + (96181/4000000) x3
h4 = (23/1000) x4
h5 = (188181/4000000) x5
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

The requested first test succeeds. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and subdivision were not used.

Boundary cases included: all height-box faces, the lower face `h1=G`, the
upper shell face `h1=E`, the threshold faces `h2=H`, `h3=H`, `h4=H`, all
zero/free faces, `t=0`, and compactified infinity.

## Exhaustiveness
This packet certifies the single rank-201 cell `N14` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N14 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables. Strict positivity on each
height/frequency slab is certified by exact tensor-Bernstein lower bounds on
the full unit height box and the stated compactified frequency interval. The
selected-leaf and Hurwitz ledgers are exact tensor-Bernstein ranges for the
displayed determinant formulas on the declared closed box.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

Missing cases:
- NONE inside the declared closed `N14` box and overlap convention.
- Other cells in the shell `[9409/200000,188181/4000000]`, higher shells,
  non-`BND_(2,4)` leaves, the full top-level `BND_(2,4)` cover, the 46-leaf
  atlas, final assembly, and the original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run through `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- No script, table, route other than this assigned output, proof, status, or
  log file was written.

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
| `S_11` | `[12811819/2000000, 640591/100000]` |
| `S_12` | `[127894318837/2000000000, 25669333154971/400000000000]` |
| `S_13` | `[4584335871272729/6400000000000, 1152760758313210437751/1600000000000000000]` |
| `S_14` | `[14461094462819793786931/8000000000000000000, 11960787728621915949434180931/6400000000000000000000000]` |
| `S_15` | `[7210985701498450761581275489/16000000000000000000000000, 3532827398919601193253/6400000000000000000]` |
| `S_21` | `[1159409/100000, 23188181/2000000]` |
| `S_22` | `[29044855154971/400000000000, 145926119837/2000000000]` |
| `S_23` | `[2151847175866927121741/32000000000000000000, 7333760822087/100000000000]` |
| `S_24` | `[-5711740283449313702505343121/128000000000000000000000000, 1520032027117/1600000000000]` |

Owned strict selected witness:
```text
h=(376361/8000000, 188181/4000000, 188181/4000000, 0, 0)
```
has `h1>9409/200000`, `h2>23/1000`, `h3>23/1000`, `h4<23/1000`, and
```text
S_24(k2) = -2069058152963882141511/128000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N14` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `14811819/4000000, 135300228337/4000000000, 4800970126211929/12800000000000, 17465617427951889663431/16000000000000000000, 24975994161508504139443275489/32000000000000000000000000` |
| `k2` | `1259409/200000, 31563673154971/800000000000, 3415163609689405121741/64000000000000000000, 1156506432639584540976656879/256000000000000000000000000, 6000164700198472363388812663147099/1024000000000000000000000000000000` |
| `k3` | `1259409/200000, 14276178907/200000000, 313080945919188783/800000000000000, 84868816201342670546848656879/256000000000000000000000000, 440314779708298217820419811495147099/1024000000000000000000000000000000` |
| `k4` | `14811819/4000000, 240814543088761/16000000000000, 6743812872794069/64000000000000, 152106428089631375701223/256000000000000000000, 429982232530479270094975946636984901/1024000000000000000000000000000000` |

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
| `k1` | `19205457/40000000, 312999997/256000000, 3209093853/2097152000, 29195961/16384000, 25416458411/13107200000, 33135613407/16777216000, 3168609/1600000, 283381647/256000000, 304181683/640000000` |
| `k2` | `191936941/256000000, 116876204371/262144000000, 162111013/819200000, 5637896213/131072000000, 35997458501/4194304000000, 381147887237/134217728000000, 6463668783/2621440000000, 38819/8000000, 226999991/256000000` |
| `k3` | `20134199/128000000, 100570633/640000000, 7307831937/32768000000, 131624731/327680000, 172598754457/262144000000, 6744623094877/8388608000000, 235900344499141/268435456000000, 30527457/32000000, 1` |
| `k4` | `2811819/4000000, 919100561/524288000, 2585694471/1638400000, 347006206189/262144000000, 15832285641/13421772800, 296786659991473/268435456000000, 32999999/32000000, 35292009/128000000, 175322597/640000000` |

Global strict compactified lower bound:
```text
6463668783/2621440000000 > 0.
```

Focused replay located this lower bound at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index: (1,1,1,1,1,1)
degree vector: (1,1,1,1,1,5)
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N14`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[2811819/4000000, 3/4]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[5/4, 5188181/4000000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h1=G=9409/200000` belongs to the prior
  `[18817/400000,9409/200000]` mixed-shell closure or adjacent lower-priority
  coverage. This packet certifies the face but does not claim new raw
  ownership there.
- The threshold faces `h2=H=23/1000`, `h3=H=23/1000`, and
  `h4=H=23/1000` are certificate faces, not new raw ownership. They are
  assigned by the deterministic first-high/first-low mixed-cell overlap
  convention to all-large coverage or adjacent deterministic mixed cells.
- The raw owned part is `h1>9409/200000`, `h2>23/1000`,
  `h3>23/1000`, and `h4<23/1000` inside the displayed closed box.
- The upper shell face `h1=E=188181/4000000` is included in this shell under
  the lower-face-to-prior convention for future higher shells.
- Certification is on the full closed box for convenience, so adjacent-cell
  threshold overlaps, free-coordinate faces, and `h5` faces are harmless
  under the stated priority convention.

Checksum:
```text
rank_201_cell: N14 only
newly_certified_cells: N14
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
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N14_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [9409/200000,188181/4000000],
h2,h3 in [23/1000,188181/4000000],
h4 in [0,23/1000],
h5 in [0,188181/4000000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 201 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the other deterministic mixed cells in the shell
`[9409/200000,188181/4000000]`, respecting the active queue and overlap
priorities.

## Recommendation
PASS_AUDIT for the declared local `N14` mixed-collar cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N14_certificate_1.md
