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
- Same-shell completed packets through `N43`:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N34_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N43_certificate_1.md`
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role format packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N51_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-173 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N51_certificate_1.md`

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
cell N51 closed box:
  h1 in [0,H], h2,h3,h4 in [0,G], h5 in [G,E]
raw ownership:
  h5 > G, h1 < H, h1,h2,h3,h4 < G
```

Normalized replay coordinates:
```text
h1 = (23/1000) x1
h2 = (1881/40000) x2
h3 = (1881/40000) x3
h4 = (1881/40000) x4
h5 = 1881/40000 + (7/400000) x5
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
so there is no exact failing vertex, frequency slab, or Bernstein coefficient
to record. The adaptive selectors from the all-large context and exact
subdivision were not used.

Boundary cases:
- All height faces of the closed `N51` box are included.
- The lower shared high face `h5=G`, the low-threshold face `h1=H`, and the
  high-threshold faces `h2=G`, `h3=G`, `h4=G` are certified but not newly
  owned.
- The upper shell face `h5=E`, the zero faces, the frequency endpoint `t=0`,
  and compactified infinity are included.

## Exhaustiveness
Argument:
- This packet certifies the single rank-173 cell `N51` only.
- Certification is on the full closed ambient `N51` box. Therefore it covers
  the selected contribution `N51 cap {S_24<=0}` as a subset of that box.
- The selected contribution is nonempty by the strict raw-owned selected
  witness recorded in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Hence the all-frequency check is exhausted by the 32 height
  corners and exact univariate Bernstein coefficients on each declared
  compactified frequency slab.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N51` box and overlap convention.
- Other active deterministic mixed cells in the shell
  `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- As a replay sanity check, the same code reproduced the current-shell `N41`
  selected-leaf, Hurwitz, and all-frequency ledgers exactly before applying
  the same code path to the present `N51` box.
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
- The fixed-selector all-frequency ledger has positive compactified Bernstein
  lower bounds on every vertex and slab.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, the all-frequency table is equivalent to checking all 32
  height corners with exact univariate Bernstein coefficients on the listed
  compactified-frequency slabs.
- Numerical roots, floating SDP, sampled plots, WSPR-only data, or solver
  status are not used as evidence.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N51` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[1287079/20000, 1045643/16000]` |
| `S_13` | `[143832175541/200000000, 2343919749771/3200000000]` |
| `S_14` | `[1468935331096836831/800000000000000, 2430090466599506907/1280000000000000]` |
| `S_15` | `[143756298582936729490473/320000000000000000000, 2370823058903450068869/5120000000000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[230119/3200, 1458321/20000]` |
| `S_23` | `[53749875900993/800000000000, 2533817/32000]` |
| `S_24` | `[-13884864749616248271/320000000000000000, 10888299339/800000000]` |

Corner check for the selected slot:
```text
S_24 corner min = -13884864749616248271/320000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 10888299339/800000000
  at x=(0,0,0,0,0).
```

Owned strict selected witness:
```text
h=(23/2000, 1881/80000, 1881/80000, 1881/80000, 37627/800000)
```
has `h5>1881/40000`, `h1<23/1000`, and
`h1,h2,h3,h4<1881/40000`, with
```text
S_24(k2) = -75212356485432083451/5120000000000000000 < 0.
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- On the selected part `S_24<=0`, the first LOW slot is exactly `(2,4)`.
- No selected-cell emptiness certificate is claimed.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N51` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 1361619/40000, 150649675541/400000000, 1770757296057816831/1600000000000000, 497909997221658455690473/640000000000000000000` |
| `k2` | `25/4, 250119/6400, 85189505640993/1600000000000, 3153071507382351729/640000000000000000, 1635867100245589576984593/256000000000000000000000` |
| `k3` | `25/4, 565/8, 621342186839/1600000000, 208573984132567137729/640000000000000000, 108211728725706084695146593/256000000000000000000000` |
| `k4` | `3727/1000, 609208513/40000000, 4244655481551/40000000000, 38601583601882084407/64000000000000000, 108541307107550999772450017/256000000000000000000000` |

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
| `k1` | `758611/1600000, 631643/512000, 4035622209/2621440000, 234153/131072, 5079203731/2621440000, 165346446063/83886080000, 631881/320000, 28341953/25600000, 386119/800000` |
| `k2` | `19195051/25600000, 11725345937/26214400000, 6542337/32768000, 1148373523/26214400000, 7524843759/838860800000, 81498550471/26843545600000, 109065627/41943040000, 15553/3200000, 2249309/2560000` |
| `k3` | `3923859/25600000, 3969331/25600000, 5867581937/26214400000, 105861/262144, 17295938803/26214400000, 675141771759/838860800000, 23603048818951/26843545600000, 3053173/3200000, 1` |
| `k4` | `281183/400000, 4621398609/2621440000, 25923981/16384000, 3464447203/2621440000, 98584753263/83886080000, 2953848524839/2684354560000, 328119/320000, 7100201/25600000, 7116233/25600000` |

Global strict compactified lower bound:
```text
109065627/41943040000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient multi-index: (1,1,1,1,1,2)
value: 109065627/41943040000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N51`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 28119/40000]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[51881/40000, 518817/400000]` | `F_i(0) >= 51881/40000 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict endpoint and infinity
ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h5=G=1881/40000` belongs first to the prior
  mixed-shell closure `[47/1000,1881/40000]` or all-large overlap coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N51` ownership and belongs
  to adjacent deterministic mixed cells or all-large/lower-priority coverage
  under the first-high/first-low convention.
- The high-threshold faces `h2=G`, `h3=G`, and `h4=G` are not raw `N51`
  ownership and are assigned to adjacent first-high cells or prior lower-shell
  coverage under the accepted overlap convention.
- The raw owned part is `h5>1881/40000`, `h1<23/1000`, and
  `h1,h2,h3,h4<1881/40000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h5=E`, zero faces, or threshold faces is harmless under the
  stated priority convention.

Checksum:
```text
rank_173_cell: N51 only
newly_certified_cells: N51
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N51_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [0,23/1000],
h2,h3,h4 in [0,1881/40000],
h5 in [1881/40000,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet supports
the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 173 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, final atlas
assembly, and the final bridge to the original fifth-order interval-family
target remain open.

## Recommendation
PASS_AUDIT for the declared local `N51` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and
the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N51_certificate_1.md
