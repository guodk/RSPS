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
- Same-shell context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N42_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N43_certificate_1.md`
- Prior same-role calibration packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N54_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N54_certificate_1.md`
- All-large/boundary context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected
  `BND_(2,4)` mixed-collar cell `N54`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N54_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The replay wrote no script or table file; this assigned artifact is the only
write.

## Finite Universe
Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N54 closed box:
  h1,h2,h3 in [H,G], h4 in [0,H], h5 in [G,E]
closed box pattern:
  (Mid,Mid,Mid,Lo,Hi)
raw ownership:
  h5 > G, h4 < H, H < h1,h2,h3 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = 23/1000 + (4809/200000) x3
h4 = (23/1000) x4
h5 = 9409/200000 + (1/4000000) x5
   = (188180+x5)/4000000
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
  all four accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.

Boundary cases:
- All height faces of the closed `N54` box are included.
- The overlap faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, `h3=G`,
  `h4=H`, and `h5=G` are certified but not newly owned raw interiors.
- The lower face `h4=0`, upper shell face `h5=E`, the endpoint `t=0`, and
  compactified infinity are included below.

## Exhaustiveness
Argument:
- This packet certifies the single local cell `N54` only.
- Certification is on the full closed ambient `N54` box displayed above.
- The selected-leaf ledger has strictly positive lower bounds for all earlier
  priority tests and a strictly negative upper bound for `S_24`. Therefore the
  whole closed cell lies in the selected `BND_(2,4)` leaf under the accepted
  deterministic first-high/first-low overlap convention.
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
- Other mixed-collar cells in the shell `[9409/200000,188181/4000000]`,
  higher mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
  `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the original
  fifth-order target remain open unless separately certified and verified by
  their responsible owners.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The replay code was calibrated against
  `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N54_certificate_1.md`
  and reproduced its selected-leaf ranges, four-vertex Hurwitz rows, global
  all-frequency lower bound, endpoint ledger, and tight coefficient exactly
  before substituting the present shell endpoints.
- No numerical root finder, floating SDP, sampled-frequency check, WSPR-only
  evidence, adaptive selector, no-common-selector claim, or black-box solver
  status is used.

Representative checks:
- The selected-leaf ledger puts the full closed cell in `BND_(2,4)`.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified
  Bernstein lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient bounds are exact rational lower and upper bounds.
- Since the fixed selector passed, there is no fixed-selector failing vertex,
  frequency slab, Bernstein coefficient, rank-106 selector replay, or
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

The table gives exact tensor-Bernstein ranges on the full closed `N54` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6394716593/100000000, 6475267343/100000000]` |
| `S_13` | `[28652101665351/40000000000, 14521963768129287/20000000000000]` |
| `S_14` | `[18452348493437366901/10000000000000000, 150723035780750243176947/80000000000000000000]` |
| `S_15` | `[721098631298539018175216101/1600000000000000000000000, 367571841552294984258377353/800000000000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[7227777343/100000000, 7296305593/100000000]` |
| `S_23` | `[271351057322412329/4000000000000000, 149089210081/2000000000]` |
| `S_24` | `[-713963173479513914326149/16000000000000000000000, -1103929214814553/100000000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -713963173479513914326149/16000000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = -1103929214814553/100000000000000
  at x=(0,0,0,0,0).
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.
An owned strict raw-interior selected witness is

```text
h=(7/200, 7/200, 7/200, 23/2000, 376361/8000000),
S_24(k2) = -443613240169077/16000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N54` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6765012093/200000000, 30006065883951/80000000000, 22206260469606995151/20000000000000000, 2497599627945670997533216101/3200000000000000000000000` |
| `k2` | `6273/1000, 7855077343/200000000, 429265609394312329/8000000000000000, 144568070497290743673851/32000000000000000000000, 750045316560704387804543955031/128000000000000000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 9762637003373/25000000000, 10608604397205069631273851/32000000000000000000000, 55039359770095795364651999555031/128000000000000000000000000000` |
| `k4` | `740591/200000, 602036479281/40000000000, 42148839850077/400000000000, 955747673070449898723039/1600000000000000000000, 53747790844656836040691249752969/128000000000000000000000000000` |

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
| `k1` | `7682183/16000000, 993101/800000, 10134826913/6553600000, 5877581/3276800, 25506487859/13107200000, 830366406607/419430400000, 3173209/1600000, 283381659/256000000, 15209087/32000000` |
| `k2` | `191936953/256000000, 116876221091/262144000000, 64844431/327680000, 11275816429/262144000000, 71995706737/8388608000000, 762321096793/268435456000000, 41369062209/16777216000000, 155279/32000000, 353629/400000` |
| `k3` | `40268413/256000000, 40228269/256000000, 58462673591/262144000000, 26324951/65536000, 172598773609/262144000000, 6744623674237/8388608000000, 235900362242053/268435456000000, 30527459/32000000, 1` |
| `k4` | `2811819/4000000, 23190331201/13107200000, 32561111/20480000, 872017/655360, 62091876029/52428800000, 372240933107/335544320000, 8273/8000, 70584039/256000000, 70129063/256000000` |

Global strict compactified lower bound:

```text
41369062209/16777216000000 > 0.
```

The global lower bound occurs at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein multi-index (x1,x2,x3,x4,x5,v): (1,1,1,1,1,1)
value: 41369062209/16777216000000 > 0.
```

Thus `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout
the closed cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N54`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[2811819/4000000, 140591/200000]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[259409/200000, 5188181/4000000]` | `F_i(0) >= 259409/200000 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h5=G=9409/200000` belongs first to the prior
  mixed-shell closure through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h4=H=23/1000` is not raw `N54` ownership. It belongs
  to adjacent first-low cells, all-large coverage, or lower-priority coverage
  under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, and
  `h3=G` are certified faces only. They are assigned by adjacent-cell and
  prior-shell priority conventions, not claimed as new raw interior by this
  packet.
- The raw owned part is
  `h5>9409/200000`, `h4<23/1000`, and
  `23/1000<h1,h2,h3<9409/200000`
  inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E=188181/4000000`, `h4=0`, or threshold faces is harmless
  under the stated priority convention.

Checksum:

```text
cell: N54 only
newly_certified_cells: N54
shell: [9409/200000,188181/4000000]
closed_box_pattern: (Mid,Mid,Mid,Lo,Hi)
selected_BND24_whole_closed_cell: yes
selector: (s+1)^5
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
shell_closed_by_this_packet: no
top_level_BND24_cover_claimed: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N54_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2,h3 in [23/1000,9409/200000],
h4 in [0,23/1000],
h5 in [9409/200000,188181/4000000],
closed-box pattern (Mid,Mid,Mid,Lo,Hi),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this certificate covers only the single selected
`N54` mixed-collar cell in the declared shell. It is not a full
`[9409/200000,188181/4000000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: other same-shell cells unless separately
certified, higher mixed-below-alpha shells, local alpha-exterior and off-chart
`BND_(2,4)` residuals, other top-level boundary-sector leaves, complete
46-leaf atlas coverage, final assembly, and any terminal proof or obstruction
for the original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N54` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for any broader shell claim, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N54_certificate_1.md
