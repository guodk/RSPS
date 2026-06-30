# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially ranks 199--205
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Prior format, convention, and calibration packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-assigned single-cell dispatch for selected `BND_(2,4)` mixed collar `N24`, with queue context in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N24_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N24 closed box:
  h1 in [H,G], h2 in [G,E], h3 in [H,E], h4 in [0,H], h5 in [0,E]
closed box pattern:
  (Mid,Hi,NotLo,Lo,Free)
raw ownership:
  h2 > G, h4 < H, H < h1 < G, h3 > H
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = 9409/200000 + (1/4000000) x2
   = (188180+x2)/4000000
h3 = 23/1000 + (96181/4000000) x3
h4 = (23/1000) x4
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

The fixed exact-order-five selector passed on the full closed ambient `N24`
box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Boundary cases:
- All height faces of the closed `N24` box are included in the certificate.
- The overlap faces `h2=G`, `h1=H`, `h1=G`, `h3=H`, and `h4=H` are certified
  but not newly owned.
- The frequency endpoint `t=0` and compactified infinity are included in the
  endpoint/infinity ledger below.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-205 cell `N24` only.
  - The certificate is on the full closed ambient `N24` box. Therefore it
    certifies the selected contribution `N24 cap {S_24<=0}` as a subset of
    that box.
  - The selected contribution is nonempty by the strict selected witness in
    the selected-leaf ledger.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency check is exhausted by the 32 height
    corners and exact univariate Bernstein coefficients on each declared
    compactified frequency slab.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N24` box and overlap convention.
  - Other cells in the shell `[9409/200000,188181/4000000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
    final assembly, and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The replay code path was calibrated against
    `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N24_certificate_1.md`
    and reproduced its checked `S_24` range, `k2` Hurwitz row, and global
    all-frequency lower bound exactly before substituting the new shell
    endpoints.
  - No script, table, route other than this assigned output, proof, status, or
    log file was written by the replay.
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
  - No numerical root finder, floating SDP, sampled-frequency check,
    WSPR-only evidence, pairwise segment evidence, adaptive selector, or
    no-common-selector claim is used.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N24` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[1282504810719/20000000000, 129505350587/2000000000]` |
| `S_13` | `[14368870772652237/20000000000000, 5811591162964051247/8000000000000000]` |
| `S_14` | `[28990987068234133787/16000000000000000, 60289217101073557459711707/32000000000000000000000]` |
| `S_15` | `[28916638035752401836418595752969/64000000000000000000000000000, 17807801557398153741/32000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[144555540587/2000000000, 1453204630719/20000000000]` |
| `S_23` | `[107592379539483162249/1600000000000000000, 7243986342761/100000000000]` |
| `S_24` | `[-285586400301209702812511069/6400000000000000000000000, 33044288342407/16000000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -285586400301209702812511069/6400000000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 33044288342407/16000000000000
  at x=(0,0,0,0,0).
```

Owned strict selected witness:

```text
h=(14009/400000, 376361/8000000, 280181/8000000, 23/2000, 188181/8000000)
```

has `23/1000<h1<9409/200000`, `h2>9409/200000`, `h3>23/1000`,
`h4<23/1000`, and

```text
S_24(k2) = -2169465241969203834186478909/102400000000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N24` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 1356563910719/40000000000, 15047633633011737/40000000000000, 35017873794807633787/32000000000000000, 100155764086639118792830297752969/128000000000000000000000000000` |
| `k2` | `6273/1000, 157101540587/4000000000, 170758198249425162249/3200000000000000000, 57825970957872621685488931/12800000000000000000000000, 300011603830186536248841647524511/51200000000000000000000000000000` |
| `k3` | `6273/1000, 14246122657/200000000, 313067609630445033/800000000000000, 4243440877077610475189088931/12800000000000000000000000, 22015739333077394192777002599124511/51200000000000000000000000000000` |
| `k4` | `740591/200000, 12040728645029/800000000000, 84297670425732907/800000000000000, 7605322242098213906747/12800000000000000000, 21499113999972162597043532830023489/51200000000000000000000000000000` |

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
| `k1` | `19205457/40000000, 312711457/256000000, 3205073529/2097152000, 145806681/81920000, 25399492259/13107200000, 1324953639/671088640, 3168609/1600000, 71061819/64000000, 304181733/640000000` |
| `k2` | `48056371/64000000, 14626057137/32768000000, 324222071/1638400000, 2255160161/52428800000, 71995188577/8388608000000, 762304368697/268435456000000, 206840077379/83886080000000, 155277/32000000, 226134371/256000000` |
| `k3` | `40268401/256000000, 201141283/1280000000, 58462660721/262144000000, 16474733/40960000, 10816583251/16384000000, 211401788561/262144000000, 1848666722333/2097152000000, 15311819/16000000, 1` |
| `k4` | `2811819/4000000, 36734399/20971520, 2581366371/1638400000, 346200313969/262144000000, 78952467537/67108864000, 295960067623333/268435456000000, 32903819/32000000, 70584027/256000000, 350645263/1280000000` |

Global strict compactified lower bound:

```text
206840077379/83886080000000 > 0.
```

The global lower bound occurs in the `k2` row on the slab `[31/64,1/2]`.
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. The fixed selector has no exact failing vertex,
frequency slab, or Bernstein coefficient in this cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N24` box:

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
- The lower shared high face `h2=G=9409/200000` belongs first to the prior
  mixed-shell summary through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The threshold faces `h1=H`, `h1=G`, `h3=H`, and `h4=H` are certificate
  faces, not new raw ownership. They are assigned to adjacent deterministic
  mixed cells, all-large packets, or lower-priority coverage according to the
  accepted deterministic first-high/first-low overlap convention.
- The raw owned part is `h2>9409/200000`, `h4<23/1000`,
  `23/1000<h1<9409/200000`, and `h3>23/1000` inside the displayed closed
  box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h2=E`, `h3=E`, `h5=0`, `h5=E`, or other free-coordinate faces is
  harmless under the stated priority convention.

Checksum:

```text
rank_205_cell: N24 only
newly_certified_cells: N24
selector: (s+1)^5
rank_106_all_large_selector_used: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
exact_subdivision_used: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N24_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,9409/200000],
h2 in [9409/200000,188181/4000000],
h3 in [23/1000,188181/4000000],
h4 in [0,23/1000],
h5 in [0,188181/4000000],
closed-box pattern (Mid,Hi,NotLo,Lo,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices.

- Remaining proof obligations:
  - Other mixed-collar cells in `[9409/200000,188181/4000000]`.
  - Higher mixed-below-alpha shells.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N24` mixed-collar cell in the declared shell. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

## Recommendation

PASS_AUDIT for the declared local `N24` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N24_certificate_1.md
