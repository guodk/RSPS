# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/regulator_after_alpha_exterior_refined_blockers_1.md`
- `routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md`
- `routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: the four rank-339 representative pending strict alpha-exterior
  children named below.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` row computations described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route certificate, or sidecar output was edited.

Source checksums read at this run:

```text
13f9693018436660cca6b51b9ee17f52dc516d5ef7d511d569836bf25799c8cd  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
801d4e790fcb6b4cd7e928f262e8b909248b48728b6be7fbf5e7afe9872fdaf6  routes/regulator_after_alpha_exterior_refined_blockers_1.md
ff218ea6d9002cabebe7d721883b59d14f5df87db8382596cbdc3b9c60da39e1  routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md
38159ef2fae6a4b90f47b8edb7d6fd990fb2eb4ca5d9f500858ae92d7f6f833f  routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md
170b324b129eba49226319f164ded6d7d011c66baa05687787b97a31f738d18c  routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md
d5afe0988754fb7696baf58da947d160206d6f42cec6bdd7399b4d5c6775244a  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md
d8ac7f7120c7be7a0cc3fcee5f93b9496cc4dcee2f4f13dbe272b48aa60766ad  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md
e0344dc7bd75d5bc28f9406c47f5035577d86d6b26b010a89bd357f00cdc9d6b  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md
366973580f67e0c781a02141cd163d7f906b9c887f7a82bfa9cba62b0f88e173  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726  routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
```

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Representative children processed, exactly as assigned:
  ```text
  AX_1234__StrictStrictStrictStrictLo
  AX_123__StrictStrictStrictLoHi0
  AX_12__StrictStrictLoLoLo
  AX_1__StrictLoLoLoLo
  ```
- Raw child semantics:
  ```text
  Strict_j: alpha < h_j < U_j
  Lo_j:     0 <= h_j <= H
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Row-system parameters for the selector pilot:
  ```text
  b(s)=s^5+c1 s^4+c2 s^3+c3 s^2+c4 s+c5
  normalization: b0=1
  c5 row: c5 > 0
  frequency rows per parent child: 32 height corners * 4 vertices
      * 40 rational u-slabs * 6 Bernstein coefficients = 30720 rows
  ```
- The 40 slab endpoints are the sorted union used by the rank-336 finite row
  replay:
  ```text
  0, 1/16, 5/64, 11/128, 3/32, 1/8, 1/4, 5/16, 3/8,
  7/16, 15/32, 31/64, 63/128, 1009/2048, 8073/16384,
  16147/32768, 32295/65536, 4037/8192, 2019/4096,
  16153/32768, 8077/16384, 16155/32768, 4039/8192,
  16157/32768, 8079/16384, 16159/32768, 505/1024,
  253/512, 507/1024, 127/256, 509/1024, 255/512,
  511/1024, 1/2, 3/4, 7/8, 15/16, 31/32, 125/128,
  63/64, 1
  ```
- Boundary cases:
  - Strict lower faces `h_j=alpha` are auxiliary and assigned to smaller
    strict masks or alpha-boundary bookkeeping.
  - Strict upper faces `h_j=U_j` are auxiliary `OUT_j` coefficient/Hurwitz
    boundary faces, not raw strict-exterior ownership.
  - Complement-band faces at `H`, `G`, and `alpha` retain the prior
    closed-face priority; no new boundary face is counted here.
  - These four children do not have strict coordinate `5`, so the common
    `h5=U5` endpoint zero is not the active blocker in this pilot.

## Exhaustiveness
- Argument:
  - This packet is a local representative pilot only. It processes exactly the
    four requested rank-339 children and does not enumerate or close the full
    780-child strict alpha-exterior universe.
  - For each representative child, the exact parent row system described above
    was formed over `Q(alpha)`.
  - The parent closed-box selected/Hurwitz predicates were checked first as a
    failure-face classifier. Each parent full closed box contains auxiliary
    non-selected or non-Hurwitz upper-face portions, so no Shape B full-parent
    certificate is available.
  - Candidate selectors were then tested in the `b0=1` chart:
    fixed `(s+1)^5`, the high-corner selector
    `s^5+255s^4+1000s^3+1000s^2+326s+8`, the rank-114 algebraic selector,
    and one deterministic active-row interpolation attempt per child.
  - Since no parent selector certificate was accepted, each parent was
    replaced by a finite exact strict-coordinate subdivision list.
- Symmetry or quotient reductions: NONE.
- Missing cases:
  - The four parent children are not certified and not emptied.
  - The 30 new subchildren are restartable pending work, not certified leaves.
  - The remaining 776 refined strict alpha-exterior children are outside this
    assigned pilot.

## Evidence

### Exact Method
The computations used `uv run python -B -` with Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on
`(4817457/102400000,12043643/256000000)`, with bisection against `P` when a
coarse interval did not separate zero. Zero was accepted only for the exact
zero representative.

The audited frequency formula was the one from
`routes/computation_spr5_encoding_1.md`:

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5.
```

It was compactified as `hat F(u)=(1-u)^5 F(u/(1-u))`.

### Failure-Face Classification
For all four parent boxes, the closed-box selected/Hurwitz predicates fail
before any selector can be accepted as a full closed-box Shape B certificate.
The first repeated selected predicate blocker is

```text
S_11: degree (1,0,0,0,0), Bernstein counts negative/zero/positive = 1/0/1,
witness index (1,0,0,0,0), value -1 < 0.
```

This witness is on the auxiliary upper face `h1=U1`, so it is a closed-box
format blocker and not a raw selected-Hurwitz obstruction.

The first frequency blockers for the tested simple selectors are:

| child | failure face class | fixed `(s+1)^5` first blocker | high-corner selector first blocker | rank-114 selector first blocker |
|---|---|---|---|---|
| `AX_1234__StrictStrictStrictStrictLo` | upper `h4=U4`; also touches lower alpha faces for `h1,h2,h3` in the corner row | `bits=00010, k1, [0,1/16], B_4`, value `-3201/32768 - (2589/81920) alpha < 0` | `bits=00010, k1, [0,1/16], B_1`, value `-5 - (1/10) alpha < 0` | `bits=00010, k1, [0,1/16], B_1`, value `-8259/1600 - (963/10000) alpha < 0` |
| `AX_123__StrictStrictStrictLoHi0` | upper `h3=U3`; also touches lower alpha faces for `h1,h2` | `bits=00100, k2, [1/8,1/4], B_4`, value `-206871339/6553600000 + (3/160) alpha < 0` | `bits=00100, k2, [11/128,3/32], B_5`, value `-381138270242221/3435973836800000 + (14250339/16777216) alpha < 0` | `bits=00100, k2, [11/128,3/32], B_5`, exact `Q(alpha)` row negative |
| `AX_12__StrictStrictLoLoLo` | upper `h2=U2`; also touches lower alpha face for `h1` | `bits=01000, k2, [3/8,7/16], B_1`, value `-849/16384 - (471/4096) alpha < 0` | `bits=01000, k2, [1/4,5/16], B_5`, value `-22465285/4194304 - (13105675/1048576) alpha < 0` | `bits=01000, k2, [1/4,5/16], B_5`, exact `Q(alpha)` row negative |
| `AX_1__StrictLoLoLoLo` | upper `h1=U1` | `bits=10000, k1, [3/4,7/8], B_3`, value `-39/256 < 0` | `bits=10000, k1, [7/8,15/16], B_3`, value `-236211/65536 < 0` | `bits=10000, k1, [7/8,15/16], B_3`, value beginning `-296500466818478899/80885030322176000 + ... < 0` |

Interpretation:
- The dominant first blockers are on auxiliary upper strict faces `h_j=U_j`.
- Lower alpha faces appear in some blocking corners, but the blocker is not
  isolated to a lower face; those lower faces remain auxiliary by priority.
- No first blocker above is a band-overlap face certificate.
- These rows do not prove no common `P^5` selector exists. They only block the
  tested parent closed-box certificate shapes.

### Selector Attempts
All selector attempts used `b0=1`.

Simple selector formulas and endpoint ledger:

| selector id | formula | field | `c5` status | infinity status |
|---|---|---|---|---|
| `fixed` | `(s+1)^5` | `Q` | `c5=1>0` | `b0=1>0` |
| `high` | `s^5+255s^4+1000s^3+1000s^2+326s+8` | `Q` | `c5=8>0` | `b0=1>0` |
| `rank114` | `s^5+255s^4+1000s^3+1000s^2+beta s+963/125` | `Q(alpha)` | `c5=963/125>0` | `b0=1>0` |

where

```text
beta =
2798692856480693/6402452008000
-19097863311121929/8003065010000 alpha
-67325352553869/400153250500 alpha^2
-6355211671371/500191563125 alpha^3.
```

Every simple selector has a negative row in the table above, so no positive
margin `eta>0` exists for that selector on the full parent closed row system.

Deterministic active-row interpolation was then attempted. For each child,
the procedure started from the fixed/rank114/high first blocker rows and
added the first independent row coefficients in the deterministic row order
until the active matrix had rank five over `Q(alpha)`. The candidate selector
is the unique solution of the five active equations `row=1`.

| child | active rows | active result |
|---|---|---|
| `AX_1234__StrictStrictStrictStrictLo` | `bits=00010,k1,[0,1/16],B_4`; `bits=00010,k1,[0,1/16],B_1`; `bits=00000,k1,[0,1/16],B_0`; `bits=00000,k1,[0,1/16],B_1`; `bits=00000,k1,[0,1/16],B_2` | rank `5`; `c5=4/3>0`; replay failed at `bits=00000,k1,[0,1/16],B_4` with a negative exact `Q(alpha)` row |
| `AX_123__StrictStrictStrictLoHi0` | `bits=00100,k2,[1/8,1/4],B_4`; `bits=00100,k2,[11/128,3/32],B_5`; `bits=00000,k1,[0,1/16],B_0`; `bits=00000,k1,[0,1/16],B_1`; `bits=00000,k1,[0,1/16],B_2` | rank `5`; `c5=102400000/71982543>0`; replay failed at `bits=00000,k1,[5/64,11/128],B_1` with a negative exact `Q(alpha)` row |
| `AX_12__StrictStrictLoLoLo` | `bits=01000,k2,[3/8,7/16],B_1`; `bits=01000,k2,[1/4,5/16],B_5`; `bits=00000,k1,[0,1/16],B_0`; `bits=00000,k1,[0,1/16],B_1`; `bits=00000,k1,[0,1/16],B_2` | rank `5`; `c5=4/3>0`; replay failed at `bits=00000,k1,[1/16,5/64],B_1` with a negative exact `Q(alpha)` row |
| `AX_1__StrictLoLoLoLo` | `bits=10000,k1,[3/4,7/8],B_3`; `bits=10000,k1,[7/8,15/16],B_3`; `bits=00000,k1,[0,1/16],B_0`; `bits=00000,k1,[0,1/16],B_1`; `bits=00000,k1,[0,1/16],B_2` | rank `5`; `c5=4/3>0`; replay failed at `bits=00000,k1,[3/8,7/16],B_1`, value `-30239300930977/381312937492480 + (56812260177851/204274787942400) alpha + (9244278119/3574808788992) alpha^2 < 0` |

The active-row candidates are not accepted selectors. Their exact formula is
the displayed row system over `Q(alpha)`; no extension field was introduced.
The negative replay rows are certificate blockers only and not infeasibility
certificates for all possible `P^5` numerators.

### Subdivision Output
Since no parent selector certificate was obtained, each representative parent
was replaced by a finite restartable strict-coordinate subdivision.

For every strict coordinate define

```text
q_j = (h_j-alpha)/(U_j-alpha),       0 < q_j < 1.
N_j: closed q_j in [0,1/2], raw 0 < q_j <= 1/2
F_j: closed q_j in [1/2,1], raw 1/2 < q_j < 1
```

The internal face `q_j=1/2` is assigned to the `N_j` child. The lower face
`q_j=0` and upper face `q_j=1` remain auxiliary closed faces only.

Canonical subchild lines are exactly the lines shown below, joined by newline
and followed by a final newline for the SHA-256 digests.

#### `AX_1234__StrictStrictStrictStrictLo`

Children: `16`

Digest:
```text
e133040f84b3aa35cc2bad2eca63089091fdd94d27d43ee3d9490e67624e9151
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4F | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3F_h4N | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3F_h4F | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[1/2,1]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3N_h4N | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3N_h4F | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3F_h4N | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3F_h4F | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[1/2,1]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3N_h4N | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3N_h4F | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3F_h4N | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3F_h4F | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[1/2,1]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3N_h4N | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3N_h4F | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3F_h4N | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3F_h4F | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[1/2,1]
```

#### `AX_123__StrictStrictStrictLoHi0`

Children: `8`

Digest:
```text
0228f3e32e0fca61a45eb9ad3bada31ca3675e00c6c64cded0bbbc4ed428f3fd
```

```text
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[0,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3F | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[1/2,1]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2F_h3N | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[0,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2F_h3F | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[1/2,1]
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2N_h3N | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[0,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2N_h3F | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[1/2,1]
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2F_h3N | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[0,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2F_h3F | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[1/2,1]
```

#### `AX_12__StrictStrictLoLoLo`

Children: `4`

Digest:
```text
db4e52201d96bc69f7361e8a89baa29df65b15bb0098ba63ab56bc0e102e77a6
```

```text
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N | h1:q=[0,1/2]; h2:q=[0,1/2]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2F | h1:q=[0,1/2]; h2:q=[1/2,1]
AX_12__StrictStrictLoLoLo__SD1__h1F_h2N | h1:q=[1/2,1]; h2:q=[0,1/2]
AX_12__StrictStrictLoLoLo__SD1__h1F_h2F | h1:q=[1/2,1]; h2:q=[1/2,1]
```

#### `AX_1__StrictLoLoLoLo`

Children: `2`

Digest:
```text
92b12aac5fa7d6e7dfb2e54012c51351ccd4400f537e7282dbc76728ca846741
```

```text
AX_1__StrictLoLoLoLo__SD1__h1N | h1:q=[0,1/2]
AX_1__StrictLoLoLoLo__SD1__h1F | h1:q=[1/2,1]
```

Aggregate subdivision digest:

```text
new_subchildren_expected: 30
aggregate_children_digest: 2772d9cb1be9959c03f47cf0d5c83ba43c1f2f183e36b6ed369abb5e64bd31fa
```

Restart stopping rules for the 30 subchildren:
1. First try selected-leaf or Hurwitz emptiness on the subchild closed box,
   with raw-open faces and internal bisector priority recorded.
2. If not empty, try an exact `cell_constant` selector in `Q(alpha)` with
   `b0=1`, `c5>0`, endpoint `u=0`, and infinity `u=1`.
3. If a first blocker remains on `q_j=1`, switch to an upper-distance split
   in `z_j=(U_j-h_j)/(U_j-alpha)` or prove an exact open-face Shape C ledger.
4. If the blocker is caused by selected/Hurwitz predicates outside the actual
   raw selected-Hurwitz subset, use an exact semialgebraic implication
   certificate before counting the subchild.

## Conclusion Mapping
- Computation result:
  ```text
  REPRESENTATIVE_ADAPTIVE_SELECTOR_OR_SUBDIVISION_PILOT_COMPLETE
  PARENT_CHILDREN_PROCESSED = 4
  PARENT_CHILDREN_CERTIFIED = 0
  PARENT_CHILDREN_EMPTIED = 0
  PARENT_CHILDREN_REPLACED_BY_FINITE_SUBDIVISION_LIST = 4
  NEW_SUBCHILDREN_EXPECTED = 30
  NEW_SUBCHILDREN_PENDING = 30
  ```
- Mathematical claim supported:
  - The four assigned representative children have exact parent row systems
    and exact first blocker ledgers for the tested selector attempts.
  - No accepted parent-cell selector certificate was obtained.
  - Each representative parent is now replaced by a finite restartable
    depth-one strict-coordinate subdivision list with exact rational endpoints
    and SHA-256 checksums.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 30 new subchildren.
  - Produce open-face ledgers for upper `q_j=1` failures before counting any
    closed upper face as raw strict-exterior coverage.
  - Produce exact selected/Hurwitz and all-frequency ledgers before accepting
    any subchild selector.
  - The full 780-child strict alpha-exterior layer, full alpha-exterior
    closure, full `BND_(2,4)`, off-chart work, other atlas leaves, theorem
    proof, counterexample, obstruction, no-common-`P^5` evidence, and branch
    exhaustion remain outside this local pilot.

Machine-readable summary:

```text
packet_id: routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1
rank_or_sidecar: 343
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
cell_layer: strict_exterior
representative_parent_children_expected: 4
representative_parent_children_processed: 4
selected_leaf_status: blocked_on_parent_closed_boxes
Hurwitz_status: blocked_on_parent_closed_boxes
selector_mode: cell_constant_and_active_interpolation_attempted
selector_field: Q(alpha)
normalization_b0: 1
c5_positive_status: positive for tested simple and active candidates
frequency_certificate_shape: finite Bernstein row replay
frequency_slab_count: 40
parent_selector_certificates_accepted: 0
parent_empty_cell_certificates_accepted: 0
children_requiring_subdivision: 4
new_subchildren_expected: 30
new_subchildren_pending: 30
aggregate_children_digest: 2772d9cb1be9959c03f47cf0d5c83ba43c1f2f183e36b6ed369abb5e64bd31fa
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
representative_parent_pending_delta: -4
restartable_subchild_pending_delta: +30
net_restartable_pending_delta: +26
global_46_leaf_full_certified_delta: 0
full_top_level_BND24_status: open
global_uncovered_remainder: not NONE
local_alpha_exterior_status: open
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Recommendation
PASS_AUDIT for the declared local representative pilot only, because at least
one assigned representative child, in fact all four, was replaced by a finite
restartable exact subchild list with checksum data.

NEEDS_MORE_EVIDENCE remains for certifying or emptying the 30 new subchildren
and for every larger alpha-exterior or global target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
