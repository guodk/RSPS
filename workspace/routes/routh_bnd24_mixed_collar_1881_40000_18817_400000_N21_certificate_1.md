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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_summary_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-161 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`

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
cell N21 closed box:
  h1 in [0,H], h2 in [G,E], h3,h4,h5 in [0,E]
raw ownership:
  h2 > G, h1 < H
```

Normalized replay coordinates:
```text
h1 = (23/1000) x1
h2 = 1881/40000 + (7/400000) x2
   = (18810+7 x2)/400000
h3 = (18817/400000) x3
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

The fixed exact-order-five selector passed. No failing fixed-selector vertex,
frequency slab, or coefficient exists for this cell, and no adaptive selector
or subdivision was used.

Boundary cases:
- All height faces of the closed `N21` box are included.
- The overlap faces `h2=G` and `h1=H` are certified but not newly owned.
- The frequency endpoints `t=0` and compactified infinity are included in
  the endpoint/infinity ledger below.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N21` box. Therefore it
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

Missing cases: NONE inside the declared closed `N21` box and overlap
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
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The exact frequency compactification is
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)`.
- The same fixed numerator `(s+1)^5` is used for all four accepted vertices.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, `hat F_i(u;x)` is affine in the height variables, so the
  all-frequency table is equivalent to checking all 32 height corners with
  exact univariate Bernstein coefficients on the listed `u`-slabs.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N21` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[1294088787/20000000, 10456451/160000]` |
| `S_13` | `[144673433981/200000000, 234505749974379/320000000000]` |
| `S_14` | `[144535864287741740319/80000000000000000, 243009834100837789643/128000000000000000]` |
| `S_15` | `[2311394122631649152680461/5120000000000000000000, 717798794623137/1280000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[2301183/32000, 1446522187/20000000]` |
| `S_23` | `[5327466661668297/80000000000000, 2402147/32000]` |
| `S_24` | `[-3472673397591869181/80000000000000000, 1978993839/102400000]` |

Owned strict selected witness:
```text
h=(0, 18817/400000, 0, 0, 18817/400000)
```
has `h2>1881/40000`, `h1<23/1000`, and
```text
S_24(k2) = -6486392766260513/5120000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N21` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 1368628787/40000000, 9470374151/25000000, 174907363379580340319/160000000000000000, 8005675247082948446080461/10240000000000000000000` |
| `k2` | `25/4, 2501183/64000, 8471422253468297/160000000000000, 786645537342279319/160000000000000000, 408125077747309329445623/64000000000000000000000` |
| `k3` | `25/4, 453881/6400, 124874983993897/320000000000, 52142012545533381319/160000000000000000, 27052162522835992295779623/64000000000000000000000` |
| `k4` | `3727/1000, 6092052041/400000000, 42446131469307/400000000000, 383944548424233491/640000000000000, 10854048544800421504698922033/25600000000000000000000000` |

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
| `k1` | `3793013/8000000, 7768549/6400000, 99701263/65536000, 29050929/16384000, 5062274731/2621440000, 1320688203/671088640, 631881/320000, 14255611/12800000, 3861183/8000000` |
| `k2` | `9625709/12800000, 5875564611/13107200000, 2044437/10240000, 71763781/1638400000, 469971729/52428800000, 5082810937/1677721600000, 67995279/26214400000, 3883/800000, 5618549/6400000` |
| `k3` | `1226153/8000000, 124037/800000, 366716917/1638400000, 6633189/16384000, 8693555351/13107200000, 339548385507/419430400000, 11872776711899/13421772800000, 383997/400000, 1` |
| `k4` | `281183/400000, 36611331/20971520, 32111049/20480000, 2148991069/1638400000, 306025947/262144000, 917349578027/838860800000, 1631183/1600000, 2218773/8000000, 222379/800000` |

Global strict compactified lower bound:
```text
67995279/26214400000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N21` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 3/4]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[5/4, 518817/400000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h2=G=1881/40000` belongs first to the prior
  mixed-shell summary through `[47/1000,1881/40000]` or adjacent lower-priority
  coverage. This packet certifies the face but does not claim new raw
  ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N21` ownership. It belongs
  to adjacent deterministic cells or all-large coverage according to the
  first-high/first-low convention.
- The raw owned part is `h2>1881/40000` and `h1<23/1000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so any future
  adjacent-cell overlap at `h2=E` or free-coordinate faces is harmless under
  the stated priority convention.

Checksum:
```text
rank_161_cell: N21 only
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N21_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [0,23/1000],
h2 in [1881/40000,18817/400000],
h3,h4,h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 161 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha
shells, off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and
final atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N21` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md
