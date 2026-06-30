# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/synthesis_after_alpha_exterior_strict_sidecars_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: the six taxonomy-guided strict alpha-exterior seed children
  listed in this packet.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` finite-row replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route certificate, or other sidecar output was edited.

Source checksums read for this run:

```text
1deea2fc30e209c664d4d55a6255242d0648cafe6cf0da5a0744f32da2858db0  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
583f53faf4a620188affb9bbe63608fa6fd06646c1468d834bded8ae2a213af4  routes/synthesis_after_alpha_exterior_strict_sidecars_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
2bd357eaa3a5db982728d2023951caace80226330a9bfe245f11b00e791b05e9  routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
170b324b129eba49226319f164ded6d7d011c66baa05687787b97a31f738d18c  routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Raw child semantics:
  ```text
  Strict_j: alpha < h_j < U_j
  Lo_j:     0 <= h_j <= H
  Mid_j:    H <= h_j <= G
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) and four-vertex Hurwitz predicates.
  ```
- The six seed children, all beyond the four rank-343 parent children, are:

| seed child | family role from rank-344 taxonomy | reason selected |
|---|---|---|
| `AX_1235__StrictStrictStrictLoStrict` | size-4, coordinate-5, `recommended_next_test=open-face repair` | tests a coordinate-5 upper-face repair family not present in rank 343 |
| `AX_125__StrictStrictLoLoStrict` | size-3, coordinate-5, `recommended_next_test=open-face repair` | tests whether coordinate-5 behavior persists at smaller strict-mask size |
| `AX_13__StrictLoStrictLoLo` | size-2, non-coordinate-5, `recommended_next_test=adaptive LP` | required adaptive-LP seed and required size-2/size-3 non-coordinate-5 seed |
| `AX_234__LoStrictStrictStrictLo` | size-3, non-coordinate-5, `recommended_next_test=selected/Hurwitz CAD/QE` | tests a non-coordinate-5 size-3 family outside the four rank-343 parents |
| `AX_5__LoLoLoLoStrict` | singleton, coordinate-5, `recommended_next_test=adaptive LP` | singleton seed in the family with the raw rank-114 sample failure |
| `AX_2__LoStrictLoLoLo` | singleton, non-coordinate-5, `recommended_next_test=strict-coordinate subdivision` | singleton control seed away from coordinate 5 |

Seed-list digest, using the six ids above in displayed order with a final
newline:

```text
b4f928ec2eeed21d5ff2297a615d5214e543f69ba60d0a4c075a0e4a13b98bb3
```

- Boundary cases:
  - Strict lower faces `h_j=alpha` are auxiliary and remain assigned to
    smaller strict masks or alpha-boundary bookkeeping.
  - Strict upper faces `h_j=U_j` are auxiliary `OUT_j` coefficient/Hurwitz
    boundary faces, not raw strict-exterior ownership.
  - Complement-band faces at `H`, `G`, and `alpha` retain the prior overlap
    priority.
  - The all-high alpha point and `AX_12345` are not part of this seed batch.

## Exhaustiveness
- Argument:
  - This is a local taxonomy-guided seed batch, not an exhaustive processing
    of the 780 pending rank-344 children.
  - The batch intentionally includes coordinate-5 open-face repair families,
    adaptive-LP families, singleton families, and a size-2/size-3
    non-coordinate-5 family.
  - For each seed child, the same finite parent row system as rank 343 was
    formed: `32` height corners, `4` vertices, `40` rational frequency slabs,
    and `6` Bernstein coefficients, for `30720` row evaluations per tested
    selector or active candidate.
  - The tested selectors were fixed `(s+1)^5`, the high-corner selector
    `s^5+255s^4+1000s^3+1000s^2+326s+8`, the rank-114 algebraic selector, and
    one deterministic active-row interpolation candidate per seed.
  - Since no accepted parent-cell selector was found, each seed was replaced
    by a depth-one strict-coordinate subdivision with exact rational
    `q_j=(h_j-alpha)/(U_j-alpha)` endpoints.
- Symmetry or quotient reductions: NONE.
- Missing cases:
  - The six parent seed children are not certified and not emptied.
  - The forty new subchildren are pending restartable work, not certified
    leaves.
  - The other pending strict alpha-exterior children and the thirty rank-343
    subchildren are outside this assigned artifact.

## Evidence

### Exact Method
The replay used `uv run python -B -` with Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

Elements of `Q(alpha)` were represented as tuples
`[c0,c1,c2,c3]`, meaning

```text
c0 + c1 alpha + c2 alpha^2 + c3 alpha^3
```

with reduction modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`, with exact zero accepted only for the zero tuple.

The audited `SPR5` row formula was the one from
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

The compactification was `hat F(u)=(1-u)^5 F(u/(1-u))`. The row systems used
the 40-slab union recorded in rank 343.

### Selector And Open-Face Results

Every simple selector and every active-row candidate failed on the parent
closed row system. The failures below are exact. For tuple values, read
`[c0,c1,c2,c3]` as `c0+c1 alpha+c2 alpha^2+c3 alpha^3`.

| seed | fixed `(s+1)^5` first negative row | high-corner first negative row | rank-114 first negative row | open-face status |
|---|---|---|---|---|
| `AX_1235__StrictStrictStrictLoStrict` | `bits=00001,k2,[5/16,3/8],B_5`, value `[-1/1024,-645/2048,0,0]` | `bits=00001,k2,[3/32,1/8],B_5`, value `[-14993/32768,-292943/32768,0,0]` | `bits=00001,k2,[3/32,1/8],B_4`, value `[19110496334586955437/524488868495360000,-515651189308233163491/655611085619200000,-9016904022375132639/163902771404800000,-172431910388106873/40975692851200000]` | first failures live on `h5=U5` with lower alpha faces `h1,h2,h3=alpha`; negative, not just endpoint zero, so no Shape C repair accepted |
| `AX_125__StrictStrictLoLoStrict` | `bits=00001,k2,[5/16,3/8],B_5`, value `[-1/1024,-135/1024,0,0]` | `bits=00001,k2,[3/32,1/8],B_5`, value `[-14993/32768,9177/16384,0,0]` | `bits=00001,k2,[3/32,1/8],B_4`, value `[19110496334586955437/524488868495360000,-509905992679583188071/655611085619200000,-9016904022375132639/163902771404800000,-172431910388106873/40975692851200000]` | first failures live on `h5=U5` with lower alpha faces `h1,h2=alpha`; negative, not just endpoint zero, so no Shape C repair accepted |
| `AX_13__StrictLoStrictLoLo` | `bits=00100,k2,[1/8,1/4],B_4`, value `[-3/256,-11/320,0,0]` | `bits=00100,k2,[3/32,1/8],B_1`, value `[-274225489/167772160,-30283491/41943040,0,0]` | `bits=00100,k2,[3/32,1/8],B_1`, value `[40596005493797199331923/1074153202678497280000,-1144459021353503443279839/1342691503348121600000,-4031112957277039854459/67134575167406080000,-380519004251834147181/83918218959257600000]` | non-coordinate-5 upper face `h3=U3`, plus lower alpha face `h1=alpha`; parent adaptive LP did not repair |
| `AX_234__LoStrictStrictStrictLo` | `bits=00010,k1,[0,1/16],B_4`, value `[-3201/32768,-1247/40960,0,0]` | `bits=00010,k1,[0,1/16],B_1`, value `[-5,-1/10,0,0]` | `bits=00010,k1,[0,1/16],B_1`, value `[-8259/1600,-963/10000,0,0]` | non-coordinate-5 upper face `h4=U4`, plus lower alpha faces `h2,h3=alpha`; parent adaptive LP did not repair |
| `AX_5__LoLoLoLoStrict` | `bits=00001,k2,[5/16,3/8],B_5`, value `-1/1024` | `bits=00001,k2,[3/32,1/8],B_5`, value `-14993/32768` | `bits=00001,k2,[3/32,1/8],B_4`, value `[41632125257722088937/987273164226560000,-1110521653678429049421/1234091455283200000,-3914901925654928481/61704572764160000,-369549203478552279/77130715955200000]` | first failures live on `h5=U5`; rank-114 is already raw-refuted in rank 344, so parent open-face repair alone is not scalable |
| `AX_2__LoStrictLoLoLo` | `bits=01000,k2,[3/8,7/16],B_1`, value `-849/16384` | `bits=01000,k2,[1/4,5/16],B_5`, value `-22465285/4194304` | `bits=01000,k2,[1/4,5/16],B_5`, value `[240478781228217104497/5370766013392486400,-57771036516143835225/53707660133924864,-1018295957377268625/13426915033481216,-19224515305897275/3356728758370304]` | singleton non-coordinate-5 upper face `h2=U2`; parent adaptive LP did not repair |

Deterministic active-row interpolation used `b0=1` and solved five active
row equations `row=1` over `Q(alpha)`. In all six seeds, the candidate had
`c5>0` but failed replay on another exact row.

| seed | active rows | `c5` | replay result |
|---|---|---|---|
| `AX_1235__StrictStrictStrictLoStrict` | fixed/high/rank114 rows above, then `bits=00000,k1,[0,1/16],B_0`, `bits=00000,k1,[0,1/16],B_1` | `[75853/53896,4331/13474,150/6737,8/6737]` | failed at `bits=00000,k1,[3/4,7/8],B_3` |
| `AX_125__StrictStrictLoLoStrict` | same active row pattern as `AX_1235` | `[75853/53896,4331/13474,150/6737,8/6737]` | failed at `bits=00000,k1,[3/4,7/8],B_3` |
| `AX_13__StrictLoStrictLoLo` | fixed/high rows above, then `bits=00000,k1,[0,1/16],B_0`, `B_1`, `B_2` | `4/3` | failed at `bits=00000,k1,[5/64,11/128],B_3` |
| `AX_234__LoStrictStrictStrictLo` | fixed/high/rank114 rows above, then `bits=00000,k1,[0,1/16],B_0`, `B_1`, `B_2` | `4/3` | failed at `bits=00000,k1,[0,1/16],B_4` |
| `AX_5__LoLoLoLoStrict` | same active row pattern as `AX_1235` | `[75853/53896,4331/13474,150/6737,8/6737]` | failed at `bits=00000,k1,[3/4,7/8],B_3` |
| `AX_2__LoStrictLoLoLo` | fixed/high rows above, then `bits=00000,k1,[0,1/16],B_0`, `B_1`, `B_2` | `4/3` | failed at `bits=00000,k1,[0,1/16],B_5` |

Interpretation:
- Parent closed-box constant selectors are not the scalable unit for these
  seed families.
- For coordinate-5 families, first failures are on the auxiliary upper
  face `h5=U5`; since the recorded first values are negative rather than
  only zero boundary factors, simply deleting the face is not an accepted
  open-face certificate.
- For non-coordinate-5 seeds, the same pattern occurs on the upper strict
  coordinate `h3`, `h4`, or `h2`.
- None of these failures is no-common-`P^5` evidence. They only block the
  tested parent-cell certificate shapes.

### Subdivision Output

For every strict coordinate use

```text
q_j = (h_j-alpha)/(U_j-alpha),       0 < q_j < 1.
N_j: closed q_j in [0,1/2], raw 0 < q_j <= 1/2
F_j: closed q_j in [1/2,1], raw 1/2 < q_j < 1
```

The internal face `q_j=1/2` is assigned to the `N_j` child. Lower faces
`q_j=0` and upper faces `q_j=1` remain auxiliary closed faces only.

Each seed parent was replaced by the following depth-one subchildren:

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[0,1/2]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5F | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[0,1/2]; h5:q=[1/2,1]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3F_h5N | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[1/2,1]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3F_h5F | h1:q=[0,1/2]; h2:q=[0,1/2]; h3:q=[1/2,1]; h5:q=[1/2,1]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3N_h5N | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[0,1/2]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3N_h5F | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[0,1/2]; h5:q=[1/2,1]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3F_h5N | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[1/2,1]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3F_h5F | h1:q=[0,1/2]; h2:q=[1/2,1]; h3:q=[1/2,1]; h5:q=[1/2,1]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3N_h5N | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[0,1/2]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3N_h5F | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[0,1/2]; h5:q=[1/2,1]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3F_h5N | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[1/2,1]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3F_h5F | h1:q=[1/2,1]; h2:q=[0,1/2]; h3:q=[1/2,1]; h5:q=[1/2,1]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3N_h5N | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[0,1/2]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3N_h5F | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[0,1/2]; h5:q=[1/2,1]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3F_h5N | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[1/2,1]; h5:q=[0,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3F_h5F | h1:q=[1/2,1]; h2:q=[1/2,1]; h3:q=[1/2,1]; h5:q=[1/2,1]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N | h1:q=[0,1/2]; h2:q=[0,1/2]; h5:q=[0,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5F | h1:q=[0,1/2]; h2:q=[0,1/2]; h5:q=[1/2,1]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2F_h5N | h1:q=[0,1/2]; h2:q=[1/2,1]; h5:q=[0,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2F_h5F | h1:q=[0,1/2]; h2:q=[1/2,1]; h5:q=[1/2,1]
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2N_h5N | h1:q=[1/2,1]; h2:q=[0,1/2]; h5:q=[0,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2N_h5F | h1:q=[1/2,1]; h2:q=[0,1/2]; h5:q=[1/2,1]
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2F_h5N | h1:q=[1/2,1]; h2:q=[1/2,1]; h5:q=[0,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2F_h5F | h1:q=[1/2,1]; h2:q=[1/2,1]; h5:q=[1/2,1]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N | h1:q=[0,1/2]; h3:q=[0,1/2]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3F | h1:q=[0,1/2]; h3:q=[1/2,1]
AX_13__StrictLoStrictLoLo__SD1__h1F_h3N | h1:q=[1/2,1]; h3:q=[0,1/2]
AX_13__StrictLoStrictLoLo__SD1__h1F_h3F | h1:q=[1/2,1]; h3:q=[1/2,1]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N | h2:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4F | h2:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3F_h4N | h2:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3F_h4F | h2:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[1/2,1]
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3N_h4N | h2:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3N_h4F | h2:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3F_h4N | h2:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3F_h4F | h2:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[1/2,1]
AX_5__LoLoLoLoStrict__SD1__h5N | h5:q=[0,1/2]
AX_5__LoLoLoLoStrict__SD1__h5F | h5:q=[1/2,1]
AX_2__LoStrictLoLoLo__SD1__h2N | h2:q=[0,1/2]
AX_2__LoStrictLoLoLo__SD1__h2F | h2:q=[1/2,1]
```

Per-parent subdivision digests:

| parent seed | new subchildren | digest |
|---|---:|---|
| `AX_1235__StrictStrictStrictLoStrict` | 16 | `7158262fef066571e71fc96362a60859b3f79ea00c097a3ea0b5882260a0a206` |
| `AX_125__StrictStrictLoLoStrict` | 8 | `c95af3a24323d74b426ed7d756ecc08029528b230a5b3090f6b8c68c267de214` |
| `AX_13__StrictLoStrictLoLo` | 4 | `53ccbc4fcf996b967f2e739bf8cb46ab63a3cc9a7f18a23452c94b3909eff896` |
| `AX_234__LoStrictStrictStrictLo` | 8 | `08ce5907f0a209b7e4c7efed87f7bf42fb1c912cee8c41fe28bac930128bfd94` |
| `AX_5__LoLoLoLoStrict` | 2 | `ac19f8c2c1b46e543b29fd716599903b6a4539c26c70ef23400143e38ba04963` |
| `AX_2__LoStrictLoLoLo` | 2 | `1a050e56aea6ab35220d657c20629f4a4e4971f5f348c05ba51b9f3b7e541b8b` |

Aggregate subdivision digest, using the forty subchild lines above in the
displayed order with a final newline after each line:

```text
new_subchildren_expected: 40
aggregate_children_digest: df41805106eed39d59db3f5e91e26714f30a59ee70e3b70e404582d418900379
```

### Scalable-Family Recommendation
- Do not continue with parent-cell constant selectors as the primary scalable
  unit for these taxonomy families. The six balanced seeds all produced
  positive-`c5` active candidates but failed exact replay.
- For coordinate-5 open-face families, first split strict coordinate `5` or
  use an upper-distance coordinate
  `z_5=(U_5-h_5)/(U_5-alpha)`. A Shape C open-face certificate may still be
  useful, but this seed batch shows that the simple `h5=U5` boundary removal
  is not enough without an exact zero-locus, empty-neighborhood, or
  semialgebraic implication ledger.
- For adaptive-LP families not involving coordinate `5`, use SD1 or
  upper-distance subdivision before spending on large parent LPs. The repeated
  upper-face blockers suggest that small subchildren are the more useful
  exact LP target.
- Keep `AX_5` separate in any scalable batch policy because rank 344 records
  an interior raw rank-114 failure there; do not recycle rank-114 as a
  coordinate-5 singleton selector library.
- The next scalable batch should process these forty subchildren and the
  thirty rank-343 subchildren under the same subchild policy, but as separate
  route artifacts unless the Orchestrator assigns a combined target.

## Conclusion Mapping
- Computation result:
  ```text
  TAXONOMY_GUIDED_SEED_BATCH_COMPLETE
  SEED_PARENT_CHILDREN_PROCESSED = 6
  PARENT_CHILDREN_CERTIFIED = 0
  PARENT_CHILDREN_EMPTIED = 0
  PARENT_CHILDREN_REPLACED_BY_FINITE_SUBDIVISION_LIST = 6
  NEW_SUBCHILDREN_EXPECTED = 40
  NEW_SUBCHILDREN_PENDING = 40
  ```
- Mathematical claim supported:
  - The six declared taxonomy-guided seed children have exact finite parent
    row replay data for the tested selector attempts.
  - No accepted parent-cell selector or open-face certificate was obtained.
  - Each seed parent now has a restartable exact SD1 subchild list with
    checksums.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the forty new subchildren.
  - Produce exact open-face Shape C or upper-distance ledgers before counting
    any `q_j=1` upper strict face as raw strict-exterior coverage.
  - Produce exact selected/Hurwitz and all-frequency ledgers before accepting
    any subchild selector.
  - Coordinate with the active rank-346 sidecar only through Orchestrator
    ownership; do not modify or merge its output here.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart work, other atlas
    leaves, theorem proof, counterexample, obstruction, no-common-`P^5`
    evidence, and branch exhaustion remain outside this local packet.

Machine-readable summary:

```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1
rank_or_sidecar: 347
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
cell_layer: strict_exterior
seed_parent_children_expected: 6
seed_parent_children_processed: 6
seed_parent_digest_sha256: b4f928ec2eeed21d5ff2297a615d5214e543f69ba60d0a4c075a0e4a13b98bb3
selector_mode: fixed, high_corner, rank114, cell_constant_active_interpolation
selector_field: Q(alpha)
normalization_b0: 1
c5_positive_status: positive for all active candidates
frequency_certificate_shape: finite Bernstein row replay
frequency_slab_count: 40
parent_selector_certificates_accepted: 0
parent_open_face_certificates_accepted: 0
parent_empty_cell_certificates_accepted: 0
children_requiring_subdivision: 6
new_subchildren_expected: 40
new_subchildren_pending: 40
aggregate_children_digest: df41805106eed39d59db3f5e91e26714f30a59ee70e3b70e404582d418900379
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
representative_parent_pending_delta: -6
restartable_subchild_pending_delta: +40
net_restartable_pending_delta: +34
global_46_leaf_full_certified_delta: 0
full_top_level_BND24_status: open
global_uncovered_remainder: not NONE
local_alpha_exterior_status: open
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Recommendation
PASS_AUDIT for the declared local taxonomy-guided seed batch only, because
all six assigned seed parents were processed and replaced by finite
restartable exact subchild lists with checksum data.

NEEDS_MORE_EVIDENCE remains for certifying or emptying the forty new
subchildren and for every larger alpha-exterior or global target.

Precise next-owner instructions:

```text
Next owner: Computation Auditor, if assigned by Orchestrator.
Target shape: process the 40 SD1 subchildren from this packet.
Required first actions:
  1. Read this packet, rank 343, rank 344, and any completed rank-346 packet.
  2. Do not overwrite rank-346 or merge its outputs without Orchestrator assignment.
  3. For each SD1 subchild, first test selected-leaf or Hurwitz emptiness on
     the closed subchild with raw-open and face-priority ledgers.
  4. If not empty, run exact `Q(alpha)` cell-constant selector rows with
     `b0=1`, `c5>0`, endpoint `u=0`, and infinity `u=1`.
  5. If first blockers remain on `q_j=1`, switch to upper-distance
     subdivision in `z_j=(U_j-h_j)/(U_j-alpha)` or provide Shape C open-face
     zero-locus/normal-derivative/semialgebraic evidence.
  6. If bad finite rows are outside the selected-Hurwitz semialgebraic subset,
     use an exact selected/Hurwitz implication certificate rather than
     counting a full-box failure.
Stop condition: local certified/empty/subdivided/pending counts only.
Forbidden language: no full alpha-exterior closure, no full BND_(2,4), no
global atlas, no theorem, no counterexample, no obstruction, no no-common-P5
evidence, and no branch exhaustion.
```

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
