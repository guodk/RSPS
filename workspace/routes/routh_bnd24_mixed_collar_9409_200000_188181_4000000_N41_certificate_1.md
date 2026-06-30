# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell and prior same-role context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N32_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N41_certificate_1.md`
- All-large overlap/context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified rank-211 single-cell dispatch for selected
  `BND_(2,4)` mixed-collar cell `N41`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N41_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The replay itself wrote no script or table file; this assigned artifact is the
only write.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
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
h2 = (9409/200000) x2
h3 = (9409/200000) x3
h4 = 9409/200000 + (1/4000000) x4
   = (188180+x4)/4000000
h5 = (188181/4000000) x5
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

The requested first test succeeds on the full closed ambient `N41` box. The
exact rank-106 all-large selector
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
  - This packet certifies the single rank-211 cell `N41` only.
  - The certificate is on the full closed ambient `N41` box. Therefore it
    certifies the selected contribution `N41 cap {S_24<=0}` as a subset of
    that box.
  - The selected contribution is nonempty by the strict raw-owned witness in
    the selected-leaf ledger.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency tensor-Bernstein check exhausts the
    height box and the declared compactified-frequency slabs.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N41` box and overlap convention.
  - Other deterministic cells in the shell `[9409/200000,188181/4000000]`,
    higher mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full
    top-level `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and
    the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - As a replay sanity check, the same code reproduced the prior
    `[18817/400000,9409/200000]` `N41` selected-leaf, Hurwitz, and
    all-frequency ledgers exactly before applying the same code path to this
    `N41` box.
  - No script, table, route other than this assigned output, proof, status, or
    log file was written.
- Representative checks:
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`, with an exact strict selected
    witness.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Bernstein coefficient lower bounds are exact rational lower bounds.
  - Numerical roots, sampled plots, floating SDP, or solver status are not
    used as evidence.
  - Since the fixed selector passed, there is no fixed-selector failing
    vertex, slab, Bernstein coefficient, rank-106 selector replay, or
    subdivision ledger to record.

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
| `S_12` | `[6435391/100000, 5228227/80000]` |
| `S_13` | `[72046781708011/100000000000, 58626470734591/80000000000]` |
| `S_14` | `[14386923998814086755431/8000000000000000000, 597275821727777382091/320000000000000000]` |
| `S_15` | `[14375362963156882422404824989/32000000000000000000000000, 35387522090696295781/64000000000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[1150591/16000, 7291609/100000]` |
| `S_23` | `[1331854740621223/20000000000000, 3020257/40000]` |
| `S_24` | `[-347298487569174398569/8000000000000000000, 10008998719/512000000]` |

Owned strict selected witness:

```text
h=(23/2000, 9409/400000, 9409/400000,
   376361/8000000, 188181/8000000)
```

This witness has `h4>9409/200000`, `h1<23/1000`,
`h2<9409/200000`, and `h3<9409/200000`, with

```text
S_24(k2) = -61307331002401781803/5120000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N41` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 6808091/200000, 75455531708011/200000000000, 17406547996089584755431/16000000000000000000, 49790555175107778921266824989/64000000000000000000000000` |
| `k2` | `25/4, 1250591/32000, 2117843374921223/40000000000000, 78631106241070201431/16000000000000000000, 407952411408901838730487011/64000000000000000000000000` |
| `k3` | `25/4, 565/8, 15595255658219/40000000000, 5214141630632580389431/16000000000000000000, 27051910539356971557418515011/64000000000000000000000000` |
| `k4` | `3727/1000, 3046023657/200000000, 424460655025251/4000000000000, 24038415977726117601/40000000000000000, 271813867740159611420917171593/640000000000000000000000000` |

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
| `k1` | `3793001/8000000, 310741831/256000000, 15952200199/10485760000, 29062227/16384000, 25324433933/13107200000, 33027795633/16777216000, 3159409/1600000, 283983819/256000000, 308894559/640000000` |
| `k2` | `193643113/256000000, 117821506091/262144000000, 16355377/81920000, 1435228469/32768000000, 4698989707/524288000000, 12701352943/4194304000000, 3398010833/1310720000000, 77639/16000000, 224741837/256000000` |
| `k3` | `49045429/320000000, 9922831/64000000, 29337133283/131072000000, 26577863/65536000, 174132052489/262144000000, 6796256074237/8388608000000, 237547960866373/268435456000000, 30719819/32000000, 1` |
| `k4` | `2811819/4000000, 915904489/524288000, 513776733/327680000, 343838453923/262144000000, 391713023103/335544320000, 293551700422159/268435456000000, 32623639/32000000, 88750673/320000000, 17790279/64000000` |

Global strict compactified lower bound:

```text
3398010833/1310720000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient multi-index: (1,1,1,1,1,2)
value: 3398010833/1310720000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N41`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[2811819/4000000, 3/4]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[5/4, 5188181/4000000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h4=G=9409/200000` belongs first to the prior
  mixed-shell closure through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N41` ownership. It belongs
  to adjacent deterministic mixed cells or all-large/lower-priority coverage
  under the deterministic first-high/first-low convention.
- The high-threshold faces `h2=G=9409/200000` and
  `h3=G=9409/200000` are not raw `N41` ownership. They are assigned to
  adjacent first-high cells or prior lower-shell/all-large coverage under the
  accepted overlap convention.
- The raw owned part is `h4>9409/200000`, `h1<23/1000`,
  `h2<9409/200000`, and `h3<9409/200000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E=188181/4000000`, free-coordinate faces, zero faces, or
  threshold faces is harmless under the stated priority convention.

Checksum:

```text
rank_211_cell: N41 only
newly_certified_cells: N41
shell: [9409/200000,188181/4000000]
selector: (s+1)^5
selected_BND24_whole_closed_cell: no
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
adaptive_selector_count: 0
shell_closed_by_this_packet: no
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N41_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [0,23/1000],
h2,h3 in [0,9409/200000],
h4 in [9409/200000,188181/4000000],
h5 in [0,188181/4000000],
closed-box pattern (Lo,NotHi,NotHi,Hi,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity, including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 211, cell
`N41`, only. It is not a proof of the original fifth-order target, not a full
`[9409/200000,188181/4000000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

- Remaining proof obligations: the other active and future deterministic
  mixed cells in the shell `[9409/200000,188181/4000000]`, higher
  mixed-below-alpha shells, local alpha-exterior and off-chart `BND_(2,4)`
  residuals, other top-level leaves, final atlas assembly, and the original
  fifth-order target remain open.

## Recommendation

PASS_AUDIT for the declared local `N41` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N41_certificate_1.md
