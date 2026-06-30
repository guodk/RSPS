# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, including the active rank-193 `N45` dispatch
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell format and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N34_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N42_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`
- Prior same-role packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N45_certificate_1.md`
- Context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_next_shell_batch_after_N31_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_bnd24_current_shell_batch_1.md`
- Replay template read for implementation comparison only: `/tmp/rspr_bnd24_cert.py`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected `BND_(2,4)` mixed collar `N45`, consistent with the active rank-193 entry in `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N45_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000 = 18818/400000
cell N45 closed box:
  h1,h2,h3 in [H,G], h4 in [G,E], h5 in [0,H]
closed box pattern:
  (Mid,Mid,Mid,Hi,Lo)
raw ownership:
  h4 > G, h5 < H, H < h1,h2,h3 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = 23/1000 + (9617/400000) x2
h3 = 23/1000 + (9617/400000) x3
h4 = 18817/400000 + (1/400000) x4
   = (18817+x4)/400000
h5 = (23/1000) x5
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
closed ambient `N45` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Constraints:
- Selected-leaf placement is checked on the full closed height box by exact
  tensor-Bernstein ranges for `S_11,...,S_15,S_21,S_22,S_23,S_24`.
- Hurwitz stability is checked for all four accepted Kharitonov vertices by
  exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`.
- Strict all-frequency positivity is checked for the same fixed numerator on
  all four accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.

Boundary cases:
- All height faces of the closed `N45` box are included.
- The overlap faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, `h3=G`,
  `h4=G`, and `h5=H` are certified but not newly owned raw interiors.
- The upper shell face `h4=E`, the zero face `h5=0`, the endpoint `t=0`, and
  compactified infinity are included in the ledgers below.

## Exhaustiveness
Argument:
- This packet certifies the single local `N45` cell only.
- The certificate is on the full closed ambient `N45` box.
- The selected-leaf ledger has strictly positive lower bounds for all earlier
  priority tests and a strictly negative upper bound for `S_24`. Therefore
  the whole closed ambient `N45` box lies in the selected `BND_(2,4)` leaf
  under the stated first-high/first-low convention.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Thus the all-frequency replay is exhausted by the 32 height
  corners and exact univariate Bernstein coefficients on each declared
  compactified-frequency slab.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N45` box and overlap convention.
- Other active deterministic mixed cells in the shell
  `[18817/400000,9409/200000]`, higher mixed-below-alpha shells,
  off-chart or non-`BND_(2,4)` residuals, other top-level leaves, the full
  46-leaf atlas, final assembly, and the original fifth-order target remain
  open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- No script, table, route, proof, status, or log file was written by the replay.

Representative checks:
- The selected-leaf ledger puts the full closed ambient `N45` box in
  `BND_(2,4)`.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified Bernstein
  lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, `hat F_i(u;x)` is affine in the height variables, so checking
  all 32 height corners with exact univariate Bernstein coefficients on the
  listed `u`-slabs exhausts the full closed height-frequency box.
- Numerical roots, sampled plots, floating SDP, solver status, WSPR-only
  evidence, adaptive selector evidence, no-common-selector claims, and
  obstruction evidence are not used.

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
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[12789446209/200000000, 12950530959/200000000]` |
| `S_13` | `[22968682232182364513/32000000000000000, 58169321762855303/80000000000000]` |
| `S_14` | `[5732979249280908609342591/3200000000000000000000, 58648413403827239668249/32000000000000000000]` |
| `S_15` | `[1587733856164212127215468157/3200000000000000000000000, 70233502136141888440649/128000000000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[14455560959/200000000, 14592603209/200000000]` |
| `S_23` | `[2090844355284120511/32000000000000000, 14108127762607/200000000000]` |
| `S_24` | `[-269377211688851135671801/6400000000000000000000, -442919207860724081/80000000000000000]` |

Strict raw-owned selected witness:

```text
h=(7/200, 7/200, 7/200, 7527/160000, 0)
```

has `23/1000<h1,h2,h3<18817/400000`,
`18817/400000<h4<9409/200000`, and `h5<23/1000`, with

```text
S_24(k2) = -9570817658581921/512000000000000 < 0.
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N45` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 13530037709/400000000, 24051854608902364513/64000000000000000, 6935844627093180809442591/6400000000000000000000, 5084944993089789499936763657/6400000000000000000000000` |
| `k2` | `6273/1000, 15710160959/400000000, 3354160599386320511/64000000000000000, 66965772905780915428199/12800000000000000000000, 85247428909059105340097327/12800000000000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 62729867718011/160000000000, 4427729198743771426228199/12800000000000000000000, 5636499270000821025588497327/12800000000000000000000000` |
| `k4` | `1481183/400000, 2408150779489/160000000000, 3364213457431987399/32000000000000000, 15237528689341979211918479/25600000000000000000000, 11106446627679666271343985033/25600000000000000000000000` |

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
| `k1` | `3841093/8000000, 31184587/25600000, 1601373047/1048576000, 58361811/32768000, 50869689229/26214400000, 66346204209/33554432000, 6346417/3200000, 28404247/25600000, 30408613/64000000` |
| `k2` | `19622749/25600000, 2397558477/5242880000, 33480337/163840000, 1200838483/26214400000, 1652440651/167772160000, 92325524959/26843545600000, 2966839539/1048576000000, 15531/3200000, 22584593/25600000` |
| `k3` | `4169871/25600000, 4199983/25600000, 1212084627/5242880000, 13459403/32768000, 3502095689/5242880000, 136460880901/167772160000, 23835547042513/26843545600000, 3081183/3200000, 1` |
| `k4` | `727/1000, 1838467817/1048576000, 257992377/163840000, 34560049267/26214400000, 39384516159/33554432000, 29518413218863/26843545600000, 656153/640000, 7039189/25600000, 35045417/128000000` |

Global strict compactified lower bound:

```text
2966839539/1048576000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 2966839539/1048576000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, Bernstein coefficient,
rank-106 selector replay, or subdivision ledger to record.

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
- The lower shared high face `h4=G=18817/400000` belongs first to the prior
  mixed-shell summary through `[1881/40000,18817/400000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h5=H=23/1000` is not raw `N45` ownership. It
  belongs to adjacent deterministic mixed cells or all-large/lower-priority
  coverage under the first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, and
  `h3=G` are certified faces only. They are assigned by adjacent-cell and
  prior-shell priority conventions, not claimed as new raw interior by this
  packet.
- The raw owned part is `h4>18817/400000`, `h5<23/1000`, and
  `23/1000<h1,h2,h3<18817/400000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E`, `h5=0`, or threshold faces is harmless under the stated
  priority convention.

Checksum:

```text
rank_193_cell: N45 only
newly_certified_cells: N45
selector: (s+1)^5
selected_BND24_whole_closed_cell: yes
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:

```text
BND24_MIXED_COLLAR_18817_400000_9409_200000_N45_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2,h3 in [23/1000,18817/400000],
h4 in [18817/400000,9409/200000],
h5 in [0,23/1000],
closed-box pattern (Mid,Mid,Mid,Hi,Lo),
accepted deterministic first-high/first-low overlap convention,
```

the full closed ambient cell is selected by `BND_(2,4)`. On the full closed
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this certificate covers only the single selected
`N45` mixed-collar cell in the declared shell. It is not a full
`[18817/400000,9409/200000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[18817/400000,9409/200000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, full atlas
assembly, and any terminal proof or obstruction for the original fifth-order
interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N45` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N45_certificate_1.md
