# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, including active rank-214 dispatch
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N41_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N43_certificate_1.md`
- Prior same-role calibration packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N45_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N45_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected
  `BND_(2,4)` mixed-collar cell `N45`, consistent with rank 214 in
  `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N45_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The replay itself wrote no helper script or table file; this assigned artifact
is the only file write.

## Finite Universe
Parameters:

```text
local/non-terminal packet only
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
shell = [9409/200000,188181/4000000]
cell N45 closed box:
  h1,h2,h3 in [H,G], h4 in [G,E], h5 in [0,H]
closed box pattern:
  (Mid,Mid,Mid,Hi,Lo)
raw ownership:
  h4 > G, h5 < H, H < h1,h2,h3 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = 23/1000 + (4809/200000) x3
h4 = 9409/200000 + (1/4000000) x4
   = (188180+x4)/4000000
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

The requested fixed exact-order-five selector succeeds on the full closed
ambient `N45` box. The exact rank-106 all-large selector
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
  `h4=G`, `h4=E`, `h5=0`, and `h5=H` are certified.
- The endpoint `t=0` and compactified infinity are included in the endpoint
  and infinity ledger below.

## Exhaustiveness
Argument:
- This packet certifies the single local `N45` cell only.
- The certificate is on the full closed ambient `N45` box.
- The selected-leaf ledger has strictly positive lower bounds for all earlier
  priority tests and a strictly negative upper bound for `S_24`. Therefore
  the whole closed ambient `N45` box lies in the selected `BND_(2,4)` leaf
  under the accepted deterministic first-high/first-low convention.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Thus the all-frequency replay is exhausted by exact
  tensor-Bernstein coefficients on the unit height box and each declared
  compactified-frequency slab.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N45` box and overlap convention.
- Other cells in the shell `[9409/200000,188181/4000000]`, higher
  mixed-below-alpha shells, off-chart or non-`BND_(2,4)` residuals, the full
  top-level `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, theorem
  proof, counterexample, obstruction, and branch exhaustion remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, executed from stdin with bytecode disabled.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- Replay sanity check: the same code path reproduced the prior
  `[18817/400000,9409/200000]` `N45` packet's `S_24` range
  `[-269377211688851135671801/6400000000000000000000, -442919207860724081/80000000000000000]`
  and global all-frequency lower bound `2966839539/1048576000000` before
  substituting the present shell endpoints.
- No numerical root finder, floating SDP, sampled-frequency check, WSPR-only
  evidence, adaptive selector, or no-common-selector claim is used.

Representative checks:
- The selected-leaf ledger puts the full closed ambient `N45` box in
  `BND_(2,4)`.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified Bernstein
  lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient bounds are exact rational bounds.
- For fixed `b`, `hat F_i(u;x)` is affine in height variables, so the
  tensor-Bernstein ledger exhausts the full closed height-frequency box.
- Numerical roots, sampled plots, floating SDP, solver status, WSPR-only
  evidence, no-common-selector evidence, and obstruction evidence are not used.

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
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6394716593/100000000, 6475267343/100000000]` |
| `S_13` | `[2871083075915314929/4000000000000000, 14542337286426777/20000000000000]` |
| `S_14` | `[573297388122159885534789159/320000000000000000000000, 7331048288164741849017/4000000000000000000]` |
| `S_15` | `[158773239132916296911691139093/320000000000000000000000000, 8779185168017763828817/16000000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[7227777343/100000000, 7296305593/100000000]` |
| `S_23` | `[5227068284416970719/80000000000000000, 7054044206039/100000000000]` |
| `S_24` | `[-13469768077324645987487861/320000000000000000000000, -110746345603829049/20000000000000000]` |

Strict raw-owned selected witness:

```text
h=(7/200, 7/200, 7/200, 376361/8000000, 0)
```

has `23/1000<h1,h2,h3<9409/200000`,
`9409/200000<h4<188181/4000000`, and `h5<23/1000`, with

```text
S_24(k2) = -23927633766612773729/1280000000000000000 < 0.
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N45` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6765012093/200000000, 3006479497775314929/8000000000000000, 693583822878922541256789159/640000000000000000000000, 508494030174582149140085718593/640000000000000000000000000` |
| `k2` | `6273/1000, 7855077343/200000000, 8385359325854970719/160000000000000000, 3347296825585295450512139/640000000000000000000000, 4261108858970081108501952947/640000000000000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 15682464499469/40000000000, 221385957232637562498512139/640000000000000000000000, 281824323557147617060605952947/640000000000000000000000000` |
| `k4` | `740591/200000, 602036479281/40000000000, 16821029219833724139/160000000000000000, 952343542291667661146439/1600000000000000000000, 694151453431738295599899353/1600000000000000000000000` |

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
| `k1` | `7682183/16000000, 311845831/256000000, 16013729799/10485760000, 29180907/16384000, 25434847733/13107200000, 33173106873/16777216000, 3173209/1600000, 14202119/12800000, 304085559/640000000` |
| `k2` | `9811373/12800000, 1198777869/2621440000, 66960413/327680000, 12008138563/262144000000, 3304555871/335544320000, 922993957999/268435456000000, 29658195139/10485760000000, 155279/32000000, 225845837/256000000` |
| `k3` | `208492891/1280000000, 41999671/256000000, 484832379/2097152000, 6729691/16384000, 1751046553/2621440000, 68230406357/83886080000, 11917768684001/13421772800000, 1540591/1600000, 1` |
| `k4` | `727/1000, 919233969/524288000, 515984733/327680000, 345600437923/262144000000, 393845067903/335544320000, 295184048326159/268435456000000, 32807639/32000000, 70391677/256000000, 350452953/1280000000` |

Global strict compactified lower bound:

```text
29658195139/10485760000000 > 0.
```

Independent focused replay located the tightest all-frequency coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient multi-index: (1,1,1,1,1,2)
Bernstein degree vector: (1,1,1,1,1,5)
value: 29658195139/10485760000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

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
- The lower shared face `h4=G=9409/200000` belongs first to prior lower-shell
  or all-large/mixed coverage. This packet certifies the face but does not
  claim new raw ownership there.
- The upper shell face `h4=E=188181/4000000` is certified as a closed face but
  is not a claim of closure for any higher mixed-below-alpha shell.
- The low-threshold face `h5=H=23/1000` and the zero face `h5=0` are certified
  boundary faces; raw `N45` ownership has `h5<H`.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, and
  `h3=G` are certified faces only. They are assigned by adjacent-cell and
  prior-shell priority conventions, not claimed as new raw interior by this
  packet.
- The raw owned part is `9409/200000<h4<188181/4000000`, `h5<23/1000`, and
  `23/1000<h1,h2,h3<9409/200000` inside the displayed closed box.

Checksum:

```text
rank_214_cell: N45 only
newly_certified_cells: N45
selector: (s+1)^5
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
rank_106_all_large_selector_uses: 0
top_level_BND24_full_cover_delta: 0
global_46_leaf_full_certified_delta: 0
theorem_proof_delta: 0
counterexample_or_obstruction_delta: 0
branch_exhaustion_delta: 0
local_status: PASS_AUDIT for this single closed N45 cell only
terminal_status: non-terminal
```

## Conclusion Mapping
Computation result:
- The single closed mixed-collar cell `N45` in selected `BND_(2,4)` for shell
  `[9409/200000,188181/4000000]` is locally certified with fixed numerator
  `(s+1)^5`.

Mathematical claim supported:
- For the four accepted Kharitonov vertices attached to this one closed cell,
  the fixed exact-order-five numerator `(s+1)^5` has strict `SPR5`
  all-frequency positivity, and all four vertices are Hurwitz on the closed
  cell.
- The full closed cell lies in selected `BND_(2,4)` under the accepted
  deterministic first-high/first-low overlap convention.

Remaining proof obligations:
- This packet does not certify any other mixed-collar cell, any remaining
  shell, any off-chart or non-`BND_(2,4)` residual, the full top-level
  `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, the theorem,
  a counterexample, an obstruction, or branch exhaustion.
- Adjacent-cell and shell-level checksum closure remain separate local audit
  obligations.
- Global proof assembly and verification remain outside this computation
  audit.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N45_certificate_1.md
