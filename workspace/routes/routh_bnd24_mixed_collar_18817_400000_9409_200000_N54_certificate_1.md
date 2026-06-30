# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially the rank-197 local `N54` dispatch.
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Current-shell format/context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N35_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`.
- Calibration packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N54_certificate_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell task, plus the rank-197 local
  `N54` dispatch in `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N54_certificate_1.md`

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
cell N54 closed box:
  h1,h2,h3 in [H,G], h4 in [0,H], h5 in [G,E]
closed box pattern:
  (Mid,Mid,Mid,Lo,Hi)
raw ownership:
  h5 > G, h4 < H, H < h1,h2,h3 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = 23/1000 + (9617/400000) x2
h3 = 23/1000 + (9617/400000) x3
h4 = (23/1000) x4
h5 = 18817/400000 + (1/400000) x5
   = (18817+x5)/400000
0 <= x1,x2,x3,x4,x5 <= 1.
```

Endpoints and accepted Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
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

The requested first fixed exact-order-five selector succeeds on the full
closed ambient `N54` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Constraints:
- Selected-leaf placement is checked on the full closed height box by exact
  tensor-Bernstein ranges for `S_11,...,S_15,S_21,S_22,S_23,S_24`.
- Hurwitz stability is checked for all four accepted Kharitonov vertices by
  exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`.
- Strict all-frequency positivity is checked for the same fixed numerator on
  all four accepted Kharitonov vertices using the audited `F_SPR5(t)`
  encoding.

Boundary cases:
- All height faces of the closed `N54` box are included.
- The overlap faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, `h3=G`,
  `h4=H`, and `h5=G` are certified but not newly owned raw interiors.
- The lower face `h4=0`, upper shell face `h5=E`, the endpoint `t=0`, and
  compactified infinity are included in the ledgers below.

## Exhaustiveness
Argument:
- This packet certifies the single rank-197 cell `N54` only.
- Certification is on the full closed ambient `N54` box displayed above.
- The selected-leaf ledger has strictly positive lower bounds for all earlier
  priority tests and a strictly negative upper bound for `S_24`. Therefore the
  whole closed cell lies in the selected `BND_(2,4)` leaf under the stated
  deterministic first-high/first-low convention.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Positivity on each height/frequency slab is certified by exact
  tensor-Bernstein coefficients on the unit height box and the stated
  compactified frequency interval.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N54` box and overlap convention.
- Other cells in the shell `[18817/400000,9409/200000]`, higher
  mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
  `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the original
  fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The replay code was calibrated against
  `routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N54_certificate_1.md`
  and reproduced its selected-leaf ranges, four-vertex Hurwitz rows, and
  global all-frequency lower bound exactly before substituting the current
  shell endpoints.
- No script, table, route other than this assigned output, proof, status, or
  log file was written by the replay.

Representative checks:
- The selected-leaf ledger puts the full closed cell in `BND_(2,4)`.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified
  Bernstein lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient bounds are exact rational lower and upper bounds.
- No numerical root finder, floating SDP, sampled-frequency check, WSPR-only
  evidence, pairwise segment evidence, adaptive selector, or no-common-selector
  claim is used.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N54` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[12789446209/200000000, 12950530959/200000000]` |
| `S_13` | `[1146085057534901/1600000000000, 58087829736086503/80000000000000]` |
| `S_14` | `[73809376394475699369/40000000000000000, 30144589975293739526727/16000000000000000000]` |
| `S_15` | `[1442200132930048060390519/3200000000000000000000, 5881213968830301565367343033/12800000000000000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[14455560959/200000000, 14592603209/200000000]` |
| `S_23` | `[2170823802146245713/32000000000000000, 4659037619/62500000]` |
| `S_24` | `[-285567114480216206243017/6400000000000000000000, -2207636321687189/200000000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -285567114480216206243017/6400000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = -2207636321687189/200000000000000
  at x=(0,0,0,0,0).
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.
An owned strict raw-interior selected witness is

```text
h=(7/200, 7/200, 7/200, 23/2000, 7527/160000),
S_24(k2) = -17744139691729/640000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N54` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 13530037709/400000000, 1200243676370901/3200000000000, 88825037662114773619/80000000000000000, 4995204820989095781290519/6400000000000000000000` |
| `k2` | `6273/1000, 15710160959/400000000, 3434140046248445713/64000000000000000, 57846990897308365056983/12800000000000000000000, 15006030061679865671066903047/2560000000000000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 312404498863669/800000000000, 4243453978144875482256983/12800000000000000000000, 1100790153016584003976801703047/2560000000000000000000000000` |
| `k4` | `1481183/400000, 2408150779489/160000000000, 67438294674449/640000000000, 15291991961879449190898879/25600000000000000000000, 1074958524507631011955780985153/2560000000000000000000000000` |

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
| `k1` | `3841093/8000000, 3972401/3200000, 20269641869/13107200000, 11755157/6553600, 51012961867/26214400000, 1660732464391/838860800000, 6346417/3200000, 14169089/12800000, 30418231/64000000` |
| `k2` | `1919371/2560000, 5843820679/13107200000, 32422357/163840000, 1127607031/26214400000, 7200395291/838860800000, 76258405891/26843545600000, 20692736757/8388608000000, 15531/3200000, 2829033/3200000` |
| `k3` | `4026859/25600000, 20114227/128000000, 5846287983/26214400000, 6581251/16384000, 8629948949/13107200000, 337231490833/419430400000, 2359005494101/2684354560000, 763187/800000, 1` |
| `k4` | `140591/200000, 46380637113/26214400000, 65122193/40960000, 34880671/26214400, 3880741711/3276800000, 372240906113/335544320000, 8273/8000, 282337/1024000, 35064653/128000000` |

Global strict compactified lower bound:

```text
20692736757/8388608000000 > 0.
```

The global lower bound occurs at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein multi-index (x1,x2,x3,x4,x5,v): (1,1,1,1,1,1)
value: 20692736757/8388608000000 > 0.
```

Thus `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout
the closed cell. Since the fixed selector passed, there is no fixed-selector
failing vertex, frequency slab, Bernstein coefficient, rank-106 selector
replay, or subdivision to record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N54`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 281183/400000]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[518817/400000, 259409/200000]` | `F_i(0) >= 518817/400000 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h5=G=18817/400000` belongs first to the prior
  mixed-shell closure through `[1881/40000,18817/400000]`, all-large coverage,
  or adjacent lower-priority coverage. This packet certifies the face but does
  not claim new raw ownership there.
- The low-threshold face `h4=H=23/1000` is not raw `N54` ownership. It belongs
  to adjacent first-low cells, all-large coverage, or lower-priority coverage
  under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, and
  `h3=G` are certified faces only. They are assigned by adjacent-cell and
  prior-shell priority conventions, not claimed as new raw interior by this
  packet.
- The raw owned part is
  `h5>18817/400000`, `h4<23/1000`, and
  `23/1000<h1,h2,h3<18817/400000`
  inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E=9409/200000`, `h4=0`, or threshold faces is harmless under
  the stated priority convention.

Checksum:

```text
rank_197_cell: N54 only
newly_certified_cells: N54
selected_BND24_whole_closed_cell: yes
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
BND24_MIXED_COLLAR_18817_400000_9409_200000_N54_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2,h3 in [23/1000,18817/400000],
h4 in [0,23/1000],
h5 in [18817/400000,9409/200000],
```

the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 197 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

Remaining proof obligations: same-shell cells outside this packet, higher
mixed-below-alpha shells, off-chart or non-`BND_(2,4)` residuals, other
top-level leaves, global atlas coverage, and final assembly remain open unless
separately certified and verified by their responsible owners.

## Recommendation
PASS_AUDIT for the declared local `N54` mixed-collar cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N54_certificate_1.md
