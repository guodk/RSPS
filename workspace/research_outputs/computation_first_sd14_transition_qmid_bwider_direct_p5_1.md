# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_enlarge_direct_p5_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_all_hurwitz_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_direct_p5_frequency_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No log, helper
script, checkpoint, temp file, or scratch artifact was created.  The exact
replay used a stdin-only Python standard-library `Fraction` script with
`python3 -B -`.  The only written path is this assigned output file:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_bwider_direct_p5_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: second enlargement attempt for the certified center positive direct-`P^5` box `B_wide_h` in the first-SD14 transition band.
- Computation artifacts: exact rational tensor-Bernstein replays for the declared wider and partial boxes.
- Output file: this file.

## Finite Universe
- Alpha interval:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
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
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Previously certified box `B_wide_h`:
  ```text
  q1 in [1351/262144,1353/262144],
  q2 in [391/262144,393/262144],
  q3 in [263/262144,265/262144],
  q5 in [263/262144,265/262144],
  h4 in [249021/40000000,249041/40000000].
  ```
- First attempted full second enlargement `B_wider_all`:
  ```text
  q1 in [5400/1048576,5416/1048576],
  q2 in [1560/1048576,1576/1048576],
  q3 in [1048/1048576,1064/1048576],
  q5 in [1048/1048576,1064/1048576],
  h4 in [249011/40000000,249051/40000000].
  ```
- Directional attempts:
  ```text
  B_q_doubled_old_h:
    q1 in [5400/1048576,5416/1048576],
    q2 in [1560/1048576,1576/1048576],
    q3 in [1048/1048576,1064/1048576],
    q5 in [1048/1048576,1064/1048576],
    h4 in [249021/40000000,249041/40000000].

  B_h4_doubled_old_q:
    q1 in [1351/262144,1353/262144],
    q2 in [391/262144,393/262144],
    q3 in [263/262144,265/262144],
    q5 in [263/262144,265/262144],
    h4 in [249011/40000000,249051/40000000].
  ```
- Single-coordinate doubled attempts:
  ```text
  B_q1_doubled_only: B_wide_h except q1 in [5400/1048576,5416/1048576].
  B_q2_doubled_only: B_wide_h except q2 in [1560/1048576,1576/1048576].
  B_q3_doubled_only: B_wide_h except q3 in [1048/1048576,1064/1048576].
  B_q5_doubled_only: B_wide_h except q5 in [1048/1048576,1064/1048576].
  B_h4_doubled_only: same declared box as B_h4_doubled_old_q.
  ```
- Boundary cases:
  - All attempted boxes are closed rational boxes.
  - The alpha interval is the accepted rational over-approximation of the algebraic branch.
  - The compactified frequency variable is `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0` and `u=1` is the leading-coefficient boundary.

## Exhaustiveness
- Argument:
  - I tested `B_wider_all` first.  It failed the exact Hurwitz Bernstein gate at `k2,Delta4`, so it was not used for any frequency claim.
  - I then tested the required directional boxes `B_q_doubled_old_h` and `B_h4_doubled_old_q`.
  - I then tested the required single-coordinate doubled boxes.
  - For each Hurwitz replay, every accepted vertex was substituted into the rows `a5`, `Delta1`, `Delta2`, `Delta3`, and `Delta4`, normalized affinely to `[0,1]^6`, and converted to tensor Bernstein form.
  - For frequency positivity on boxes whose Hurwitz rows passed, I formed the accepted compactified numerator
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u))
    ```
    and used exact dyadic subdivision in `u`, with parameter variable order `(alpha,q1,q2,q3,q5,h4,v)`.
  - A strictly positive minimum Bernstein coefficient certifies positivity on the corresponding closed box or slab by the tensor-Bernstein convex-hull property.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - NONE for the required listed enlargement attempts.
  - The full `B_wider_all` and `B_q_doubled_old_h` are not certified positive selector boxes.
  - This packet does not certify a selected leaf, a full SD14 child, a transition-band cover, an atlas region, or a global theorem.

## Evidence

### Attempt Summary

| attempted box | Hurwitz result | frequency result | first failing row or smallest certified lower bound |
|---|---|---|---|
| `B_wider_all` | FAIL/INCONCLUSIVE | not attempted | `k2, Delta4`, index `(4,2,2,2,2,2)`, lower `-12197279259782223349847023044402843893530349643347969/1267650600228229401496703205376000000000000000000000000` |
| `B_q_doubled_old_h` | FAIL/INCONCLUSIVE | not attempted | `k2, Delta4`, index `(4,2,2,2,2,2)`, lower `-12137619327497796665757367192221045824898592536639489/1267650600228229401496703205376000000000000000000000000` |
| `B_h4_doubled_old_q` | PASS | PASS | smallest Hurwitz lower `2531853984345813036068916166715658235548178940908083479/507060240091291760598681282150400000000000000000000000000`; smallest frequency lower `909649702384404898634735061/944473296573929042739200000000` |
| `B_q1_doubled_only` | PASS | PASS | smallest Hurwitz lower `21973374452512183144836073570266378100365468259983219/10141204801825835211973625643008000000000000000000000000`; smallest frequency lower `2109307468512076463060388601/37778931862957161709568000000000` |
| `B_q2_doubled_only` | FAIL/INCONCLUSIVE | not attempted | `k2, Delta4`, index `(4,2,2,2,2,2)`, lower `-16544502860461961344077186914972217962550323018443249/126765060022822940149670320537600000000000000000000000000` |
| `B_q3_doubled_only` | FAIL/INCONCLUSIVE | not attempted | `k2, Delta4`, index `(4,2,2,2,2,2)`, lower `-479762013381829647258284240006885871794539934989608681/507060240091291760598681282150400000000000000000000000000` |
| `B_q5_doubled_only` | PASS | PASS | smallest Hurwitz lower `1129686066363315799161244887654771131336449248116655387/253530120045645880299340641075200000000000000000000000000`; smallest frequency lower `350584609622925148889240853/472236648286964521369600000000` |
| `B_h4_doubled_only` | PASS | PASS | same declared box and same certificate as `B_h4_doubled_old_q` |

All negative entries above are exact Bernstein coefficients for `k2,Delta4`;
they are certificate failures for the declared larger boxes, not positive-cell
evidence.

### Hurwitz Rows For Promoted Partial Box

Promoted certified partial box:

```text
B_h4_doubled_old_q:
q1 in [1351/262144,1353/262144],
q2 in [391/262144,393/262144],
q3 in [263/262144,265/262144],
q5 in [263/262144,265/262144],
h4 in [249011/40000000,249051/40000000].
```

Certificate type: exact rational tensor-Bernstein lower-bound certificate on
variable order `(alpha,q1,q2,q3,q5,h4)`.

| vertex | row | degree vector | power terms | Bernstein coeffs | min index | exact lower bound |
|---|---:|---:|---:|---:|---:|---|
| k1 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `47126790814803/67108864000000` |
| k1 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `247218486298387/67108864000000` |
| k1 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,0,1,0,0)` | `151806035206706854825405893273/4503599627370496000000000000` |
| k1 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,0,0,1,0)` | `566633005280415151820013816964164994657305367/1511157274518286468382720000000000000000000` |
| k1 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(0,2,0,0,0,2)` | `362069708499649701937100529095307310531503140336629224260961/324518553658426726783156020576256000000000000000000000000` |
| k2 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `34836230856617/26843545600000` |
| k2 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `169547303063401/26843545600000` |
| k2 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,1,0,0,0)` | `28504380733928418800039088993/720575940379279360000000000` |
| k2 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,2,0,1)` | `80300063751012916243287071059285626218344713/1511157274518286468382720000000000000000000` |
| k2 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `2531853984345813036068916166715658235548178940908083479/507060240091291760598681282150400000000000000000000000000` |
| k3 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `34836230856617/26843545600000` |
| k3 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `169547303063401/26843545600000` |
| k3 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,0,0,0,0)` | `51790312184288357378012493521/720575940379279360000000000` |
| k3 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(0,0,0,2,0,0)` | `190513819181511312697966854496056637191813601/483570327845851669882470400000000000000000` |
| k3 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `168645221688967269766420235991247862982599782120915948083479/507060240091291760598681282150400000000000000000000000000` |
| k4 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `47126790814803/67108864000000` |
| k4 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `247218486298387/67108864000000` |
| k4 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,1,1,0,0)` | `66922456618584698799787114409/4503599627370496000000000000` |
| k4 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,0,1,1)` | `157528555123733320237239091644746234439864583/1511157274518286468382720000000000000000000` |
| k4 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,0,0,0)` | `299270145814630622151611581072097467435555210002197030385369/507060240091291760598681282150400000000000000000000000000` |

All twenty Hurwitz lower bounds for `B_h4_doubled_old_q` are strictly positive.
The smallest Hurwitz lower bound is the `k2,Delta4` row displayed in the
attempt summary.

### Direct P5 Frequency Certificate For Promoted Partial Box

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

Certificate type: exact rational compactified tensor-Bernstein subdivision,
parameter variable order `(alpha,q1,q2,q3,q5,h4,v)`, per-slab degree vector
`(1,1,1,1,1,1,5)`, and 384 Bernstein coefficients per slab.

Endpoint strictness:

```text
k1: t=0 lower bound 424141117333227/6710886400000000; t=infinity lower bound 1.
k2: t=0 lower bound 313526077709553/2684354560000000; t=infinity lower bound 1.
k3: t=0 lower bound 313526077709553/2684354560000000; t=infinity lower bound 1.
k4: t=0 lower bound 424141117333227/6710886400000000; t=infinity lower bound 1.
```

Per-vertex compactified subdivision ledger for `B_h4_doubled_old_q`:

```text
k1:
  [0,1], depth 0,
    min_index = (1,0,0,0,1,0,0),
    lower = 424141117333227/6710886400000000.

k2:
  [0,1/4], depth 2,
    min_index = (0,0,0,0,0,0,0),
    lower = 313526077709553/2684354560000000.
  [1/4,3/8], depth 3,
    min_index = (1,1,0,1,1,0,5),
    lower = 774317774993692382133/1759218604441600000.
  [3/8,7/16], depth 4,
    min_index = (1,1,1,1,1,1,5),
    lower = 139660762669723891837769/1407374883553280000000.
  [7/16,15/32], depth 5,
    min_index = (1,1,1,1,1,1,5),
    lower = 3970872562160155748529381/225179981368524800000000.
  [15/32,31/64], depth 6,
    min_index = (1,1,1,1,1,1,5),
    lower = 11916735075910905528498901/7205759403792793600000000.
  [31/64,125/256], depth 8,
    min_index = (1,1,1,1,1,1,5),
    lower = 2284071537195371123491102223/7378697629483820646400000000.
  [125/256,251/512], depth 9,
    min_index = (1,1,1,1,1,1,5),
    lower = 8835101957820350439888277433/236118324143482260684800000000.
  [251/512,503/1024], depth 10,
    min_index = (1,1,1,1,1,1,5),
    lower = 2227593536949115213344169561/1511157274518286468382720000000.
  [503/1024,63/128], depth 10,
    min_index = (1,1,1,1,1,1,1),
    lower = 909649702384404898634735061/944473296573929042739200000000.
  [63/128,1/2], depth 7,
    min_index = (1,1,1,1,1,1,0),
    lower = 59615454243516214579353/1844674407370955161600000.
  [1/2,1], depth 1,
    min_index = (0,0,0,0,0,0,5),
    lower = 1.

k3:
  [0,1/4], depth 2,
    min_index = (0,0,0,0,0,0,0),
    lower = 313526077709553/2684354560000000.
  [1/4,5/16], depth 4,
    min_index = (1,1,1,1,1,1,5),
    lower = 152269121959408504748663/7036874417766400000000.
  [5/16,21/64], depth 6,
    min_index = (1,1,1,1,1,1,5),
    lower = 37279509120466191016094631/7205759403792793600000000.
  [21/64,43/128], depth 7,
    min_index = (1,1,1,1,1,1,5),
    lower = 2188301112213386713064909/1844674407370955161600000.
  [43/128,11/32], depth 7,
    min_index = (1,1,1,1,1,1,4),
    lower = 268795765970574062552061/4503599627370496000000000.
  [11/32,3/8], depth 5,
    min_index = (1,1,1,1,1,1,0),
    lower = 34760221019885120237753/225179981368524800000000.
  [3/8,1/2], depth 3,
    min_index = (1,1,1,1,1,1,0),
    lower = 47539085074660662837/1759218604441600000.
  [1/2,1], depth 1,
    min_index = (0,0,0,0,0,0,5),
    lower = 1.

k4:
  [0,1/2], depth 1,
    min_index = (1,0,0,0,1,0,0),
    lower = 424141117333227/6710886400000000.
  [1/2,5/8], depth 3,
    min_index = (1,1,1,1,1,1,5),
    lower = 16571898614739074268521/219902325555200000000.
  [5/8,3/4], depth 3,
    min_index = (1,1,1,1,1,1,1),
    lower = 27519599345081405360971/549755813888000000000.
  [3/4,1], depth 2,
    min_index = (0,0,0,0,0,0,5),
    lower = 1.
```

Subdivision summary:

| vertex | accepted slabs | Bernstein checks | smallest vertex lower bound |
|---|---:|---:|---|
| k1 | 1 | 1 | `[0,1]`, depth 0, `424141117333227/6710886400000000` |
| k2 | 11 | 21 | `[503/1024,63/128]`, depth 10, `909649702384404898634735061/944473296573929042739200000000` |
| k3 | 8 | 15 | `[43/128,11/32]`, depth 7, `268795765970574062552061/4503599627370496000000000` |
| k4 | 4 | 7 | `[0,1/2]`, depth 1, `424141117333227/6710886400000000` |

The smallest frequency lower bound for the promoted partial box is

```text
k2, slab [503/1024,63/128], depth 10, index (1,1,1,1,1,1,1):
909649702384404898634735061/944473296573929042739200000000
> 0.
```

### Auxiliary Single-Coordinate Passing Replays

The following single-coordinate boxes also passed both gates under the same
selector.  These are recorded only as declared single-coordinate boxes.

```text
B_q1_doubled_only:
  smallest Hurwitz lower =
    21973374452512183144836073570266378100365468259983219/
    10141204801825835211973625643008000000000000000000000000.
  smallest frequency lower =
    2109307468512076463060388601/
    37778931862957161709568000000000
    at k2, slab [503/1024,1007/2048], depth 11.

B_q5_doubled_only:
  smallest Hurwitz lower =
    1129686066363315799161244887654771131336449248116655387/
    253530120045645880299340641075200000000000000000000000000.
  smallest frequency lower =
    350584609622925148889240853/
    472236648286964521369600000000
    at k2, slab [503/1024,63/128], depth 10.
```

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = BWIDER_PARTIAL_DIRECT_P5_PASS
  B_WIDER_ALL_STATUS = HURWITZ_FAIL_OR_INCONCLUSIVE_AT_k2_Delta4
  B_Q_DOUBLED_OLD_H_STATUS = HURWITZ_FAIL_OR_INCONCLUSIVE_AT_k2_Delta4
  CERTIFIED_PROMOTED_PARTIAL_BOX = B_h4_doubled_old_q
  CERTIFIED_AUXILIARY_SINGLE_COORDINATE_BOXES = B_q1_doubled_only, B_q5_doubled_only
  FAILED_SINGLE_COORDINATE_BOXES = B_q2_doubled_only, B_q3_doubled_only
  CERTIFICATE = exact rational tensor-Bernstein Hurwitz rows plus compactified direct-P5 frequency subdivision
  VERTICES = k1,k2,k3,k4
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On the closed rational box `B_h4_doubled_old_q`, all accepted Kharitonov vertices pass the fifth-order Hurwitz rows and the fixed selector has positive compactified direct-`P^5` frequency numerator for every `t>=0`.
  - The same exact replay also supports the two declared single-coordinate boxes `B_q1_doubled_only` and `B_q5_doubled_only`.
  - No positivity claim is made for `B_wider_all`, `B_q_doubled_old_h`, `B_q2_doubled_only`, or `B_q3_doubled_only`.
- Remaining proof obligations:
  - Any further enlargement in `q2` or `q3`, any all-q enlargement, or the full `B_wider_all` requires a new declared split or a different exact certificate route.
  - The interval-family vertex/source bridge, selected-leaf bridge, final cell assembly, and any full transition-band or global theorem claim remain outside this local computation audit.

## Recommendation
PASS_AUDIT for the promoted partial box `B_h4_doubled_old_q` and the recorded
auxiliary single-coordinate boxes `B_q1_doubled_only` and `B_q5_doubled_only`.

NEEDS_MORE_EVIDENCE for the full `B_wider_all`, the q-only doubled box, and the
single-coordinate `q2` and `q3` doubled boxes.

Output status: `BWIDER_PARTIAL_DIRECT_P5_PASS`.

COMPUTATION_AUDITOR_DONE
