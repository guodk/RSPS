# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_high_h4_selector_search_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_sd14_cell_certificate_attempt_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. This packet is an
endpoint-only finite-frequency infeasibility certificate for the monic WSPR
oracle. It is not a high-`h4` subbox certificate, not a no-common-`P^5`
certificate, and not a target obstruction.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan.
- Claim file: exact high-`h4` endpoint from the prior WSPR high-`h4` search.
- Computation artifacts: exact finite-row Farkas replay below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_high_h4_corner_farkas_1.md`

## Finite Universe
- Field:
  ```text
  K=Q(alpha),  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
                         +251440 alpha-11975=0,
  alpha in I=(4817457/102400000, 12043643/256000000).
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
- Accepted vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Compactified affine row formula, for `u=t/(1+t)` and `v=1-u`:
  ```text
  r_{a,u}(x)=hat W_a(u,x)=b(u)+A1(u)x1+A2(u)x2+A3(u)x3+A4(u)x4,

  b  = a1 u^4 - a3 u^3 v + a5 u^2 v^2,
  A1 = -u^4 + a2 u^3 v - a4 u^2 v^2,
  A2 = -a1 u^3 v + a3 u^2 v^2 - a5 u v^3,
  A3 = u^3 v - a2 u^2 v^2 + a4 u v^3,
  A4 = a1 u^2 v^2 - a3 u v^3 + a5 v^4.
  ```
  Every displayed row coefficient is in `K` and is affine in `alpha`.
- Narrow row pool tried, as requested:
  ```text
  k2: u in {491/1000, 123/250, 59/120}
  k3: u in {3/10, 301/1000}
  k4: u in {33/50, 659/1000}
  ```
- Nonzero certificate rows:
  ```text
  R1=(k2, u=123/250),   t=123/127,
  R2=(k2, u=59/120),    t=59/61,
  R3=(k3, u=301/1000),  t=301/699,
  R4=(k4, u=33/50),     t=33/17,
  R5=(k4, u=659/1000),  t=659/341.
  ```
  The tried rows `(k2,491/1000)` and `(k3,3/10)` receive zero dual weight and
  are not needed in the final certificate.

## Exhaustiveness
- Argument:
  - The finite universe is exactly one endpoint and the five rational
    compactified frequencies listed above.
  - For a common monic WSPR seed `x`, all four vertex WSPR inequalities must
    hold for every `t>=0`; in particular, the five finite rows must satisfy
    `Rj(x)>=0`.
  - A nonnegative Farkas combination of these five rows with all `x`
    coefficients cancelled and negative constant term proves that even this
    finite subset is infeasible.
- Symmetry or quotient reductions:
  - Only the accepted even-frequency quotient `t=omega^2>=0` and its
    compactification `u=t/(1+t)` are used.
- Missing cases:
  - NONE for the declared endpoint finite-row infeasibility certificate.
  - No subbox, SD14-cell, alpha-exterior-chart, global atlas, no-common-`P^5`,
    or target-theorem claim is made.

## Evidence

### Exact Farkas Certificate

Let `Ajm` be the coefficient of `xm` in row `Rj`. Define
`lambda=(lambda1,...,lambda5)` as the unique solution in `K^5` of

```text
sum_j lambda_j = 1,
sum_j lambda_j A_j1 = 0,
sum_j lambda_j A_j2 = 0,
sum_j lambda_j A_j3 = 0,
sum_j lambda_j A_j4 = 0.
```

This is an exact linear solve over `K=Q(alpha)`, reducing powers by

```text
alpha^4 = 11975/256 - (251440/256) alpha
          - (65696/256) alpha^2 - (4608/256) alpha^3.
```

The exact solve gives the following numerical values, shown only for
orientation:

```text
lambda1 ~= 0.46589213456566997445,
lambda2 ~= 0.53054489937710081302,
lambda3 ~= 0.00204461307011881963,
lambda4 ~= 0.00136776787940830829,
lambda5 ~= 0.00015058510770208461.
```

The exact `K`-arithmetic replay verified:

```text
sum_j lambda_j = 1,
sum_j lambda_j A_jm = 0  for m=1,2,3,4.
```

Therefore, for every `x`,

```text
sum_j lambda_j Rj(x) = C in K.
```

Using the isolating interval `I` above and rational interval arithmetic on the
exact `K` expressions gives the sign ledger

```text
465878/1000000 < lambda1 < 465897/1000000,
530540/1000000 < lambda2 < 530559/1000000,
  2044/1000000 < lambda3 <   2045/1000000,
  1366/1000000 < lambda4 <   1371/1000000,
   148/1000000 < lambda5 <    152/1000000,

-292/1000000 < C < -291/1000000.
```

Thus all `lambda_j` are strictly positive and `C<0`, with signs accepted by
exact interval arithmetic rather than floating-point evaluation.

If some `x` satisfied all five finite inequalities `Rj(x)>=0`, then the
nonnegative combination would give

```text
0 <= sum_j lambda_j Rj(x) = C < 0,
```

which is impossible. Hence the five-row finite system is infeasible.

### Diagnostic Search Notes

The seven-row narrowed pool was tested first. A floating LP over that pool
selected the five rows above with the two zero-weight rows recorded in the
Finite Universe section. The final certificate does not depend on the floating
LP; the displayed contradiction was replayed over `Q(alpha)` with exact row
coefficients and rational interval sign checks.

## Conclusion Mapping
- Computation result:
  ```text
  HIGH_H4_CORNER_COMMON_MONIC_WSPR_EMPTY = CERTIFIED_FOR_THIS_ENDPOINT
  CERTIFICATE_TYPE = exact finite-frequency Farkas over Q(alpha)
  ROW_COUNT = 5
  ```
- Mathematical claim supported:
  - At the exact endpoint
    `q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384, h4=23/1000`,
    no monic quartic seed `x=(x1,x2,x3,x4)` can satisfy the common WSPR
    inequalities for all accepted vertices, because the five displayed
    necessary finite-frequency inequalities are already infeasible.
- Remaining proof obligations:
  - This only empties the common monic WSPR route at one endpoint.
  - This does not prove no common `P^5` SPR numerator.
  - This does not obstruct the original target theorem.
  - This does not certify any positive or negative statement on a high-`h4`
    subbox or the full SD14 child.

## Recommendation
PASS_AUDIT for the declared endpoint-only finite Farkas certificate.

Route use should be limited to:

```text
HIGH_H4_CORNER_COMMON_MONIC_WSPR_EMPTY
```

and should not be upgraded to no-common-`P^5`, subbox emptiness, target
obstruction, or branch exhaustion.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_high_h4_corner_farkas_1.md
