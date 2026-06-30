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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior format/context packets read for replay consistency:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9_200_23_500_batch_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-157 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N12 closed box:
  h1 in [G,E], h2 in [0,H], h3,h4,h5 in [0,E]
raw ownership:
  h1 > G, h2 < H
```

Normalized replay coordinates:

```text
h1 = 1881/40000 + (7/400000) x1
h2 = (23/1000) x2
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

Primary selector tested and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

This is a fixed exact-order-five real numerator. No adaptive selector, WSPR
selector, segment-only evidence, sampled-frequency evidence, floating solver,
or no-common-selector claim is used.

Boundary cases included: all height-box faces, the lower face `h1=G`, the
upper shell face `h1=E`, the low threshold face `h2=H`, all zero/free faces,
`t=0`, and compactified infinity.

## Exhaustiveness
This packet certifies the single rank-157 cell `N12` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N12 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

For fixed `b`, the compactified polynomial

```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```

is affine in the five height variables. Positivity on each height/frequency
slab is therefore certified by exact tensor-Bernstein coefficients on the full
unit height box and the stated compactified frequency interval.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

Missing cases:
- NONE inside the declared closed `N12` box and overlap convention.
- Other mixed cells in the shell `[1881/40000,18817/400000]`, higher shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run through `uv run python -B -`.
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
| `S_11` | `[1281183/200000, 128119/20000]` |
| `S_12` | `[12755379/200000, 1280834737/20000000]` |
| `S_13` | `[228241307725621/320000000000, 230078193983324697/320000000000000]` |
| `S_14` | `[22834251501108393644898879/12800000000000000000000, 14914684553574307517/8000000000000000]` |
| `S_15` | `[2281497186755591946374498293857/5120000000000000000000000000, 14096310632409447/25600000000000]` |
| `S_21` | `[231881/20000, 2318817/200000]` |
| `S_22` | `[1457373737/20000000, 1831317/25000]` |
| `S_23` | `[2158220583467454287/32000000000000000, 1229857519429/16000000000]` |
| `S_24` | `[-576199309325467831141521/12800000000000000000000, 8898306297/512000000]` |

Owned strict selected witness:

```text
h=(37627/800000, 0, 0, 0, 18817/400000)
```

has `h1>1881/40000`, `h2<23/1000`, and

```text
S_24(k2) = -3878172317043/1024000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N12` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 26991941/800000, 239053137725621/640000000000, 27625800504111042547498879/25600000000000000000000, 7902125118109673333794274093857/10240000000000000000000000000` |
| `k2` | `251881/40000, 1583314237/40000000, 3426381520187454287/64000000000000000, 112868721071143026258479/25600000000000000000000, 58558211259967211454345299343/10240000000000000000000000000` |
| `k3` | `251881/40000, 227881/3200, 62443358013011/160000000000, 8343113765323844583858479/25600000000000000000000, 4328549254384021075463704499343/10240000000000000000000000000` |
| `k4` | `1481183/400000, 6055988291/400000000, 6790163600826355487/64000000000000000, 7678109344237507/12800000000000, 27132360808830031879574877/64000000000000000000000` |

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
| `k1` | `3793013/8000000, 31159477/25600000, 1599680433/1048576000, 5823729/3276800, 5068910899/2621440000, 6608045703/3355443200, 631881/320000, 28255379/25600000, 3803481/8000000` |
| `k2` | `19166137/25600000, 11675016647/26214400000, 1618239/8192000, 27857293/655360000, 27074169/3276800000, 894568619/335544320000, 9748659511/4194304000000, 3883/800000, 22730039/25600000` |
| `k3` | `4933463/32000000, 124037/800000, 2915222611/13107200000, 13145967/32768000, 17215282549/26214400000, 672527880489/838860800000, 23520334135537/26843545600000, 3043549/3200000, 1` |
| `k4` | `281183/400000, 183346329/104857600, 51564279/32768000, 34588118161/26214400000, 39456581301/33554432000, 29589734988613/26843545600000, 3290793/3200000, 222379/800000, 353147/1280000` |

Global strict compactified lower bound:

```text
9748659511/4194304000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N12` box:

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
- The lower shared high face `h1=G=1881/40000` belongs to the prior
  `[47/1000,1881/40000]` mixed-shell closure. This packet certifies the face
  but does not claim new raw ownership there.
- The low threshold face `h2=H=23/1000` is not raw `N12` ownership. It is
  assigned by the deterministic first-low convention to all-large coverage or
  to adjacent mixed cells with a later strict low coordinate, as applicable.
- The raw owned part is `h1>1881/40000` and `h2<23/1000` inside the displayed
  closed box.
- The upper shell face `h1=E=18817/400000` is included in this shell under the
  lower-face-to-prior convention for future higher shells.
- Certification is on the full closed box for convenience, so adjacent-cell
  threshold overlaps are harmless under the stated priority convention.

Checksum:

```text
rank_157_cell: N12 only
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N12_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [1881/40000,18817/400000],
h2 in [0,23/1000],
h3,h4,h5 in [0,18817/400000],
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 157 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the remaining deterministic mixed cells in the
shell `[1881/40000,18817/400000]`, beginning with `N13` if the orchestration
queue continues in lexical cell order. Higher shells, global assembly, and the
original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N12` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md
