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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N34_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N14_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N31_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/STATUS.md`, current rank-188 dispatch, plus the user-specified single-cell task.
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N34_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000 = 18818/400000
cell N34 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [0,H], h5 in [0,E]
closed box pattern:
  (Mid,Mid,Hi,Lo,Free)
raw ownership:
  h3 > G, h4 < H, h1,h2 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (9617/400000) x1
h2 = 23/1000 + (9617/400000) x2
h3 = 18817/400000 + (1/400000) x3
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

Primary selector tested first and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
b0=1,b1=5,b2=10,b3=10,b4=5,b5=1.
```

The requested first test succeeds on the full closed ambient `N34` box. The
exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and subdivision were not used.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=G`, `h4=H`, the upper shell face
`h3=E`, all zero/free-coordinate faces, the endpoint `t=0`, and compactified
infinity.

## Exhaustiveness
Argument:
- This packet certifies the single rank-188 cell `N34` only.
- The certificate is on the full closed ambient `N34` box. Therefore it
  certifies the selected contribution `N34 cap {S_24<=0}` even though part of
  the closed box lies outside the selected leaf.
- The selected contribution is nonempty by the strict raw-owned selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Thus the all-frequency tensor-Bernstein check is exhausted by
  the 32 height corners and exact univariate Bernstein coefficients on each
  declared compactified frequency slab.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N34` box and overlap convention.
- Other cells in the shell `[18817/400000,9409/200000]`, higher
  mixed-below-alpha shells, off-chart or non-`BND_(2,4)` residuals, other
  top-level leaves, the full 46-leaf atlas, final assembly, and the original
  fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The replay code reproduced the prior
  `[1881/40000,18817/400000]` `N34` selected-leaf, Hurwitz, endpoint, and
  all-frequency ledgers exactly before applying the same code path to this
  cell.
- No script, table, route, proof, status, or log file was written by the
  replay.

Representative checks:
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and both signs for `S_24`, with an exact strict selected
  witness.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has strict positive compactified
  Bernstein lower bounds on every accepted vertex and every frequency slab.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, `hat F_i(u;x)` is affine in the height variables, so the
  all-frequency table is equivalent to checking all 32 height corners with
  exact univariate Bernstein coefficients on the listed `u`-slabs.
- Numerical roots, floating SDP, sampled-frequency evidence, WSPR-only
  evidence, edge-only evidence, pairwise evidence, no-common-selector claims,
  and obstruction evidence are not used.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N34` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[12789445209/200000000, 12940913959/200000000]` |
| `S_13` | `[57388121172992503/80000000000000, 29057945493591231/40000000000000]` |
| `S_14` | `[579646579760890393/320000000000000, 30144596314766613723727/16000000000000000000]` |
| `S_15` | `[112887063612872523962769/250000000000000000000, 712311846046088421/1280000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[14465177959/200000000, 14592604209/200000000]` |
| `S_23` | `[1075929983121112601/16000000000000000, 29193250011441/400000000000]` |
| `S_24` | `[-285573340114078867043617/6400000000000000000000, 903609261143/1600000000000]` |

Owned strict selected witness:
```text
h=(28017/800000, 28017/800000, 9409/200000, 0, 0)
```
has `23/1000<h1,h2<18817/400000`, `h3>18817/400000`, `h4<23/1000`, and
```text
S_24(k2) = -7966442011117782073/1024000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N34` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 13530036709/400000000, 60094128714792503/160000000000000, 699991502535519893/640000000000000, 390995668015012219862769/500000000000000000000` |
| `k2` | `6273/1000, 15719777959/400000000, 1707588145172212601/32000000000000000, 57840252852603653156383/12800000000000000000000, 15004282152241061061644157647/2560000000000000000000000000` |
| `k3` | `6273/1000, 142207643/2000000, 609703698203/1562500000, 4243445812152734869956383/12800000000000000000000, 1100788034684728799880515357647/2560000000000000000000000000` |
| `k4` | `1481183/400000, 2408150379489/160000000000, 6747719262931245713/64000000000000000, 38059610700688886591/64000000000000000, 1075868787126182167462656135153/2560000000000000000000000000` |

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
| `k1` | `960273/2000000, 15678851/12800000, 1004349201/655360000, 11689923/6553600, 50855931541/26214400000, 331425726069/167772160000, 6337217/3200000, 1133527/1024000, 15209113/32000000` |
| `k2` | `19193701/25600000, 11687629863/26214400000, 16211141/81920000, 563798129/13107200000, 3600043753/419430400000, 38124628601/13421772800000, 1034496177/419430400000, 1553/320000, 11321149/12800000` |
| `k3` | `80537/512000, 20114179/128000000, 730784561/3276800000, 13162487/32768000, 138079097/209715200, 674462673881/838860800000, 23590045792321/26843545600000, 3052747/3200000, 1` |
| `k4` | `140591/200000, 9203064283/5242880000, 129428961/81920000, 17361820337/13107200000, 98986604397/83886080000, 14841999020897/13421772800000, 33/32, 3529211/12800000, 17532317/64000000` |

Global strict compactified lower bound:
```text
1034496177/419430400000 > 0.
```

The tightest row occurs for `k2` on the slab `[31/64,1/2]`, at the tensor
Bernstein coefficient index
```text
(u_index,x1,x2,x3,x4,x5)=(1,1,1,1,1,1).
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
exact failing vertex, frequency slab, Bernstein coefficient, rank-106
selector replay, or subdivision ledger to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N34` box:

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
- The lower shared high face `h3=G=18817/400000` belongs first to the prior
  `[1881/40000,18817/400000]` mixed-shell closure or all-large overlap
  coverage. This packet certifies the face but does not claim new raw
  ownership there.
- The low-threshold face `h4=H=23/1000` is not raw `N34` ownership. It
  belongs to adjacent deterministic mixed cells or all-large/lower-priority
  coverage under the first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority
  conventions, not claimed as new raw interior by this packet.
- The raw owned part is `h3>18817/400000`, `h4<23/1000`, and
  `23/1000<h1,h2<18817/400000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h3=E`, `h5=0`, `h5=E`, or other threshold faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_188_cell: N34 only
newly_certified_cells: N34
selector: (s+1)^5
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
rank_106_selector_used: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:
```text
BND24_MIXED_COLLAR_18817_400000_9409_200000_N34_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2 in [23/1000,18817/400000],
h3 in [18817/400000,9409/200000],
h4 in [0,23/1000],
h5 in [0,9409/200000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet supports
the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 188 only. It
is not a proof of the original fifth-order target, not a full
`[18817/400000,9409/200000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a counterexample, not an
obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[18817/400000,9409/200000]`, higher mixed-below-alpha
shells, off-chart or non-`BND_(2,4)` residuals, other top-level leaves, full
atlas assembly, and the final bridge to the original fifth-order
interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N34` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the full mixed shell, full top-level
`BND_(2,4)` leaf, full boundary-sector manifest, global 46-leaf atlas, and
the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N34_certificate_1.md
