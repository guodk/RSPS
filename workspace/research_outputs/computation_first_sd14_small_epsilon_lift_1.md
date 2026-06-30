# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_h4_low_split_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first SD14 child, small-epsilon lift over the WSPR-positive low-middle slab.
- Computation artifacts: exact rational compactified Bernstein/interval replay below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md`

## Finite Universe
- First SD14 child q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Closed h4 slab tested:
  ```text
  0 <= h4 <= 11/2000.
  ```
- Alpha interval:
  ```text
  alpha in (4817457/102400000,12043643/256000000).
  ```
- Fixed WSPR seed:
  ```text
  x=(125/34,229/51,67/76,5/12).
  ```
- Lift formula tested:
  ```text
  b_epsilon(s)=epsilon*s^5+c_x(s),
  F_i(t)=W_i(t)+epsilon*t^3*(t^2-a2_i*t+a4_i).
  ```

## Exhaustiveness
- For each accepted Kharitonov vertex `k1,...,k4`, I compactified
  `F_i` as
  ```text
  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
  ```
- The compactified interval `0<=u<=1` was split into 64 rational intervals
  `[m/64,(m+1)/64]`. On each interval, the degree-5 Bernstein coefficients
  were computed exactly.
- For fixed `alpha`, each Bernstein coefficient is affine in
  `(q1,q2,q3,q5,h4)`, so all 32 parameter corners were checked. Each corner
  value is `A+B alpha`; it was lower-bounded by `A+B*alpha_lo` if `B>=0` and
  by `A+B*alpha_hi` if `B<0`.
- The table minimum is over all four vertices, all 64 compactified
  subintervals, all six Bernstein coefficients, and all 32 parameter corners.
- Missing cases:
  - This narrowed packet does not optimize the allowable epsilon.
  - This narrowed packet does not newly replay Hurwitz persistence beyond the
    prior local packets and the supplied WSPR-certified scope.
  - No whole SD14, shard, atlas, or target theorem conclusion is claimed.

## Evidence

### Epsilon Ladder On `0<=h4<=11/2000`

```text
epsilon     min exact Bernstein/interval lower bound                         status
1/1000      2543985781527417079/221963909857280000000000                    PASS
1/10000     28524722734459545079/2219639098572800000000000                  PASS
1/100000    1/100000                                                         PASS
```

Thus all requested ladder values pass on the closed slab
`0<=h4<=11/2000`. The selected best passing ladder value is the largest tested
one:

```text
epsilon_selected = 1/1000.
```

For `epsilon=1/1000`, the global worst row is:

```text
vertex = k2
u-subinterval = [31/64,32/64]
Bernstein index = 3
parameter corner bits = (q1_hi,q2_hi,q3_hi,q5_hi,h4_hi)
row expression =
  2312856940004227/130056978432000000
  - (51716278762939/136902082560000) alpha
lower bound =
  2543985781527417079/221963909857280000000000
  > 0.
```

Per-vertex minima for `epsilon=1/1000`:

```text
k1  22083634213381771/22817013760000000000
k2  2543985781527417079/221963909857280000000000
k3  3305204942710992906623/5742089524897382400000000
k4  1431675312118348319523891/1818328349550837760000000000
```

## Conclusion Mapping
- Computation result:
  ```text
  FIRST_SD14_SMALL_EPSILON_LIFT_TESTED_SLAB = [0,11/2000]
  EPSILON_1_1000_LIFT = PASS
  EPSILON_1_10000_LIFT = PASS
  EPSILON_1_100000_LIFT = PASS
  SELECTED_BEST_TESTED_EPSILON = 1/1000
  ```
- Coverage update for the first SD14 child:
  ```text
  [0,11/2000]
    status: fixed WSPR seed plus small-epsilon lift certified by this packet,
            subject to the already required Hurwitz/source-bridge use.

  (11/2000,279/40000)
    status: open from the current local decomposition ledger.

  [279/40000,23/1000]
    status: locally Hurwitz-empty by the prior packet
            computation_first_sd14_h4_decomposition_1.md.
  ```
- Remaining proof obligations:
  - If a later proof needs a standalone Hurwitz persistence ledger for the
    enlarged positive slab, replay it separately; this narrowed artifact only
    supplies the requested epsilon ladder.
  - Do not claim the whole first SD14 child, shard, atlas, or target theorem
    from this packet alone.

## Recommendation
PASS_AUDIT for the requested epsilon-ladder lift check on the closed slab
`0<=h4<=11/2000`, with selected tested epsilon `1/1000`.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md
