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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with rank-144 `N31` dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md`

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
cell N31 closed box:
  h1 in [0,H], h2 in [0,G], h3 in [G,E], h4,h5 in [0,E]
raw ownership:
  h3 > G, h1 < H, h1,h2 < G
```

Normalized replay coordinates:
```text
h1 = (23/1000) x1
h2 = (47/1000) x2
h3 = 47/1000 + x3/40000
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

Fixed selector tested first and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This is a fixed exact-order-five real numerator. The fixed selector passes,
so no failing fixed-selector vertex, slab, or Bernstein coefficient exists,
and no adaptive selector or subdivision is used.

Boundary cases:
- All height faces of the closed N31 box are included in the certificate.
- The overlap faces `h3=G`, `h1=H`, and `h2=G` are certified but not newly
  owned.
- The frequency endpoint `t=0` and compactified infinity are included below.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient N31 box. Therefore it
  certifies the selected contribution `N31 cap {S_24<=0}` as a subset of that
  box.
- The selected contribution is nonempty. A strict raw-owned selected witness is
  ```text
  h=(23/2000, 47/2000, 3761/80000, 1881/80000, 1881/80000),
  S_24(k2) = -85616368943380839/6400000000000000 < 0.
  ```
  The earlier selected-leaf inequalities are positive on the whole closed box
  by the Bernstein lower bounds below.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed N31 box and overlap convention.
Other cells in the shell `[47/1000,1881/40000]`, higher shells,
non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- As a replay sanity check, the same code reproduced the selected-leaf and
  all-frequency ledgers in the same-shell `N21` packet.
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
The table gives exact tensor-Bernstein ranges on the full closed N31 box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[1287079/20000, 130517/2000]` |
| `S_13` | `[14424656303/20000000, 586260280389/800000000]` |
| `S_14` | `[1444596603376402831/800000000000000, 1518791291901533/800000000000]` |
| `S_15` | `[14430843267045713390889/32000000000000000000, 287117852607/512000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[144013/2000, 1458321/20000]` |
| `S_23` | `[1331991000537/20000000000, 152267789/2000000]` |
| `S_24` | `[-34699635785595583/800000000000000, 32870443/2000000]` |

Corner check for the selected slot:
```text
S_24 corner min = -34699635785595583/800000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 32870443/2000000
  at x=(0,0,0,0,0).
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- The selected part `S_24<=0` is nonempty.
- No selected-cell emptiness certificate is claimed.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed N31 box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 1361619/40000, 15105466303/40000000, 1747368700877382831/1600000000000000, 49979170073415250010889/64000000000000000000` |
| `k2` | `25/4, 156513/4000, 2117984880537/40000000000, 7896052085144417/1600000000000000, 409655078229377498377/64000000000000000000` |
| `k3` | `25/4, 8834/125, 620871936839/1600000000, 521459620290000467/1600000000000000, 27053846560265514228427/64000000000000000000` |
| `k4` | `3727/1000, 7615153/500000, 4249837700231/40000000000, 1201978224673/2000000000, 679585106245612653177/1600000000000000000` |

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
| `k1` | `379309/800000, 3124351/2560000, 160386623/104857600, 29175/16384, 126835081/65536000, 826344729/419430400, 15797/8000, 708549/640000, 1544477/3200000` |
| `k2` | `479881/640000, 146569037/327680000, 654253/3276800, 114851899/2621440000, 752938927/83886080000, 8164251703/2684354560000, 273224247/104857600000, 1557/320000, 2253077/2560000` |
| `k3` | `1962043/12800000, 79391/512000, 586777271/2621440000, 16541/40960, 216200447/327680000, 8439302669/10485760000, 295038962393/335544320000, 152659/160000, 1` |
| `k4` | `28119/40000, 22977203/13107200, 5165973/3276800, 3458651563/2621440000, 788059707/671088640, 2952736717879/2684354560000, 328119/320000, 3550161/12800000, 711633/2560000` |

Global strict compactified lower bound:
```text
273224247/104857600000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
N31 box:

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
- The lower shared face `h3=G=47/1000` belongs first to prior lower-shell or
  mixed/all-large packets. This packet certifies the face but does not claim
  new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw N31 ownership and belongs
  to adjacent deterministic mixed cells or prior lower/all-large coverage
  under the first-high/first-low convention.
- The high-threshold face `h2=G=47/1000` is not raw N31 ownership and is
  assigned to adjacent first-high cells such as the already certified N21
  closed-box coverage.
- The raw owned part is `h3>47/1000`, `h1<23/1000`, and `h2<47/1000` inside
  the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, free-coordinate faces, or the `h1=0`, `h2=0` boundaries
  is harmless under the stated priority convention.

Checksum:
```text
rank_144_cell: N31 only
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N31_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [0,23/1000],
h2 in [0,47/1000],
h3 in [47/1000,1881/40000],
h4,h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 144 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N31` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md
