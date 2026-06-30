# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N12_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: user-specified local algebraic mixed-below-alpha `BND_(2,4)` sidecar cell `N12`
- Computation artifacts: the route packets listed above and the exact inline replay described below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited.

## Finite Universe
Certified local cell:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h)=256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000,12043643/256000000)

cell N12 closed box:
  h1 in [G,alpha],
  h2 in [0,H],
  h3,h4,h5 in [0,alpha]

closed-cell pattern:
  (Hi,Lo,Free,Free,Free)

raw ownership:
  h1 > G, h2 < H, and h1,h2,h3,h4,h5 < alpha
```

Root isolation:

```text
P(4817457/102400000) < 0,
P(12043643/256000000) > 0,
P'(h)=1024h^3+13824h^2+131392h+251440 > 0 for h>=0.
```

Normalized replay coordinates:

```text
h1 = G + (alpha-G)x1,
h2 = H x2,
h3 = alpha x3,
h4 = alpha x4,
h5 = alpha x5,
0 <= x1,x2,x3,x4,x5 <= 1.
```

Accepted endpoints and Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Selected `BND_(2,4)` convention:

```text
Delta_0=1,
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
S_11,...,S_15,S_21,S_22,S_23 > 0,  S_24 <= 0.
```

First selector tested and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed selector passed on the full closed cell. Therefore the exact
rank-114 algebraic selector

```text
s^5+255s^4+1000s^3+1000s^2+beta s+963/125,
beta in Q(alpha)
```

was not used, no adaptive selector was used, and no exact subdivision was used.

Boundary cases:
- The closed face `h1=G` is certified here only as auxiliary closed-face
  evidence; new raw ownership is assigned to the prior rational shell/all-large
  overlap.
- The closed face `h2=H` is certified here only as auxiliary closed-face
  evidence; ownership is assigned to lower-window/all-large priority.
- Any closed face `h_j=alpha` is certified here only as auxiliary local face
  evidence. It is assigned to alpha-exterior bookkeeping and is not new raw
  ownership in this packet.
- The frequency endpoint `t=0` and compactified infinity are included.

## Exhaustiveness
This packet certifies the single sidecar cell `N12` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N12 cap {S_24<=0}` without needing a semialgebraic subdivision of the selected
slot.

For fixed `b`, the compactified frequency numerator

```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```

is affine in the five height variables and degree five in `u`. The all-frequency
ledger checks the 32 height corners and degree-five Bernstein coefficients on
the declared compactified-frequency slabs. The selected-leaf and Hurwitz
ledgers use exact tensor-Bernstein coefficients in the five height variables.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

Missing cases:
- NONE inside the declared closed `N12` box and overlap convention.
- Other mixed-below-alpha cells, alpha-exterior bookkeeping, non-`BND_(2,4)`
  leaves, the full top-level `BND_(2,4)` cover, the 46-leaf atlas, final
  assembly, and the original fifth-order interval-family target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run through `uv run python -B -`.
- Algebraic coefficients were reduced in `Q(alpha)` to cubic representatives
  modulo `P(alpha)=0`.
- Signs were certified by exact rational interval evaluation on the isolating
  interval for `alpha`, refined only when a coefficient's interval did not
  separate zero. Zero was accepted only for the exact zero representative.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.

### Selected-Leaf Ledger
Exact tensor-Bernstein signs on the full closed `N12` box:

```text
S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23:
  all coefficients strictly positive;
  least certified lower bound > 6.

S_24:
  204 Bernstein coefficients strictly negative,
  39 Bernstein coefficients strictly positive,
  0 zero coefficients.
```

Certified envelope for the selected slot:

```text
min(S_24 Bernstein coefficients) <
-60950295447494200588349878090050315880766813724254167062672811465639547338568982832893962508441174022779663359664763233464810718549087384671889634841
/1353842624082429130653522550851115089568572790710847937094960732721983060451965636249987502980536903367866802227247837807116288000000000000000000000

max(S_24 Bernstein coefficients) >
58290588016102473/3355443200000000.
```

Thus this is a nonempty selected contribution, not an empty selected cell and
not a whole-selected box.

Owned strict selected witness:

```text
x1=x2=x3=x4=x5=1/2,
h1=(G+alpha)/2,
h2=23/2000,
h3=h4=h5=alpha/2.
```

This point has `h1>G`, `h2<H`, and all coordinates below `alpha`. At this point,

```text
S_24(k2) =
  5512637405054078753/335544320000000000
- 33391792775428370927/52428800000000000 alpha
- 9388797255235460449/83886080000000000 alpha^2
- 2256439857/409600000 alpha^3

< -12123230621717444740379889849179203
  /879609302220800000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the exact tensor-Bernstein lower-bound check for
`Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N12` box found no
zero or negative coefficient.

Summary:

```text
k1 Delta1,...,Delta5: all Bernstein coefficients > 0
k2 Delta1,...,Delta5: all Bernstein coefficients > 0
k3 Delta1,...,Delta5: all Bernstein coefficients > 0
k4 Delta1,...,Delta5: all Bernstein coefficients > 0
least certified determinant lower bound > 3
```

The high-corner all-large algebraic boundary zero from the rank-114 residual
does not occur in this sidecar box because `h2<=H<alpha`. Hence all four
accepted Kharitonov vertices are Hurwitz throughout the full closed cell.

### All-Frequency `SPR5` Ledger
The audited quintic formula is

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

The fixed selector `(s+1)^5` was checked on these compactified-frequency slabs:

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

For all four vertices, all 32 height corners, and all 6 degree-five Bernstein
coefficients on each of the 9 slabs, every coefficient was strictly positive:

```text
4 vertices * 9 slabs * 32 height corners * 6 coefficients
= 6912 positive algebraic Bernstein coefficients.
```

There were no zero or negative compactified Bernstein coefficients. Least
certified lower bounds by vertex:

| vertex | least certified lower bound |
|---|---:|
| `k1` | `27717377734784163523795528841828637855330783482887617921/58460065493236116728147393308651320786237301719040000000` |
| `k2` | `71190539961965194790744347575214510938445876431444008316387/30649910817317777167166940543006183672374782443672043520000000` |
| `k3` | `36050789924423228195363230451231443745799030143038352471/233840261972944466912589573234605283144949206876160000000` |
| `k4` | `2580615883155860334399198233537213618544872155111044131/9353610478917778676503582929384211325797968275046400000` |

Global strict compactified lower bound:

```text
71190539961965194790744347575214510938445876431444008316387
/30649910817317777167166940543006183672374782443672043520000000
> 1/1000 > 0.
```

The global lower bound occurs for `k2`, slab `[31/64,1/2]`, height corner
`(1,1,1,1,1)`, Bernstein coefficient index `1`.

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector.

```text
k1,k4: a5 = 3/4-h5 >= 3/4-alpha
       > 3/4 - 12043643/256000000
       = 179956357/256000000 > 0.

k2,k3: a5 = 5/4+h5 >= 5/4 > 0.
```

### Infinity Ledger
At compactified infinity:

```text
b0=1, so hat F_i(1)=1
```

for all four vertices. Thus the numerator is exact order five and has strict
positive infinity ledger.

## Overlap Priority And Checksum
Overlap priority:
- `h1=G=4817457/102400000` is assigned to the prior rational shell/all-large
  overlap. This packet certifies that face but does not claim new raw ownership
  there.
- `h2=H=23/1000` is assigned to lower-window/all-large priority. This packet
  certifies that face but does not claim new raw ownership there.
- Any `h_j=alpha` face is assigned to alpha-exterior bookkeeping. This packet
  uses those faces only as auxiliary closed-face evidence.
- The raw owned part is the selected contribution inside
  `h1>G`, `h2<H`, and all coordinates below `alpha`.

Checksum:

```text
local_packet_cell: N12
shell: [4817457/102400000,alpha]
closed_cell_pattern: (Hi,Lo,Free,Free,Free)
fixed_selector_tested: 1
selector: (s+1)^5
fixed_selector_first_test_passed: 1
rank_114_algebraic_selector_used: 0
rank_114_algebraic_selector_tested: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
Computation result:

```text
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N12_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local sidecar cell

```text
r=1/4,
h1 in [4817457/102400000,alpha],
h2 in [0,23/1000],
h3,h4,h5 in [0,alpha],
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the fixed exact `P^5`
numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`, including
`t=0` and infinity.

Local/non-terminal status: this is a local certificate for one sidecar cell
only. It is not a proof of the original fifth-order target, not a full
mixed-below-alpha batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf
atlas cover, not a theorem proof, not a counterexample, not an obstruction, and
not branch exhaustion.

Remaining proof obligations: other algebraic mixed-below-alpha sidecar cells,
alpha-exterior bookkeeping, non-`BND_(2,4)` leaves, global atlas assembly, and
the original fifth-order target remain open.

## Recommendation
PASS_AUDIT for the declared local `N12` mixed-below-alpha sidecar cell only.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md
