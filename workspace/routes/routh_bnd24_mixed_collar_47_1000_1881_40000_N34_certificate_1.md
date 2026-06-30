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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-146 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N34_certificate_1.md`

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
cell N34 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h3 > G, h4 < H, h1,h2 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = 23/1000 + (3/125) x2
h3 = 47/1000 + x3/40000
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
there is no fixed-selector failing vertex, frequency slab, or Bernstein
coefficient to record. The adaptive selector
`s^5+255s^4+1000s^3+1000s^2+326s+8` from the all-large context was not used,
and no subdivision was used.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=G`, `h4=H`, the frequency endpoint
`t=0`, and compactified infinity.

## Exhaustiveness
This packet certifies the single rank-146 cell `N34` only. The certificate is
on the full closed ambient `N34` box, so it certifies the selected
contribution `N34 cap {S_24<=0}` even though part of the closed box lies
outside the selected leaf.

Missing cases:
- NONE inside the declared closed `N34` box and overlap convention.
- Other active or future mixed cells in the shell `[47/1000,1881/40000]`,
  higher shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas, final
  assembly, and the original fifth-order target remain open.

No height-variable symmetry or quotient reduction is used. The only frequency
reductions are the accepted `omega -> t=omega^2` and
`u=t/(1+t)` compactification.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the rank-145 `N32` selected-leaf, Hurwitz,
  and fixed-selector all-frequency ledgers exactly before applying the same
  code path to `N34`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N34` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[999192/15625, 32352169/500000]` |
| `S_13` | `[179340083559/250000000, 3632219670761/5000000000]` |
| `S_14` | `[3622829800867/2000000000, 9420049177276777/5000000000000]` |
| `S_15` | `[361275617788501786193/800000000000000000, 1780768919133/3200000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[36163169/500000, 18240597/250000]` |
| `S_23` | `[672528507537/10000000000, 9123204547/125000000]` |
| `S_24` | `[-222872023895359/5000000000000, 290594441/500000000]` |

Owned strict selected witness:
```text
h=(7/200, 7/200, 3761/80000, 0, 0)
```
has `h1,h2 in (23/1000,47/1000)`, `h3>47/1000`, `h4<23/1000`, and
```text
S_24(k2) = -99230388989/12800000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N34` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 8456411/250000, 187796500809/500000000, 4374994832867/4000000000, 1251226640792570726193/1600000000000000000` |
| `k2` | `6273/1000, 39299669/1000000, 1067314167537/20000000000, 45437100113891/10000000000000, 2357322191008778971/400000000000000000` |
| `k3` | `6273/1000, 71103779/1000000, 3902116398669/10000000000, 1657715664690733/5000000000000, 86003946399819918773/200000000000000000` |
| `k4` | `3703/1000, 7525717/500000, 105437085441/1000000000, 1189405336897/2000000000, 672459721312997916753/1600000000000000000` |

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
| `k1` | `192057/400000, 39197/32000, 10043449/6553600, 730617/409600, 127139371/65536000, 828561699/419430400, 15843/8000, 708459/640000, 608383/1280000` |
| `k2` | `479851/640000, 73050081/163840000, 40531/204800, 14100227/327680000, 90169169/10485760000, 958441373/335544320000, 520568187/209715200000, 779/160000, 28303/32000` |
| `k3` | `100681/640000, 2011617/12800000, 73083537/327680000, 164537/409600, 1685569/2560000, 4215453397/5242880000, 147439643719/167772160000, 152639/160000, 1` |
| `k4` | `28119/40000, 23007563/13107200, 323571/204800, 1736177/1310720, 247466097/209715200, 7420992841/6710886400, 33/32, 176469/640000, 109583/400000` |

Global strict compactified lower bound:
```text
520568187/209715200000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N34` box:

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
- The lower shared face `h3=G=47/1000` belongs first to prior lower-shell or
  all-large coverage. This packet certifies the face but does not claim new
  raw ownership there.
- The low-threshold face `h4=H=23/1000` is not raw `N34` ownership. It belongs
  to adjacent deterministic mixed cells or all-large/lower-priority coverage
  under the first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority
  conventions, not claimed as new raw interior by this packet.
- The raw owned part is `h3>47/1000`, `h4<23/1000`, and
  `23/1000<h1,h2<47/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, `h5` faces, or threshold faces is harmless under the
  stated priority convention.

Checksum:
```text
rank_146_cell: N34 only
newly_certified_cells: N34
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N34_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2 in [23/1000,47/1000],
h3 in [47/1000,1881/40000],
h4 in [0,23/1000],
h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet supports
the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 146 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
other top-level leaves, global atlas assembly, and any terminal proof or
obstruction for the original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N34` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and
the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N34_certificate_1.md
