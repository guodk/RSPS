PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_summary_1.md`
- Same-shell completed packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role packet for replay sanity:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-166 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N32 closed box:
  h1 in [H,G], h2 in [0,H], h3 in [G,E], h4,h5 in [0,E]
raw ownership:
  h3 > G, h2 < H, h1 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = (23/1000) x2
h3 = 1881/40000 + (7/400000) x3
h4 = (18817/400000) x4
h5 = (18817/400000) x5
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
```

This is a fixed exact-order-five real numerator. The fixed selector passed,
so there is no exact failing vertex, slab, or coefficient to record. No
adaptive selector, WSPR-only evidence, sampled-frequency evidence, edge-only
evidence, obstruction evidence, or subdivision is used.

Boundary cases:
- All height faces of the closed `N32` box are included.
- The overlap faces `h3=G`, `h2=H`, `h1=H`, and `h1=G` are certified but not
  newly owned raw interiors.
- The upper shell face `h3=E`, free-coordinate upper faces, zero faces, `t=0`,
  and compactified infinity are included in the ledgers below.

## Exhaustiveness
Argument:
- This packet certifies the single rank-166 cell `N32` only.
- Certification is on the full closed box displayed above. Therefore it
  covers the selected contribution `N32 cap {S_24<=0}` and also proves that
  the fixed selector works on the closed-box overlap faces.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Hence the all-frequency tensor-Bernstein check is exhausted by
  the 32 height corners and exact univariate Bernstein coefficients on each
  declared `u`-slab.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N32` box and overlap convention.
- Other cells in the shell `[1881/40000,18817/400000]`, higher
  mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
  final assembly, and the original fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- A replay sanity check reproduced the prior
  `routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`
  selected-leaf, Hurwitz, and all-frequency ledgers exactly before applying
  the same code path to the present `N32` box.
- No script, table, route, proof, status, or log file was written by the
  replay.

Representative checks:
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and both signs for `S_24`, with an exact strict selected
  witness.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified
  Bernstein lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, the all-frequency table is equivalent to checking all 32
  height corners with exact univariate Bernstein coefficients on the listed
  compactified-frequency slabs.
- Numerical roots, floating SDP, sampled plots, or solver status are not used
  as evidence.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N32` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[12755463/200000, 4032837/62500]` |
| `S_13` | `[11444848824009/16000000000, 57996597474011/80000000000]` |
| `S_14` | `[229275710230230307220271/128000000000000000000, 751784447145380137/400000000000000]` |
| `S_15` | `[22900562022236637682233700593/51200000000000000000000000, 710546883794367/1280000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[18156873/250000, 14650487/200000]` |
| `S_23` | `[21582497797563303/320000000000000, 59992454103/800000000]` |
| `S_24` | `[-5761126135591475035449/128000000000000000000, 25484612597/3200000000]` |

Owned strict selected witness:
```text
h=(7/200, 0, 18817/400000, 0, 18817/400000)
```
has `h3>1881/40000`, `h2<23/1000`, `23/1000<h1<1881/40000`, and
```text
S_24(k2) = -5643029861873/320000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N32` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 6748029/200000, 11984691424009/32000000000, 277319339296945414620271/256000000000000000000, 79317698669654539662287900593/102400000000000000000000000` |
| `k2` | `6273/1000, 19725123/500000, 34264065293563303/640000000000000, 1129604081337185564551/256000000000000000000, 586057800667114603043656167/102400000000000000000000000` |
| `k3` | `6273/1000, 2838381/40000, 62261635315511/160000000000, 83431231207048285028551/256000000000000000000, 43285541081147170093657744167/102400000000000000000000000` |
| `k4` | `148119/40000, 605604063/40000000, 67981625367785663/640000000000000, 769147564253941/1280000000000, 2717859797297525572775461/6400000000000000000000` |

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
| `k1` | `3793013/8000000, 31299937/25600000, 1606320781/1048576000, 1168659/655360, 5081122693/2621440000, 33103820517/16777216000, 632801/320000, 14127721/12800000, 15214099/32000000` |
| `k2` | `9583079/12800000, 5837526611/13107200000, 6473019/32768000, 1114350373/26214400000, 6932888289/838860800000, 71625649081/26843545600000, 19516053283/8388608000000, 15539/3200000, 22699979/25600000` |
| `k3` | `19733901/128000000, 793841/5120000, 5830481797/26214400000, 1314603/3276800, 8607670601/13107200000, 336264890757/419430400000, 11760197147549/13421772800000, 760889/800000, 1` |
| `k4` | `281183/400000, 920051819/524288000, 51759939/32768000, 34710236101/26214400000, 7916753061/6710886400, 29679231345673/26843545600000, 3299993/3200000, 7116191/25600000, 35315183/128000000` |

Global strict compactified lower bound:
```text
19516053283/8388608000000 > 0.
```

Thus `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout
the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N32`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 3/4]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[5/4, 518817/400000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h3=G=1881/40000` belongs first to the prior
  `[47/1000,1881/40000]` mixed-shell closure or all-large overlap coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N32` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by adjacent-cell and prior-shell priority conventions, not
  claimed as new raw interior by this packet.
- The raw owned part is `h3>1881/40000`, `h2<23/1000`, and
  `23/1000<h1<1881/40000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, `h4` faces, `h5` faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_166_cell: N32 only
newly_certified_cells: N32
selector: (s+1)^5
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:
```text
BND24_MIXED_COLLAR_1881_40000_18817_400000_N32_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,1881/40000],
h2 in [0,23/1000],
h3 in [1881/40000,18817/400000],
h4,h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 166 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, global atlas assembly, and the final bridge to the
original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N32` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and
the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md
