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
- Same-shell completed packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N15_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N21_certificate_1.md`
- Prior same-role and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_summary_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/STATUS.md`, rank-207 single-cell dispatch, plus the user-specified `N31` task.
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md`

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
cell N31 closed box:
  h1 in [0,H], h2 in [0,G], h3 in [G,E], h4,h5 in [0,E]
closed box pattern:
  (Lo,NotHi,Hi,Free,Free)
raw ownership:
  h3 > G, h1 < H, h2 < G
```

Normalized replay coordinates:

```text
h1 = (23/1000) x1
h2 = (9409/200000) x2
h3 = 9409/200000 + (1/4000000) x3
   = (188180+x3)/4000000
h4 = (188181/4000000) x4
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

The requested first test succeeds on the full closed ambient `N31` box. The
rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Boundary cases:
- All height-box faces are included in the certificate.
- The overlap faces `h3=G`, `h1=H`, and `h2=G` are certified but not newly
  owned.
- The frequency endpoint `t=0` and compactified infinity are included below.

## Exhaustiveness
Argument:
- This packet certifies the single rank-207 cell `N31` only.
- The certificate is on the full closed ambient `N31` box. Therefore it
  certifies the selected contribution `N31 cap {S_24<=0}` as a subset of that
  box.
- The selected contribution is nonempty. A strict raw-owned selected witness is

```text
h=(23/2000, 9409/400000, 376361/8000000,
   188181/8000000, 188181/8000000),
S_24(k2) = -343172342427018242771673/25600000000000000000000 < 0.
```

- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N31` box and overlap convention.
- Other deterministic cells in the shell `[9409/200000,188181/4000000]`,
  higher mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf
  atlas, final assembly, and the original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run through `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- As a replay sanity check, the same code reproduced the prior
  `[18817/400000,9409/200000]` `N31` selected-leaf, Hurwitz, and
  all-frequency ledgers exactly.

Representative checks:
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and both signs for `S_24`, with an exact strict selected
  witness.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified
  Bernstein lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, `hat F_i(u)=(1-u)^5 F_i(u/(1-u))` is affine in the five
  height variables. Thus the all-frequency table is exhausted by the 32 height
  corners and exact univariate Bernstein coefficients on the listed `u`-slabs.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N31` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[128707819/2000000, 26103499/400000]` |
| `S_13` | `[14424692872349/20000000000, 2931323581644207/4000000000000]` |
| `S_14` | `[14445913237047878791531/8000000000000000000, 1518813993844452668663/800000000000000000]` |
| `S_15` | `[14429473585621123373809490889/32000000000000000000000000, 1435598281090269/2560000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[28802411/400000, 145832181/2000000]` |
| `S_23` | `[26637088343129067/400000000000000, 1522624508219/20000000000]` |
| `S_24` | `[-69459852939665200034933/1600000000000000000000, 1313426701537/80000000000]` |

Corner check for the selected slot:

```text
S_24 corner min = -69459852939665200034933/1600000000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 1313426701537/80000000000
  at x=(0,0,0,0,0).
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- The selected part `S_24<=0` is nonempty.
- No selected-cell emptiness certificate is claimed.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N31` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 136161819/4000000, 15105501972349/40000000000, 17473644199967176791531/16000000000000000000, 49977972907812703944871490889/64000000000000000000000000` |
| `k2` | `25/4, 31302411/800000, 42356861129129067/800000000000000, 15726053083792933965067/3200000000000000000000, 81589609814325907931815273127/12800000000000000000000000000` |
| `k3` | `25/4, 14134409/200000, 6208698885411239/16000000000000, 1042828124103391052441167/3200000000000000000000, 5410381059738855493845266247227/12800000000000000000000000000` |
| `k4` | `3727/1000, 3046023607/200000000, 4249744086841223/40000000000000, 24039136720120991/40000000000000, 271821975169325536988708254593/640000000000000000000000000` |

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
| `k1` | `37930009/80000000, 312435451/256000000, 16038725363/10485760000, 5835027/3276800, 25367113157/13107200000, 165269499813/83886080000, 3159409/1600000, 70854819/64000000, 154447277/320000000` |
| `k2` | `47987371/64000000, 7328265631/16384000000, 65421493/327680000, 11481816979/262144000000, 75183527527/8388608000000, 812877439663/268435456000000, 27183740847/10485760000000, 155277/32000000, 225306377/256000000` |
| `k3` | `196181683/1280000000, 7938263/51200000, 58674255071/262144000000, 3308119/8192000, 10809897691/16384000000, 105490452343/131072000000, 7375926250547/8388608000000, 15265819/16000000, 1` |
| `k4` | `2811819/4000000, 4595461291/2621440000, 516599433/327680000, 345865717063/262144000000, 78805956471/67108864000, 295273300718179/268435456000000, 32811819/32000000, 355002681/1280000000, 71161113/256000000` |

Global strict compactified lower bound:

```text
27183740847/10485760000000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 27183740847/10485760000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N31`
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
  mixed-shell closure through `[18817/400000,9409/200000]` or adjacent
  lower-priority coverage. This packet certifies the face but does not claim
  new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N31` ownership. It belongs
  to adjacent deterministic mixed cells or all-large coverage according to the
  first-high/first-low convention.
- The high-threshold face `h2=G=9409/200000` is not raw `N31` ownership. It
  is assigned to adjacent first-high cells or prior coverage under the
  accepted overlap convention.
- The raw owned part is `h3>9409/200000`, `h1<23/1000`, and
  `h2<9409/200000` inside the displayed closed box.
- The upper shell face `h3=E=188181/4000000` is included in this shell under
  the lower-face-to-prior convention for future higher shells.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at free-coordinate faces or zero faces is harmless under the stated
  priority convention.

Checksum:

```text
rank_207_cell: N31 only
newly_certified_cells: N31
shell: [9409/200000,188181/4000000]
selector: (s+1)^5
rank_106_all_large_selector_used: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
shell_closed_by_this_packet: no
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:

```text
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N31_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [0,23/1000],
h2 in [0,9409/200000],
h3 in [9409/200000,188181/4000000],
h4,h5 in [0,188181/4000000],
closed-box pattern (Lo,NotHi,Hi,Free,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 207 only. It
is not a proof of the original fifth-order target, not a full
`[9409/200000,188181/4000000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[9409/200000,188181/4000000]`, higher mixed-below-alpha
shells, local alpha-exterior and off-chart `BND_(2,4)` residuals, other
top-level leaves, final atlas assembly, and the original fifth-order target
remain open.

## Recommendation
PASS_AUDIT for the declared local `N31` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the global boundary-sector manifest, the 46-leaf atlas,
final assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md
