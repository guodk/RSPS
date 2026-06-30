# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_h4_low_split_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

## Finite Universe
- First SD14 child q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Tested closed slabs:
  ```text
  0 <= h4 <= rho,
  rho in {23/4000,29/5000,117/20000,59/10000,3/500}.
  ```
- Alpha interval:
  ```text
  alpha in (4817457/102400000,12043643/256000000).
  ```
- Fixed WSPR seed:
  ```text
  x=(125/34,229/51,67/76,5/12).
  ```
- Lift formula:
  ```text
  b_epsilon(s)=epsilon*s^5+c_x(s),
  F_i(t)=W_i(t)+epsilon*t^3*(t^2-a2_i*t+a4_i).
  ```

## Exhaustiveness
- WSPR replay: for each accepted Kharitonov vertex, compactified
  `hat W_i(u)=(1-u)^4 W_i(u/(1-u))`, split `u in [0,1]` into 64 rational
  intervals, and checked all degree-4 Bernstein coefficients at all 32
  parameter corners.
- Lift replay: same method for
  `hat F_i(u)=(1-u)^5 F_i(u/(1-u))`, degree 5, 64 rational intervals, and all
  32 parameter corners.
- For fixed `alpha`, each checked Bernstein row is affine in
  `(q1,q2,q3,q5,h4)`, so corner checking is exhaustive for these interval
  lower bounds. Each corner row has form `A+B alpha`; lower bounds use
  `alpha_lo` if `B>=0` and `alpha_hi` if `B<0`.
- Missing cases: no rho other than the five listed above is claimed in this
  narrowed packet. No whole-SD14, shard, or global claim is made.

## Evidence

### Fixed Seed WSPR

All five requested rho values fail. The worst lower-bound row is always

```text
vertex = k2
u-subinterval = [31/64,1/2]
Bernstein index = 2
parameter corner = (q1_hi,q2_hi,q3_hi,q5_hi,h4_hi)
```

| rho | exact worst lower bound | status |
|---|---:|---|
| `23/4000` | `-1925657840696143/88785563942912000000` | FAIL |
| `29/5000` | `-8079415311938029/266356691828736000000` | FAIL |
| `117/20000` | `-10381857101787629/266356691828736000000` | FAIL |
| `59/10000` | `-248711742973279/5222680231936000000` | FAIL |
| `3/500` | `-17289182471336429/266356691828736000000` | FAIL |

This is not merely a weak Bernstein lower bound: at the same all-upper
parameter corner, vertex `k2`, and rational frequency

```text
u=63/128,  t=u/(1-u)=63/65,
```

the compactified WSPR value has the following exact upper bounds, all strictly
negative:

| rho | exact witness upper bound |
|---|---:|
| `23/4000` | `-6875213104917385571/872797607784402124800000` |
| `29/5000` | `-14418241360210825571/872797607784402124800000` |
| `117/20000` | `-21961269615504265571/872797607784402124800000` |
| `59/10000` | `-29504297870797705571/872797607784402124800000` |
| `3/500` | `-44590354381384585571/872797607784402124800000` |

### Small-Epsilon Lift

For `epsilon in {1/1000,1/10000,1/100000}`, all requested rho values also fail.
The worst lower-bound row is always

```text
vertex = k2
u-subinterval = [31/64,1/2]
Bernstein index = 3
parameter corner = (q1_hi,q2_hi,q3_hi,q5_hi,h4_hi)
```

| rho | epsilon | exact worst lower bound | status |
|---|---:|---:|---|
| `23/4000` | `1/1000` | `-2321724561271942921/221963909857280000000000` | FAIL |
| `23/4000` | `1/10000` | `-20147789397267814921/2219639098572800000000000` | FAIL |
| `23/4000` | `1/100000` | `-198408437757226534921/22196390985728000000000000` | FAIL |
| `29/5000` | `1/1000` | `-3294866629831814921/221963909857280000000000` | FAIL |
| `29/5000` | `1/10000` | `-29882291823613286921/2219639098572800000000000` | FAIL |
| `29/5000` | `1/100000` | `-295756543761428006921/22196390985728000000000000` | FAIL |
| `117/20000` | `1/1000` | `-4268008698391686921/221963909857280000000000` | FAIL |
| `117/20000` | `1/10000` | `-39616794249958758921/2219639098572800000000000` | FAIL |
| `117/20000` | `1/100000` | `-393104649765629478921/22196390985728000000000000` | FAIL |
| `59/10000` | `1/1000` | `-5241150766951558921/221963909857280000000000` | FAIL |
| `59/10000` | `1/10000` | `-49351296676304230921/2219639098572800000000000` | FAIL |
| `59/10000` | `1/100000` | `-490452755769830950921/22196390985728000000000000` | FAIL |
| `3/500` | `1/1000` | `-7187434904071302921/221963909857280000000000` | FAIL |
| `3/500` | `1/10000` | `-68820301528995174921/2219639098572800000000000` | FAIL |
| `3/500` | `1/100000` | `-685148967778233894921/22196390985728000000000000` | FAIL |

## Conclusion Mapping
- Computation result:
  ```text
  REQUESTED_RHO_WSPR_PASS_VALUES_ABOVE_11_2000 = NONE
  REQUESTED_RHO_SMALL_EPSILON_LIFT_PASS_VALUES = NONE
  UPDATED_REMAINING_H4_INTERVAL_FROM_REQUESTED_LADDER = (11/2000,139031/20000000)
  ```
- The fixed WSPR seed does not extend to any of the five requested rho values.
- Since no requested rho above `11/2000` is WSPR-positive, the small-epsilon
  lift gives no improved positive slab on this narrowed ladder.
- No whole-SD14, shard, atlas, obstruction, or global theorem claim is made.

## Recommendation
NEEDS_MORE_EVIDENCE for the remaining transition band. The next owner should
use a different selector, a finer h4 decomposition, or a non-fixed-seed route;
the fixed seed and tested small-epsilon lifts do not certify any of the five
requested rho values.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_fixed_seed_transition_refine_1.md
