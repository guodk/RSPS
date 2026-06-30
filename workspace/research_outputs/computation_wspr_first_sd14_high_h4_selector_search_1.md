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

No file under `/home/gdk/guodk/RSPR/workspace` was edited. This packet is
point-level only. It does not attempt or claim a high-`h4` sub-box, the whole
first SD14 child, any shard, any alpha-exterior chart, or the target theorem.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan.
- Claim file: exact high-`h4` negative-witness corner from `computation_wspr_sd14_cell_certificate_attempt_1.md`.
- Computation artifacts: sampled compactified WSPR LP search and rationalization diagnostics below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_high_h4_selector_search_1.md`

## Finite Universe
- Scope: one exact endpoint instance, the high-`h4` negative-witness corner of
  the first SD14 child.
- Alpha:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0,
  alpha in (4817457/102400000,12043643/256000000).
  ```
- Corner:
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
- Endpoint and vertex convention:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- WSPR oracle for a monic quartic seed
  `c_x(s)=s^4+x1 s^3+x2 s^2+x3 s+x4`:
  ```text
  W_a(x,t)
    = (a1-x1) t^4
      + (x3-a1 x2+a2 x1-a3) t^3
      + (a1 x4-a2 x3+a3 x2-a4 x1+a5) t^2
      + (-a3 x4+a4 x3-a5 x2) t
      + a5 x4.
  ```

## Exhaustiveness
- Argument:
  - The finite universe is exactly one endpoint instance and the four accepted
    Kharitonov vertices at that endpoint.
  - The search used the compactification
    `u=t/(1+t)` and `hat W_i(u)=(1-u)^4 W_i(u/(1-u))`.
  - For fixed rational `u`, each inequality `hat W_i(u)>0` is affine in
    `x=(x1,x2,x3,x4)`. The numerical search solved sampled LPs maximizing a
    common sampled lower bound `eta`.
- Symmetry or quotient reductions:
  - Only the accepted quotient `t=omega^2>=0` is used.
- Missing cases:
  - No exact common WSPR seed was found.
  - No exact Farkas/CAD/Positivstellensatz emptiness certificate was produced.
  - Therefore this packet does not prove that the four common WSPR regions are
    empty at the endpoint.
  - No high-`h4` sub-box or cell certificate is claimed.

## Evidence

### Exact Old-Seed Failure Replayed From The Prior Packet

The old point-pilot seed was

```text
x=(125/34,229/51,67/76,5/12).
```

At the same exact corner, vertex `k2`, and `t=1`,

```text
W_2(1)=(-98213/8192) alpha + 2732541037/5292032000.
```

The accepted isolating interval gives

```text
W_2(1) <= -12917119007743/270952038400000 < 0.
```

Thus the old seed is exactly refuted at this endpoint.

### Sampled Monic-Quartic Search

I searched for a replacement monic quartic seed by solving sampled LPs:

```text
maximize eta
subject to hat W_i(m/N) >= eta,
           i=1,2,3,4 and m=0,...,N.
```

The alpha branch was corrected to the positive isolating interval above. The
search was run with positive boxes and with a widened box

```text
x1 in [-1000,3.7], x2 in [-1000,1000],
x3 in [-1000,1000], x4 in [1e-8,1000].
```

The widened run returned the same optimizer as the narrower run for `N=800`,
so the reported candidate was not sitting on the artificial wide bounds. The
best sampled lower bounds remained negative:

```text
N=100:
  x ~= (1.18364344, 1.31401927, 0.88660377, 0.00000001),
  eta ~= -1.833716889e-4.

N=200:
  x ~= (1.02162925, 1.47620236, 0.72759989, 0.19242873),
  eta ~= -2.551069607e-4.

N=400:
  x ~= (0.93882522, 1.55150309, 0.64388462, 0.27484090),
  eta ~= -2.845890834e-4.

N=800:
  x ~= (0.92423130, 1.56411328, 0.63298370, 0.28442480),
  eta ~= -2.897304095e-4.

N=1600:
  x ~= (0.92008346, 1.56772733, 0.62744531, 0.28927171),
  eta ~= -2.918876679e-4.
```

Dense diagnostic resampling of the `N=1600` optimizer still found negative
compactified values, with the first observed minima near

```text
k2, u ~= 0.4916,  hat W_2(u) ~= -2.9246e-4,
k3, u ~= 0.3000,  hat W_3(u) ~= -2.9189e-4,
k4, u ~= 0.6594,  hat W_4(u) ~= -2.9189e-4.
```

This is search evidence only. It is not an exact finite-frequency
infeasibility certificate because no exact nonnegative Farkas combination was
completed.

### Rationalization Attempts

The best sampled candidates were rationalized with bounded denominators and
then resampled. No rationalized candidate passed even the diagnostic sampled
positivity test. For the `N=1600` optimizer, representative rationalizations
included:

```text
max denominator 20:
  x=(12/13,11/7,5/8,2/7),
  sampled minimum ~= -2.9880e-4.

max denominator 1000:
  x=(875/951,1331/849,32/51,151/522),
  sampled minimum ~= -2.9308e-4.

max denominator 5000:
  x=(1324/1439,3449/2200,2181/3476,1394/4819),
  sampled minimum ~= -2.9247e-4.
```

Since no candidate survived the diagnostic sampled test, no exact Sturm or
Bernstein half-line positivity replay was available to record.

## Conclusion Mapping
- Computation result:
  ```text
  HIGH_H4_CORNER_REPLACEMENT_COMMON_WSPR_SEED_FOUND = NO
  FAILURE_CLASSIFICATION = SEARCH_OR_ANSATZ_FAILURE
  EXACT_EMPTY_COMMON_WSPR_CERTIFICATE = NOT_SUPPLIED
  SUBBOX_EXTENSION_ATTEMPTED = 0
  ```
- Mathematical claim supported:
  - The old fixed seed is exactly refuted at the high-`h4` corner.
  - The sampled monic-quartic search did not find a replacement seed at the
    exact endpoint.
- Remaining proof obligations:
  - Either find a different point seed by a stronger method, or produce an
    exact finite-frequency/Farkas, CAD, or other semialgebraic certificate if
    claiming endpoint empty-common-WSPR.
  - This packet gives no evidence for no-common-`P^5` and no obstruction to
    the original target.

## Recommendation
NEEDS_MORE_EVIDENCE.

For the next point-level attempt, do not route this as empty-WSPR unless an
exact emptiness certificate is supplied. A focused next computation would be
an exact finite-frequency Farkas search around the active sampled frequencies
listed above, or a different seed ansatz not constrained by the sampled LP
normalization.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_high_h4_selector_search_1.md
