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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-158 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N13 closed box:
  h1 in [G,E], h2 in [H,E], h3 in [0,H], h4,h5 in [0,E]
raw ownership:
  h1 > G, h2 > H, h3 < H
```

Normalized replay coordinates:
```text
h1 = 1881/40000 + (7/400000) x1
h2 = 23/1000 + (9617/400000) x2
h3 = (23/1000) x3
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

Primary selector tested and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This is a fixed exact-order-five numerator. The fixed-selector test passes,
so the adaptive selectors from the all-large context are not used, and no
subdivision is used.

- Constraints:
  - All selected-leaf and Hurwitz inequalities are checked on the full closed
    height box above by exact tensor-Bernstein bounds.
  - All-frequency positivity is checked for the same fixed numerator on all
    four accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
  - The local fixed-`b` Kharitonov bridge remains the source-theorem bridge
    from the four supplied vertices to the interval family for this local
    cell.
- Boundary cases:
  - All closed height-box faces are included.
  - `t=0` is included through the endpoint ledger.
  - Compactified infinity is included through `u=t/(1+t)` and `b0=1`.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-158 cell `N13` only.
  - Certification is on the full closed box displayed above. Therefore it
    covers the selected contribution `N13 cap {S_24<=0}` and also proves the
    fixed selector works on closed-box overlap faces.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Hence the all-frequency tensor-Bernstein check is exhausted by
    the 32 height corners and exact univariate Bernstein coefficients on each
    declared `u`-slab.
- Symmetry or quotient reductions:
  - No symmetry is used. The only quotient/compactification reductions are
    `omega -> t=omega^2` and `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N13` box and overlap convention.
  - Other cells in the shell `[1881/40000,18817/400000]`, residual
    non-all-large or non-`BND_(2,4)` regions, the full 46-leaf atlas, final
    assembly, and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run as `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and
    height-corner plus univariate Bernstein bounds on the unit height box times
    each frequency slab.
  - No script, table, route, proof, status, or log file was written.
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
  - The same nine fixed-selector frequency slabs used in the prior mixed
    `N13` certificate were replayed:

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N13` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 128119/20000]` |
| `S_12` | `[12799063209/200000000, 513758355223/8000000000]` |
| `S_13` | `[228895398138421/320000000000, 230427768932820697/320000000000000]` |
| `S_14` | `[22886145898166151644898879/12800000000000000000000, 2387347817111490804221047/1280000000000000000000]` |
| `S_15` | `[2286996651248415382284078613857/5120000000000000000000000000, 28207631388499280427/51200000000000000]` |
| `S_21` | `[231881/20000, 2318817/200000]` |
| `S_22` | `[580527155223/8000000000, 14582986209/200000000]` |
| `S_23` | `[2140861611880854287/32000000000000000, 1197415246629/16000000000]` |
| `S_24` | `[-277208193294103934241321/6400000000000000000000, 632280792929/64000000000]` |

Owned strict selected witness:
```text
h=(18817/400000, 18817/400000, 0, 18817/400000, 18817/400000)
```
has `h1>1881/40000`, `h2>23/1000`, `h3<23/1000`, and
```text
S_24(k2) = -219827007342839839001121/6400000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N13` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 13539654709/400000000, 239734481905621/640000000000, 27691321784768800547498879/25600000000000000000000, 7921172898118857179911854413857/10240000000000000000000000000` |
| `k2` | `251881/40000, 630903355223/16000000000, 3403408495983054287/64000000000000000, 65028519483761494458679/12800000000000000000000, 33737901393006687270568462743/5120000000000000000000000000` |
| `k3` | `251881/40000, 2854305763/40000000, 62861982809429/160000000000, 4243030149369817912058679/12800000000000000000000, 2201356173005600819680547662743/5120000000000000000000000000` |
| `k4` | `1481183/400000, 2411997579489/160000000000, 6718940916271355487/64000000000000000, 151979122167701233539/256000000000000000, 4296316311035215993451359493857/10240000000000000000000000000` |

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
| `k1` | `380263/800000, 15565313/12800000, 799575749/524288000, 1165077/655360, 5073373819/2621440000, 6615787503/3355443200, 632801/320000, 2836703/2560000, 30456699/64000000` |
| `k2` | `1928029/2560000, 5899107031/13107200000, 16499751/81920000, 585621797/13107200000, 3933889617/419430400000, 43328637257/13421772800000, 1420790807/524288000000, 3883/800000, 11321743/12800000` |
| `k3` | `1986849/12800000, 2013443/12800000, 2963884631/13107200000, 6653391/16384000, 1736351569/2621440000, 338711649417/419430400000, 473560952441/536870912000, 1531183/1600000, 1` |
| `k4` | `281183/400000, 183396929/104857600, 128867421/81920000, 17270733047/13107200000, 19687827123/16777216000, 14758421915747/13421772800000, 410147/400000, 3529213/12800000, 17590031/64000000` |

Global strict compactified lower bound:
```text
1420790807/524288000000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 1420790807/524288000000 > 0.
```

Thus the fixed selector has no exact failing vertex, slab, or coefficient in
this cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N13`
box:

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

### Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h1=G=1881/40000` belongs to the prior mixed
  shell and all-large overlap packets. This packet certifies the face but does
  not claim new raw ownership there.
- The threshold faces `h2=H=23/1000` and `h3=H=23/1000` are certificate faces,
  not new raw ownership. They are assigned by the mixed-cell/all-large overlap
  convention used in the preceding shell packets.
- The raw owned part is `h1>1881/40000`, `h2>23/1000`, and `h3<23/1000`
  inside the displayed closed box.
- Certification is on the full closed box for convenience, so any future
  adjacent-cell overlap at `h1=E`, `h2=E`, or free-coordinate faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_158_cell: N13 only
newly_certified_cells: N13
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
- Computation result:

```text
BND24_MIXED_COLLAR_1881_40000_18817_400000_N13_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported:

For the single local cell
```text
r=1/4,
h1 in [1881/40000,18817/400000],
h2 in [23/1000,18817/400000],
h3 in [0,23/1000],
h4,h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

- Remaining proof obligations:

Local/non-terminal status: this is a local certificate for rank 158 only. It
is not a proof of the original fifth-order target, not a full
`[1881/40000,18817/400000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a counterexample, not an
obstruction, and not branch exhaustion. Other deterministic mixed cells in
this shell and all global assembly obligations remain open.

## Recommendation
PASS_AUDIT for the declared local `N13` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md
