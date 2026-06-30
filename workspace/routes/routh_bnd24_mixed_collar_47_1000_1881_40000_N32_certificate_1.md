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
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-145 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`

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
cell N32 closed box:
  h1 in [H,G], h2 in [0,H], h3 in [G,E], h4,h5 in [0,E]
raw ownership:
  h3 > G, h2 < H, h1 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = (23/1000) x2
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

Primary selector tested first and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This is a fixed exact-order-five numerator. The fixed selector passed, so
there is no failing fixed-selector vertex, frequency slab, or Bernstein
coefficient to record. The adaptive selector
`s^5+255s^4+1000s^3+1000s^2+326s+8` was not used, and no subdivision was
used.

Boundary cases included: all closed height-box faces, `t=0`, and
compactified infinity.

## Exhaustiveness
This packet certifies the single rank-145 cell `N32` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N32 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

Missing cases:
- NONE inside the declared closed `N32` box and overlap convention.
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
- A replay sanity check reproduced the rank-136 `N12` selected-leaf, Hurwitz,
  and fixed-selector all-frequency ledgers exactly before applying the same
  code path to `N32`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N32` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[1275559/20000, 32262721/500000]` |
| `S_13` | `[14306165447/20000000, 579964967589/800000000]` |
| `S_14` | `[1432991556247672351/800000000000000, 9397221306749887/5000000000000]` |
| `S_15` | `[14314163070767941391769/32000000000000000000, 8881823403459/16000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[36313721/500000, 1465041/20000]` |
| `S_23` | `[1348982810457/20000000000, 1499839603/20000000]` |
| `S_24` | `[-35982866213645503/800000000000000, 63789207/8000000]` |

Owned strict selected witness:
```text
h=(7/200, 0, 1881/40000, 0, 1881/40000)
```
has `h3>47/1000`, `h2<23/1000`, `23/1000<h1<47/1000`, and
```text
S_24(k2) = -56383273477/3200000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N32` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 1349619/40000, 14980975447/40000000, 1733266225350252351/1600000000000000, 49575064833960308411769/64000000000000000000` |
| `k2` | `6273/1000, 39450221/1000000, 2141576690457/40000000000, 7085560735494497/1600000000000000, 367605976518189998857/64000000000000000000` |
| `k3` | `6273/1000, 141919/2000, 622618131339/1600000000, 521484055889902547/1600000000000000, 27055114303624034040907/64000000000000000000` |
| `k4` | `3703/1000, 7570153/500000, 4248909064151/40000000000, 1201805202757/2000000000, 679487410672138352193/1600000000000000000` |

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
| `k1` | `379309/800000, 3129991/2560000, 160631703/104857600, 73041/40960, 63513899/32768000, 413796987/209715200, 791/400, 706389/640000, 1521437/3200000` |
| `k2` | `479161/640000, 145942037/327680000, 647341/3276800, 111465019/2621440000, 694186927/83886080000, 7190028343/2684354560000, 1960102089/838860800000, 1557/320000, 2269997/2560000` |
| `k3` | `1973563/12800000, 79391/512000, 583081271/2621440000, 16433/40960, 215194967/327680000, 8406713669/10485760000, 294007655633/335544320000, 152179/160000, 1` |
| `k4` | `28119/40000, 11500619/6553600, 5175981/3276800, 3471017203/2621440000, 791674179/671088640, 2967919633759/2684354560000, 329999/320000, 711633/2560000, 3531609/12800000` |

Global strict compactified lower bound:
```text
1960102089/838860800000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N32` box:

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
- The low-threshold face `h2=H=23/1000` is not raw `N32` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by the adjacent-cell and prior-shell priority convention, not
  claimed as new raw interior by this packet.
- The raw owned part is `h3>47/1000`, `h2<23/1000`, and
  `23/1000<h1<47/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, `h4` faces, `h5` faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_145_cell: N32 only
newly_certified_cells: N32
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N32_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,47/1000],
h2 in [0,23/1000],
h3 in [47/1000,1881/40000],
h4,h5 in [0,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 145 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
other top-level leaves, global atlas assembly, and any terminal proof or
obstruction for the original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N32` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level `BND_(2,4)`
leaf, the full boundary-sector manifest, the global cover, and the original
target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md
