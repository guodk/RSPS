PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no `memory.md` was present at `/home/gdk/guodk/RSPR/workspace/memory.md`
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
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-142 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md`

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
cell N24 closed box:
  h1 in [H,G], h2 in [G,E], h3 in [H,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h2 > G, h4 < H, h1 in (H,G), h3 > H
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = 47/1000 + x2/40000
h3 = 23/1000 + (961/40000) x3
h4 = (23/1000) x4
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
there is no fixed-selector failing vertex, slab, or coefficient to report. No
adaptive selector, WSPR selector, subdivision, sampled-frequency evidence, or
pairwise segment evidence is used.

Boundary cases included: every face of the closed height box, the overlap
threshold faces `h1=H`, `h1=G`, `h2=G`, `h3=H`, `h4=H`, the frequency endpoint
`t=0`, and compactified infinity.

## Exhaustiveness
This packet certifies the single rank-142 cell `N24` only. The certificate is
on the full closed ambient N24 box, so it covers the selected contribution
`N24 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

Missing cases:
- NONE inside the declared closed `N24` box and overlap convention.
- Other mixed cells in the shell `[47/1000,1881/40000]`, higher shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

No height-variable symmetry or quotient reduction is used. The only frequency
reductions are the accepted `omega -> t=omega^2` and compactification
`u=t/(1+t)`.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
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
The table gives exact tensor-Bernstein ranges on the full closed `N24` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[4007877/62500, 1295050487/20000000]` |
| `S_13` | `[179612705559/250000000, 581156943292247/800000000000]` |
| `S_14` | `[3623912223187/2000000000, 60288466819662553407/32000000000000000]` |
| `S_15` | `[361495226433674078753/800000000000000000, 1780773504195141/3200000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[1445560487/20000000, 18165033/250000]` |
| `S_23` | `[53800529287617/800000000000, 9055443547/125000000]` |
| `S_24` | `[-1426635127350347137/32000000000000000, 1039931141/500000000]` |

Owned strict selected witness:
```text
h=(7/200, 3761/80000, 2801/80000, 23/2000, 1881/80000)
```
has `h1 in (23/1000,47/1000)`, `h2>47/1000`, `h3>23/1000`, and
`h4<23/1000`, with
```text
S_24(k2) = -1083333376292492417/51200000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N24` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 8478629/250000, 188097340809/500000000, 4377280615187/4000000000, 1251987224053267818753/1600000000000000000` |
| `k2` | `6273/1000, 1571020487/40000000, 85383256147617/1600000000000, 290505721201992863/64000000000000000, 15071727321680591725303/2560000000000000000000` |
| `k3` | `6273/1000, 71230331/1000000, 3913337001591/10000000000, 21218727912624150863/64000000000000000, 1100848822834853570923303/2560000000000000000000` |
| `k4` | `3703/1000, 602053657/40000000, 4215009724331/40000000000, 3802769920020451/6400000000000, 1075015037635288324566537/2560000000000000000000` |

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
| `k1` | `192057/400000, 3127117/2560000, 160253721/104857600, 729033/409600, 126997243/65536000, 828094131/419430400, 15843/8000, 710619/640000, 3041913/6400000` |
| `k2` | `480571/640000, 73132581/163840000, 3242471/16384000, 22559393/524288000, 721142977/83886080000, 7659951577/2684354560000, 2079852299/838860800000, 1557/320000, 2261351/2560000` |
| `k3` | `402721/2560000, 2011603/12800000, 584666921/2621440000, 164753/409600, 27041869/40960000, 4228075897/5242880000, 147894408139/167772160000, 153119/160000, 1` |
| `k4` | `28119/40000, 22958987/13107200, 25813671/16384000, 3462007069/2621440000, 3947630193/3355443200, 2959606815553/2684354560000, 329039/320000, 705867/2560000, 3506623/12800000` |

Global strict compactified lower bound:
```text
2079852299/838860800000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N24` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[28119/40000, 3/4]` | `F_i(0) >= 28119/40000 > 0` |
| `k2,k3` | `[5/4, 51881/40000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The threshold faces `h1=H`, `h1=G`, `h2=G`, `h3=H`, and `h4=H` are
  certificate faces, not new raw ownership. They are assigned to adjacent
  deterministic mixed cells, prior all-large packets, or lower-priority
  coverage according to the first-high / first-low convention used in the
  preceding same-shell packets.
- The raw owned part is `h2>47/1000`, `h4<23/1000`,
  `23/1000<h1<47/1000`, and `h3>23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h2=E`, `h3=E`, `h5=0`, `h5=E`, or other free-coordinate faces
  is harmless under the stated priority convention.

Checksum:
```text
rank_142_cell: N24 only
newly_certified_cells: N24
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N24_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,47/1000],
h2 in [47/1000,1881/40000],
h3 in [23/1000,1881/40000],
h4 in [0,23/1000],
h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 142 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N24` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full mixed shell, full top-level
`BND_(2,4)` leaf, full boundary-sector manifest, global 46-leaf atlas, and
the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md
