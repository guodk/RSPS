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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_23_500_47_1000_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-140 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`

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
cell N21 closed box:
  h1 in [0,H], h2 in [G,E], h3,h4,h5 in [0,E]
raw ownership:
  h2 > G, h1 < H
```

Normalized replay coordinates:
```text
h1 = (23/1000) x1
h2 = 47/1000 + x2/40000
h3 = (1881/40000) x3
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
This fixed exact-order-five selector passed. No failing fixed-selector
vertex, frequency slab, or coefficient exists for this cell, and no adaptive
selector or subdivision was used.

Boundary cases:
- All height faces of the closed N21 box are included.
- The overlap faces `h2=G` and `h1=H` are certified but not newly owned.
- The frequency endpoints `t=0` and compactified infinity are included in
  the endpoint/infinity ledger below.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient N21 box. Therefore it
  certifies the selected contribution `N21 cap {S_24<=0}` as a subset of
  that box.
- The selected contribution is nonempty by the strict selected witness in the
  selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed N21 box and overlap convention.
Other cells in the shell `[47/1000,1881/40000]`, higher shells, non-`BND_(2,4)`
leaves, the full 46-leaf atlas, final assembly, and the original fifth-order
target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- As a replay sanity check, the same code reproduced the selected-leaf,
  Hurwitz, and all-frequency ledgers in the N12 input packet.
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
The table gives exact tensor-Bernstein ranges on the full closed N21 box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[2022009/31250, 1045643/16000]` |
| `S_13` | `[14467301283/20000000, 2345048349771/3200000000]` |
| `S_14` | `[1445364567439642831/800000000000000, 243007218450429251/128000000000000]` |
| `S_15` | `[14447398101944108637969/32000000000000000000, 7177964759313/12800000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[230119/3200, 18081597/250000]` |
| `S_23` | `[53277895380993/800000000000, 240221/3200]` |
| `S_24` | `[-34706012330362669/800000000000000, 1237391/64000]` |

Owned strict selected witness:
```text
h=(0, 1881/40000, 0, 0, 1881/40000)
```
has `h2>47/1000`, `h1<23/1000`, and
```text
S_24(k2) = -6418782689241/5120000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed N21 box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 8553911/250000, 15152554663/40000000, 1749078432140622831/1600000000000000, 50036521780291071657969/64000000000000000000` |
| `k2` | `25/4, 250119/6400, 84717525120993/1600000000000, 7888740490133831/1600000000000000, 409282400649474286111/64000000000000000000` |
| `k3` | `25/4, 11347/160, 624374835089/1600000000, 521458765054931831/1600000000000000, 27053808845095759324111/64000000000000000000` |
| `k4` | `3727/1000, 609208513/40000000, 4244658090451/40000000000, 3839474478921859/6400000000000, 1085437663090088691440433/2560000000000000000000` |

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
| `k1` | `379309/800000, 776857/640000, 4985067/3276800, 726273/409600, 126556747/65536000, 33017163/16777216, 15797/8000, 712779/640000, 386119/800000` |
| `k2` | `481291/640000, 73446081/163840000, 408907/2048000, 14355881/327680000, 94091069/10485760000, 1019584037/335544320000, 3411441/1310720000, 389/80000, 561857/640000` |
| `k3` | `245253/1600000, 49619/320000, 73346987/327680000, 165833/409600, 13583777/20480000, 4244370397/5242880000, 148410061519/167772160000, 153599/160000, 1` |
| `k4` | `28119/40000, 915283/524288, 3211107/2048000, 26862449/20480000, 244821543/209715200, 183470600197/167772160000, 163119/160000, 443763/1600000, 88953/320000` |

Global strict compactified lower bound:
```text
3411441/1310720000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
N21 box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[28119/40000, 3/4]` | `F_i(0) >= 28119/40000 > 0` |
| `k2,k3` | `[5/4, 51881/40000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared face `h2=G=47/1000` belongs first to prior mixed/all-large
  packets. This packet certifies the face but does not claim new raw ownership
  there.
- The low-threshold face `h1=H=23/1000` is not raw N21 ownership. It belongs
  to adjacent first-low cells or all-large coverage according to the
  deterministic first-high/first-low convention.
- The raw owned part is `h2>47/1000` and `h1<23/1000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so any future
  adjacent-cell overlap at `h2=E` or other free-coordinate faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_140_cell: N21 only
newly_certified_cells: N21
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N21_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [0,23/1000],
h2 in [47/1000,1881/40000],
h3,h4,h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 140 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N21` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md
