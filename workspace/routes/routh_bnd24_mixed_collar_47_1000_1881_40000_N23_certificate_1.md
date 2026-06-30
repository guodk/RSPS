PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no `memory.md` was present in `/home/gdk/guodk/RSPR/workspace`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-141 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 47/1000
E = 1881/40000
cell N23 closed box:
  h1 in [H,G], h2 in [G,E], h3 in [0,H], h4,h5 in [0,E]
raw ownership:
  h2 > G, h3 < H, h1 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = 47/1000 + x2/40000
h3 = (23/1000) x3
h4 = (1881/40000) x4
h5 = (1881/40000) x5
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
This is a fixed exact-order-five numerator. The fixed selector passed, so
there is no exact failing vertex, frequency slab, or Bernstein coefficient to
record. The adaptive selector from the all-large packets and subdivision were
not needed.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=G`, `h3=H`, the endpoint `t=0`, and compactified
infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient N23 box. Therefore it
  certifies the selected contribution `N23 cap {S_24<=0}` as a subset of that
  box.
- The selected contribution is nonempty by the strict raw-interior selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed N23 box and overlap convention.
Other cells in the shell `[47/1000,1881/40000]`, higher shells,
non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- As a replay sanity check, the same code reproduced the selected-leaf ledger
  in the N12 input packet exactly.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed N23 box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[32087041/500000, 1295970487/20000000]` |
| `S_13` | `[14348832987/20000000, 58083780641/80000000]` |
| `S_14` | `[1433793423930112351/800000000000000, 60166501864894364407/32000000000000000]` |
| `S_15` | `[14330982565410997781889/32000000000000000000, 7109139061602459/12800000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[1444640487/20000000, 36306041/500000]` |
| `S_23` | `[669070656491/10000000000, 1478564583/20000000]` |
| `S_24` | `[-1384900309623800097/32000000000000000, 4365229693/400000000]` |

Owned strict selected witness:
```text
h=(7/200, 1881/40000, 0, 1881/40000, 1881/40000)
```
has `h1 in (23/1000,47/1000)`, `h2>47/1000`, `h3<23/1000`, and
```text
S_24(k2) = -190167406445584937/6400000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed N23 box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 33938541/1000000, 15028063807/40000000, 1735009860232692351/1600000000000000, 49633316757826314401889/64000000000000000000` |
| `k2` | `6273/1000, 1570100487/40000000, 1063614492241/20000000000, 326358603561799903/64000000000000000, 16931810711389740767543/2560000000000000000000` |
| `k3` | `6273/1000, 71207331/1000000, 392865951137/1000000000, 21216472552328439903/64000000000000000, 1100731812487351790607543/2560000000000000000000` |
| `k4` | `3703/1000, 603014657/40000000, 4199462954371/40000000000, 3799577774469451/6400000000000, 1074131944844981408286537/2560000000000000000000` |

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
| `k1` | `38027/80000, 777547/640000, 19964303/13107200, 181827/102400, 15843683/8192000, 10333479/5242880, 791/400, 2845359/2560000, 3045757/6400000` |
| `k2` | `1930933/2560000, 1181167991/2621440000, 3300131/16384000, 117156061/2621440000, 787797937/83886080000, 1739621669/536870912000, 285416617/104857600000, 1557/320000, 563927/640000` |
| `k3` | `1987017/12800000, 402721/2560000, 592806591/2621440000, 1332439/3276800, 1741032469/2621440000, 67944995737/83886080000, 2375102420353/2684354560000, 307199/320000, 1` |
| `k4` | `28119/40000, 2290611/1310720, 1608141/1024000, 430762769/327680000, 490892331/419430400, 367929536039/335544320000, 163579/160000, 705867/2560000, 703631/2560000` |

Global strict compactified lower bound:
```text
285416617/104857600000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
N23 box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[28119/40000, 3/4]` | `F_i(0) >= 28119/40000 > 0` |
| `k2,k3` | `[5/4, 51881/40000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared face `h2=G=47/1000` belongs first to prior mixed/all-large
  shell packets. This packet certifies the face but does not claim new raw
  ownership there.
- The faces `h1=H`, `h1=G`, and `h3=H` are threshold faces assigned by the
  deterministic first-high/first-low overlap convention to adjacent mixed
  cells or all-large/lower-priority coverage. This packet certifies those
  faces but does not claim them as new raw interiors.
- The raw owned part is `h2>47/1000`, `h3<23/1000`, and
  `23/1000<h1<47/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h2=E`, free-coordinate faces, or `h4,h5` faces is harmless under
  the stated priority convention.

Checksum:
```text
rank_141_cell: N23 only
newly_certified_cells: N23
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N23_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,47/1000],
h2 in [47/1000,1881/40000],
h3 in [0,23/1000],
h4,h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 141 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N23` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md
