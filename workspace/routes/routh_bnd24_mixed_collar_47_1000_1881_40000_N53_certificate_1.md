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
- Prior same-shell packets through `N43`:
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N34_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N35_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N41_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N42_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N43_certificate_1.md`
- All-large adaptive context:
  `routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`,
  `routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with rank-154 `N53` dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N53_certificate_1.md`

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
cell N53 closed box:
  h1,h2 in [H,G], h3 in [0,H], h4 in [0,G], h5 in [G,E]
raw ownership:
  h5 > G, h3 < H, h1,h2 in (H,G), h4 < G
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = 23/1000 + (3/125) x2
h3 = (23/1000) x3
h4 = (47/1000) x4
h5 = 47/1000 + x5/40000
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
`s^5+255s^4+1000s^3+1000s^2+326s+8` was read from the all-large context but
was not used, and no subdivision was used.

Boundary cases included: all closed height-box faces, the threshold faces
`h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, `h4=G`, `h5=G`, the frequency endpoint
`t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the single rank-154 cell `N53` only.
- The selected-leaf ledger has strictly positive lower bounds for all earlier
  priority tests and a strictly negative upper bound for `S_24`; hence the
  whole closed ambient `N53` box is in the selected `BND_(2,4)` leaf under the
  stated convention.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial is affine in the
  height variables, and the replay checks all tensor-Bernstein coefficients
  over the full height box and the listed frequency slabs.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N53` box and overlap
convention. Other active and future mixed cells in the shell
`[47/1000,1881/40000]`, higher mixed-below-alpha shells, non-`BND_(2,4)`
leaves, the full 46-leaf atlas, final assembly, and the original fifth-order
target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the same-shell `N43` packet's selected-leaf,
  Hurwitz, and fixed-selector all-frequency ledgers exactly before applying
  the same code path to `N53`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N53` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[31998169/500000, 32399169/500000]` |
| `S_13` | `[14306174427/20000000, 145138797/200000]` |
| `S_14` | `[456410125361379/250000000000, 37603968920274783/20000000000000]` |
| `S_15` | `[357381439132983639633/800000000000000000, 229338455462632663/500000000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[36116169/500000, 36457169/500000]` |
| `S_23` | `[8437895371/125000000, 1520719143/20000000]` |
| `S_24` | `[-865233580338393/20000000000000, -1064362104349/500000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(7/200, 7/200, 23/2000, 47/2000, 3761/80000),
S_24(k2) = -7210452234321/320000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N53` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 33849669/1000000, 14983627807/40000000, 550218940754629/500000000000, 1237739707720207779633/1600000000000000000` |
| `k2` | `6273/1000, 39252669/1000000, 3342428249/62500000, 204346607841607/40000000000000, 10601706361430412767/1600000000000000000` |
| `k3` | `6273/1000, 71056779/1000000, 392035104833/1000000000, 13260573765683607/40000000000000, 687971827537431214767/1600000000000000000` |
| `k4` | `3703/1000, 15075459/1000000, 26247018463/250000000, 596872091918819/1000000000000, 671339756280756315753/1600000000000000000` |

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
| `k1` | `15211/32000, 4939/4000, 3156569/2048000, 732967/409600, 127284037/65536000, 4144737281/2097152000, 15843/8000, 2836719/2560000, 4759/10000` |
| `k2` | `1928053/2560000, 1179847991/2621440000, 660031/3276800, 117167149/2621440000, 788246737/83886080000, 8713756153/2684354560000, 57209289/20971520000, 1559/320000, 1411/1600` |
| `k3` | `397421/2560000, 402733/2560000, 592810991/2621440000, 1330711/3276800, 1736375509/2621440000, 67743035737/83886080000, 2367826189633/2684354560000, 306239/320000, 1` |
| `k4` | `28119/40000, 115686133/65536000, 162283/102400, 21700957/16384000, 617716889/524288000, 18511006993/16777216000, 4113/4000, 705879/2560000, 703639/2560000` |

Global strict compactified lower bound:
```text
57209289/20971520000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N53` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[28119/40000, 703/1000]` | `F_i(0) >= 28119/40000 > 0` |
| `k2,k3` | `[1297/1000, 51881/40000]` | `F_i(0) >= 1297/1000 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared face `h5=G=47/1000` belongs first to prior lower-shell,
  mixed, or all-large coverage. This packet certifies the face but does not
  claim new raw ownership there.
- The low-threshold face `h3=H=23/1000` is not raw `N53` ownership and belongs
  to adjacent deterministic mixed cells or prior lower/all-large coverage
  under the first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority, not
  claimed as new raw interiors by this packet.
- The high-threshold face `h4=G=47/1000` is certified but not raw `N53`
  ownership; it is assigned by the adjacent-cell and prior-shell priority
  convention.
- The raw owned part is `h5>47/1000`, `h3<23/1000`,
  `23/1000<h1,h2<47/1000`, and `h4<47/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E`, the `h4=0` boundary, or other threshold faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_154_cell: N53 only
newly_certified_cells: N53
selected_BND24_whole_closed_cell: yes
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N53_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2 in [23/1000,47/1000],
h3 in [0,23/1000],
h4 in [0,47/1000],
h5 in [47/1000,1881/40000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 154 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, global atlas
assembly, and any terminal proof or obstruction for the original target remain
open.

## Recommendation
PASS_AUDIT for the declared local `N53` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global 46-leaf
atlas, and the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N53_certificate_1.md
