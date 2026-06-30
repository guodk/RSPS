# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_high_h4_corner_farkas_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_farkas_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_high_h4_selector_search_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_selector_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_high_h4_corner_hurwitz_endpoint_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: point-level selector probe in the remaining first-SD14 transition band.
- Computation artifacts: exact `Q(alpha)` Hurwitz replay and exact Sturm replay described below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md`

## Finite Universe
- Field:
  ```text
  K=Q(alpha),
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975=0,
  alpha in I=(4817457/102400000,12043643/256000000).
  ```
- Remaining h4 transition band:
  ```text
  (11/2000,139031/20000000).
  ```
- Chosen midpoint:
  ```text
  h4_mid = (11/2000 + 139031/20000000)/2
          = 249031/40000000.
  ```
- First SD14 q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Two exact point instances:
  ```text
  P_upper:
    q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384,
    h4=249031/40000000.

  P_mid:
    q1=169/32768, q2=49/32768, q3=33/32768, q5=33/32768,
    h4=249031/40000000.
  ```
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted vertex map:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```

## Exhaustiveness
- Argument:
  - The finite universe is exactly the two point instances above and their four accepted vertices.
  - Hurwitz status was audited first using the fifth-order determinant checklist for each accepted vertex.
  - For each determinant value in `K`, powers were reduced by
    ```text
    alpha^4 = 11975/256 - (15715/16) alpha
              - (2053/8) alpha^2 - 18 alpha^3.
    ```
  - Signs in `K` were certified by substituting
    `alpha = alpha_lo + x(alpha_hi-alpha_lo)`, `0<=x<=1`, and converting the resulting degree-at-most-3 rational polynomial to the Bernstein basis on `[0,1]`.
  - After `P_upper` failed Hurwitz, no selector search was used for that point.
  - For the Hurwitz point `P_mid`, a sampled direct normalized `P^5` LP search supplied a rational candidate. The final positivity check uses exact Sturm sequences over `K[t]`, not the sampled LP.
- Symmetry or quotient reductions:
  - Only the accepted frequency quotient `t=omega^2>=0` and the accepted four Kharitonov vertices are used.
- Missing cases:
  - No cell, subbox, shard, atlas, or global claim is made.
  - No claim is made for any other point in the remaining transition band.
  - The WSPR ansatz was not converted to a certificate because the direct normalized `P^5` search already produced an exact point-level positive certificate for `P_mid`.

## Evidence

### Hurwitz Audit

The determinant checklist is

```text
Delta1=a1,
Delta2=a1 a2-a3,
Delta3=a1 a2 a3-a1^2 a4-a3^2+a1 a5,
Delta4=a1 a2 a3 a4-a1 a2^2 a5+a2 a3 a5
       -a1^2 a4^2-a3^2 a4+2a1 a4 a5-a5^2.
```

For `P_upper`, all displayed determinant signs are positive except
`k2,Delta4`.  The exact Bernstein sign isolation gives

```text
P_upper, k2, Delta4:
  Bernstein interval enclosure is contained in
  [-0.097219118, -0.097218756].
```

Therefore `P_upper` is Hurwitz-empty at this point and is not a selector point.

For `P_mid`, all four accepted vertices pass the determinant checklist.  The
only small determinant is again `k2,Delta4`, but it is strictly positive:

```text
P_mid, k2, Delta4:
  Bernstein interval enclosure is contained in
  [0.019702604, 0.019702966].
```

The full determinant sign ledger for `P_mid` is:

```text
vertex  Delta1       Delta2       Delta3        Delta4
k1      >0 (~3.68)   >0 (~33.71)  >0 (~374.97) >0 (~1115.73)
k2      >0 (~6.32)   >0 (~39.56)  >0 (~53.14)  >0 (~0.0197)
k3      >0 (~6.32)   >0 (~71.87)  >0 (~393.98) >0 (~332.60)
k4      >0 (~3.68)   >0 (~14.86)  >0 (~104.25) >0 (~590.22)
```

### Direct Normalized `P^5` Selector At `P_mid`

Use the normalized exact-order-five numerator

```text
b(s)=s^5+7530 s^4+10000 s^3+10000 s^2+7293 s+9/100.
```

For a vertex `a=(a1,...,a5)`, the audited direct `SPR5` numerator is

```text
F_a(t)
  = t^5
    + (a1 b1-a2-b2)t^4
    + (b4-a1 b3+a2 b2-a3 b1+a4)t^3
    + (a1 b5-a2 b4+a3 b3-a4 b2+a5 b1)t^2
    + (-a3 b5+a4 b4-a5 b3)t
    + a5 b5.
```

The exact Sturm sequence for each `F_{k_i}` over `K[t]` has degrees

```text
5,4,3,2,1,0.
```

At `t=0` and at `+infinity`, each sequence entry was sign-certified in
`K=Q(alpha)` by the same Bernstein sign isolation on the accepted alpha
interval.  The sign-variation ledger is:

```text
vertex  signs at 0           V(0)  signs at +infinity  V(inf)  roots in (0,inf)
k1      + + + + + -          1     + + + - - -         1       0
k2      + + + - - -          1     + + + + + -         1       0
k3      + + + + - -          1     + + + + + -         1       0
k4      + + + - - -          1     + + + + - -         1       0
```

Also `F_{k_i}(0)=a5(k_i) b5>0` for every vertex and the leading coefficient is
`1>0`.  Since each exact Sturm count gives no root in `(0,infty)`, every
`F_{k_i}(t)` is strictly positive on `[0,infty)`.

For orientation only, the ascending coefficient vectors of the four
`F_{k_i}` after substituting the accepted branch of `alpha` are approximately:

```text
k1: [0.063202193011, 20279.749623173, 1809.135981806,
     1504.310210924, 17726.882316792, 1]
k2: [0.116797806989, 32648.450376827, -32608.235981806,
     -37508.310210924, 37553.117683208, 1]
k3: [0.116797806989, 14325.141222677, -44797.484773205,
     13652.984126775, 37548.001302529, 1]
k4: [0.063202193011, 38603.058777323, 13998.384773205,
     -49656.984126775, 17731.998697471, 1]
```

These decimals are not used as the certificate; the certificate is the exact
Sturm sign ledger above.

### Search Notes

The sampled search was used only to find the rational direct candidate.  A
sampled WSPR LP near `P_mid` also produced small positive-looking margins, but
that route was not exact-replayed because the direct normalized `P^5`
candidate already gives the requested point-level positive selector.  No
finite-frequency Farkas search was needed for `P_mid`.

## Conclusion Mapping
- Computation result:
  ```text
  P_UPPER_H4_MID_STATUS = HURWITZ_EMPTY_BY_k2_DELTA4
  P_MID_H4_MID_STATUS = HURWITZ_OPEN_AND_DIRECT_P5_POSITIVE
  P_MID_DIRECT_SELECTOR =
    s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  P_MID_DIRECT_SELECTOR_CERTIFICATE = exact Sturm over Q(alpha), four vertices
  POINT_LEVEL_ONLY = 1
  ```
- Mathematical claim supported:
  - The q-upper h4-midpoint is not a usable positive-selector point because the accepted vertex `k2` is not Hurwitz.
  - The q-mid h4-midpoint is a Hurwitz point and has a common normalized direct exact-order-five `P^5` selector for all four accepted vertices.
  - The remaining transition band is not diagnosed as uniformly obstruction-like by these probes.  At this h4 level it contains at least one Hurwitz-empty representative and at least one point-level positive direct-selector representative.
- Remaining proof obligations:
  - This packet does not certify a neighborhood of `P_mid`.
  - This packet does not certify the whole remaining band `(11/2000,139031/20000000)`.
  - Any cell-level use needs a separate robust certificate over a declared closed subcell, plus the fixed-`b` Kharitonov/source bridge and final assembly checks.

## Recommendation
PASS_AUDIT for the two declared point-level diagnoses:

```text
P_UPPER_H4_MID_STATUS = HURWITZ_EMPTY_BY_k2_DELTA4
P_MID_H4_MID_DIRECT_P5_SELECTOR = PASS
```

NEEDS_MORE_EVIDENCE for any cell, shard, global, no-common-`P^5`, or target-theorem upgrade.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md
