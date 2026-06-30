# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_selector_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_high_h4_corner_farkas_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_high_h4_selector_search_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: exact high-`h4` corner endpoint from the direct-`P^5` selector packet.
- Computation artifacts: exact finite-row Farkas replay over `Q(alpha)` below; scratch search/replay scripts `/tmp/direct_p5_farkas_search.py` and `/tmp/direct_p5_farkas_exact.py`.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_farkas_1.md`

## Finite Universe
- Scope: one exact endpoint instance only. This packet is not a cell, shard, subbox, atlas, robust-Hurwitz, or target-theorem certificate.
- Field:
  ```text
  K=Q(alpha),
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975=0,
  alpha in I=(4817457/102400000,12043643/256000000).
  ```
- Endpoint:
  ```text
  q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384,
  h4=23/1000.
  ```
- Heights:
  ```text
  h1=(16299/16384) alpha + 1275/65536,
  h2=(16359/16384) alpha + 375/32768,
  h3=(16367/16384) alpha + 255/32768,
  h4=23/1000,
  h5=(16367/16384) alpha + 51/65536.
  ```
- Accepted endpoint vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Normalized direct-`P^5` chart:
  ```text
  b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5.
  ```
- Normalization obligation:
  - For an exact fifth-order numerator
    `b(s)=b0 s^5+b1 s^4+...+b5`, strict positivity of the compactified
    direct `SPR5` numerator at `u=1` forces `b0>0`.
  - Multiplication of `b` by a positive scalar preserves all strict
    real-part inequalities.
  - Therefore the chart `b0=1` is admissible for an infeasibility proof.
    Ruling out this normalized chart rules out all exact-order-five common
    numerators for the same finite vertex-frequency inequalities.
- For vertex `a=(a1,...,a5)`, compactified frequency `u=t/(1+t)`, and
  `v=1-u`, the necessary finite row is
  ```text
  hat F_a(u,b)=c+A1 b1+A2 b2+A3 b3+A4 b4+A5 b5 >= 0,

  c  = u^5 - a2 u^4 v + a4 u^3 v^2,
  A1 = a1 u^4 v - a3 u^3 v^2 + a5 u^2 v^3,
  A2 = -u^4 v + a2 u^3 v^2 - a4 u^2 v^3,
  A3 = -a1 u^3 v^2 + a3 u^2 v^3 - a5 u v^4,
  A4 = u^3 v^2 - a2 u^2 v^3 + a4 u v^4,
  A5 = a1 u^2 v^3 - a3 u v^4 + a5 v^5.
  ```
- Certificate row set, chosen from the sampled active `N=80` direct-`P^5`
  information:
  ```text
  R1=(k2, u=0),       t=0,
  R2=(k2, u=39/80),   t=39/41,
  R3=(k2, u=1/2),     t=1,
  R4=(k3, u=27/80),   t=27/53,
  R5=(k4, u=13/20),   t=13/7,
  R6=(k4, u=53/80),   t=53/27.
  ```
  No `k1` row is needed: any numerator common to all four vertices would in
  particular satisfy this selected subset of `k2`, `k3`, and `k4` rows.

## Exhaustiveness
- Argument:
  - The finite universe is exactly the endpoint and the six rational
    compactified frequencies listed above.
  - A common normalized direct-`P^5` SPR numerator for the four accepted
    vertices would satisfy all six displayed necessary inequalities.
  - A nonnegative Farkas combination of these six rows cancelling all
    coefficients of `b1,...,b5` and leaving a negative constant proves that
    even this finite necessary subsystem is infeasible.
- Symmetry or quotient reductions:
  - Only the accepted even-frequency quotient `t=omega^2>=0` and
    compactification `u=t/(1+t)` are used.
- Missing cases:
  - NONE for the declared endpoint finite-row infeasibility certificate.
  - No robust-Hurwitz endpoint audit is supplied here.
  - No source-bridge verification is supplied here.
  - No cell, shard, subbox, atlas, global cover, target counterexample, or
    branch-exhaustion claim is made.

## Evidence

### Floating Active-Set Search

The previous direct-`P^5` selector packet reported sampled infeasibility on
denser compactified grids. I replayed the sampled dual LP

```text
minimize   sum_j lambda_j c_j
subject to sum_j lambda_j = 1,
           sum_j lambda_j A_jm = 0,  m=1,...,5,
           lambda_j >= 0
```

over grids from the prior packet. The final certificate below uses the coarse
`N=80` active support. The floating dual orientation was

```text
objective ~= -0.00012701267819394978,

lambda1 ~= 0.00009456500801949147,  R1=(k2,0),
lambda2 ~= 0.6561043852118664,      R2=(k2,39/80),
lambda3 ~= 0.3400471222426937,      R3=(k2,1/2),
lambda4 ~= 0.0021345251542334823,   R4=(k3,27/80),
lambda5 ~= 0.0009678911502074471,   R5=(k4,13/20),
lambda6 ~= 0.0006515112329794983,   R6=(k4,53/80).
```

The floating LP was used only to choose rows. The certificate below was
replayed exactly over `K=Q(alpha)`.

### Exact Farkas Certificate

Let `Rj(b)=cj+sum_m Ajm bm` be the six exact rows above. Define
`lambda=(lambda1,...,lambda6)` as the unique exact solution in `K^6` of

```text
sum_j lambda_j = 1,
sum_j lambda_j A_j1 = 0,
sum_j lambda_j A_j2 = 0,
sum_j lambda_j A_j3 = 0,
sum_j lambda_j A_j4 = 0,
sum_j lambda_j A_j5 = 0.
```

The exact replay reduces powers by

```text
alpha^4 = 11975/256 - (15715/16) alpha
          - (2053/8) alpha^2 - 18 alpha^3.
```

It verifies exactly in `K` that

```text
sum_j lambda_j = 1,
sum_j lambda_j A_jm = 0 for m=1,...,5.
```

Therefore, for every normalized vector `(b1,...,b5)`,

```text
sum_j lambda_j Rj(b) = C := sum_j lambda_j cj in K.
```

Using the accepted isolating interval `I` and rational interval arithmetic on
the exact `K` expressions gives the sign ledger

```text
  9/100000   < lambda1 < 1/10000,
656/1000    < lambda2 < 657/1000,
 34/100     < lambda3 < 341/1000,
 21/10000   < lambda4 < 22/10000,
 96/100000  < lambda5 < 98/100000,
 65/100000  < lambda6 < 66/100000,

-128/1000000 < C < -127/1000000.
```

Thus every multiplier is strictly positive and `C<0`, with signs certified by
exact interval arithmetic rather than floating-point evaluation.

If a normalized `b0=1` vector satisfied the six finite necessary inequalities,
then `Rj(b)>=0` for every `j`, hence

```text
0 <= sum_j lambda_j Rj(b) = C < 0,
```

which is impossible. The finite row subsystem is infeasible.

## Conclusion Mapping
- Computation result:
  ```text
  HIGH_H4_CORNER_COMMON_NORMALIZED_DIRECT_P5_EMPTY = CERTIFIED_FOR_THIS_ENDPOINT
  CERTIFICATE_TYPE = exact finite-frequency Farkas over Q(alpha)
  ROW_COUNT = 6
  NORMALIZATION_B0_EQUALS_1 = justified by b0>0 strict-infinity obligation
  POINT_LEVEL_ONLY = 1
  ```
- Mathematical claim supported:
  - At the exact endpoint
    `q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384, h4=23/1000`,
    no normalized direct exact-order-five numerator
    `b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5` can satisfy the selected finite
    necessary inequalities for the accepted vertices `k1,...,k4`.
  - By the normalization obligation, no unnormalized exact-order-five common
    numerator can satisfy those same vertex-frequency necessary inequalities.
  - Consequently, at this endpoint there is no common normalized direct
    `P^5` SPR numerator for the four accepted vertices.
- Remaining proof obligations:
  - This packet is endpoint-level only.
  - It does not certify robust Hurwitz stability of the endpoint interval
    family or any neighboring cell.
  - It does not include fresh source-bridge verification.
  - It must not be promoted to a target counterexample, robust interval-family
    obstruction, cell claim, shard claim, or global claim without those
    separate audits.

## Recommendation
PASS_AUDIT for the declared endpoint-only finite-frequency Farkas certificate.

Route use should be limited to:

```text
HIGH_H4_CORNER_COMMON_NORMALIZED_DIRECT_P5_EMPTY
```

Do not upgrade this packet to a target obstruction, robust-Hurwitz endpoint
audit, source-bridge verification, cell emptiness claim, shard claim, global
cover claim, or branch exhaustion.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_farkas_1.md
