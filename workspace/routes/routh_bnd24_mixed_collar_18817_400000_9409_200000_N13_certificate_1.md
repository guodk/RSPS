# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_summary_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_bnd24_current_shell_batch_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current mixed-collar dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N13_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000
cell N13 closed box:
  h1 in [G,E], h2 in [H,E], h3 in [0,H], h4,h5 in [0,E]
raw ownership:
  h1 > G, h2 > H, h3 < H
```

Normalized replay coordinates:
```text
h1 = 18817/400000 + (1/400000) x1
h2 = 23/1000 + (4809/200000) x2
h3 = (23/1000) x3
h4 = (9409/200000) x4
h5 = (9409/200000) x5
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

Primary selector tested and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This fixed exact-order-five numerator passes. The rank-106 all-large selector
and subdivision were not used.

- Constraints:
  - The earlier selected-leaf priority inequalities and the four-vertex
    Hurwitz inequalities are checked on the full closed height box by exact
    tensor-Bernstein bounds.
  - All-frequency positivity is checked for the same fixed numerator on all
    four accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
  - The fixed-`b` Kharitonov bridge remains the source-theorem bridge from the
    four supplied vertices to the interval family for this local cell.
- Boundary cases:
  - All closed height-box faces are included.
  - `t=0` is included through the endpoint ledger.
  - Compactified infinity is included through `u=t/(1+t)` and `b0=1`.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-179 cell `N13` only.
  - Certification is on the full closed `N13` height box. Since the fixed
    selector and Hurwitz checks hold on the whole closed box, they cover the
    selected contribution `N13 cap {S_24<=0}` and all closed overlap faces.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Therefore all-frequency positivity is exhausted by the 32
    height corners and exact univariate Bernstein coefficients on each
    declared `u`-slab.
- Symmetry or quotient reductions:
  - No symmetry is used. The only quotient/compactification reductions are
    `omega -> t=omega^2` and `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N13` box and overlap convention.
  - Other cells in the shell `[18817/400000,9409/200000]`, residual
    non-all-large or non-`BND_(2,4)` regions, the full top-level
    `BND_(2,4)` cover, the 46-leaf atlas, final assembly, and the original
    fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run as `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and
    height-corner plus univariate Bernstein bounds on the unit height box
    times each frequency slab.
  - No script, table, route other than this assigned output, proof, status, or
    log file was written.
- Representative checks:
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`, with an exact strict selected
    witness.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The same nine fixed-selector frequency slabs used in the previous `N13`
    mixed-collar certificate were replayed:

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N13` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this packet certifies the selected
contribution by the displayed selected witness; it does not assert that the
entire closed `N13` box lies in `BND_(2,4)`.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 1281183/200000]` |
| `S_12` | `[6399525593/100000000, 2568775650847/40000000000]` |
| `S_13` | `[57223798770709/80000000000, 11521323564871554401/16000000000000000]` |
| `S_14` | `[1430381577160238199723039/800000000000000000000, 2984171114606114118301007/1600000000000000000000]` |
| `S_15` | `[71467715983578070401343816049/160000000000000000000000000, 70518679298022259731/128000000000000000]` |
| `S_21` | `[2318817/200000, 1159409/100000]` |
| `S_22` | `[2902644250847/40000000000, 7291496593/100000000]` |
| `S_23` | `[267605508615537671/4000000000000000, 23948034146799/320000000000]` |
| `S_24` | `[-17326997411958393290261/400000000000000000000, 12637326264281/1280000000000]` |

Owned strict selected witness:
```text
h=(9409/200000, 9409/200000, 0, 9409/200000, 9409/200000)
```
has `h1>18817/400000`, `h2>23/1000`, `h3<23/1000`, and
```text
S_24(k2) = -13740671228680934626961/400000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N13` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 6769821093/200000000, 59933567207909/160000000000, 1730704837769213692623039/1600000000000000000000, 247535602913138983907647716049/320000000000000000000000000` |
| `k2` | `2518817/400000, 3154525950847/80000000000, 425423880687437671/8000000000000000, 4062694415223490259739/800000000000000000000, 1053899495558710384788634251/160000000000000000000000000` |
| `k3` | `2518817/400000, 28543145291/400000000, 1257242324964781/3200000000000, 265187080752653740659739/800000000000000000000, 68791915430965154210802234251/160000000000000000000000000` |
| `k4` | `740591/200000, 602998279281/40000000000, 839865395906945071/8000000000000000, 18997348834536014787/32000000000000000, 134259151730068758587800776049/320000000000000000000000000` |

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
| `k1` | `190131/400000, 6226127/5120000, 319830557/209715200, 58253913/32768000, 50733796843/26214400000, 66157951071/33554432000, 6328017/3200000, 1418351/1280000, 15228323/32000000` |
| `k2` | `964013/1280000, 2949545887/6553600000, 8249827/40960000, 292802569/6553600000, 1966677509/209715200000, 21655823389/6710886400000, 710064939/262144000000, 1941/400000, 22643537/25600000` |
| `k3` | `993413/6400000, 1006711/6400000, 1481933587/6553600000, 3326687/8192000, 868174673/1310720000, 169355669609/209715200000, 236780292889/268435456000, 765591/800000, 1` |
| `k4` | `140591/200000, 1833970753/1048576000, 257735133/163840000, 34541513659/26214400000, 7875142467/6710886400, 29516888343247/26843545600000, 3281181/3200000, 1764601/6400000, 8794987/32000000` |

Global strict compactified lower bound:
```text
710064939/262144000000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 710064939/262144000000 > 0.
```

Thus the fixed selector has no exact failing vertex, slab, or coefficient in
this cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N13`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 3/4]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[5/4, 259409/200000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive infinity
ledger.

### Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h1=G=18817/400000` belongs to the previous
  mixed shell and all-large overlap packets. This packet certifies the face
  but does not claim new raw ownership there.
- The threshold faces `h2=H=23/1000` and `h3=H=23/1000` are certificate
  faces, not new raw ownership. They are assigned by the deterministic
  first-high/first-low mixed-cell overlap convention.
- The raw owned part is `h1>18817/400000`, `h2>23/1000`, and
  `h3<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlaps at `h1=E`, `h2=E`, or free-coordinate faces are harmless under the
  stated priority convention.

Checksum:
```text
rank_179_cell: N13 only
newly_certified_cells: N13
selector: (s+1)^5
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
```

## Conclusion Mapping
- Computation result:
  - `BND24_MIXED_COLLAR_18817_400000_9409_200000_N13_FIXED_SELECTOR_CERT_FOUND`
- Mathematical claim supported:
  - Local/non-terminal single-cell certificate for the selected contribution
    of closed mixed-collar cell `N13` under the accepted deterministic
    first-high/first-low overlap convention.
  - On the full displayed closed box, all earlier selected-leaf priority
    tests are strictly positive, the selected contribution is nonempty by an
    exact `S_24<0` witness, the four accepted Kharitonov vertices are Hurwitz,
    and the fixed exact-order-five numerator `(s+1)^5` gives strict
    all-frequency `SPR5` positivity on all four vertices.
  - The fixed-`b` Kharitonov bridge packet supports the local interval-family
    step for this supplied numerator on this cell.
- Remaining proof obligations:
  - This packet does not close the shell `[18817/400000,9409/200000]`; other
    single-cell packets in that shell remain separate obligations.
  - Full top-level `BND_(2,4)` coverage remains open.
  - Full 46-leaf atlas coverage remains open.
  - Final assembly and the original fifth-order target proof remain open.
  - No counterexample, obstruction, or branch exhaustion is claimed here.

## Recommendation
PASS_AUDIT for this local/non-terminal single-cell certificate only.

Local/non-terminal status: this artifact certifies only the selected
contribution of `N13` in the mixed collar
`[18817/400000,9409/200000]` at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

BND24_MIXED_COLLAR_18817_400000_9409_200000_N13_FIXED_SELECTOR_CERT_FOUND
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N13_certificate_1.md
