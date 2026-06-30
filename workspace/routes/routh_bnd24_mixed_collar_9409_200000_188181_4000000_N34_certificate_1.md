# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially the active rank-209
  `N34` dispatch
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N32_certificate_1.md`
- Prior same-role replay reference:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N34_certificate_1.md`
- Batch/routing context found by grep:
  `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_bnd24_current_shell_batch_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/STATUS.md`, rank-209 single-cell
  dispatch, plus the user-specified `N34` task.
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below.
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N34_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.
The replay itself wrote no script or table file; this assigned artifact is the
only write.

## Finite Universe
Certified cell:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N34 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [0,H], h5 in [0,E]
closed box pattern:
  (Mid,Mid,Hi,Lo,Free)
raw ownership:
  h3 > G, h4 < H, h1,h2 in (H,G)
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = 9409/200000 + (1/4000000) x3
   = (188180+x3)/4000000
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

The requested first test succeeds on the full closed ambient `N34` box. The
exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=G`, `h4=H`, the upper shell face
`h3=E`, the free-coordinate faces `h5=0` and `h5=E`, the endpoint `t=0`, and
compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the single rank-209 cell `N34` only.
- The certificate is on the full closed ambient `N34` box. Therefore it
  certifies the selected contribution `N34 cap {S_24<=0}` even though part of
  the closed box lies outside the selected leaf.
- The selected contribution is nonempty by the strict raw-owned selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Thus the all-frequency tensor-Bernstein check is exhausted by
  the 32 height corners and exact univariate Bernstein coefficients on each
  declared compactified frequency slab.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N34` box and overlap convention.
- Other cells in the shell `[9409/200000,188181/4000000]`, higher
  mixed-below-alpha shells, local alpha-exterior and off-chart
  `BND_(2,4)` residuals, other top-level leaves, the full 46-leaf atlas,
  final assembly, and the original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run through `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- As a replay sanity check, the same code reproduced the prior
  `[18817/400000,9409/200000]` `N34` selected-leaf, Hurwitz, endpoint, and
  all-frequency ledgers exactly before applying the same code path to this
  cell.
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
  evidence, edge-only evidence, pairwise evidence, no-common-selector claims,
  and obstruction evidence are not used.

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
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[6394716543/100000000, 6470458343/100000000]` |
| `S_13` | `[14347020054430737/20000000000000, 290579549168335033/400000000000000]` |
| `S_14` | `[144911553933664297/80000000000000, 150723038950487478875497/80000000000000000000]` |
| `S_15` | `[722475911441397856550160721/1600000000000000000000000, 142462408791131811/256000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[7232586343/100000000, 7296305643/100000000]` |
| `S_23` | `[5379620728296915861/80000000000000000, 456143535491/6250000000]` |
| `S_24` | `[-713964729888229012193549/16000000000000000000000, 112757826869/200000000000]` |

Owned strict selected witness:

```text
h=(14009/400000, 14009/400000, 188181/4000000, 0, 0)
```

has `23/1000<h1,h2<9409/200000`, `h3>9409/200000`, `h4<23/1000`, and

```text
S_24(k2) = -9959289406200099247/1280000000000000000 < 0.
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- The selected part `S_24<=0` is nonempty.
- No selected-cell emptiness certificate is claimed.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N34` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6765012043/200000000, 15023521263730737/40000000000000, 174997762827969797/160000000000000, 2502369980048803833868160721/3200000000000000000000000` |
| `k2` | `6273/1000, 7859886343/200000000, 8537911789734915861/160000000000000000, 144566385985842573906451/32000000000000000000000, 750036577010414710932544855631/128000000000000000000000000000` |
| `k3` | `6273/1000, 4443989/62500, 6243365614995243/16000000000000, 10608602355705496810926451/32000000000000000000000, 55039349178426500150009205475631/128000000000000000000000000000` |
| `k4` | `740591/200000, 602036469281/40000000000, 843463066150402329/8000000000000000, 4757441336951572003/8000000000000000, 53793308273201812371419436552969/128000000000000000000000000000` |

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
| `k1` | `19205457/40000000, 7839427/6400000, 502174727/327680000, 5844963/3276800, 25427971157/13107200000, 165712893813/83886080000, 3168609/1600000, 35422707/32000000, 60836347/128000000` |
| `k2` | `11996059/16000000, 29219052399/65536000000, 506597/2560000, 1409475707/32768000000, 8999424869/1048576000000, 95288993513/33554432000000, 51710624457/20971520000000, 77639/16000000, 5660573/6400000` |
| `k3` | `10067101/64000000, 201141297/1280000000, 3653916381/16384000000, 6581237/16384000, 43149690709/65536000000, 1686155841613/2097152000000, 58975088273341/67108864000000, 15263729/16000000, 1` |
| `k4` | `2811819/4000000, 4601533291/2621440000, 64714497/40960000, 8680911649/6553600000, 49493307069/41943040000, 7420999902769/6710886400000, 33/32, 17646009/64000000, 21915331/80000000` |

Global strict compactified lower bound:

```text
51710624457/20971520000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 1
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 51710624457/20971520000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, Bernstein coefficient,
rank-106 selector replay, or subdivision ledger to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N34`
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
- The lower shared high face `h3=G=9409/200000` belongs first to the prior
  mixed-shell closure through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h4=H=23/1000` is not raw `N34` ownership. It
  belongs to adjacent deterministic mixed cells or all-large/lower-priority
  coverage under the first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority
  conventions, not claimed as new raw interior by this packet.
- The raw owned part is `h3>9409/200000`, `h4<23/1000`, and
  `23/1000<h1,h2<9409/200000` inside the displayed closed box.
- The upper shell face `h3=E=188181/4000000` is included in this shell under
  the lower-face-to-prior convention for future higher shells.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h5=0`, `h5=E`, or other threshold faces is harmless under the
  stated priority convention.

Checksum:

```text
rank_209_cell: N34 only
newly_certified_cells: N34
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
Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N34_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2 in [23/1000,9409/200000],
h3 in [9409/200000,188181/4000000],
h4 in [0,23/1000],
h5 in [0,188181/4000000],
closed-box pattern (Mid,Mid,Hi,Lo,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices, including `t=0` and infinity.

Local/non-terminal status: this certificate covers only the single rank-209
`N34` mixed-collar cell in the declared shell. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[9409/200000,188181/4000000]`, higher mixed-below-alpha
shells, local alpha-exterior and off-chart `BND_(2,4)` residuals, other
top-level leaves, full atlas assembly, and the original fifth-order target
remain open.

## Recommendation
PASS_AUDIT for the declared local `N34` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N34_certificate_1.md
