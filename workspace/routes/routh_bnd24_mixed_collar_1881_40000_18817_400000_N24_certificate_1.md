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
- Same-shell completed packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`.
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`.
- Prior same-role packet for replay calibration:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-163 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N24_certificate_1.md`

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
cell N24 closed box:
  h1 in [H,G], h2 in [G,E], h3 in [H,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h2 > G, h4 < H, h1 in (H,G), h3 > H
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = 1881/40000 + (7/400000) x2
   = (18810+7 x2)/400000
h3 = 23/1000 + (9617/400000) x3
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
so there is no fixed-selector failing vertex, frequency slab, or Bernstein
coefficient to report. No adaptive selector, WSPR selector, subdivision,
sampled-frequency evidence, pairwise segment evidence, or no-common-selector
claim is used.

Boundary cases included: every face of the closed height box, the threshold
faces `h1=H`, `h1=G`, `h2=G`, `h3=H`, `h4=H`, all zero/free-coordinate faces,
the upper shell faces at `E`, the frequency endpoint `t=0`, and compactified
infinity.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-163 cell `N24` only.
  - Certification is on the full closed ambient `N24` box, so it covers the
    selected contribution `N24 cap {S_24<=0}` even though part of the closed
    box lies outside the selected leaf.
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
  - Other cells in the shell `[1881/40000,18817/400000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
    final assembly, and the original fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The replay code was first calibrated against the prior
  `[47/1000,1881/40000]` `N24` packet and reproduced its selected-leaf,
  Hurwitz, and all-frequency ledgers exactly.
- No script, table, route, proof, status, or log file was written by the
  replay.

Representative checks:
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and both signs for `S_24`, with an exact strict selected
  witness.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified Bernstein
  lower bounds on every vertex and slab.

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
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[51300463839/800000000, 12950530959/200000000]` |
| `S_13` | `[574757383614247/800000000000, 58115882119686503/80000000000000]` |
| `S_14` | `[231929001323018323/128000000000000, 60289115210776314286951/32000000000000000000]` |
| `S_15` | `[2313370952777257875797220249/5120000000000000000000000, 178077925244299509/320000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[14455560959/200000000, 58128159839/800000000]` |
| `S_23` | `[215189421473796809/3200000000000000, 1448831591899/20000000000]` |
| `S_24` | `[-57103414525045820316153/1280000000000000000000, 1325922795063/640000000000]` |

Owned strict selected witness:
```text
h=(7/200, 37627/800000, 2801/80000, 23/2000, 18817/800000)
```
has `h1 in (23/1000,1881/40000)`, `h2>1881/40000`, `h3>23/1000`, and
`h4<23/1000`, with
```text
S_24(k2) = -1083880184387623606001/51200000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N24` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 54262843839/1600000000, 601908039533747/1600000000000, 280144309925718323/256000000000000, 8012522136589774968777820249/10240000000000000000000000` |
| `k2` | `6273/1000, 15710160959/400000000, 341520628518396809/6400000000000000, 11579882760793541483847/2560000000000000000000, 6007840034306622812025048999/1024000000000000000000000000` |
| `k3` | `6273/1000, 2849219513/40000000, 6261340039114979/16000000000000, 848697195982427464443847/2560000000000000000000, 440318533128015069820363368999/1024000000000000000000000000` |
| `k4` | `148119/40000, 240817164777/16000000000, 1685970837079841/16000000000000, 15210796653145216427/25600000000000000, 429988140411855317295830658601/1024000000000000000000000000` |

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
| `k1` | `1920549/4000000, 31271149/25600000, 64101473/41943040, 29161329/16384000, 5079894571/2621440000, 6624761463/3355443200, 633721/320000, 7106183/6400000, 30418581/64000000` |
| `k2` | `4805647/6400000, 2925229243/6553600000, 32422797/163840000, 225535907/5242880000, 7202645139/838860800000, 76328304379/26843545600000, 20714427653/8388608000000, 15539/3200000, 22613447/25600000` |
| `k3` | `4026907/25600000, 20114481/128000000, 5846349847/26214400000, 823743/2048000, 540830891/819200000, 21140216727/26214400000, 739467591899/838860800000, 1531183/1600000, 1` |
| `k4` | `281183/400000, 183671951/104857600, 258136647/163840000, 34620036733/26214400000, 1579049721/1342177280, 29596015099681/26843545600000, 3290383/3200000, 7058489/25600000, 35065141/128000000` |

Global strict compactified lower bound:
```text
20714427653/8388608000000 > 0.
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
- The lower shared high face `h2=G=1881/40000` belongs to the prior
  `[47/1000,1881/40000]` mixed-shell closure or adjacent lower-priority
  coverage. This packet certifies the face but does not claim new raw
  ownership there.
- The threshold faces `h1=H`, `h1=G`, `h3=H`, and `h4=H` are certificate
  faces, not new raw ownership. They are assigned to adjacent deterministic
  mixed cells, all-large packets, or lower-priority coverage according to the
  first-high / first-low convention used in the preceding same-shell packets.
- The raw owned part is `h2>1881/40000`, `h4<23/1000`,
  `23/1000<h1<1881/40000`, and `h3>23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h2=E`, `h3=E`, `h5=0`, `h5=E`, or other free-coordinate faces
  is harmless under the stated priority convention.

Checksum:
```text
rank_163_cell: N24 only
newly_certified_cells: N24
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N24_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,1881/40000],
h2 in [1881/40000,18817/400000],
h3 in [23/1000,18817/400000],
h4 in [0,23/1000],
h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 163 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha
shells, off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and
final atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N24` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full mixed shell, full top-level
`BND_(2,4)` leaf, full boundary-sector manifest, global 46-leaf atlas, and
the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N24_certificate_1.md
