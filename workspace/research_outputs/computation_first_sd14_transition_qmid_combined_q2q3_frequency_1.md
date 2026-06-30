# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_q2q3_boundary_bisect_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_bwider_direct_p5_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_enlarge_direct_p5_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. The exact replay
used stdin-only Python standard-library `Fraction` arithmetic via
`uv run python -B -`. No helper script, checkpoint, or scratch artifact was
created. The only written path is this assigned output file:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_frequency_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: combined q2/q3 direct-`P^5` frequency gate at the best prior combined Hurwitz-pass width.
- Computation artifacts: exact rational tensor-Bernstein Hurwitz replay and compactified direct-`P^5` frequency replay below.
- Output file: this file.

## Finite Universe
- Alpha interval:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- Center point:
  ```text
  q1=169/32768, q2=49/32768, q3=33/32768, q5=33/32768,
  h4=249031/40000000.
  ```
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Tested closed combined q2/q3 box at half-width `(11/2)/1048576`:
  ```text
  B_q2q3_width_11_2:
  alpha in [4817457/102400000, 12043643/256000000],
  q1 in [1351/262144, 1353/262144],
  q2 in [3125/2097152, 3147/2097152],
  q3 in [2101/2097152, 2123/2097152],
  q5 in [263/262144, 265/262144],
  h4 in [249021/40000000, 249041/40000000].
  ```
- The intervals for q2 and q3 are exactly
  ```text
  [49/32768 - (11/2)/1048576, 49/32768 + (11/2)/1048576],
  [33/32768 - (11/2)/1048576, 33/32768 + (11/2)/1048576].
  ```
- Accepted height chart:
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
- Boundary cases:
  - The tested parameter box is closed and rational.
  - The compactified frequency variable is `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0`, and `u=1` is the leading-coefficient boundary.
  - A strictly positive tensor-Bernstein lower bound certifies positivity on the corresponding closed box or slab. A negative Bernstein coefficient is only a certificate failure/inconclusive row unless converted into an actual point with nonpositive value.

## Exhaustiveness
- Argument:
  - I replayed every accepted vertex and every fifth-order Hurwitz row `a5`, `Delta1`, `Delta2`, `Delta3`, and `Delta4` on `B_q2q3_width_11_2`.
  - For each Hurwitz row, I substituted the accepted chart, normalized variables as `(alpha,q1,q2,q3,q5,h4)` on `[0,1]^6`, and converted the exact rational power polynomial to tensor Bernstein form.
  - Since all twenty Hurwitz lower bounds are strictly positive, the prior combined Hurwitz pass at `(11/2)/1048576` is independently replayed here.
  - For direct-`P^5` frequency, I formed the accepted compactified numerator
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u))
    ```
    and used exact dyadic subdivision in `u`, with parameter variable order `(alpha,q1,q2,q3,q5,h4,v)`.
  - The frequency replay stopped at the first max-depth nonpositive Bernstein coefficient, so it does not certify the combined q2/q3 width `(11/2)/1048576`.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - `k3` and `k4` compactified frequency rows were not needed after the first `k2` certificate failure/inconclusive row.
  - No combined direct-`P^5` frequency pass is promoted by this packet.
  - This packet does not certify a selected leaf, full SD14 child, transition-band cover, atlas region, or global theorem.

## Evidence

### Hurwitz Determinant Certificate

For `a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`, the checked rows are

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
         - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

Certificate type: exact rational tensor-Bernstein lower-bound certificate on
variable order `(alpha,q1,q2,q3,q5,h4)`.

| vertex | row | degree vector | power terms | Bernstein coeffs | min index | exact lower bound |
|---|---:|---:|---:|---:|---:|---|
| k1 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `47126790814803/67108864000000` |
| k1 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `247218486298387/67108864000000` |
| k1 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,0,1,0,0)` | `1214446482485056296283276657707/36028797018963968000000000000` |
| k1 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,0,0,1,0)` | `36264443166371736764075446255664894290547440143/96714065569170333976494080000000000000000000` |
| k1 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(0,2,0,0,0,2)` | `23172417647476203995129526014039093958440004144719374809825449/20769187434139310514121985316880384000000000000000000000000` |
| k2 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `34836230856617/26843545600000` |
| k2 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `169547303063401/26843545600000` |
| k2 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,1,0,0,0)` | `45606919245045087162546817143/1152921504606846976000000000` |
| k2 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,2,0,1)` | `5139123442774105260442566180934369040568283377/96714065569170333976494080000000000000000000` |
| k2 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `27789158764229529187135104084425000740029862578216941231/32451855365842672678315602057625600000000000000000000000000` |
| k3 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `34836230856617/26843545600000` |
| k3 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `169547303063401/26843545600000` |
| k3 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,0,0,0,0)` | `414322047828104944436521321939/5764607523034234880000000000` |
| k3 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(0,0,0,2,0,0)` | `12192847960969874191678204249925130452692002329/30948500982134506872478105600000000000000000` |
| k3 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `10793200172072145075759456767230282000708485668247504936941231/32451855365842672678315602057625600000000000000000000000000` |
| k4 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `47126790814803/67108864000000` |
| k4 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `247218486298387/67108864000000` |
| k4 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,1,1,0,0)` | `107075570756015809615665285359/7205759403792793600000000000` |
| k4 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,0,1,1)` | `10081777790843704196788137630246572694155843727/96714065569170333976494080000000000000000000` |
| k4 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,0,0,0)` | `19153192874323434106050163161616402061770402479646893946255041/32451855365842672678315602057625600000000000000000000000000` |

All twenty Hurwitz lower bounds are strictly positive. The smallest Hurwitz
lower bound is

```text
k2, Delta4 at index (4,2,2,2,2,2):
27789158764229529187135104084425000740029862578216941231/
32451855365842672678315602057625600000000000000000000000000
> 0.
```

This matches the exact previous combined `(11/2)/1048576` Hurwitz row recorded
in `computation_first_sd14_transition_qmid_q2q3_boundary_bisect_1.md`.

### Direct P5 Frequency Replay

For a vertex `a=(a1,...,a5)`, the fixed-selector numerator is

```text
F_a(t)
  = t^5
    + (7530 a1-a2-10000)t^4
    + (7293-10000a1+10000a2-7530a3+a4)t^3
    + ((9/100)a1-7293a2+10000a3-10000a4+7530a5)t^2
    + (-(9/100)a3+7293a4-10000a5)t
    + (9/100)a5.
```

Certificate attempt type: exact rational compactified tensor-Bernstein
subdivision on `hat F_a(u)=(1-u)^5 F_a(u/(1-u))`, variable order
`(alpha,q1,q2,q3,q5,h4,v)`, per-slab degree vector `(1,1,1,1,1,1,5)`, and
384 Bernstein coefficients per slab.

Replay status:

```text
FREQUENCY_STATUS = FAIL_OR_INCONCLUSIVE_CERTIFICATE
```

The first failing/inconclusive compactified frequency row is

```text
vertex = k2
slab = [515017/1048576, 257509/524288]
depth = 20
index = (1,1,1,1,1,1,5)
exact lower =
-7870269888225729371888820602159608834213/
2126764793255865396646091296448551321600000000
```

Details of the stopping row:

```text
power terms = 66
Bernstein coefficients = 384
accepted positive k2 slabs before stop = 22
k1 endpoint/slab [0,1] passed at depth 0 with lower
424141117333227/6710886400000000.
```

This is a negative Bernstein coefficient in the exact subdivision certificate.
It is not an exhibited parameter/frequency counterexample and does not prove
that `F_k2(t)<=0` anywhere on the closed box.

Consistency check against the prior certified `B_wide_h` frequency replay:
using the same exact code path on the previous width `4/1048576`, the known
worst row was reproduced exactly:

```text
k2, slab [503/1024,63/128], depth 10,
index (1,1,1,1,1,1,1),
lower =
928034546787550274483592661/
944473296573929042739200000000
> 0.
```

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = COMBINED_Q2Q3_FREQUENCY_FAIL_OR_INCONCLUSIVE
  TESTED_COMBINED_Q2Q3_WIDTH = (11/2)/1048576
  HURWITZ_STATUS_AT_TESTED_WIDTH = PASS
  FREQUENCY_STATUS_AT_TESTED_WIDTH = FAIL_OR_INCONCLUSIVE_CERTIFICATE
  FIRST_FREQUENCY_ROW = k2, slab [515017/1048576,257509/524288], depth 20
  FIRST_FREQUENCY_INDEX = (1,1,1,1,1,1,5)
  PROMOTED_COMBINED_Q2Q3_WIDTH = NONE
  BEST_IMPORTED_FULL_COMBINED_PASS = 4/1048576
  NEXT_FULL_PASS_BRACKET = [4/1048576 pass, (11/2)/1048576 fail_or_inconclusive]
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On `B_q2q3_width_11_2`, all accepted Kharitonov vertices pass the fifth-order Hurwitz rows.
  - The compactified direct-`P^5` frequency certificate did not pass at the same width.
  - The prior `B_wide_h` combined q2/q3 width `4/1048576` remains the imported best full Hurwitz-plus-frequency pass for this selector.
- Remaining proof obligations:
  - To promote a combined q2/q3 positive-selector box beyond `4/1048576`, replay smaller frequency splits between `4/1048576` and `(11/2)/1048576`, or use a repaired selector/certificate route.
  - The conditional split test before `6/1048576` was not triggered because `(11/2)/1048576` did not pass the compactified frequency gate.
  - This packet is local computation evidence only. It does not claim a global theorem, proof, obstruction, or actual counterexample.

## Recommendation
NEEDS_MORE_EVIDENCE for any combined q2/q3 direct-`P^5` frequency enlargement
past the previously certified `B_wide_h` width `4/1048576`.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_frequency_1.md
