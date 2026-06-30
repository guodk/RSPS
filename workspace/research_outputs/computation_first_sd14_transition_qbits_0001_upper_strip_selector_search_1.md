# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_alpha_refine_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_h4_width_bisect_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_positive_search_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No helper script,
scratch file, checkpoint, or log was written.  The numerical proposal and exact
replays used stdin-only `uv run --no-project python -B -`, with exact checks in
standard-library `Fraction` arithmetic.  The only repository file written by
this audit is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: qbit `0001` full q-half cell, upper h4 strip immediately above the old fixed-selector pass.
- Computation artifacts: sampled LP selector proposal, exact rational tensor-Bernstein Hurwitz replay, and exact compactified direct-`P^5` frequency replay.
- Output file: this file.

## Finite Universe
- Alpha interval, using the original accepted rational over-box:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
  This contains the refined isolating interval recorded in
  `computation_first_sd14_transition_qbits_000x_alpha_refine_1.md`, so the
  certificate below applies to the actual algebraic-alpha branch.
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
  The coordinate `h4` is the direct rational subband variable.
- Accepted vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Full qbit `0001` q-half cell, qbit order `(q1,q2,q3,q5)`:

| coordinate | interval |
|---|---|
| `q1` | `[21/4096,169/32768]` |
| `q2` | `[3/2048,49/32768]` |
| `q3` | `[1/1024,33/32768]` |
| `q5` | `[33/32768,17/16384]` |

- Certified upper h4 strip:
  ```text
  h4 in [251892/40000000,251900/40000000].
  ```
  This contains the one-unit next strip
  `[251892/40000000,251893/40000000]`.
- Old selector, not promoted on this strip:
  ```text
  b_old(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
  The alpha-refinement packet gives an actual negative fixed-selector value
  on the algebraic branch at the upper endpoint of the one-unit strip, so this
  audit did not try to promote `b_old` on the same closed box.
- New promoted rational exact-order-five selector:
  ```text
  b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7300s+9/100.
  ```
- Boundary cases:
  - The q/h4/alpha box is closed and rational.
  - Frequency is compactified by `t=u/(1-u)`, `0<=u<=1`.
  - `u=0` is `t=0`; `u=1` is the leading-coefficient boundary.  Since
    `b0=1`, the compactified boundary value at infinity is exactly `1`.

## Exhaustiveness
- Argument:
  - I first used a numerical LP only to propose a selector.  The LP used all
    64 parameter corners of the closed rational box and a dense compactified
    frequency grid, with `b5` fixed at `9/100` and perturbation bounds
    `|b1-7530|, |b2-10000|, |b3-10000|, |b4-7293| <= 10`.  The rationalized
    candidate was then checked from scratch exactly.
  - For every accepted vertex, I substituted the accepted chart into the
    Hurwitz rows `a5, Delta1, Delta2, Delta3, Delta4`, mapped the six
    variables `(alpha,q1,q2,q3,q5,h4)` to the unit cube, and converted each
    exact rational polynomial to tensor-Bernstein form.
  - For direct `P^5` frequency, I formed the accepted numerator
    ```text
    F_a(t)
      = t^5
        + (7520 a1-a2-10010)t^4
        + (7300-10010a1+10010a2-7520a3+a4)t^3
        + ((9/100)a1-7300a2+10010a3-10010a4+7520a5)t^2
        + (-(9/100)a3+7300a4-10010a5)t
        + (9/100)a5.
    ```
  - I checked `hat F_a(u)=(1-u)^5 F_a(u/(1-u))` by exact rational
    compactified Bernstein subdivision.  Because `hat F_a` is degree at most
    one in each parameter variable and degree five in the slab variable, the
    tensor-Bernstein coefficients are obtained exactly from all 64 parameter
    Bernstein corners and the degree-five Bernstein coefficients in the slab
    variable.
  - No q5, q1, or h4 split was needed for the promoted strip.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient
    `t=omega^2>=0` are used.
- Missing cases:
  - This audit covers only qbit `0001` on
    `h4 in [251892/40000000,251900/40000000]`.
  - No claim is made for `h4>251900/40000000`, other qbits, selected-leaf
    signs, transition-band assembly, source bridges, the atlas, or a global
    theorem.

## Evidence

### Search Result

The promoted selector differs from the old one only in the four middle
integer coefficients:

```text
(b1,b2,b3,b4,b5):
old = (7530,10000,10000,7293,9/100)
new = (7520,10010,10010,7300,9/100).
```

The LP and sampling rows are proposal data only.  The exact certificates below
are the promoted evidence.

### Hurwitz Certificate

For `a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`, the checked rows are:

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 =
  a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
  - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

Certificate type: exact rational tensor-Bernstein lower-bound certificate on
variable order `(alpha,q1,q2,q3,q5,h4)`.  All twenty displayed lower bounds are
strictly positive.

| vertex | row | degree vector | power terms | min index | exact lower bound |
|---|---|---:|---:|---:|---|
| `k1` | `a5` | `(1,0,0,0,1,0)` | 4 | `(1,0,0,0,1,0)` | `2945345695019/4194304000000` |
| `k1` | `Delta1` | `(1,1,0,0,0,0)` | 4 | `(1,1,0,0,0,0)` | `30902429281843/8388608000000` |
| `k1` | `Delta2` | `(2,1,1,1,0,0)` | 14 | `(2,1,0,1,0,0)` | `29649152414789923208886041/879609302220800000000000` |
| `k1` | `Delta3` | `(3,2,1,2,1,1)` | 53 | `(3,2,0,0,1,0)` | `2161471934539216046417788386426518480309/5764607523034234880000000000000000000` |
| `k1` | `Delta4` | `(4,2,2,2,2,2)` | 146 | `(0,2,0,0,0,2)` | `552446000832156691349537660802699972786613764571439/495176015714152109959649689600000000000000000000` |
| `k2` | `a5` | `(1,0,0,0,1,0)` | 4 | `(0,0,0,0,0,0)` | `870907570979/671088640000` |
| `k2` | `Delta1` | `(1,1,0,0,0,0)` | 4 | `(0,0,0,0,0,0)` | `105965405491/16777216000` |
| `k2` | `Delta2` | `(2,1,1,1,0,0)` | 14 | `(0,0,1,0,0,0)` | `2226862226028399311505747/56294995342131200000000` |
| `k2` | `Delta3` | `(3,2,1,2,1,1)` | 53 | `(3,2,1,2,0,1)` | `250936475452774486108241958480067549433/4722366482869645213696000000000000000` |
| `k2` | `Delta4` | `(4,2,2,2,2,2)` | 146 | `(4,2,2,2,2,2)` | `3775146166421840955010016985586031533154754381687/2475880078570760549798248448000000000000000000000000` |
| `k3` | `a5` | `(1,0,0,0,1,0)` | 4 | `(0,0,0,0,0,0)` | `870907570979/671088640000` |
| `k3` | `Delta1` | `(1,1,0,0,0,0)` | 4 | `(0,0,0,0,0,0)` | `105965405491/16777216000` |
| `k3` | `Delta2` | `(2,1,1,1,0,0)` | 14 | `(0,0,0,0,0,0)` | `50574578371199361612683/703687441776640000000` |
| `k3` | `Delta3` | `(3,2,1,2,1,1)` | 53 | `(0,0,0,2,0,0)` | `4651106087677121138361705532005034727/11805916207174113034240000000000000` |
| `k3` | `Delta4` | `(4,2,2,2,2,2)` | 146 | `(4,2,2,2,2,2)` | `823398854046918511274151397505394647007097708994381687/2475880078570760549798248448000000000000000000000000` |
| `k4` | `a5` | `(1,0,0,0,1,0)` | 4 | `(1,0,0,0,1,0)` | `2945345695019/4194304000000` |
| `k4` | `Delta1` | `(1,1,0,0,0,0)` | 4 | `(1,1,0,0,0,0)` | `30902429281843/8388608000000` |
| `k4` | `Delta2` | `(2,1,1,1,0,0)` | 14 | `(2,1,1,1,0,0)` | `1045680152525859735192590769/70368744177664000000000000` |
| `k4` | `Delta3` | `(3,2,1,2,1,1)` | 53 | `(3,2,1,0,1,1)` | `1922965197095130416399467475082592206581/18446744073709551616000000000000000000` |
| `k4` | `Delta4` | `(4,2,2,2,2,2)` | 146 | `(4,2,2,0,0,0)` | `73065112779070560913103996446575570693991320501114844559/123794003928538027489912422400000000000000000000000000` |

The global Hurwitz minimum is the `k2,Delta4` row:

```text
3775146166421840955010016985586031533154754381687
/2475880078570760549798248448000000000000000000000000 > 0.
```

### Direct P5 Frequency Certificate

Endpoint strictness:

| vertex | exact `t=0` lower bound | `t=infinity` |
|---|---|---|
| `k1` | `26508111255171/419430400000000` | `1` |
| `k2` | `7838168138811/67108864000000` | `1` |
| `k3` | `7838168138811/67108864000000` | `1` |
| `k4` | `26508111255171/419430400000000` | `1` |

Certificate type: exact rational compactified tensor-Bernstein subdivision,
parameter variable order `(alpha,q1,q2,q3,q5,h4,v)`, per-slab degree vector
`(1,1,1,1,1,1,5)`, and 384 Bernstein coefficients per slab.

| vertex | Bernstein checks | accepted slabs | worst accepted slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---:|---:|---|---:|---:|---|
| `k1` | 1 | 1 | `[0,1]` | 0 | `(1,0,0,0,1,0,0)` | `26508111255171/419430400000000` |
| `k2` | 23 | 12 | `[503/1024,1007/2048]` | 11 | `(1,1,1,1,1,1,2)` | `1281042850176832632430457059/9444732965739290427392000000000` |
| `k3` | 11 | 6 | `[0,1/4]` | 2 | `(0,0,0,0,0,0,0)` | `7838168138811/67108864000000` |
| `k4` | 7 | 4 | `[0,1/2]` | 1 | `(1,0,0,0,1,0,0)` | `26508111255171/419430400000000` |

The smallest accepted compactified-frequency lower bound is:

```text
k2, slab [503/1024,1007/2048], depth 11,
index (1,1,1,1,1,1,2),
1281042850176832632430457059
/9444732965739290427392000000000 > 0.
```

Accepted slab schedule:

```text
k1:
  [0,1]

k2:
  [0,1/4], [1/4,3/8], [3/8,7/16], [7/16,15/32],
  [15/32,31/64], [31/64,125/256], [125/256,251/512],
  [251/512,503/1024], [503/1024,1007/2048],
  [1007/2048,63/128], [63/128,1/2], [1/2,1]

k3:
  [0,1/4], [1/4,5/16], [5/16,11/32],
  [11/32,3/8], [3/8,1/2], [1/2,1]

k4:
  [0,1/2], [1/2,5/8], [5/8,3/4], [3/4,1]
```

Thus every compactified polynomial `hat F_i(u)` is strictly positive on
`0<=u<=1` over the promoted closed rational box.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_0001_UPPER_STRIP_NEW_SELECTOR_PASS
  QBITS_CERTIFIED = 0001
  Q_INTERVALS = full q-half cell listed above
  H4_CERTIFIED = [251892/40000000,251900/40000000]
  SELECTOR = s^5+7520s^4+10010s^3+10010s^2+7300s+9/100
  SPLIT_USED = none
  CERTIFICATE = exact rational Hurwitz tensor-Bernstein plus compactified direct-P5 frequency tensor-Bernstein subdivision
  ALPHA_INTERVAL = [4817457/102400000,12043643/256000000]
  VERTICES = k1,k2,k3,k4
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On the displayed closed qbit `0001` upper h4 strip, all four accepted
    vertices satisfy the fifth-order Hurwitz rows.
  - The new rational exact-order-five selector has positive direct-`P^5`
    compactified frequency numerator for every `t>=0` on all four accepted
    vertices throughout the same closed box.
  - The one-unit next strip `[251892/40000000,251893/40000000]` is certified
    because it is contained in the displayed certified strip.
- Remaining proof obligations:
  - This is local positive-selector evidence only.  It does not prove selected
    leaf membership, source-theorem bridges, transition-band assembly, other
    qbits, adjacent h4 strips, or any global theorem.
  - No infeasibility or no-common-`SPR` claim is made for the old selector or
    for h4 beyond `251900/40000000`.

## Recommendation
PASS_AUDIT for qbit `0001` on
`h4 in [251892/40000000,251900/40000000]` using the new rational selector
`s^5+7520s^4+10010s^3+10010s^2+7300s+9/100`.

NEEDS_MORE_EVIDENCE for any extension past `251900/40000000` or for merging
this local strip into a larger transition-band cover.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md
