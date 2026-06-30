# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell completed packets through `N32`:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N32_certificate_1.md`
- Prior same-role calibration packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`
- All-large/boundary context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected
  `BND_(2,4)` mixed-collar cell `N43`
- Computation artifacts: the route packets listed above and the exact
  rational replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N43_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N43 closed box:
  h1,h2 in [H,G], h3 in [0,H], h4 in [G,E], h5 in [0,E]
closed box pattern:
  (Mid,Mid,Lo,Hi,Free)
raw ownership:
  h4 > G, h3 < H, H < h1 < G, H < h2 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = (23/1000) x3
h4 = 9409/200000 + (1/4000000) x4
   = (188180+x4)/4000000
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

Primary selector tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
b0=1,b1=5,b2=10,b3=10,b4=5,b5=1.
```

The requested fixed exact-order-five selector passes on the full closed
ambient `N43` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Boundary cases:
- All height faces of the closed `N43` box are included.
- The overlap faces `h4=G`, `h3=H`, `h1=H`, `h1=G`, `h2=H`, and `h2=G` are
  certified but not newly owned.
- The frequency endpoint `t=0` and compactified infinity are included below.

## Exhaustiveness
Argument:
- This packet certifies the single `N43` cell only.
- The certificate is on the full closed ambient `N43` box. Therefore it
  certifies the selected contribution `N43 cap {S_24<=0}` as a subset of that
  box.
- The selected contribution is nonempty by the strict raw-owned selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Thus the all-frequency replay is exhausted by the 32 height
  corners and exact univariate Bernstein coefficients on the listed
  compactified-frequency slabs.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N43` box and overlap convention.
- Other cells in the shell `[9409/200000,188181/4000000]`, higher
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
  `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`
  and reproduced its `S_24` range, four-vertex Hurwitz rows, and global
  all-frequency lower bound exactly before substituting the present shell
  endpoints.
- No numerical root finder, floating SDP, sampled-frequency check, WSPR-only
  evidence, adaptive selector, or no-common-selector claim is used.

Representative checks:
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and both signs for `S_24`.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified
  Bernstein lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, the all-frequency check is affine in height variables, so
  checking all height corners and univariate Bernstein coefficients on each
  slab exhausts the closed height-frequency box.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N43` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6399525593/100000000, 6479867343/100000000]` |
| `S_13` | `[2866350532680044929/4000000000000000, 1452099225935529/2000000000000]` |
| `S_14` | `[572152577382051359261989159/320000000000000000000000, 147877853223762884837947/80000000000000000000]` |
| `S_15` | `[571741032832863806579146499470221/1280000000000000000000000000000, 43809616105518071/80000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[7223177343/100000000, 7291496593/100000000]` |
| `S_23` | `[5352108586199724139/80000000000000000, 7233371993289/100000000000]` |
| `S_24` | `[-13861660124369810693081821/320000000000000000000000, 68123725027760351/20000000000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -13861660124369810693081821/320000000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 68123725027760351/20000000000000000
  at x=(0,0,0,0,0).
```

Owned strict selected witness:

```text
h=(7/200, 7/200, 23/2000, 188181/4000000, 188181/4000000)
```

has `23/1000<h1,h2<9409/200000`, `h3<23/1000`,
`h4>9409/200000`, and

```text
S_24(k2) = -9704981580258884489/320000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N43` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6769821093/200000000, 3001838954540044929/8000000000000000, 692281882722591614983989159/640000000000000000000000, 1980284151022666722202324817470221/2560000000000000000000000000000` |
| `k2` | `6273/1000, 7850477343/200000000, 8508476027637724139/160000000000000000, 3250090668917237584918179/640000000000000000000000, 16862058656753702610558382842399/2560000000000000000000000000000` |
| `k3` | `6273/1000, 71056779/1000000, 78718303893961/200000000000, 212149486842906691705718179/640000000000000000000000, 1100669936798118482680464647642399/2560000000000000000000000000000` |
| `k4` | `740591/200000, 602998279281/40000000000, 16797307221545672139/160000000000000000, 951541142718077038473039/1600000000000000000000, 53796291158942321997347881311789/128000000000000000000000000000` |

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
| `k1` | `3802619/8000000, 311017831/256000000, 15971428199/10485760000, 29111907/16384000, 25385291933/13107200000, 33116474433/16777216000, 3168609/1600000, 284234739/256000000, 304566459/640000000` |
| `k2` | `194496193/256000000, 118551054691/262144000000, 16499647/81920000, 732005167/16384000000, 9833314139/1048576000000, 108276891029/33554432000000, 221889983/81920000000, 77639/16000000, 225569837/256000000` |
| `k3` | `49670599/320000000, 10067101/64000000, 29638657583/131072000000, 26726399/65536000, 174808599409/262144000000, 6819093252037/8388608000000, 238298594850253/268435456000000, 30811819/32000000, 1` |
| `k4` | `2811819/4000000, 917118889/524288000, 514604733/327680000, 344609321923/262144000000, 392712419103/335544320000, 294342368938159/268435456000000, 32715639/32000000, 17646009/64000000, 87949867/320000000` |

Global strict compactified lower bound:

```text
221889983/81920000000 > 0.
```

Independent focused replay located the tightest all-frequency coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 221889983/81920000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N43`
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
  mixed-shell summary through `[18817/400000,9409/200000]`, all-large
  coverage, or lower-priority closure under the accepted deterministic
  first-high/first-low convention. This packet certifies the face but does not
  claim new raw ownership there.
- The low-threshold face `h3=H=23/1000` is not raw `N43` ownership. It
  belongs to adjacent first-low cells, all-large packets, or lower-priority
  coverage under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority, not
  claimed as new raw interior by this packet.
- The raw owned part is `h4>9409/200000`, `h3<23/1000`,
  `23/1000<h1<9409/200000`, and `23/1000<h2<9409/200000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E=188181/4000000`, `h5=0`, `h5=E`, or other threshold/free
  faces is harmless under the stated priority convention.

Checksum:

```text
cell: N43 only
newly_certified_cells: N43
shell: [9409/200000,188181/4000000]
selector: (s+1)^5
rank_106_all_large_selector_used: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N43_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2 in [23/1000,9409/200000],
h3 in [0,23/1000],
h4 in [9409/200000,188181/4000000],
h5 in [0,188181/4000000],
closed-box pattern (Mid,Mid,Lo,Hi,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices, including `t=0` and infinity.

Local/non-terminal status: this certificate covers only the single selected
`N43` mixed-collar cell in the declared shell. It is not a full
`[9409/200000,188181/4000000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: other mixed-collar cells in
`[9409/200000,188181/4000000]`, higher mixed-below-alpha shells, local
alpha-exterior and off-chart `BND_(2,4)` residuals, other top-level leaves,
complete 46-leaf atlas coverage, final assembly, and any terminal proof or
obstruction for the original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N43` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N43_certificate_1.md
