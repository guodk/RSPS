# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_pilot_alpha_exterior_sd13_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_sd14_cell_certificate_attempt_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_point_neighborhood_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the target contract and alpha-exterior plan.
- Claim file: first SD14 child with a low-`h4` split.
- Computation artifacts: exact rational compactified Bernstein/interval replay described below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_h4_low_split_1.md`

## Finite Universe
- First SD14 child:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384],
  0 <= h4 <= rho.
  ```
- Global height cap:
  ```text
  H=23/1000.
  ```
- Alpha data:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in (4817457/102400000,12043643/256000000).
  ```
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Endpoint map:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
  ```
- Accepted Kharitonov vertices:
  ```text
  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Fixed WSPR seed:
  ```text
  x=(125/34,229/51,67/76,5/12),
  c_x(s)=s^4+(125/34)s^3+(229/51)s^2+(67/76)s+5/12.
  ```
- Fixed lift tested separately:
  ```text
  epsilon=1/100,
  b(s)=(1/100)s^5+c_x(s).
  ```

## Exhaustiveness
- Argument:
  - For fixed `x`, each WSPR oracle polynomial
    `W_i(t)=W_{k_i}(x,t)` is affine in the coefficient vector of `k_i`.
  - After substituting the strict-coordinate map, every compactified
    Bernstein coefficient is affine in `(q1,q2,q3,q5,h4)` for fixed `alpha`.
  - Hence its minimum over the closed parameter box occurs at one of the 32
    parameter corners. Each corner value has form `A+B alpha`.
  - The replay lower-bounds `A+B alpha` by using `alpha_lo` if `B>=0` and
    `alpha_hi` if `B<0`. These are exact rational interval lower bounds.
  - The WSPR replay uses
    `hat W_i(u)=(1-u)^4 W_i(u/(1-u))` and subdivides `u in [0,1]` into 64
    intervals.
  - The lift replay uses
    `F_i(t)=W_i(t)+(1/100)t^3(t^2-a2_i t+a4_i)`,
    `hat F_i(u)=(1-u)^5 F_i(u/(1-u))`, and subdivides `u in [0,1]` into 32
    intervals.
- Symmetry or quotient reductions:
  - Only the accepted quotient `t=omega^2>=0` and compactification
    `u=t/(1+t)` are used.
- Missing cases:
  - This packet certifies only the displayed fixed-seed WSPR inequalities and
    the optional fixed lift on low-`h4` slabs.
  - It does not certify the whole SD14 child, whole shard, selected-leaf
    ledger, Hurwitz determinant ledger, an adaptive selector, or the target
    theorem.

## Evidence

### Threshold Table

The table lists the exact global minimum compactified Bernstein/interval lower
bound over all four vertices, all compactified subintervals, all Bernstein
coefficients, and all 32 parameter corners.

```text
rho          WSPR lower bound                         WSPR   lift lower bound                         lift
1/1000000    3004407612208276973/4261707069259776000000  PASS   74726426618520264907/227291043693854720000000  PASS
1/100000     3003620344006141421/4261707069259776000000  PASS   74688965033380143307/227291043693854720000000  PASS
1/10000      2995747661984785901/4261707069259776000000  PASS   3911281535893627753/11962686510202880000000    PASS
1/1000       2917020841771230701/4261707069259776000000  PASS   70568190667966767307/227291043693854720000000  PASS
1/200        9586551108551857/88785563942912000000       PASS   17265196157146649/1040455827456000000000       PASS
11/2000      5735235427159571/266356691828736000000      PASS   -27797432940325351/1040455827456000000000      FAIL
3/500        -17289182471336429/266356691828736000000    FAIL   -72860062037797351/1040455827456000000000      FAIL
23/2000      -270557779354792429/266356691828736000000   FAIL   -568548982109989351/1040455827456000000000     FAIL
23/1000      -50110172059659673/16647293239296000000     FAIL   -1604989451351845351/1040455827456000000000    FAIL
```

Consequences of the tested ladder:
- Largest tested slab certified for both WSPR and the `epsilon=1/100` lift:
  ```text
  rho_common = 1/200.
  ```
- Largest tested slab certified for the WSPR seed alone:
  ```text
  rho_WSPR = 11/2000.
  ```
- On the user's short coarse ladder
  `{1/1000000,1/100000,1/10000,1/1000,H/2,H}`, the largest certified row for
  both WSPR and lift is `rho=1/1000`; the inserted rows above show that the
  certified common low slab can be enlarged to `rho=1/200`.

### Controlling Positive Rows

For the common slab `rho=1/200`, the worst WSPR Bernstein row is:

```text
vertex = k2
u-subinterval = [31/64,32/64]
Bernstein index = 2
parameter corner bits = (q1_hi,q2_hi,q3_hi,q5_hi,h4_hi)
row expression =
  2745051955913/78034187059200
  - (122462740711/164282499072) alpha
lower bound =
  9586551108551857/88785563942912000000
  > 0.
```

For the same `rho=1/200`, the worst lifted Bernstein row is:

```text
vertex = k2
u-subinterval = [16/32,17/32]
Bernstein index = 1
parameter corner bits = (q1_hi,q2_hi,q3_hi,q5_hi,h4_hi)
row expression =
  591930399799/33869004800000
  - (79390372103/213909504000) alpha
lower bound =
  17265196157146649/1040455827456000000000
  > 0.
```

For the WSPR-only slab `rho=11/2000`, the worst WSPR Bernstein row is:

```text
vertex = k2
u-subinterval = [31/64,32/64]
Bernstein index = 2
parameter corner bits = (q1_hi,q2_hi,q3_hi,q5_hi,h4_hi)
row expression =
  805384270877/22951231488000
  - (122462740711/164282499072) alpha
lower bound =
  5735235427159571/266356691828736000000
  > 0.
```

Thus the fixed seed is exactly certified by this replay on the whole low slab
`0<=h4<=11/2000`. The fixed `epsilon=1/100` lift is exactly certified by this
replay on the whole low slab `0<=h4<=1/200`.

### Exact Failure Witnesses

The first inserted row where the fixed lift fails is `rho=11/2000`. At the
closed parameter point

```text
q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384,
h4=11/2000,
vertex = k2,
t=1,
```

the exact lifted oracle value is

```text
F_2(1)
  = 37238051547/66150400000
    - (19626241/1638400) alpha
  <= -84445563360049/135476019200000000
  < 0.
```

Therefore the fixed `epsilon=1/100` lift cannot certify the slab
`0<=h4<=11/2000` or any larger slab containing this point.

The first inserted row where the fixed WSPR seed itself fails is `rho=3/500`.
At the closed parameter point

```text
q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384,
h4=3/500,
vertex = k2,
t=1,
```

the exact WSPR oracle value is

```text
W_2(1)
  = 2983982189/5292032000
    - (98213/8192) alpha
  <= -108345924757/677380096000000
  < 0.
```

Therefore the fixed WSPR seed cannot certify the slab `0<=h4<=3/500` or any
larger slab containing this point. This agrees with the previous whole-child
failure at `rho=H=23/1000`.

## Conclusion Mapping
- Computation result:
  ```text
  FIRST_SD14_LOW_H4_FIXED_SEED_WSPR_CERTIFIED_RHO_TESTED = 11/2000
  FIRST_SD14_LOW_H4_FIXED_EPSILON_1_100_LIFT_CERTIFIED_RHO_TESTED = 1/200
  FIRST_SD14_LOW_H4_COMMON_WSPR_AND_LIFT_CERTIFIED_RHO_TESTED = 1/200
  FIXED_LIFT_FIRST_INSERTED_FAILURE = 11/2000, exact k2/t=1 witness
  FIXED_WSPR_FIRST_INSERTED_FAILURE = 3/500, exact k2/t=1 witness
  ```
- Mathematical claim supported:
  - The fixed point-pilot WSPR seed certifies a nontrivial low-`h4` slab much
    larger than Dewey's `h4<=1/1000000`: the tested WSPR-only slab is
    `0<=h4<=11/2000`.
  - The same seed with the fixed `epsilon=1/100` lift certifies the common
    low-`h4` slab `0<=h4<=1/200`.
- Remaining proof obligations:
  - No certification is supplied for `h4>11/2000` with this fixed WSPR seed.
  - No certification is supplied for `h4>1/200` with the fixed
    `epsilon=1/100` lift.
  - No whole SD14 child, whole shard, selected-leaf closure, Hurwitz-ledger
    closure, adaptive selector, or original target proof is claimed.

## Recommendation
PASS_AUDIT for the declared low slabs only:

```text
WSPR fixed seed:      0 <= h4 <= 11/2000.
WSPR plus fixed lift: 0 <= h4 <= 1/200.
```

ROUTE_REPAIR_NEEDED for pushing this same fixed seed through the high-`h4`
side: the fixed lift has an exact negative witness at `h4=11/2000`, and the
fixed WSPR seed has an exact negative witness at `h4=3/500`.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_h4_low_split_1.md
