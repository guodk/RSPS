PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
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
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role format packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-165 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N31_certificate_1.md`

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
cell N31 closed box:
  h1 in [0,H], h2 in [0,G], h3 in [G,E], h4,h5 in [0,E]
raw ownership:
  h3 > G, h1 < H, h1,h2 < G
```

Normalized replay coordinates:
```text
h1 = (23/1000) x1
h2 = (1881/40000) x2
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

Fixed selector tested first and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This is a fixed exact-order-five real numerator. The fixed selector passes,
so no failing fixed-selector vertex, frequency slab, or Bernstein coefficient
exists for this cell. No adaptive selector or subdivision is used.

Boundary cases:
- All faces of the closed height box are included.
- The overlap faces `h3=G`, `h1=H`, and `h2=G` are certified but not newly
  owned.
- The frequency endpoint `t=0` and compactified infinity are included below.

## Exhaustiveness
Argument:
- This packet certifies the single rank-165 cell `N31` only.
- The certificate is on the full closed ambient `N31` box. Therefore it
  certifies the selected contribution `N31 cap {S_24<=0}` as a subset of that
  box.
- The selected contribution is nonempty. A strict raw-owned selected witness is
  ```text
  h=(23/2000, 1881/80000, 37627/800000, 18817/800000, 18817/800000),
  S_24(k2) = -685901369204025542733/51200000000000000000 < 0.
  ```
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N31` box and overlap
convention. Other cells in the shell `[1881/40000,18817/400000]`, higher
mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
final assembly, and the original fifth-order target remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- No script, table, route, proof, status, or log file was written by the
  replay.

Representative checks:
- The selected-leaf ledger has strict positive lower bounds for all earlier
  priority tests and both signs for `S_24`, with an exact strict selected
  witness.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has positive compactified
  Bernstein lower bounds on every vertex and slab.

Reproducibility notes:
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- As a replay sanity check, the same code reproduced the same-shell `N21`
  ledger entries
  `S_24 in [-3472673397591869181/80000000000000000,1978993839/102400000]`
  and global all-frequency lower bound `67995279/26214400000`.
- For fixed `b`, `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five
  height variables, so the all-frequency table is exhausted by the 32 height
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
| `S_12` | `[12870783/200000, 5220691/80000]` |
| `S_13` | `[576987027503/800000000, 117252621999297/160000000000]` |
| `S_14` | `[144459030253514149569/80000000000000000, 12150470293580317657/6400000000000000]` |
| `S_15` | `[14429643648959265256358127/32000000000000000000000, 57423800282553/102400000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[5760499/80000, 14583217/200000]` |
| `S_23` | `[532758878619501/8000000000000, 60905991839/800000000]` |
| `S_24` | `[-138889081690442616693/3200000000000000000, 52561797297/3200000000]` |

Corner check for the selected slot:
```text
S_24 corner min = -138889081690442616693/3200000000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 52561797297/3200000000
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
| `k1` | `3727/1000, 13616183/400000, 604219407503/1600000000, 174736302437302749569/160000000000000000, 49978080264899216370158127/64000000000000000000000` |
| `k2` | `25/4, 6260499/160000, 847155316019501/16000000000000, 31486293841457583307/6400000000000000000, 16335624511943498998587819/2560000000000000000000000` |
| `k3` | `25/4, 2826881/40000, 62087016670511/160000000000, 2085682896951886947907/6400000000000000000, 1082087743547887130652266019/2560000000000000000000000` |
| `k4` | `3727/1000, 609207813/40000000, 169991251540181/1600000000000, 961573073690671/1600000000000, 108730045496316134290221017/256000000000000000000000` |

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
| `k1` | `3793013/8000000, 31243507/25600000, 1603869431/1048576000, 1167003/655360, 5073414013/2621440000, 33053850717/16777216000, 631881/320000, 7085483/6400000, 15444739/32000000` |
| `k2` | `4798747/6400000, 183207273/409600000, 6542211/32768000, 1148254453/26214400000, 7521020289/838860800000, 81378030841/26843545600000, 2721973929/1048576000000, 15539/3200000, 22530689/25600000` |
| `k3` | `19618581/128000000, 793841/5120000, 5867480297/26214400000, 330813/819200, 540495731/819200000, 42196226079/52428800000, 1475186548633/1677721600000, 1526583/1600000, 1` |
| `k4` | `281183/400000, 919090419/524288000, 51659841/32768000, 34586531191/26214400000, 7880591511/6710886400, 29527326392803/26843545600000, 3281183/3200000, 35500767/128000000, 7116191/25600000` |

Global strict compactified lower bound:
```text
2721973929/1048576000000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 2721973929/1048576000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, slab, or coefficient to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N31`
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
  mixed-shell summary through `[47/1000,1881/40000]` or adjacent lower-priority
  coverage. This packet certifies the face but does not claim new raw
  ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N31` ownership. It belongs
  to adjacent deterministic mixed cells or all-large coverage according to the
  first-high/first-low convention.
- The high-threshold face `h2=G=1881/40000` is not raw `N31` ownership. It is
  assigned to adjacent first-high cells or prior coverage under the accepted
  overlap convention.
- The raw owned part is `h3>1881/40000`, `h1<23/1000`, and
  `h1,h2<1881/40000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h3=E`, free-coordinate faces, or zero faces is harmless under
  the stated priority convention.

Checksum:
```text
rank_165_cell: N31 only
newly_certified_cells: N31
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N31_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [0,23/1000],
h2 in [0,1881/40000],
h3 in [1881/40000,18817/400000],
h4,h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 165 only. It
is not a proof of the original fifth-order target, not a full
`[1881/40000,18817/400000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a counterexample, not an
obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha
shells, off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and
final atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N31` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N31_certificate_1.md
