# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no workspace-local `memory.md` was present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md` active-dispatch excerpts
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- Same-shell format and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N31_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N32_certificate_1.md`
- Prior same-role packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N41_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected `BND_(2,4)` mixed collar `N41`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N41_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000
cell N41 closed box:
  h1 in [0,H], h2,h3 in [0,G], h4 in [G,E], h5 in [0,E]
closed box pattern:
  (Lo,NotHi,NotHi,Hi,Free)
raw ownership:
  h4 > G, h1 < H, h2 < G, h3 < G
```

Normalized replay coordinates:

```text
h1 = (23/1000) x1
h2 = (18817/400000) x2
h3 = (18817/400000) x3
h4 = 18817/400000 + (1/400000) x4
   = (18817+x4)/400000
h5 = (9409/200000) x5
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

The requested fixed exact-order-five selector passed on the full closed
ambient `N41` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

- Constraints:
  - All four accepted Kharitonov vertices are checked for Hurwitz positivity
    on the closed cell.
  - The fixed selector is checked by the audited `F_SPR5(t)` polynomial on
    every frequency `t>=0`.
  - The selected contribution is the subset of the closed cell satisfying the
    selected `BND_(2,4)` priority inequalities above.
- Boundary cases:
  - All height faces of the closed `N41` box are included.
  - The overlap faces `h4=G`, `h1=H`, `h2=G`, and `h3=G` are certified but not
    newly owned raw interiors.
  - The endpoint `t=0` and compactified infinity are included in the
    endpoint/infinity ledger.

## Exhaustiveness
- Argument:
  - This packet certifies the full closed ambient `N41` box. Therefore it
    certifies the selected contribution `N41 cap {S_24<=0}` as a subset.
  - The selected contribution is nonempty by the strict raw-owned selected
    witness in the selected-leaf ledger.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency check is exhausted by the 32 height
    corners and exact univariate Bernstein coefficients on the declared
    compactified-frequency slabs.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N41` box and overlap convention.
  - Other cells in the shell `[18817/400000,9409/200000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
    final assembly, and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - As a replay sanity check, the same code reproduced the prior
    `[1881/40000,18817/400000]` `N41` selected-leaf, Hurwitz, and
    all-frequency ledgers exactly before applying the same code path to this
    `N41` box.
  - No script, table, route, proof, status, or log file was written by the
    replay.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The all-frequency ledger has positive compactified Bernstein lower bounds
    on every vertex and slab.
- Reproducibility notes:
  - Bernstein coefficient lower bounds are exact rational lower bounds.
  - Numerical roots, sampled plots, floating SDP, or solver status are not
    used as evidence.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N41` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[12870783/200000, 10456451/160000]` |
| `S_13` | `[144093549898193/200000000000, 234505772474379/320000000000]` |
| `S_14` | `[35967313354610320351/20000000000000000, 238910410431914974379/128000000000000000]` |
| `S_15` | `[1796922554847430186701441/4000000000000000000000, 283100260327111110357/512000000000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[2301183/32000, 14583217/200000]` |
| `S_23` | `[5327450921456697/80000000000000, 9664847/128000]` |
| `S_24` | `[-217051746447157381/5000000000000000, 40037648511/2048000000]` |

The strict raw-owned selected witness

```text
h=(23/2000, 18817/800000, 18817/800000, 7527/160000, 9409/400000)
```

has `h4>18817/400000`, `h1<23/1000`, `h2<18817/400000`, and
`h3<18817/400000`, with

```text
S_24(k2) = -6130018216447573699701/512000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N41` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 13616183/400000, 150911049898193/400000000000, 43516373278346420351/40000000000000000, 6223821509905029621801441/8000000000000000000000` |
| `k2` | `25/4, 2501183/64000, 8471406513256697/160000000000000, 196621094068457601/40000000000000000, 51005281391204517817809/8000000000000000000000` |
| `k3` | `25/4, 565/8, 62381032295511/160000000000, 13035392528809673101/40000000000000000, 3381498140505988489457309/8000000000000000000000` |
| `k4` | `3727/1000, 6092052041/400000000, 21223056925889/200000000000, 96153759693389325569/160000000000000000, 2718142287191294819559622457/6400000000000000000000000` |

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
| `k1` | `3793003/8000000, 31074187/25600000, 1595220087/1048576000, 58124451/32768000, 50648861629/26214400000, 66055581729/33554432000, 6318817/3200000, 14199191/12800000, 30889463/64000000` |
| `k2` | `9682157/12800000, 1472770201/3276800000, 8177713/40960000, 143525051/3276800000, 234967513/26214400000, 5081697979/1677721600000, 84972857/32768000000, 1553/320000, 22474193/25600000` |
| `k3` | `4904561/32000000, 992287/6400000, 2933721179/13107200000, 6644473/16384000, 1741321117/2621440000, 339812855833/419430400000, 11877399070409/13421772800000, 1535991/1600000, 1` |
| `k4` | `140591/200000, 1831808857/1048576000, 256888377/163840000, 34383850867/26214400000, 39171311679/33554432000, 29355178428463/26843545600000, 652473/640000, 1775017/6400000, 1779031/6400000` |

Global strict compactified lower bound:

```text
84972857/32768000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient multi-index: (1,1,1,1,1,2)
value: 84972857/32768000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N41`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 3/4]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[5/4, 259409/200000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict endpoint and infinity
ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h4=G=18817/400000` belongs first to the prior
  mixed-shell closure through `[1881/40000,18817/400000]`, all-large coverage,
  or adjacent lower-priority coverage. This packet certifies the face but does
  not claim new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N41` ownership. It belongs
  to adjacent deterministic mixed cells or all-large/lower-priority coverage
  under the deterministic first-high/first-low convention.
- The high-threshold faces `h2=G=18817/400000` and
  `h3=G=18817/400000` are not raw `N41` ownership. They are assigned to
  adjacent first-high cells or prior lower-shell/all-large coverage under the
  accepted overlap convention.
- The raw owned part is `h4>18817/400000`, `h1<23/1000`,
  `h2<18817/400000`, and `h3<18817/400000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E`, free-coordinate faces, zero faces, or threshold faces is
  harmless under the stated priority convention.

Checksum:

```text
local_packet_cell: N41 only
newly_certified_cells: N41
selector: (s+1)^5
selected_BND24_whole_closed_cell: no
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_18817_400000_9409_200000_N41_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [0,23/1000],
h2,h3 in [0,18817/400000],
h4 in [18817/400000,9409/200000],
h5 in [0,9409/200000],
closed-box pattern (Lo,NotHi,NotHi,Hi,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty, all four accepted
Kharitonov vertices are Hurwitz, and the fixed exact-order-five numerator
`(s+1)^5` satisfies `F_SPR5(t)>0` for every `t>=0` on all four vertices
throughout the closed ambient box.

Local/non-terminal status: this is a local certificate for `N41` only. It is
not a proof of the original fifth-order target, not a full mixed-shell batch,
not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not a
counterexample, not an obstruction, and not branch exhaustion.

- Remaining proof obligations: the other active and future deterministic
  mixed cells in the shell `[18817/400000,9409/200000]`, higher
  mixed-below-alpha shells, off-chart or non-`BND_(2,4)` residuals, other
  top-level leaves, and final assembly remain open.

## Recommendation

PASS_AUDIT for the declared local `N41` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` cover, the 46-leaf atlas, and the original theorem.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N41_certificate_1.md
