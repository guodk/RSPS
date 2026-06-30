# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell format/context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N32_certificate_1.md`
- Prior same-role overlap packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N35_certificate_1.md`
- Replay templates read for implementation calibration only:
  `/tmp/rspr_bnd24_cert.py` and `/tmp/rspr_n13_3_80_9_200_audit.py`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell task, with status context in
  `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N35_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The replay was run by exact rational stdin code via `uv run python -B -`; no
script or table artifact was written by the replay.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N35 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [H,E], h5 in [0,H]
closed box pattern:
  (Mid,Mid,Hi,NotLo,Lo)
raw ownership:
  h3 > G, h5 < H, H < h1,h2 < G, h4 > H
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = 9409/200000 + (1/4000000) x3
   = (188180+x3)/4000000
h4 = 23/1000 + (96181/4000000) x4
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
closed ambient `N35` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

- Constraints:
  - Selected-leaf placement is checked on the full closed height box by exact
    tensor-Bernstein ranges for `S_11,...,S_15,S_21,S_22,S_23,S_24`.
  - Hurwitz stability is checked for all four accepted Kharitonov vertices by
    exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`.
  - Strict all-frequency positivity is checked for the same fixed numerator on
    all four accepted Kharitonov vertices using the audited `F_SPR5(t)`
    encoding.
- Boundary cases:
  - All height faces of the closed `N35` box are included.
  - The overlap faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=G`, `h4=H`, and
    `h5=H` are certified but not newly owned raw interiors.
  - The lower face `h5=0`, upper shell faces `h3=E` and `h4=E`, the endpoint
    `t=0`, and compactified infinity are included in the ledgers below.

## Exhaustiveness
- Argument:
  - This packet certifies the single local cell `N35` only.
  - Certification is on the full closed ambient `N35` box displayed above.
  - The selected-leaf ledger has strictly positive lower bounds for all
    earlier priority tests and a strictly negative upper bound for `S_24`.
    Therefore the whole closed cell lies in the selected `BND_(2,4)` leaf
    under the stated deterministic first-high/first-low convention.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Positivity on each height/frequency slab is certified by exact
    tensor-Bernstein coefficients on the unit height box and the stated
    compactified frequency interval.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N35` box and overlap convention.
  - Other cells in the shell `[9409/200000,188181/4000000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
    `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the
    original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - No script, table, route other than this assigned output, proof, status, or
    log file was written by the replay.
- Representative checks:
  - The selected-leaf ledger puts the full closed cell in `BND_(2,4)`.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Bernstein coefficient bounds are exact rational lower and upper bounds.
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

The table gives exact tensor-Bernstein ranges on the full closed `N35` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6394716543/100000000, 6470458343/100000000]` |
| `S_13` | `[57452786077011/80000000000, 290846750162284833/400000000000000]` |
| `S_14` | `[574491894258727320519201159/320000000000000000000000, 739615564972940861511/400000000000000000]` |
| `S_15` | `[159080592658731344645152663093/320000000000000000000000000, 884298953933224112991/1600000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[7232586343/100000000, 7296305643/100000000]` |
| `S_23` | `[130676674584741/2000000000000, 3543558481903/50000000000]` |
| `S_24` | `[-336744982500903276163/8000000000000000000, -347648605023981/50000000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -336744982500903276163/8000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = -347648605023981/50000000000000
  at x=(0,0,0,0,0).
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.
A strict raw-selected interior witness is

```text
h=(14009/400000, 14009/400000, 376361/8000000,
   280181/8000000, 23/2000),
S_24(k2) =
-6263358290968360415911251/256000000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N35` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6765012043/200000000, 60158790914211/160000000000, 694942235589531872241201159/640000000000000000000000, 509478373845364262365753242593/640000000000000000000000000` |
| `k2` | `6273/1000, 7859886343/200000000, 209633951120691/4000000000000, 83681576020478723837/16000000000000000000, 106526646274069415444501/16000000000000000000000` |
| `k3` | `6273/1000, 4443989/62500, 6257846609667243/16000000000000, 2213859166975387534643/6400000000000000000, 2818242719559668331600539/6400000000000000000000` |
| `k4` | `740591/200000, 602036469281/40000000000, 16830754602810970719/160000000000000000, 4761615392156845836567/8000000000000000000, 8676706824271357031791/20000000000000000000` |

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
| `k1` | `19205457/40000000, 312711451/256000000, 16057953363/10485760000, 5847723/3276800, 25456661357/13107200000, 165932244813/83886080000, 3173209/1600000, 283753837/256000000, 152042777/320000000` |
| `k2` | `195361831/256000000, 23917366181/52428800000, 33480199/163840000, 1200812779/26214400000, 8261358899/838860800000, 92298480931/26843545600000, 14828924661/5242880000000, 77639/16000000, 226134377/256000000` |
| `k3` | `104246429/640000000, 20999831/128000000, 1515100897/6553600000, 26861053/65536000, 174504769867/262144000000, 1360021722283/1677721600000, 237579345723151/268435456000000, 30715639/32000000, 1` |
| `k4` | `727/1000, 4604316291/2621440000, 517427433/327680000, 346636585063/262144000000, 79005835671/67108864000, 296063969234179/268435456000000, 32903819/32000000, 35195837/128000000, 175226467/640000000` |

Global strict compactified lower bound:

```text
14828924661/5242880000000 > 0.
```

The global lower bound occurs at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 14828924661/5242880000000 > 0.
```

Thus `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout
the closed cell. Since the fixed selector passed, there is no fixed-selector
failing vertex, frequency slab, Bernstein coefficient, rank-106 selector
replay, or subdivision to record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N35`
box:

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
- The lower shared high face `h3=G=9409/200000` belongs first to the prior
  mixed-shell closure through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h5=H=23/1000` is not raw `N35` ownership. It belongs
  to adjacent first-low cells, all-large coverage, or lower-priority coverage
  under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority
  conventions, not claimed as new raw interior by this packet.
- The face `h4=H` is certified but not raw `N35` ownership; the raw owned part
  has `h4>H`.
- The raw owned part is
  `h3>9409/200000`, `h5<23/1000`,
  `23/1000<h1,h2<9409/200000`, and `h4>23/1000`
  inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, `h4=E`, `h5=0`, or threshold faces is harmless under the
  stated priority convention.

Checksum:

```text
cell: N35 only
shell: [9409/200000,188181/4000000]
newly_certified_cells: N35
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
- Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N35_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2 in [23/1000,9409/200000],
h3 in [9409/200000,188181/4000000],
h4 in [23/1000,188181/4000000],
h5 in [0,23/1000],
closed-box pattern (Mid,Mid,Hi,NotLo,Lo),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact-order-five numerator `(s+1)^5` gives strict all-frequency
`SPR5` positivity on all four vertices, including `t=0` and infinity.

- Remaining proof obligations:
  - Other active deterministic mixed cells in the shell
    `[9409/200000,188181/4000000]`.
  - Higher mixed-below-alpha shells.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete top-level `BND_(2,4)` coverage.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N35` mixed-collar cell in the declared shell. It is not a full
`[9409/200000,188181/4000000]` shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

## Recommendation

PASS_AUDIT for the declared local `N35` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N35_certificate_1.md
