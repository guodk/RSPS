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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- Same-shell completed packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N15_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N21_certificate_1.md`.
- Prior same-role replay packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-183 local dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N23_certificate_1.md`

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
cell N23 closed box:
  h1 in [H,G], h2 in [G,E], h3 in [0,H], h4,h5 in [0,E]
closed box pattern:
  (Mid,Hi,Lo,Free,Free)
raw ownership:
  h2 > G, h3 < H, h1 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (9617/400000) x1
   = (9200+9617 x1)/400000
h2 = 18817/400000 + (1/400000) x2
   = (18817+x2)/400000
h3 = (23/1000) x3
h4 = (9409/200000) x4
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

Primary selector tested first and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
b0=1,b1=5,b2=10,b3=10,b4=5,b5=1.
```

The requested fixed exact-order-five selector passes on the full closed
ambient `N23` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Boundary cases included: all height-box faces, the lower shared high face
`h2=G`, the shell faces `h1=H`, `h1=G`, `h2=E`, `h3=H`, the zero/free faces,
the endpoint `t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the single rank-183 cell `N23` only.
- Certification is on the full closed ambient `N23` box. Therefore it covers
  the selected contribution `N23 cap {S_24<=0}` and all threshold faces used
  for overlap closure.
- The selected contribution is nonempty by the strict raw-ownership witness in
  the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N23` box and overlap convention.
- Other cells in the shell `[18817/400000,9409/200000]`, higher
  mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
  `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the original
  fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- As a replay sanity check, the same code reproduced the prior
  `[1881/40000,18817/400000]` `N23` selected-leaf, Hurwitz, endpoint, and
  all-frequency ledgers exactly.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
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
The table gives exact tensor-Bernstein ranges on the full closed `N23` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[5133869820511/80000000000, 6479867343/100000000]` |
| `S_13` | `[229579129985417/320000000000, 290419842409/400000000]` |
| `S_14` | `[5735072647321811795357591/3200000000000000000000, 7520892680450731720383/4000000000000000000]` |
| `S_15` | `[114635569920163549054603237543/256000000000000000000000000, 177728842212476139/320000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[7223177343/100000000, 5808971020511/80000000000]` |
| `S_23` | `[1070424118963645599/16000000000000000, 14784949527/200000000]` |
| `S_24` | `[-27722578089881219701399/640000000000000000000, 697549939565503/64000000000000]` |

Owned strict selected witness:
```text
h=(28017/800000, 9409/200000, 0, 9409/200000, 9409/200000)
```

has `h1 in (23/1000,18817/400000)`, `h2>18817/400000`, `h3<23/1000`, and
```text
S_24(k2) = -380719203577837417057381/12800000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N23` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 5430106420511/160000000000, 240446702826439/640000000000, 6939927862895377995457591/6400000000000000000000, 397051794995090377796450537543/512000000000000000000000000` |
| `k2` | `6273/1000, 7850477343/200000000, 1701697309133045599/32000000000000000, 6500964486003692278601/1280000000000000000000, 1686408696349731810299606809/256000000000000000000000000` |
| `k3` | `6273/1000, 28483039041/400000000, 157147177809557/400000000000, 424299392834443870038601/1280000000000000000000, 110067081195790249882843446809/256000000000000000000000000` |
| `k4` | `1481183/400000, 1205998049153/80000000000, 3359465361990037999/32000000000000000, 37994739378471816731/64000000000000000, 268518598936162897167022875137/640000000000000000000000000` |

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
| `k1` | `190131/400000, 3887723/3200000, 99821427/65536000, 290923353/163840000, 50699868067/26214400000, 13226881731/6710886400, 6328017/3200000, 14226791/12800000, 3807087/8000000` |
| `k2` | `9654557/12800000, 2952853037/6553600000, 32999353/163840000, 234243731/5242880000, 7866981611/838860800000, 86631887779/26843545600000, 2840592911/1048576000000, 15529/3200000, 2819623/3200000` |
| `k3` | `19868267/128000000, 4026847/25600000, 5927739573/26214400000, 33310169/81920000, 8705076953/13107200000, 339723063193/419430400000, 11875464520121/13421772800000, 1535991/1600000, 1` |
| `k4` | `140591/200000, 366497947/209715200, 8040699/5120000, 2153808301/1638400000, 2454452679/2097152000, 1839639856291/1677721600000, 817891/800000, 7058413/25600000, 35180017/128000000` |

Global strict compactified lower bound:
```text
2840592911/1048576000000 > 0.
```

Independent focused replay located the tightest all-frequency coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 2840592911/1048576000000 > 0.
```

Thus the fixed selector has no exact failing vertex, slab, or coefficient in
this cell, and `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N23`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 3/4]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[5/4, 259409/200000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h2=G=18817/400000` belongs first to the prior
  mixed-shell closure `[1881/40000,18817/400000]`, same-shell adjacent
  coverage, or lower-priority closure under the accepted deterministic
  first-high/first-low convention. This packet certifies the face but does
  not claim new raw ownership there.
- The faces `h1=H`, `h1=G`, and `h3=H` are threshold faces assigned by the
  deterministic first-high/first-low overlap convention to adjacent mixed
  cells or all-large/lower-priority coverage. This packet certifies those
  faces but does not claim them as new raw interiors.
- The raw owned part is `h2>18817/400000`, `h3<23/1000`, and
  `23/1000<h1<18817/400000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h2=E`, free-coordinate faces, or `h4,h5` faces is harmless under
  the stated priority convention.

Checksum:
```text
rank_183_cell: N23 only
newly_certified_cells: N23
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
BND24_MIXED_COLLAR_18817_400000_9409_200000_N23_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,18817/400000],
h2 in [18817/400000,9409/200000],
h3 in [0,23/1000],
h4,h5 in [0,9409/200000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 183 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[18817/400000,9409/200000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, global atlas assembly, and the final bridge to the
original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N23` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N23_certificate_1.md
