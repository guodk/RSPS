PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9_200_23_500_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_23_500_47_1000_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_after_fixed_selector_failure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-136 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 47/1000
E = 1881/40000
cell N12 closed box:
  h1 in [G,E], h2 in [0,H], h3,h4,h5 in [0,E]
raw ownership:
  h1 > G, h2 < H
```

Normalized replay coordinates:
```text
h1 = 47/1000 + x1/40000
h2 = (23/1000) x2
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

Primary selector tested and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This is a fixed exact-order-five numerator. No adaptive selector, WSPR
selector, sampled-frequency evidence, or pairwise segment evidence is used.

## Exhaustiveness
This packet certifies the single rank-136 cell `N12` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N12 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

Missing cases:
- NONE inside the declared closed `N12` box and overlap convention.
- Other mixed cells in the shell `[47/1000,1881/40000]`, higher shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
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
The table gives exact tensor-Bernstein ranges on the full closed `N12` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3203/500]` |
| `S_12` | `[1275547/20000, 32021169/500000]` |
| `S_13` | `[2282427260229/3200000000, 14379986471493/20000000000]` |
| `S_14` | `[2283453545094704518079/1280000000000000000, 9321673133671093/5000000000000]` |
| `S_15` | `[22817048963449377697543401/51200000000000000000000, 8810256275901/16000000000]` |
| `S_21` | `[5797/500, 231881/20000]` |
| `S_22` | `[36434169/500000, 183131/2500]` |
| `S_23` | `[2158330788737279/32000000000000, 1537342407/20000000]` |
| `S_24` | `[-57584970749128798601/1280000000000000000, 5564393/320000]` |

Owned strict selected witness:
```text
h=(3761/80000, 0, 0, 0, 1881/40000)
```
has `h1>47/1000`, `h2<23/1000`, and
```text
S_24(k2) = -38619899067/10240000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N12` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 2699213/80000, 2390546260229/6400000000, 2762611040751321338079/2560000000000000000, 79023598941154458859123401/102400000000000000000000` |
| `k2` | `6297/1000, 39582669/1000000, 3426486978337279/64000000000000, 11323799346416781399/2560000000000000000, 587490033891449035761519/102400000000000000000000` |
| `k3` | `6297/1000, 5697/80, 624433479339/1600000000, 834373153200405501399/2560000000000000000, 43288113561190237818081519/102400000000000000000000` |
| `k4` | `148119/40000, 605604763/40000000, 6790236339209159/64000000000000, 383908404884963/640000000000, 27133190314315484242389/64000000000000000000` |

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
| `k1` | `379309/800000, 3115951/2560000, 159967919/104857600, 145593/81920, 126722563/65536000, 165200871/83886080, 15797/8000, 2825547/2560000, 380353/800000` |
| `k2` | `1916641/2560000, 1167531071/2621440000, 161833/819200, 174151/4096000, 86739419/10485760000, 179535853/67108864000, 978712883/419430400000, 389/80000, 2272997/2560000` |
| `k3` | `493389/3200000, 49619/320000, 291538023/1310720000, 1314631/3276800, 1721551357/2621440000, 67253437777/83886080000, 2352052650841/2684354560000, 304357/320000, 1` |
| `k4` | `28119/40000, 4583653/2621440, 5156421/3276800, 3458807803/2621440000, 3945653943/3355443200, 2958970552519/2684354560000, 329079/320000, 88953/320000, 176577/640000` |

Global strict compactified lower bound:
```text
978712883/419430400000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N12` box:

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
- The lower shared face `h1=G=47/1000` belongs to prior mixed/all-large
  packets. This packet certifies the face but does not claim new raw
  ownership there.
- The low threshold face `h2=H=23/1000` belongs to all-large or lower-priority
  coverage. This packet certifies the face but does not claim raw ownership
  there.
- The raw owned part is `h1>47/1000` and `h2<23/1000` inside the displayed
  closed box.
- Certification is on the full closed box for convenience, so any future
  adjacent-cell overlap at `h1=E` or other free-coordinate faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_136_cell: N12 only
newly_certified_cells: N12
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N12_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [47/1000,1881/40000],
h2 in [0,23/1000],
h3,h4,h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 136 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the remaining deterministic mixed cells in the
shell `[47/1000,1881/40000]`, beginning with the next selected first-high /
first-low cell such as `N13` if the orchestration queue continues in lexical
cell order.

## Recommendation
PASS_AUDIT for the declared local `N12` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md
