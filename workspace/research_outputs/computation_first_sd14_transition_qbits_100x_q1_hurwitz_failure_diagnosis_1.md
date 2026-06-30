# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_q1_ladder_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_ladder_enlarge_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. No helper script,
log, scratch file, or checkpoint was written. The exact replay used stdin-only
Python through `uv run python -B -` with `sympy 1.14.0` and exact rational
arithmetic. The only written path is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_q1_hurwitz_failure_diagnosis_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`,
  via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: local qbits `1000` and `1001` first q1-ladder
  `k2,Delta4` Hurwitz failure diagnosis.
- Computation artifacts: exact rational endpoint-polynomial sign checks and
  exact rational tensor-Bernstein upper-bound replays for `k2,Delta4`.
- Output file: this file.

## Finite Universe
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in [4817457/102400000,12043643/256000000].
  ```
- Refined root interval used for orientation and sign checks:
  ```text
  alpha in
  [1176136999032356863171/25000000000000000000000,
   47045479961294274526841/1000000000000000000000000],

  P(left)<0, P(right)>0.
  ```
  Decimal orientation:
  ```text
  0.047045479961294274526840000000
    < alpha <
  0.047045479961294274526841000000.
  ```
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted vertex and row:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),
  k2=(u1,l2,l3,u4,u5),

  Delta4 =
    a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
    - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
  ```
- Diagnosed first q1-ladder failures at
  `h4 in [247018/40000000,251044/40000000]`:
  ```text
  qbit 1000:
    r=4,
    q1 upper = 1356/262144,
    top q2=49/32768, q3=33/32768, q5=33/32768,
    h4 top = 251044/40000000.

  qbit 1001:
    r=2,
    q1 upper = 1354/262144,
    top q2=49/32768, q3=33/32768, q5=17/16384,
    h4 top = 251044/40000000.
  ```
- Boundary cases:
  - A top Bernstein index `(4,2,2,2,2,2)` for degree vector
    `(4,2,2,2,2,2)` equals the polynomial value at the all-upper endpoint of
    `(alpha,q1,q2,q3,q5,h4)` for the rational over-box.
  - A negative value at the all-upper rational-alpha endpoint is not by itself
    an accepted-domain witness, because the target uses the algebraic root
    `alpha`.
  - A nonpositive maximum Bernstein coefficient for `Delta4(k2)` on a closed
    rational box certifies `Delta4(k2)<=0` on that whole box and therefore
    certifies a local Hurwitz-empty subcell for the accepted `k2` vertex.

## Exhaustiveness
- Argument:
  - I substituted the accepted chart and `k2` into `Delta4`.
  - At each failing top endpoint, the resulting row is a quartic rational
    polynomial `g(alpha)`.
  - For both qbits, `g` is negative at both endpoints of the original rational
    alpha interval. In addition, the exact univariate Bernstein upper bound
    for `g'` on the same alpha interval is negative. Therefore `g` is strictly
    decreasing on the full recorded alpha interval, and `g(alpha)<0` at the
    actual algebraic root.
  - I replayed candidate q/h4 tails by exact rational tensor-Bernstein
    upper-bound certificates for `Delta4(k2)` in variable order
    `(alpha,q1,q2,q3,q5,h4)`, degree vector `(4,2,2,2,2,2)`.
  - The full high-q1 tails starting at the failing q1 endpoints are not
    certified empty by this single `k2,Delta4<=0` row: their maximum
    Bernstein coefficients are positive.
  - Smaller high-corner collars are certified empty by the same exact rational
    alpha-over-box replay. These are local pruning evidence only.
- Symmetry or quotient reductions:
  - None beyond the accepted Kharitonov vertex convention already recorded in
    the inputs.
- Missing cases:
  - The full high-q1 tails are not disposed of by this audit.
  - This audit does not test sharper positive-selector replays for the
    nonempty remainder of the failing rows.
  - This audit does not cover other qbits, other h4 ranges, selected-leaf
    assembly, transition-band assembly, source bridges, any global theorem, or
    any target counterexample.

## Evidence

### Endpoint Alpha Diagnosis

For qbit `1000`, `r=4`, top endpoint
`(q1,q2,q3,q5,h4)=(1356/262144,49/32768,33/32768,33/32768,251044/40000000)`,
the exact row polynomial `g_1000(alpha)=Delta4(k2)` has coefficients
high-to-low:

```text
-2284756918698006995/2305843009213693952
1050797136710690420734797/72057594037927936000000
-11827165777884982108098861659907/225179981368524800000000000000
-36354102939280317724101499575141/45035996273704960000000000000
1372325155945645669039243390617/36028797018963968000000000000
```

The exact endpoint checks on the original rational alpha interval are:

```text
g_1000(4817457/102400000)
= -200261234436572699622159519190761347708749503357027/
   158456325028528675187087900672000000000000000000000000
< 0,

g_1000(12043643/256000000)
= -313300871174952028981394239175191195231031482189163/
   247588007857076054979824844800000000000000000000000000
< 0.
```

The second value exactly matches the prior rational-over-box failing
Bernstein coefficient at index `(4,2,2,2,2,2)`.

The exact Bernstein upper bound for `g_1000'` on
`[4817457/102400000,12043643/256000000]` is attained at index `0` and equals

```text
-314153894207608431009823233436446660680207647443/
 386856262276681335905976320000000000000000000
< 0.
```

On the refined alpha interval, the decimal endpoint values are

```text
g_1000(left)  = -0.00126500005231537810875627077680,
g_1000(right) = -0.00126500005231537810956833956022.
```

Therefore the qbit `1000`, `r=4` first failure is actual algebraic-alpha
`k2,Delta4<0` evidence at the displayed endpoint. It is not only a
rational-alpha over-box artifact.

For qbit `1001`, `r=2`, top endpoint
`(q1,q2,q3,q5,h4)=(1354/262144,49/32768,33/32768,17/16384,251044/40000000)`,
the exact row polynomial `g_1001(alpha)=Delta4(k2)` has coefficients
high-to-low:

```text
-2284704644573521365/2305843009213693952
210157469550822463141327/14411518807585587200000
-473112469850734829341548372717/9007199254740992000000000000
-7270716103008656070089727142359/9007199254740992000000000000
1372344332099557366262642835807/36028797018963968000000000000
```

The exact endpoint checks on the original rational alpha interval are:

```text
g_1001(4817457/102400000)
= -1218272814777270945095801992095077949910224957837/
   6338253001141147007483516026880000000000000000000000
< 0,

g_1001(12043643/256000000)
= -1919258748660480628705855219503108256797063112453/
   9903520314283042199192993792000000000000000000000000
< 0.
```

The second value exactly matches the prior rational-over-box failing
Bernstein coefficient at index `(4,2,2,2,2,2)`.

The exact Bernstein upper bound for `g_1001'` on
`[4817457/102400000,12043643/256000000]` is attained at index `0` and equals

```text
-12565980455270125267898929109658320560034005533/
 15474250491067253436239052800000000000000000
< 0.
```

On the refined alpha interval, the decimal endpoint values are

```text
g_1001(left)  = -0.000193383525604673975347215648737,
g_1001(right) = -0.000193383525604673976159273102814.
```

Therefore the qbit `1001`, `r=2` first failure is actual algebraic-alpha
`k2,Delta4<0` evidence at the displayed endpoint. It is not only a
rational-alpha over-box artifact.

### Full-Tail Replay

Certificate type:

```text
certificate = exact rational tensor Bernstein upper-bound replay
row = k2,Delta4
box variable order = (alpha,q1,q2,q3,q5,h4)
degree vector = (4,2,2,2,2,2)
power-basis terms = 146
Bernstein coefficients = 1215
```

The full high-q1 tails starting at the failing endpoints do not certify
`Delta4(k2)<=0` on the full qbit-side q2/q3/q5 and h4 ranges:

| qbits | tested tail | max Bernstein index | exact max upper bound | status |
|---|---|---:|---:|---|
| `1000` | `q1 [1356/262144,85/16384]`, full q2/q3/q5, full h4 | `(0,0,0,0,0,0)` | `2159022001717112709380951278267771297663389404421/19342813113834066795298816000000000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |
| `1001` | `q1 [1354/262144,85/16384]`, full q2/q3/q5, full h4 | `(0,0,0,0,0,0)` | `5580100917752349351571380057606384135598621264539/49517601571415210995964968960000000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |

These positive upper bounds mean only that this `k2,Delta4<=0` certificate
does not prune the whole high-q1 tails. They are not positive-selector
evidence.

### Certified Local Empty Collars

The following closed high-corner collars are certified locally Hurwitz-empty by
`Delta4(k2)<=0` over the original rational alpha interval.

For qbit `1000`:

```text
EMPTY_CANDIDATE_1000_Q1_R4_TOP_COLLAR:
  alpha in [4817457/102400000,12043643/256000000],
  q1 in [1356/262144,85/16384],
  q2 in [6271/4194304,49/32768],
  q3 in [4223/4194304,33/32768],
  q5 in [4223/4194304,33/32768],
  h4 in [251043/40000000,251044/40000000].
```

The maximum Bernstein coefficient for `Delta4(k2)` on this closed box is
attained at index `(0,0,0,0,0,0)` and equals

```text
-174544712036348790059767097905636748555683916194662933661/
 332306998946228968225951765070086144000000000000000000000000
< 0.
```

For orientation, the minimum Bernstein coefficient is attained at
`(4,2,2,2,2,2)` and equals

```text
-789801998495768501763048048644517908257275321654653/
 61897001964269013744956211200000000000000000000000000
< 0.
```

A nearest wider q-collar tested in this replay,
`q2,q3,q5` width `1/2097152` with the same q1 and h4 ranges, has positive
maximum coefficient

```text
8665615764607358815769644152658034376951904801436939683/
41538374868278621028243970633760768000000000000000000000000
> 0.
```

For qbit `1001`:

```text
EMPTY_CANDIDATE_1001_Q1_R2_TOP_COLLAR:
  alpha in [4817457/102400000,12043643/256000000],
  q1 in [1354/262144,85/16384],
  q2 in [25087/16777216,49/32768],
  q3 in [16895/16777216,33/32768],
  q5 in [17407/16777216,17/16384],
  h4 in [251043/40000000,251044/40000000].
```

The maximum Bernstein coefficient for `Delta4(k2)` on this closed box is
attained at index `(0,0,0,0,0,0)` and equals

```text
-6870159135598475999538292892417312419993561624458398243/
 1701411834604692317316873037158841057280000000000000000000000
< 0.
```

For orientation, the minimum Bernstein coefficient is attained at
`(4,2,2,2,2,2)` and equals

```text
-539604780817506584862493840896601363203087524380589/
 30948500982134506872478105600000000000000000000000000
< 0.
```

A nearest wider q-collar tested in this replay,
`q2,q3,q5` width `1/8388608` with the same q1 and h4 ranges, has positive
maximum coefficient

```text
38159991628412527601269169748518820956372625635587746269/
212676479325586539664609129644855132160000000000000000000000
> 0.
```

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS =
    QBITS_100X_Q1_HURWITZ_FAILURES_ACTUAL_ALPHA_NEGATIVE_WITH_LOCAL_EMPTY_COLLARS

  QBIT_1000_FIRST_FAILURE =
    r=4, q1 upper 1356/262144, k2,Delta4,
    Bernstein index (4,2,2,2,2,2),
    ACTUAL_ALPHA_NEGATIVE = YES,
    RATIONAL_ALPHA_OVERBOX_ARTIFACT_ONLY = NO

  QBIT_1001_FIRST_FAILURE =
    r=2, q1 upper 1354/262144, k2,Delta4,
    Bernstein index (4,2,2,2,2,2),
    ACTUAL_ALPHA_NEGATIVE = YES,
    RATIONAL_ALPHA_OVERBOX_ARTIFACT_ONLY = NO

  FULL_HIGH_Q1_TAIL_EMPTY_BY_THIS_ROW = NO

  CERTIFIED_LOCAL_EMPTY_COLLARS =
    EMPTY_CANDIDATE_1000_Q1_R4_TOP_COLLAR,
    EMPTY_CANDIDATE_1001_Q1_R2_TOP_COLLAR

  TARGET_COUNTEREXAMPLE_CLAIM = 0
  GLOBAL_COVER_CLAIM = 0
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - At the displayed failing top endpoints, both qbits have actual
    algebraic-alpha `k2,Delta4<0`; the failures are not merely artifacts of
    using the rational alpha upper endpoint.
  - The two displayed high-corner collars are locally Hurwitz-empty because
    `Delta4(k2)<=0` on their closures.
- Remaining proof obligations:
  - The full high-q1 tails starting at the failing q1 endpoints remain open
    outside the displayed collars.
  - The positive Bernstein maxima for wider collars and full tails are
    inconclusive certificate failures, not positive-selector evidence.
  - Any use of the empty collars in a larger cover still needs deterministic
    overlap ownership, source bridges, selected-leaf bookkeeping, and final
    verification.
  - No target counterexample, obstruction, global theorem, or branch exhaustion
    is claimed here.

## Recommendation
PASS_AUDIT for the actual-alpha diagnosis of the two first
`k2,Delta4` q1-ladder failures and for the two displayed local
Hurwitz-empty collars.

NEEDS_MORE_EVIDENCE for the full high-q1 tails and for all remaining
transition-band coverage.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_q1_hurwitz_failure_diagnosis_1.md
