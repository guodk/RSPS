# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, including active rank 217
  for this `N53` dispatch
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell/context packets read for format and overlap calibration:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`
- Prior same-role packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N53_certificate_1.md`
- Replay templates read for implementation calibration only:
  `/tmp/rspr_bnd24_cert.py`,
  `/tmp/rspr_bnd24_next_shell_audit.py`,
  `/tmp/rspr_bnd24_report.py`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch, consistent with
  `/home/gdk/guodk/RSPR/workspace/STATUS.md` active rank 217
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N53_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The replay used exact sparse polynomial dictionaries and `fractions.Fraction`
via `python3 -B -`; no script or table artifact was written by the replay.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N53 closed box:
  h1,h2 in [H,G], h3 in [0,H], h4 in [0,G], h5 in [G,E]
closed box pattern:
  (Mid,Mid,Lo,NotHi,Hi)
raw ownership:
  h5 > G, h3 < H, H < h1,h2 < G, h4 < G
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = (23/1000) x3
h4 = (9409/200000) x4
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

The requested fixed exact-order-five selector succeeds on the full closed
ambient `N53` box. The exact rank-106 all-large selector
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
  - All height faces of the closed `N53` box are included.
  - The overlap faces `h5=G`, `h3=H`, `h1=H`, `h1=G`, `h2=H`, `h2=G`, and
    `h4=G` are certified but not newly owned raw interiors.
  - The lower face `h4=0`, upper shell face `h5=E`, endpoint `t=0`, and
    compactified infinity are included in the ledgers below.

## Exhaustiveness
- Argument:
  - This packet certifies the single local rank-217 cell `N53` only.
  - Certification is on the full closed ambient `N53` box displayed above.
  - The selected-leaf ledger has strictly positive lower bounds for all
    earlier priority tests and a strictly negative upper bound for `S_24`.
    Therefore the whole closed cell lies in the selected `BND_(2,4)` leaf
    under the accepted deterministic first-high/first-low convention.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Positivity on each height/frequency slab is certified by exact
    tensor-Bernstein coefficients, realized as the 32 height corners and exact
    univariate Bernstein coefficients on the stated compactified frequency
    interval.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N53` box and overlap convention.
  - Other active cells in the shell `[9409/200000,188181/4000000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
    `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the
    original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run by stdin code via `python3 -B -`.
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

The table gives exact tensor-Bernstein ranges on the full closed `N53` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6399525593/100000000, 6479867343/100000000]` |
| `S_13` | `[143059496556477/200000000000, 290279573037/400000000]` |
| `S_14` | `[1460494973101013642163039/800000000000000000000, 150417869806041906637947/80000000000000000000]` |
| `S_15` | `[1429352688287056520724289159941/3200000000000000000000000000, 366867802345637709242066353/800000000000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[7223177343/100000000, 7291496593/100000000]` |
| `S_23` | `[269975464471737671/4000000000000000, 152072422413/2000000000]` |
| `S_24` | `[-693081660401276469465369/16000000000000000000000, -214869844225553/100000000000000]` |

Corner replay for the selected slot:

```text
S_24 corner min = -693081660401276469465369/16000000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = -214869844225553/100000000000000
  at x=(0,0,0,0,0).
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.
A strict raw-selected interior witness is

```text
h=(7/200, 7/200, 23/2000, 9409/400000, 376361/8000000),
```

which has `23/1000<h1,h2<9409/200000`, `h3<23/1000`,
`h4<9409/200000`, `h5>9409/200000`, and

```text
S_24(k2) = -72174372094901709/3200000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N53` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6769821093/200000000, 149833917649477/400000000000, 1760678869295609135063039/1600000000000000000000, 4950710745408302810166367159941/6400000000000000000000000000` |
| `k2` | `6273/1000, 7850477343/200000000, 427793836543637671/8000000000000000, 162506037874178872534631/32000000000000000000000, 843110738084095217085594396211/128000000000000000000000000000` |
| `k3` | `6273/1000, 71056779/1000000, 196017693559/500000000, 10607476402283618655734631/32000000000000000000000, 55033507528276226920927953596211/128000000000000000000000000000` |
| `k4` | `740591/200000, 602998279281/40000000000, 839865388501035071/8000000000000000, 954962634379645628723039/1600000000000000000000, 53703643114382034934775329752969/128000000000000000000000000000` |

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
| `k1` | `7605239/16000000, 3160987/2560000, 20202229601/13107200000, 5863781/3276800, 25456932059/13107200000, 828950595607/419430400000, 3168609/1600000, 283670199/256000000, 15228323/32000000` |
| `k2` | `192802573/256000000, 117981810191/262144000000, 65998591/327680000, 11712088909/262144000000, 78666751537/8388608000000, 866223196633/268435456000000, 5680447737/2097152000000, 155279/32000000, 11287901/12800000` |
| `k3` | `39736493/256000000, 40268413/256000000, 59277318191/262144000000, 26613491/65536000, 173634920749/262144000000, 6774226435537/8388608000000, 236780283150073/268435456000000, 30623639/32000000, 1` |
| `k4` | `2811819/4000000, 23137454201/13107200000, 129827309/81920000, 17360790467/13107200000, 494172611407/419430400000, 14808752414471/13421772800000, 1645191/1600000, 70584039/256000000, 14071979/51200000` |

Global strict compactified lower bound:

```text
5680447737/2097152000000 > 0.
```

The global lower bound occurs at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 5680447737/2097152000000 > 0.
```

Thus `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout
the closed cell. Since the fixed selector passed, there is no fixed-selector
failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N53`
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
- The low-threshold face `h3=H=23/1000` is not raw `N53` ownership. It belongs
  to adjacent first-low cells, all-large packets, or lower-priority coverage
  under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority,
  not claimed as new raw interior by this packet.
- The high-excluded face `h4=G=9409/200000` is certified but not raw `N53`
  ownership. It is assigned by adjacent-cell and prior-shell priority.
- The raw owned part is `h5>9409/200000`, `h3<23/1000`,
  `23/1000<h1,h2<9409/200000`, and `h4<9409/200000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E=188181/4000000`, `h4=0`, or other threshold faces is
  harmless under the stated priority convention.

Checksum:

```text
rank_217_cell: N53 only
cell: N53 only
shell: [9409/200000,188181/4000000]
newly_certified_cells: N53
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
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N53_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2 in [23/1000,9409/200000],
h3 in [0,23/1000],
h4 in [0,9409/200000],
h5 in [9409/200000,188181/4000000],
closed-box pattern (Mid,Mid,Lo,NotHi,Hi),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

- Local/non-terminal status: this is a local certificate for rank 217 `N53`
  only. It is not a proof of the original fifth-order target, not a full
  mixed-shell batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf
  atlas cover, not a theorem proof, not a counterexample, not an obstruction,
  and not branch exhaustion.
- Remaining proof obligations: other active deterministic cells in the shell
  `[9409/200000,188181/4000000]` such as `N45`, `N51`, `N52`, and `N54`,
  higher mixed-below-alpha shells, off-chart or non-`BND_(2,4)` residuals,
  other top-level leaves, global atlas assembly, and any terminal proof or
  obstruction for the original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N53` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global 46-leaf
atlas, and the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N53_certificate_1.md
