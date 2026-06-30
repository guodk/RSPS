PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_summary_1.md`
- Same-shell completed packets through `N32`:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-cell format/calibration packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N34_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-167 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N34_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N34 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h3 > G, h4 < H, h1,h2 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = 23/1000 + (961/40000) x2
h3 = 1881/40000 + (7/400000) x3
h4 = (23/1000) x4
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
so there is no exact failing fixed-selector vertex, frequency slab, or
Bernstein coefficient to record. The adaptive selectors from the all-large
context and exact subdivision were not used.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=G`, `h4=H`, the upper shell face
`h3=E`, all zero/free-coordinate faces, the endpoint `t=0`, and compactified
infinity.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-167 cell `N34` only.
  - Certification is on the full closed ambient `N34` box. Therefore it covers
    the selected contribution `N34 cap {S_24<=0}` even though part of the
    closed box lies outside the selected leaf.
  - The selected contribution is nonempty by the strict raw-owned selected
    witness in the selected-leaf ledger.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency tensor-Bernstein check is exhausted by
    the 32 height corners and exact univariate Bernstein coefficients on each
    declared compactified frequency slab.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N34` box and overlap convention.
  - Other cells in the shell `[1881/40000,18817/400000]`, higher
    mixed-below-alpha shells, off-chart or non-`BND_(2,4)` residuals, other
    top-level leaves, the full 46-leaf atlas, final assembly, and the original
    fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The replay code was calibrated against the prior
  `[47/1000,1881/40000]` `N34` packet and reproduced its selected-leaf,
  Hurwitz, endpoint, and all-frequency ledgers exactly before applying the
  same code path to this cell.
- No script, table, route, proof, status, or log file was written by the
  replay.

Representative checks:
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and both signs for `S_24`, with an exact strict selected
  witness.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has strict positive compactified
  Bernstein lower bounds on every accepted vertex and every frequency slab.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, `hat F_i(u;x)` is affine in the height variables, so the
  all-frequency table is equivalent to checking all 32 height corners with
  exact univariate Bernstein coefficients on the listed `u`-slabs.
- Numerical roots, floating SDP, sampled-frequency evidence, WSPR-only
  evidence, edge-only evidence, and no-common-selector claims are not used.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N34` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[1278953037/20000000, 1294089487/20000000]` |
| `S_13` | `[573884083032747/800000000000, 5811575640156979/8000000000000]` |
| `S_14` | `[5796491279320537/3200000000000, 602890087494988315499/320000000000000000]` |
| `S_15` | `[1444977506360069355973461/3200000000000000000000, 2849241668632971/5120000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[1446521487/20000000, 1459255437/20000000]` |
| `S_23` | `[21519432516388337/320000000000000, 729842310687/10000000000]` |
| `S_24` | `[-570962976964608919057/12800000000000000000, 22860894451/40000000000]` |

Owned strict selected witness:
```text
h=(2801/80000, 2801/80000, 18817/400000, 0, 0)
```
has `h3>1881/40000`, `h4<23/1000`, `23/1000<h1,h2<1881/40000`, and
```text
S_24(k2) = -19898045917979817/2560000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N34` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 1353012537/40000000, 600944347772747/1600000000000, 6999946610866037/6400000000000, 5004780682788802849373461/6400000000000000000000` |
| `k2` | `6273/1000, 1571981487/40000000, 34152588484188337/640000000000000, 115880508540757820943/25600000000000000000, 60120777799590350388184431/10240000000000000000000000` |
| `k3` | `6273/1000, 17775951/250000, 312168420781669/800000000000, 8486981088124629988943/25600000000000000000, 4403190067197556156973440431/10240000000000000000000000` |
| `k4` | `148119/40000, 24081820161/1600000000, 6747822576640721/64000000000000, 38060170735073387/64000000000000, 4303552783318884278626160249/10240000000000000000000000` |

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
| `k1` | `1920549/4000000, 1567883/1280000, 100434743/65536000, 5844951/3276800, 5085585613/2621440000, 33142529517/16777216000, 633721/320000, 14169121/12800000, 6083719/12800000` |
| `k2` | `9596879/12800000, 5843851611/13107200000, 1621143/8192000, 281928373/6553600000, 1801029441/209715200000, 19095340057/6710886400000, 5182842699/2097152000000, 7773/1600000, 1132117/1280000` |
| `k3` | `251683/1600000, 20114579/128000000, 365397467/1638400000, 1316259/3276800, 8629985201/13107200000, 337232615757/419430400000, 11795062419749/13421772800000, 763189/800000, 1` |
| `k4` | `281183/400000, 920304819/524288000, 12942873/8192000, 1736179961/1310720000, 9898653621/8388608000, 1484199352841/1342177280000, 33/32, 882319/3200000, 8766343/32000000` |

Global strict compactified lower bound:
```text
5182842699/2097152000000 > 0.
```

The tightest row occurs for `k2` on the slab `[31/64,1/2]`. Therefore
`F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout the
closed cell. Since the fixed selector passed, there is no exact failing
vertex, slab, or Bernstein coefficient to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N34`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 3/4]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[5/4, 518817/400000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h3=G=1881/40000` belongs first to the prior
  `[47/1000,1881/40000]` mixed-shell closure or all-large overlap coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The low-threshold face `h4=H=23/1000` is not raw `N34` ownership. It belongs
  to adjacent deterministic mixed cells or all-large/lower-priority coverage
  under the first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority
  conventions, not claimed as new raw interior by this packet.
- The raw owned part is `h3>1881/40000`, `h4<23/1000`, and
  `23/1000<h1,h2<1881/40000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h3=E`, `h5=0`, `h5=E`, or other threshold faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_167_cell: N34 only
newly_certified_cells: N34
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N34_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2 in [23/1000,1881/40000],
h3 in [1881/40000,18817/400000],
h4 in [0,23/1000],
h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet supports
the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 167 only. It
is not a proof of the original fifth-order target, not a full
`[1881/40000,18817/400000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a counterexample, not an
obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha
shells, off-chart or non-`BND_(2,4)` residuals, other top-level leaves, full
atlas assembly, and the final bridge to the original fifth-order
interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N34` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full mixed shell, full top-level
`BND_(2,4)` leaf, full boundary-sector manifest, global 46-leaf atlas, and
the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N34_certificate_1.md
