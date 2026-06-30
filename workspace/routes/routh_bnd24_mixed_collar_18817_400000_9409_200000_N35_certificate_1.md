# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially the rank-189 active `N35` dispatch
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Prior/current format and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N32_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_next_shell_batch_after_N31_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_bnd24_current_shell_batch_1.md`.
- Replay templates read for implementation calibration only:
  `/tmp/rspr_bnd24_cert.py` and `/tmp/rspr_n13_3_80_9_200_audit.py`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell task, plus the rank-189 local `N35` dispatch in `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N35_certificate_1.md`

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
cell N35 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [H,E], h5 in [0,H]
closed box pattern:
  (Mid,Mid,Hi,NotLo,Lo)
raw ownership:
  h3 > G, h5 < H, H < h1,h2 < G, h4 > H
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (9617/400000) x1
h2 = 23/1000 + (9617/400000) x2
h3 = 18817/400000 + (1/400000) x3
h4 = 23/1000 + (4809/200000) x4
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
  - This packet certifies the single rank-189 cell `N35` only.
  - Certification is on the full closed ambient `N35` box displayed above.
  - The selected-leaf ledger has strictly positive lower bounds for all
    earlier priority tests and a strictly negative upper bound for `S_24`.
    Therefore the whole closed cell lies in the selected `BND_(2,4)` leaf
    under the stated first-high/first-low convention.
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
  - Other cells in the shell `[18817/400000,9409/200000]`, higher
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
| `S_11` | `[1281183/200000, 3227/500]` |
| `S_12` | `[12789445209/200000000, 12940913959/200000000]` |
| `S_13` | `[229811307847659/320000000000, 29084665315175631/40000000000000]` |
| `S_14` | `[5744923086179319042287191/3200000000000000000000, 147923073019831116193/80000000000000000]` |
| `S_15` | `[1590807076420303356113892357/3200000000000000000000000, 11053733859962844289/20000000000000000]` |
| `S_21` | `[5773/500, 2318817/200000]` |
| `S_22` | `[14465177959/200000000, 14592604209/200000000]` |
| `S_23` | `[20908391511757/320000000000, 28348532849841/400000000000]` |
| `S_24` | `[-1346917281149737859549/32000000000000000000, -2780800706767907/400000000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -1346917281149737859549/32000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = -2780800706767907/400000000000000
  at x=(0,0,0,0,0).
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.
An owned strict raw-interior selected witness is

```text
h=(28017/800000, 28017/800000, 9409/200000, 9409/200000, 0),
S_24(k2) = -23963690531548134369/1024000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N35` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 13530036709/400000000, 240635338014859/640000000000, 6949427361916540302387191/6400000000000000000000, 5094787420958416475307487857/6400000000000000000000000` |
| `k2` | `6273/1000, 15719777959/400000000, 33541554752779/640000000000, 334795079769212140451/64000000000000000000, 426194136546207054794123/64000000000000000000000` |
| `k3` | `6273/1000, 142207643/2000000, 9777885725423/25000000000, 22138605458647533984451/64000000000000000000, 28182444748858310762206123/64000000000000000000000` |
| `k4` | `1481183/400000, 2408150379489/160000000000, 6732316710350320511/64000000000000000, 38093003312441272542399/64000000000000000000, 138827601870556995657111/320000000000000000000` |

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
| `k1` | `960273/2000000, 1563557/1280000, 4014487359/2621440000, 11695443/6553600, 50913311941/26214400000, 331864428069/167772160000, 6346417/3200000, 28375393/25600000, 950269/2000000` |
| `k2` | `19536187/25600000, 2391737893/5242880000, 16740131/81920000, 120082771/2621440000, 826189547/83886080000, 9231637627/2684354560000, 1483246861/524288000000, 1553/320000, 5653361/6400000` |
| `k3` | `10424661/64000000, 2099987/12800000, 151510291/655360000, 13430537/32768000, 17450486443/26214400000, 136002232699/167772160000, 23757944081407/26843545600000, 614313/640000, 1` |
| `k4` | `727/1000, 9208630283/5242880000, 64678413/40960000, 4332956651/3276800000, 1543082613/1310720000, 1850399760061/1677721600000, 1645191/1600000, 3519593/12800000, 17522699/64000000` |

Global strict compactified lower bound:

```text
1483246861/524288000000 > 0.
```

The global lower bound occurs at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 1483246861/524288000000 > 0.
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
- The lower shared high face `h3=G=18817/400000` belongs first to the prior
  mixed-shell closure through `[1881/40000,18817/400000]`, all-large coverage,
  or adjacent lower-priority coverage. This packet certifies the face but does
  not claim new raw ownership there.
- The low-threshold face `h5=H=23/1000` is not raw `N35` ownership. It belongs
  to adjacent first-low cells, all-large coverage, or lower-priority coverage
  under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority
  conventions, not claimed as new raw interior by this packet.
- The face `h4=H` is certified but not raw `N35` ownership; the raw owned part
  has `h4>H`.
- The raw owned part is
  `h3>18817/400000`, `h5<23/1000`,
  `23/1000<h1,h2<18817/400000`, and `h4>23/1000`
  inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, `h4=E`, `h5=0`, or threshold faces is harmless under the
  stated priority convention.

Checksum:

```text
rank_189_cell: N35 only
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
BND24_MIXED_COLLAR_18817_400000_9409_200000_N35_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2 in [23/1000,18817/400000],
h3 in [18817/400000,9409/200000],
h4 in [23/1000,9409/200000],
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
    `[18817/400000,9409/200000]`.
  - Higher mixed-below-alpha shells.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete top-level `BND_(2,4)` coverage.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
rank-189 `N35` mixed-collar cell in the declared shell. It is not a full
`[18817/400000,9409/200000]` shell batch, not a full top-level `BND_(2,4)`
cover, not a 46-leaf atlas cover, not a theorem proof, not a counterexample,
not an obstruction, and not branch exhaustion.

## Recommendation

PASS_AUDIT for the declared local `N35` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N35_certificate_1.md
