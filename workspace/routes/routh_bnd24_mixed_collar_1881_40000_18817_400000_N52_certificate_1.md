PASS_AUDIT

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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_summary_1.md`
- Same-shell completed packets through `N43`:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N34_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N43_certificate_1.md`
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role replay sanity packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N52_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-174 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N52_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N52 closed box:
  h1 in [H,G], h2 in [0,H], h3,h4 in [0,G], h5 in [G,E]
raw ownership:
  h5 > G, h2 < H, h1 in (H,G), h3,h4 < G
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = (23/1000) x2
h3 = (1881/40000) x3
h4 = (1881/40000) x4
h5 = 1881/40000 + (7/400000) x5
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
```

This is a fixed exact-order-five real numerator. The fixed selector passed,
so there is no fixed-selector failing vertex, frequency slab, or Bernstein
coefficient to record. The adaptive selectors in the all-large context were
read but not used, and no subdivision was used.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=H`, `h3=G`, `h4=G`, `h5=G`, the upper shell face
`h5=E`, the frequency endpoint `t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N52` box. Therefore it
  certifies the selected contribution `N52 cap {S_24<=0}` as a subset of that
  box.
- The selected contribution is nonempty by the strict raw-owned selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. The all-frequency replay is therefore exhausted by the 32 height
  corners and exact univariate Bernstein coefficients on each declared
  compactified-frequency slab.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N52` box and overlap
convention. Other active and future mixed cells in the shell
`[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the prior
  `routh_bnd24_mixed_collar_47_1000_1881_40000_N52_certificate_1.md`
  selected-leaf ranges, all four Hurwitz lower-bound rows, and fixed-selector
  global all-frequency lower bound `393092073/167772160000` exactly before
  applying the same code path to this `N52` box.
- No script, table, route, proof, status, or log file was written by the
  replay.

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
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[1275547/20000, 32309721/500000]` |
| `S_13` | `[11412134227479/16000000000, 579684548109/800000000]` |
| `S_14` | `[2331392892699837238079/1280000000000000000, 46986458878123817/25000000000000]` |
| `S_15` | `[228152258763494197235099457/512000000000000000000000, 91669883406551263053/200000000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[36266721/500000, 183131/2500]` |
| `S_23` | `[2177282315177279/32000000000000, 15611216541/200000000]` |
| `S_24` | `[-57594949955937277481/1280000000000000000, 4117056329/800000000]` |

Owned strict selected witness:
```text
h=(4641/160000, 23/4000, 1881/160000, 1881/160000, 75247/1600000)
```
has `h5>1881/40000`, `h2<23/1000`,
`23/1000<h1<1881/40000`, and `h3,h4<1881/40000`, with
```text
S_24(k2) = -2375476007335154126201/327680000000000000000 < 0.
```
At the same witness, the earlier priority tests are strictly positive:
```text
S_11=515359/80000,
S_12=20583401257/320000000,
S_13=1472600074332563841/2048000000000000,
S_14=609153431364687440785799/327680000000000000000,
S_15=237893137552227730238012422647/524288000000000000000000000,
S_21=924641/80000,
S_22=23314365257/320000000,
S_23=154750058597580159/2048000000000000.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N52` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 2699213/80000, 11952729227479/32000000000, 2810327498885254058079/2560000000000000000, 790221309583232805650899457/1024000000000000000000000` |
| `k2` | `6273/1000, 39403221/1000000, 3445438504777279/64000000000000, 11313961192968302519/2560000000000000000, 5869875404252235808000023/1024000000000000000000000` |
| `k3` | `6273/1000, 5673/80, 623090111859/1600000000, 834335066064391470519/2560000000000000000, 432867215970329389560256023/1024000000000000000000000` |
| `k4` | `148119/40000, 605604763/40000000, 6790232191877159/64000000000000, 964941509808865331/1600000000000000, 2713256892237979266069961/6400000000000000000000` |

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
| `k1` | `758611/1600000, 1581929/1280000, 505218823/327680000, 1172421/655360, 5086912411/2621440000, 165596295063/83886080000, 632801/320000, 28255463/25600000, 380353/800000` |
| `k2` | `19166221/25600000, 11675133687/26214400000, 1294629/6553600, 1114469443/26214400000, 6936711759/838860800000, 71746168711/26843545600000, 3910712243/1677721600000, 15553/3200000, 1133119/1280000` |
| `k3` | `3946923/25600000, 3969331/25600000, 5830583437/26214400000, 2629227/6553600, 17215416613/26214400000, 672531936009/838860800000, 23520458335921/26843545600000, 3043563/3200000, 1` |
| `k4` | `281183/400000, 4626205609/2621440000, 2597403/1638400, 1738408847/1310720000, 49518386319/41943040000, 1484519510063/1342177280000, 33/32, 7116233/25600000, 7063073/25600000` |

Global strict compactified lower bound:
```text
3910712243/1677721600000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 1
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 3910712243/1677721600000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed
`N52` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 28119/40000]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[51881/40000, 518817/400000]` | `F_i(0) >= 51881/40000 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h5=G=1881/40000` belongs first to the prior
  `[47/1000,1881/40000]` mixed-shell closure or all-large overlap coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N52` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by adjacent-cell and prior-shell priority, not claimed as new
  raw interior by this packet.
- The threshold faces `h3=G` and `h4=G` are certified faces only because raw
  `N52` ownership has `h3,h4<G`; these faces are assigned by adjacent-cell or
  prior-shell priority.
- The raw owned part is `h5>1881/40000`, `h2<23/1000`,
  `23/1000<h1<1881/40000`, and `h3,h4<1881/40000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E`, the zero faces of `h2,h3,h4`, or other threshold faces is
  harmless under the stated priority convention.

Checksum:
```text
rank_174_cell: N52 only
newly_certified_cells: N52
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N52_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,1881/40000],
h2 in [0,23/1000],
h3,h4 in [0,1881/40000],
h5 in [1881/40000,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet supports
the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 174 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha
shells, other top-level leaves, global atlas assembly, and any terminal proof
or obstruction for the original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N52` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and
the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N52_certificate_1.md
