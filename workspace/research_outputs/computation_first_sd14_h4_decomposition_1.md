# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_h4_low_split_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_sd14_cell_certificate_attempt_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_high_h4_corner_hurwitz_endpoint_audit_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_farkas_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_high_h4_corner_farkas_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. This packet is a
local h4-decomposition audit for the first SD14 child only.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first SD14 child from rank-386 shard 2, first new SD14 line.
- Computation artifacts: exact rational Bernstein/sign replay described below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`

## Finite Universe
- Parameters:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384],
  0 <= h4 <= H,  H=23/1000.
  ```
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in (4817457/102400000,12043643/256000000).
  ```
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Endpoint and accepted-vertex map:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Known h4 seed/lift ledger imported from prior packets:
  ```text
  fixed WSPR seed x=(125/34,229/51,67/76,5/12)
  fixed epsilon=1/100 lift certified on 0 <= h4 <= 1/200
  fixed WSPR seed certified on 0 <= h4 <= 11/2000
  fixed epsilon=1/100 lift fails at h4=11/2000
  fixed WSPR seed fails at h4=3/500
  endpoint h4=H is Hurwitz-empty by k2,Delta4<0
  ```

## Exhaustiveness
- Argument:
  - Low-slab Hurwitz persistence was checked for all four accepted vertices on
    the full closed box `0<=h4<=1/200`.
  - For each Hurwitz determinant, I substituted
    `alpha`, `q1`, `q2`, `q3`, `q5`, and `h4` into a unit cube and converted
    the resulting exact rational polynomial to the tensor Bernstein basis.
    Positive lower Bernstein coefficients certify positivity on the whole
    closed box. The alpha interval is an over-approximation, so the sign
    certificate applies to the actual algebraic alpha.
  - High-h4 Hurwitz emptiness was checked by the same exact Bernstein method
    for `Delta4(k2)` on slabs `sigma<=h4<=H`. A nonpositive upper Bernstein
    coefficient bound certifies `Delta4(k2)<=0` on the whole slab.
- Symmetry or quotient reductions:
  - None beyond the accepted four Kharitonov vertices.
- Missing cases:
  - The remaining interval `(1/200,279/40000)` is not closed by this packet.
  - The smaller-epsilon lift optimization for the WSPR-only slab was skipped
    under the narrowed task and remains next work.
  - No whole SD14, shard, atlas, global target proof, target obstruction, or
    branch exhaustion is claimed.

## Evidence

### Low Slab Hurwitz Persistence

On `0<=h4<=1/200`, all coefficient minima for the four accepted vertices are
positive. The worst coefficient lower bound is

```text
k1/k4 a5 >= 2945345695019/4194304000000 > 0.
```

The exact Bernstein determinant replay gives:

```text
vertex determinant  min Bernstein lower bound
k1     Delta1       15450740662743/4194304000000
k1     Delta2       14823852042086322168334341/439804651110400000000000
k1     Delta3       43217882656586478621418735525552081049/115292150460684697600000000000000000
k1     Delta4       345393964669216794404570112908131246060121080763/309485009821345068724781056000000000000000000

k2     Delta1       105965405491/16777216000
k2     Delta2       1113390677540383331981067/28147497671065600000000
k2     Delta3       3923177598771791926641128479189482101929/73786976294838206464000000000000000000
k2     Delta4       41317471299290731004605962711548549687664893810427/309485009821345068724781056000000000000000000000000

k3     Delta1       105965405491/16777216000
k3     Delta2       50574578371199361612683/703687441776640000000
k3     Delta3       464796568689333549408032030127650123/1180591620717411303424000000000000
k3     Delta4       103006045126612316589101452354381226136273936637810427/309485009821345068724781056000000000000000000000000

k4     Delta1       15450740662743/4194304000000
k4     Delta2       261386502806161535358719109/17592186044416000000000000
k4     Delta3       480748955239353424622675237437068511001/4611686018427387904000000000000000000
k4     Delta4       11411992597502029841435462042585245560174499853977163/19342813113834066795298816000000000000000000000000
```

The worst determinant row is `k2,Delta4`, still strictly positive. Therefore
Hurwitz persistence holds for all four accepted vertices on the whole slab
`0<=h4<=1/200`.

Combined with the imported fixed `epsilon=1/100` lift positivity on the same
slab, this supports the local positive SPR cell certificate:

```text
FIRST_SD14_CHILD_LOCAL_POSITIVE_SPR_SLAB = [0,1/200]
```

This remains subject to the fixed-numerator Kharitonov source bridge and final
assembly obligations before any global theorem use.

### High-h4 Hurwitz-empty Ladder

For `k2,Delta4` on the full q-box and `sigma<=h4<=H`, the requested rational
ladder gives the following exact maximum Bernstein bounds:

```text
sigma       max Bernstein upper bound                                      status
1/200       1136665084053728646758724213428421253518131/
            3094850098213450687247810560000000000000000                  FAIL
11/2000     845533500729824939110434426280585331331891/
            3094850098213450687247810560000000000000000                  FAIL
3/500       554340187155382204725165089458705279865651/
            3094850098213450687247810560000000000000000                  FAIL
7/1000     -28231630745120344256312233207187210906829/
            3094850098213450687247810560000000000000000                  PASS
1/100      -1777428610459564632888253393381923785944269/
            3094850098213450687247810560000000000000000                  PASS
23/2000    -2652860458699063638153447894068887818742989/
            3094850098213450687247810560000000000000000                  PASS
23/1000    -9382961973446391672876824418541473391586509/
            3094850098213450687247810560000000000000000                  PASS
```

A small refinement of the same ladder gives:

```text
sigma       max Bernstein upper bound                                      status
139/20000   180564904741198146554938029028321182679/
            618970019642690137449562112000000000000000                   FAIL
279/40000  -13664325947894002978347547093930247335117/
            3094850098213450687247810560000000000000000                  PASS
```

Thus this packet certifies the high slab

```text
FIRST_SD14_CHILD_HURWITZ_EMPTY_HIGH_SLAB = [279/40000,23/1000]
CERTIFICATE = k2,Delta4 <= 0 by exact Bernstein upper bound.
```

Because one accepted vertex fails the Hurwitz determinant checklist on this
slab, the local interval family is Hurwitz-empty there. This is only local
bookkeeping evidence, not target obstruction evidence.

### Coverage Ledger

```text
[0,1/200]
  status: certified local positive SPR slab
  evidence: imported fixed WSPR seed plus epsilon=1/100 lift positivity;
            new all-four-vertex Hurwitz persistence audit above
  caveat: subject to source-bridge/final assembly later

(1/200,11/2000]
  status: open
  evidence available: fixed WSPR seed positivity only
  next work: smaller-epsilon or exact allowable-epsilon lift, plus any needed
             Hurwitz persistence audit on the enlarged slab

(11/2000,3/500]
  status: open
  evidence available: epsilon=1/100 lift already fails at 11/2000;
                      fixed WSPR seed has not yet failed until 3/500
  next work: new lift/selector or decomposition

(3/500,279/40000)
  status: open
  evidence available: fixed WSPR seed fails at 3/500; high-Hurwitz empty
                      certificate does not start until 279/40000
  next work: new selector/decomposition or sharper Hurwitz-empty threshold

[279/40000,23/1000]
  status: certified local Hurwitz-empty slab
  evidence: k2,Delta4<=0 exact Bernstein upper bound
```

## Conclusion Mapping
- Computation result:
  ```text
  HURWITZ_PERSISTENCE_ON_LOW_POSITIVE_SLAB_0_TO_1_200 = PASS
  LOW_LOCAL_POSITIVE_SPR_SLAB = [0,1/200]
  REQUESTED_HIGH_LADDER_FIRST_PASS = 7/1000
  REFINED_HIGH_HURWITZ_EMPTY_THRESHOLD_CERTIFIED = 279/40000
  HIGH_HURWITZ_EMPTY_SLAB = [279/40000,23/1000]
  REMAINING_H4_INTERVAL = (1/200,279/40000)
  ```
- Mathematical claim supported:
  - The first SD14 child is locally covered on the low slab by positive SPR
    evidence and on the high slab by Hurwitz emptiness.
  - The middle h4 interval remains restartable and open.
- Remaining proof obligations:
  - Complete the skipped smaller-epsilon lift optimization or find a new
    selector/decomposition for `(1/200,279/40000)`.
  - Any use of the local positive slab in a proof still needs accepted
    source-bridge and final assembly verification.
  - No full SD14/shard/global theorem conclusion follows from this packet.

## Recommendation
NEEDS_MORE_EVIDENCE for the whole first SD14 child.

PASS_AUDIT for the two declared local subclaims only:

```text
FIRST_SD14_CHILD_LOCAL_POSITIVE_SPR_SLAB = [0,1/200]
FIRST_SD14_CHILD_HURWITZ_EMPTY_HIGH_SLAB = [279/40000,23/1000]
```

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md
