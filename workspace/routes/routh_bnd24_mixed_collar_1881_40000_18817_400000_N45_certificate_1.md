PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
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
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N45_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-172 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N45_certificate_1.md`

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
cell N45 closed box:
  h1,h2,h3 in [H,G], h4 in [G,E], h5 in [0,H]
raw ownership:
  h4 > G, h5 < H, h1,h2,h3 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = 23/1000 + (961/40000) x2
h3 = 23/1000 + (961/40000) x3
h4 = 1881/40000 + (7/400000) x4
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
```

This is a fixed exact-order-five real numerator. The fixed selector passed,
so there is no fixed-selector failing vertex, frequency slab, or Bernstein
coefficient to record. The adaptive selectors in the all-large context were
read but not used, and no exact subdivision was used.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, `h3=G`, `h4=G`, `h5=H`,
the upper shell face `h4=E`, the zero face `h5=0`, the frequency endpoint
`t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N45` box. Therefore it
  certifies the selected contribution `N45 cap {S_24<=0}` as a subset of that
  box.
- The selected-leaf ledger is stronger here: `S_24(k2)<0` on the full closed
  ambient box, while all earlier priority tests are strictly positive there.
  Thus the full closed `N45` box lies in selected leaf `BND_(2,4)`.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. The replay is exhausted by the 32 height corners and exact
  univariate Bernstein coefficients on each declared compactified-frequency
  slab.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N45` box and overlap
convention. Other active and future mixed cells in the shell
`[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and
  univariate Bernstein lower bounds at all 32 height corners on each
  compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the prior
  `routh_bnd24_mixed_collar_47_1000_1881_40000_N45_certificate_1.md`
  selected-leaf ranges and global all-frequency lower bound
  `298620139/104857600000` exactly before applying the same code path to this
  `N45` box.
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
The table gives exact tensor-Bernstein ranges on the full closed `N45` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range is strictly negative, so the whole closed ambient `N45` box is
selected by `BND_(2,4)`.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[1278953737/20000000, 1295050487/20000000]` |
| `S_13` | `[22968805605952441/32000000000000, 581691284161819/800000000000]` |
| `S_14` | `[229320737300858519948271/128000000000000000000, 58648603091699603073/32000000000000000]` |
| `S_15` | `[63509778684075087558457517/128000000000000000000000, 70233647678476699833/128000000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[1445560487/20000000, 1459254737/20000000]` |
| `S_23` | `[20909655488532873/320000000000000, 1410840321631/20000000000]` |
| `S_24` | `[-5384970757663266800759/128000000000000000000, -4424559881822089/800000000000000]` |

Strict raw-owned selected witness:
```text
h=(7/200, 7/200, 7/200, 18817/400000, 0)
```
has `h4>1881/40000`, `h5<23/1000`, and
`23/1000<h1,h2,h3<1881/40000`, with
```text
S_24(k2) = -59816270321152961/3200000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N45` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 1353013237/40000000, 24051984995552441/64000000000000, 277435639565296827348271/256000000000000000000, 203399159045473958832593017/256000000000000000000000` |
| `k2` | `6273/1000, 1571020487/40000000, 33542805856332873/640000000000000, 1342128855203307799241/256000000000000000000, 1708530032673810828433793/256000000000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 627299357589/1600000000, 88556040628042785399241/256000000000000000000, 112731839719498465813233793/256000000000000000000000` |
| `k4` | `148119/40000, 24081848161/1600000000, 67285341617105663/640000000000000, 1523775277774292641799/2560000000000000000, 1110661023684863274093433/2560000000000000000000` |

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
| `k1` | `768221/1600000, 31184617/25600000, 1601373553/1048576000, 5836179/3276800, 5086964557/2621440000, 1326922749/671088640, 634641/320000, 2840431/2560000, 30409013/64000000` |
| `k2` | `1962277/2560000, 47951553/104857600, 6696251/32768000, 1201012741/26214400000, 330718793/33554432000, 92510849593/26843545600000, 2974075973/1048576000000, 15553/3200000, 22584659/25600000` |
| `k3` | `20849837/128000000, 4200097/25600000, 242422113/1048576000, 269191/655360, 350211377/524288000, 13646135821/16777216000, 2383561476409/2684354560000, 308119/320000, 1` |
| `k4` | `727/1000, 183846697/104857600, 51598491/32768000, 34560089461/26214400000, 39384584601/33554432000, 29518474343113/26843545600000, 3280773/3200000, 7039339/25600000, 35046271/128000000` |

Global strict compactified lower bound:
```text
2974075973/1048576000000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 2974075973/1048576000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N45` box:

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
- The lower shared high face `h4=G=1881/40000` belongs first to the prior
  `[47/1000,1881/40000]` mixed-shell closure or all-large overlap coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The low-threshold face `h5=H=23/1000` is not raw `N45` ownership. It
  belongs to adjacent deterministic mixed cells or all-large/lower-priority
  coverage under the first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, and
  `h3=G` are certified faces only. They are assigned by adjacent-cell and
  prior-shell priority conventions, not claimed as new raw interior by this
  packet.
- The raw owned part is `h4>1881/40000`, `h5<23/1000`, and
  `23/1000<h1,h2,h3<1881/40000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E`, `h5=0`, or threshold faces is harmless under the stated
  priority convention.

Checksum:
```text
rank_172_cell: N45 only
newly_certified_cells: N45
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N45_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2,h3 in [23/1000,1881/40000],
h4 in [1881/40000,18817/400000],
h5 in [0,23/1000],
```
the full closed ambient cell is selected by `BND_(2,4)`. On the full closed
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 172 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
other top-level leaves, global atlas assembly, and any terminal proof or
obstruction for the original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N45` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full mixed shell, full top-level
`BND_(2,4)` leaf, full boundary-sector manifest, global 46-leaf atlas, and
the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N45_certificate_1.md
