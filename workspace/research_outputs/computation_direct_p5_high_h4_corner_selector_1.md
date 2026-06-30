# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_high_h4_selector_search_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_sd14_cell_certificate_attempt_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: exact high-`h4` corner endpoint from the WSPR failure packets.
- Computation artifacts: sampled normalized direct-`P^5` LP search described below; scratch discovery script `/tmp/direct_p5_search.py`.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_selector_1.md`

## Finite Universe
- Scope: one exact endpoint instance only. This packet does not attempt a cell, subbox, shard, atlas, or target-theorem certificate.
- Alpha:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0,
  alpha in (4817457/102400000,12043643/256000000).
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
- Endpoint map and accepted vertices:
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
- Audited direct `SPR5` numerator:
  ```text
  F_i(t)
    = t^5
      + (a1 b1 - a2 - b2)t^4
      + (b4 - a1 b3 + a2 b2 - a3 b1 + a4)t^3
      + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
      + (-a3 b5 + a4 b4 - a5 b3)t
      + a5 b5.
  ```

## Exhaustiveness
- Argument:
  - This was a sampled direct feasibility search, not an exact semialgebraic decision procedure.
  - The compactification was `u=t/(1+t)`, with
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
    ```
  - For fixed rational sampled `u`, each inequality `hat F_i(u)>0` is affine in `(b1,...,b5)`.
  - The LP objective was to maximize a common sampled margin `eta` subject to
    ```text
    hat F_i(m/N) >= eta,
    i=1,2,3,4 and m=0,...,N.
    ```
- Symmetry or quotient reductions:
  - Only the accepted quotient `t=omega^2>=0` and compactification `u=t/(1+t)` were used.
- Missing cases:
  - No exact Sturm, Bernstein, SOS, CAD, or Farkas certificate is supplied.
  - No exact no-common-`P^5` obstruction is claimed.
  - No whole cell, subbox, shard, atlas, or target theorem is claimed.

## Evidence

### Fixed Selector Regression

The alpha-exterior plan's first fixed selector,

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1,
```

is exactly refuted at this endpoint. At vertex `k2` and `t=1`,

```text
F_2(1)=-(16348000 alpha - 768167)/1024000.
```

Using the accepted alpha interval,

```text
F_2(1) <= -59680941/65536000000 < 0.
```

Thus the fixed selector is not a direct-`P^5` witness at this point.

### Sampled Normalized Direct-`P^5` LP Search

The sampled LP was run in the normalized chart `b0=1` with variables
`b1,...,b5` and sampled compactified grids. The alpha branch was the accepted
small positive branch near `0.047045479961294275`.

```text
mode      N     sampled eta             representative b
sample    20    1.0000000000            (429.254326, 1876.38145, 944.074483, 1171.47366, 1.42404472)
sample    40    1.0000000000            (2107.01502, 8330.58017, 4764.43626, 5480.17781, 1.42404472)
sample    80   -0.000127012678          (7.81231176, 11.4135250, 10.4086132, 7.83772879, -0.0000978696)
sample   160   -0.000366469179          (1.73445792, 4.43049675, 2.54260588, 2.57704369, -0.000282383)
sample   320   -0.000417001691          (1.74520764, 4.43073947, 2.57868533, 2.58963694, -0.000321321)
sample   640   -0.000429432427          (1.74038704, 4.43059128, 2.56105175, 2.58344327, -0.000330899)
```

The coarse `N=20` and `N=40` positive sampled margins were false positives:
dense root/minimum diagnostics found negative values between sampled
frequencies. For example, the `N=40` optimizer had diagnostic negative minima
near vertices `k2`, `k3`, and `k4`.

For the denser sampled grids `N>=80`, the optimized sampled margin was
negative. A direct feasibility check with the same sampled constraints and
`eta=0` was infeasible for `N=80`, `N=100`, and `N=160` in floating HiGHS
LP diagnostics.

The negative sampled optimum was stable across the certified alpha interval
endpoints:

```text
alpha endpoint                 N=80 eta             N=160 eta
4817457/102400000             -0.000127012181      -0.000366469025
accepted branch midpoint       -0.000127012678      -0.000366469179
12043643/256000000            -0.000127012853      -0.000366469234
```

This is still only sampled numerical evidence. It is not an exact
finite-frequency Farkas certificate.

### Rationalization Attempts

Rationalizations of the sampled optimizers did not produce a positive
diagnostic candidate. Representative attempts from the denser runs either kept
negative sampled/dense minima or forced `b5<=0`, which fails the `t=0`
condition `a5 b5>0`.

No rational or `Q(alpha)` coefficient vector was found with positive sampled
margin on the denser grids.

## Conclusion Mapping
- Computation result:
  ```text
  DIRECT_P5_HIGH_H4_CORNER_POSITIVE_MARGIN_SAMPLED_CANDIDATE_FOUND = NO
  EXACT_DIRECT_P5_SELECTOR_CERTIFICATE = NOT_SUPPLIED
  EXACT_NO_COMMON_P5_OBSTRUCTION_CERTIFICATE = NOT_SUPPLIED
  FAILURE_CLASSIFICATION = SEARCH_FAILURE
  POINT_LEVEL_ONLY = 1
  ```
- Mathematical claim supported:
  - The fixed selector `(s+1)^5` fails exactly at the endpoint.
  - The sampled normalized direct-`P^5` search did not find a positive-margin candidate at the endpoint.
  - Since no exact Farkas/CAD/SOS/Sturm obstruction certificate is supplied, this is not a proof that no common direct `P^5` numerator exists.
- Comparison with the failed WSPR route:
  - This packet does not exhibit the requested phenomenon "direct `P^5` succeeds while monic WSPR failed."
  - The prior WSPR failure remains only a failure of the WSPR-first route/search at this point; it is not upgraded here to a no-common-`P^5` statement.
- Remaining proof obligations:
  - If this endpoint remains important, either produce an exact finite-frequency no-common-`P^5` certificate from the sampled active rows, or try a different exact selector/search method.
  - No broader cell or subbox work should use this packet as a positive certificate.

## Recommendation
NEEDS_MORE_EVIDENCE.

For this exact high-`h4` corner endpoint, the sampled normalized direct-`P^5`
search found no positive-margin sampled candidate on the denser grids. Treat
this as `SEARCH_FAILURE`, not as exact infeasibility.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_selector_1.md
