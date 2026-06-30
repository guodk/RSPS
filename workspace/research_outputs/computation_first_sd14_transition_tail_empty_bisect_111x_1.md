# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/prompts/orchestration.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qupper_hurwitz_subcell_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_midtail_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_late_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`.
- Claim file: first-SD14 transition-band local Hurwitz-empty tail continuation for qbits `1110` and `1111`.
- Computation artifacts: exact rational tensor Bernstein replays for `k2,Delta4`.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_111x_1.md`.

## Finite Universe
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in [4817457/102400000,12043643/256000000].
  ```
- Relevant h4 endpoints:
  ```text
  eta_4 = 66848746962807/10737418240000000
  eta_5 = 55037586898807/8589934592000000
  eta_8 = 37320846802807/5368709120000000
  ```
- Audited q boxes, with qbits ordered as `(q1,q2,q3,q5)`:

| qbits | q1 interval | q2 interval | q3 interval | q5 interval |
|---|---|---|---|---|
| `1110` | `[169/32768,85/16384]` | `[49/32768,25/16384]` | `[33/32768,17/16384]` | `[1/1024,33/32768]` |
| `1111` | `[169/32768,85/16384]` | `[49/32768,25/16384]` | `[33/32768,17/16384]` | `[33/32768,17/16384]` |

- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted vertex:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),
  k2=(u1,l2,l3,u4,u5).
  ```
- Hurwitz determinant row:
  ```text
  Delta4 =
    a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
    - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
  ```
- Boundary cases:
  - All displayed q/h4 boxes are closed rational boxes.
  - A nonpositive maximum Bernstein coefficient for `Delta4(k2)` certifies `Delta4(k2)<=0` on the whole closed box, so the box is locally Hurwitz-empty for this first-SD14 child.
  - A positive maximum Bernstein coefficient is only a failure or inconclusive row for this certificate format. It is not positive-selector evidence and not a target obstruction.

## Exhaustiveness
- Argument:
  - I replayed the same exact rational polynomial used in the joint-decomposition packet. After affine substitution in variables `(alpha,q1,q2,q3,q5,h4)`, `Delta4(k2)` has degree vector `(4,2,2,2,2,2)`, 146 power-basis terms, and 1215 tensor Bernstein coefficients.
  - The known passing tails `[eta_5,eta_8]` for `1110` and `1111` were replayed as anchors.
  - The coarse lower slice `[eta_4,eta_5]` was replayed and failed the current `k2,Delta4<=0` upper-bound certificate for both qbits classes.
  - For each qbits class, I bisected the possible lower h4 start inside `[eta_4,eta_5]` for 30 exact rational rounds and tested the whole merged tail `[sigma,eta_8]`, not merely the new adjacent slice.
  - The final passing and failing rows below were replayed directly on the displayed merged tail intervals.
- Symmetry or quotient reductions:
  - None beyond the accepted Kharitonov vertex convention and the q-half decomposition already recorded by Faraday.
- Missing cases:
  - This is only the requested tail bisection for qbits `1110` and `1111`.
  - The lower side of each final bisection bracket remains unresolved by this `k2,Delta4` certificate.
  - No positive-selector cell, target obstruction, global cover, other SD14 child, shard, source bridge, or final theorem is claimed.

## Evidence

### Certificate Type

```text
certificate = exact rational tensor Bernstein upper-bound certificate
row = k2,Delta4
box variable order = (alpha,q1,q2,q3,q5,h4)
degree vector = (4,2,2,2,2,2)
power-basis terms = 146
Bernstein coefficients = 1215
maximum Bernstein index in every displayed row = (0,0,0,0,0,0)
bisection depth = 30
final bracket width =
  7792946642807/46116860184273879040000000
```

### Anchor Replays

The existing passing tail `[eta_5,eta_8]` was reproduced exactly:

| qbits | h4 interval | max Bernstein upper bound for `Delta4(k2)` | status |
|---|---|---:|---|
| `1110` | `[55037586898807/8589934592000000,37320846802807/5368709120000000]` | `-8123092783233968921324813253372691894428115557264072001/830767497365572420564879412675215360000000000000000000000` | PASS |
| `1111` | `[55037586898807/8589934592000000,37320846802807/5368709120000000]` | `-12007338735308413202481417793028595516825741719880801601/830767497365572420564879412675215360000000000000000000000` | PASS |

The coarse lower slice `[eta_4,eta_5]` fails this upper-bound certificate:

| qbits | h4 slice | max Bernstein upper bound for `Delta4(k2)` | status |
|---|---|---:|---|
| `1110` | `[66848746962807/10737418240000000,55037586898807/8589934592000000]` | `31646581708074245028043706224723540598436038831784340799/1298074214633706907132624082305024000000000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |
| `1111` | `[66848746962807/10737418240000000,55037586898807/8589934592000000]` | `25577383581516341861457992264164749428827897364535700799/1298074214633706907132624082305024000000000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |

### Passing Merged Tail Intervals

Each row certifies `Delta4(k2)<=0` on the whole displayed merged tail
`[sigma_pass,eta_8]`. Earlier passing bisection midpoints are contained in the
listed final merged tails.

| qbits | certified h4 merged tail | max Bernstein upper bound for `Delta4(k2)` | status |
|---|---|---:|---|
| `1110` | `[293085571253053794321557/46116860184273879040000000,37320846802807/5368709120000000]` | `-669697671208783478589085271207901170389776001371397616489350684201/23945242826029513411849172299223580994042798784118784000000000000000000000000` | PASS |
| `1111` | `[72985053911527275800097/11529215046068469760000000,37320846802807/5368709120000000]` | `-47093011278347242648371406033598483600965561218446978614606901041/1496577676626844588240573268701473812127674924007424000000000000000000000000` | PASS |

Thus both qbits classes extend the certified Hurwitz-empty tail strictly below
`eta_5`.

### First Lower Bisection Failure/Inconclusive Rows

For each qbits class, the following row is the nearest lower tested start in
the final 30-step bisection bracket. The positive maximum means only that this
exact tensor-Bernstein `k2,Delta4<=0` certificate did not certify the larger
merged tail `[sigma_fail,eta_8]`.

| qbits | first lower tested h4 merged tail | max Bernstein upper bound for `Delta4(k2)` | status |
|---|---|---:|---|
| `1110` | `[234468456996208678143/36893488147419103232000,37320846802807/5368709120000000]` | `36820638141972454681133571253295443307043843389349558806780831/9578097130411805364739668919689432397617119513647513600000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |
| `1111` | `[291940215638316156557581/46116860184273879040000000,37320846802807/5368709120000000]` | `8251971400544777511408875099155370484140751668909284698338657511/23945242826029513411849172299223580994042798784118784000000000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |

## Conclusion Mapping
- Computation result:
  ```text
  STATUS = TAIL_111X_EMPTY_EXTENDED
  QBITS_EXTENDED = 1110,1111
  CERTIFICATE = k2,Delta4 <= 0 by exact rational tensor Bernstein upper bounds
  BISECTION_MODE = merged_tail_lower_endpoint_search
  BISECTION_DEPTH = 30
  LOCAL_ONLY = 1
  TARGET_OBSTRUCTION_CLAIM = 0
  GLOBAL_COVER_CLAIM = 0
  ```
- Mathematical claim supported:
  - The two displayed first-SD14 q-half boxes are locally Hurwitz-empty on their displayed merged h4 tails.
- Remaining proof obligations:
  - Resolve the lower bisection-bracket side for each qbits class by further subdivision, another empty-cell certificate, or a positive-selector route.
  - Do not use the inconclusive rows as positive evidence or as any global obstruction.
  - Any promotion into a larger decomposition still requires deterministic overlap ownership, source bridges, and final verification.

## Recommendation
PASS_AUDIT for the two displayed local Hurwitz-empty merged tail intervals.

NEEDS_MORE_EVIDENCE below the two recorded lower bisection failure rows and for
any use outside the displayed local q/h4 boxes.

COMPUTATION_AUDITOR_DONE
