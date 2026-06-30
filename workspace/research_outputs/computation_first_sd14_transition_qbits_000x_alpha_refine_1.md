# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_h4_width_bisect_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_positive_search_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No repository
scratch file was created.  The exact replay used in-memory Python
standard-library `Fraction` arithmetic via
`UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp uv run --no-project python -B -`.
The only repository file written by this audit is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_alpha_refine_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: local positive-selector cells for first-SD14 transition qbits `0000` and `0001` at centered h4 half-width `2862/40000000`.
- Computation artifacts: exact rational tensor-Bernstein Hurwitz and compactified direct-`P^5` frequency replays, plus an exact affine-in-alpha endpoint sign diagnosis.
- Output file: this file.

## Finite Universe
- Alpha polynomial:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975.
  ```
- Previous rational alpha over-box:
  ```text
  [4817457/102400000, 12043643/256000000].
  ```
- Refined isolating interval used here:
  ```text
  I_alpha_ref =
  [47045479961/1000000000000, 23522739981/500000000000]
  = [0.047045479961, 0.047045479962].
  ```
  Its upper endpoint is strictly below the previous displayed upper endpoint
  `12043643/256000000`.
- Root isolation sign checks:
  ```text
  P(47045479961/1000000000000)
  = -296173635166901580278853640932910166559
    /3906250000000000000000000000000000000000000000 < 0,

  P(23522739981/500000000000)
  = 44392493180629231857236534691705490321
    /244140625000000000000000000000000000000000000 > 0.
  ```
  Since `P'(x)=1024x^3+13824x^2+131392x+251440>0` for `x>=0`, this interval
  contains the unique positive root on the accepted branch.
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
  The coordinate `h4` is the direct centered rational subband variable.
- Accepted vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Qbit cells, qbit order `(q1,q2,q3,q5)`:

| qbits | q1 | q2 | q3 | q5 |
|---|---|---|---|---|
| `0000` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[1/1024,33/32768]` |
| `0001` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[33/32768,17/16384]` |

- Main refined replay h4 box:
  ```text
  centered half-width = 2862/40000000,
  h4 in [246169/40000000,251893/40000000].
  ```
- Boundary cases:
  - All boxes are closed rational boxes.
  - Frequency is compactified by `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0`, and `u=1` is the leading-coefficient boundary.
  - This audit keeps the exact rational tensor-Bernstein Hurwitz rows and compactified direct-`P^5` frequency rows.  It does not treat fixed-selector failure as a target counterexample.

## Exhaustiveness
- Argument:
  - For each qbits cell and each vertex, I substituted the accepted chart into
    the Hurwitz rows `a5, Delta1, Delta2, Delta3, Delta4`.
  - Each Hurwitz row was mapped affinely to the unit cube in variables
    `(alpha,q1,q2,q3,q5,h4)` and converted to exact tensor-Bernstein form.
  - For the fixed direct-`P^5` selector, I formed the accepted frequency numerator
    ```text
    F_a(t)
      = t^5
        + (7530 a1-a2-10000)t^4
        + (7293-10000a1+10000a2-7530a3+a4)t^3
        + ((9/100)a1-7293a2+10000a3-10000a4+7530a5)t^2
        + (-(9/100)a3+7293a4-10000a5)t
        + (9/100)a5.
    ```
  - I checked `hat F_a(u)=(1-u)^5 F_a(u/(1-u))` by exact tensor-Bernstein
    subdivision in variable order `(alpha,q1,q2,q3,q5,h4,v)`, where
    `u=r+(s-r)v` on each slab.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - This is not a full transition-band cover for qbits `0000` or `0001`.
  - No claim is made for qbits `1000`, `1001`, other SD14 children, other shards, the atlas, source bridges, final assembly, or a global theorem.

## Evidence

### Replay Validation

Before using the refined interval, I replayed the previous `2861/40000000`
certificate over the old alpha interval.  The exact worst Hurwitz and
compactified-frequency rows reproduced the rows in
`computation_first_sd14_transition_qbits_000x_h4_width_bisect_1.md`,
including the `0001` worst frequency row

```text
k2, slab [16097/32768,32195/65536], depth 16,
index (1,1,1,1,1,1,2),
lower = 91940012218113862186312454627519
        /316912650057057350374175801344000000000.
```

### Hurwitz Certificate At Refined Width 2862

Certificate type: exact rational tensor-Bernstein lower-bound certificate on
`(alpha,q1,q2,q3,q5,h4)` over `I_alpha_ref`.  The worst row is
`k2,Delta4` for both qbits cells.  The degree vector is
`(4,2,2,2,2,2)`, with 146 power terms and 1215 Bernstein coefficients.

| qbits | status | row | min index | exact lower bound |
|---|---|---|---|---|
| `0000` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `89836315746939220077379619989857130202314800139029206324450907/14411518807585587200000000000000000000000000000000000000000000000` |
| `0001` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `56137367649785182063092454620317798435741255721535284781482327/36028797018963968000000000000000000000000000000000000000000000000` |

Thus the refined `2862` blocker is not a Hurwitz determinant.

### Direct P5 Frequency Replay At Refined Width 2862

For `0000`, the refined-width frequency certificate passes:

| qbits | status | checks/slabs | worst vertex/slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---|---:|---|---:|---|---|
| `0000` | PASS | `44/24` | `k2`, `[503/1024,63/128]` | 10 | `(1,1,1,1,1,1,1)` | `1674193782879568693351989689743/1152921504606846976000000000000000` |

For `0001`, the refined-width frequency replay fails at the same structural
endpoint row:

| qbits | status | checks before stop | accepted slabs before stop | failed vertex/slab | depth | index `(alpha,q1,q2,q3,q5,h4,v)` | exact Bernstein value |
|---|---|---:|---:|---|---:|---|---|
| `0001` | FAIL | 51 | 22 | `k2`, `[16097/32768,128777/262144]` | 18 | `(1,1,1,1,1,1,5)` | `-609742776878414304921368956279440033963/1014120480182583521197362564300800000000000000` |

The index is the upper endpoint in every box coordinate and `v=1`, i.e. the
same q/h/frequency endpoint identified in the previous rational-over-box
audit, but now with the refined alpha upper endpoint.

### Exact-Alpha Diagnosis Of The Failed Row

At the endpoint

```text
q1 = 169/32768,
q2 = 49/32768,
q3 = 33/32768,
q5 = 17/16384,
h4 = 251893/40000000,
u  = 128777/262144,
vertex = k2,
```

the compactified fixed-selector value is affine in alpha:

```text
hat F(alpha) =
  798202064940830980327139164805035630701
  /50706024009129176059868128215040000000

  - alpha *
  678664216900497841920904929186262423
  /2028240960365167042394725128601600.
```

Its exact values at the refined isolating endpoints are both negative:

```text
hat F(47045479961/1000000000000)
= -1218806889539928112000817007629693805503
  /2028240960365167042394725128601600000000000000 < 0,

hat F(23522739981/500000000000)
= -609742776878414304921368956279440033963
  /1014120480182583521197362564300800000000000000 < 0.
```

Since `hat F(alpha)` is affine and the actual algebraic root lies in
`I_alpha_ref`, the fixed selector has an actual negative compactified
frequency value on the actual algebraic-alpha branch at this endpoint.  The
`2862/40000000` cutoff for the pair `0000/0001` is therefore not only an
artifact of the previous rational alpha upper endpoint.

This is not a target counterexample and not a no-common-`P^5` obstruction.  It
only says that the fixed selector

```text
s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
```

cannot certify the closed `0001` cell at centered h4 half-width
`2862/40000000`.

### Diagnostic Width Ladder

Because `0001` fails already at `2862`, the joint `0000/0001` width ladder was
not promoted beyond the previously certified `2861/40000000`.  As diagnostic
restart data, I also replayed the refined interval at `2863`, `2875`, and
`2900`.

For `0000`, the fixed selector still passed all tested widths; the worst row
remained `k2`, slab `[503/1024,63/128]`, depth 10, index
`(1,1,1,1,1,1,1)`:

| half-width | h4 interval | exact lower bound |
|---:|---|---|
| `2862` | `[246169/40000000,251893/40000000]` | `1674193782879568693351989689743/1152921504606846976000000000000000` |
| `2863` | `[246168/40000000,251894/40000000]` | `1671949539178012861339189689743/1152921504606846976000000000000000` |
| `2875` | `[246156/40000000,251906/40000000]` | `1645018614759342877185589689743/1152921504606846976000000000000000` |
| `2900` | `[246131/40000000,251931/40000000]` | `1588912522220447076865589689743/1152921504606846976000000000000000` |

For `0001`, each tested width had a negative compactified-frequency
Bernstein row for `k2` at depth 18:

| half-width | h4 interval | failed slab | index | exact Bernstein value |
|---:|---|---|---|---|
| `2862` | `[246169/40000000,251893/40000000]` | `[16097/32768,128777/262144]` | `(1,1,1,1,1,1,5)` | `-609742776878414304921368956279440033963/1014120480182583521197362564300800000000000000` |
| `2863` | `[246168/40000000,251894/40000000]` | `[128775/262144,16097/32768]` | `(1,1,1,1,1,1,5)` | `-6646417019930763743359767265904503/6189700196426901374495621120000000000000` |
| `2875` | `[246156/40000000,251906/40000000]` | `[64385/131072,128771/262144]` | `(1,1,1,1,1,1,5)` | `-70868433239706208522699140560092496337/40564819207303340847894502572032000000000000` |
| `2900` | `[246131/40000000,251931/40000000]` | `[128765/262144,64383/131072]` | `(1,1,1,1,1,1,5)` | `-13846725025441942714972046944275755433/6338253001141147007483516026880000000000000` |

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_000X_ALPHA_REFINED_2862_FIXED_SELECTOR_ACTUAL_NEGATIVE
  ALPHA_REFINED = [47045479961/1000000000000,23522739981/500000000000]
  QBITS_REPLAYED = 0000,0001
  H4_REPLAYED = [246169/40000000,251893/40000000]
  HALF_WIDTH_REPLAYED = 2862/40000000
  HURWITZ_STATUS_2862 = PASS for 0000 and 0001
  FREQUENCY_STATUS_2862_0000 = PASS
  FREQUENCY_STATUS_2862_0001 = FAIL_FIXED_SELECTOR_ACTUAL_NEGATIVE
  JOINT_BEST_CERTIFIED_HALF_WIDTH = 2861/40000000, inherited from the prior old-alpha-overbox certificate
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  CERTIFICATE = exact rational Hurwitz tensor-Bernstein plus compactified direct-P5 frequency tensor-Bernstein subdivision
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - Over the refined alpha interval, qbits `0000` and `0001` both pass the
    Hurwitz gate at centered h4 half-width `2862/40000000`.
  - Qbits `0000` also passes the fixed-selector direct-`P^5` gate at that
    width.
  - Qbits `0001` fails the fixed-selector direct-`P^5` gate at that width by an
    actual negative compactified-frequency value on the algebraic-alpha branch.
- Remaining proof obligations:
  - Do not promote centered half-width `2862/40000000` for the joint
    `0000/0001` fixed-selector cell.
  - To extend beyond the previous joint pass at `2861/40000000`, use a smaller
    split, a different exact `P^5` selector, or a separate algebraic-alpha
    route.  Exact-alpha reduction of this same fixed selector cannot turn the
    displayed endpoint row positive.
  - Any promotion into a selected leaf, transition-band cover, shard, atlas
    region, or final theorem still requires the corresponding source,
    interval-family, selected-leaf, and final verification bridges.

## Recommendation
ROUTE_REPAIR_NEEDED for the attempted joint `0000/0001` h4-width extension
using the fixed selector.  The refined-alpha diagnostic itself is complete:
the blocker at `2862/40000000` is an actual fixed-selector negative value, not
only a rational alpha over-box artifact.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_alpha_refine_1.md
