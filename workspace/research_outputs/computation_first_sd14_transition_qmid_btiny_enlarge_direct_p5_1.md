# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_all_hurwitz_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_direct_p5_frequency_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_direct_p5_subcell_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No scratch file was created.  The exact replay used an in-memory Python standard-library `Fraction` script.  The only written path is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_enlarge_direct_p5_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: enlargement of the certified positive direct-`P^5` `B_tiny` subbox in the first-SD14 transition band.
- Computation artifacts: exact rational tensor-Bernstein replays for the queued `B_wide_h` box.
- Output file: this file.

## Finite Universe
- Certified enlarged box `B_wide_h`:
  ```text
  alpha in [4817457/102400000, 12043643/256000000],
  q1 in [1351/262144, 1353/262144],
  q2 in [391/262144, 393/262144],
  q3 in [263/262144, 265/262144],
  q5 in [263/262144, 265/262144],
  h4 in [249021/40000000, 249041/40000000].
  ```
- Center point:
  ```text
  q1=169/32768, q2=49/32768, q3=33/32768, q5=33/32768,
  h4=249031/40000000.
  ```
- Previously certified `B_tiny` used the same center with q half-width `1/1048576` and h4 half-width `1/40000000`.  The certified box here has q half-width `4/1048576=1/262144` and h4 half-width `10/40000000`, so it strictly contains `B_tiny`; its q-widths are four times those of `B_tiny` and its h4-width is ten times that of `B_tiny`.
- Accepted alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975,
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
- Boundary cases:
  - The certified parameter box is closed and rational.
  - The alpha interval is the accepted rational over-approximation of the algebraic branch, so rational interval certificates on the displayed alpha interval apply to the branch.
  - The compactified frequency line is `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0` and `u=1` is the strict leading-coefficient boundary.

## Exhaustiveness
- Argument:
  - I first tested the largest queued enlargement `B_wide_h`.  Because it passed, the smaller queued `B_small` is automatically contained in the certified box and no halving was needed.
  - For every accepted vertex, I substituted the chart and normalized `(alpha,q1,q2,q3,q5,h4)` affinely to `[0,1]^6`.
  - For Hurwitz persistence, I converted each exact rational row `a5,Delta1,Delta2,Delta3,Delta4` to tensor Bernstein form and required a strictly positive minimum Bernstein coefficient.
  - For direct `P^5` frequency positivity, I formed the accepted numerator `F_a(t)`, compactified to `hat F_a(u)=(1-u)^5 F_a(u/(1-u))`, subdivided `u` into the listed dyadic slabs, and converted every slab to tensor Bernstein form over `(alpha,q1,q2,q3,q5,h4,v)`.
  - Every listed minimum Bernstein coefficient is strictly positive, so the same closed box passes both required gates.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - NONE for the requested local enlargement gate on `B_wide_h`.
  - This packet does not certify a selected leaf, a full SD14 child, a transition-band cover, an atlas region, or a global theorem.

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

Certificate type: exact rational tensor-Bernstein lower-bound certificate on variable order `(alpha,q1,q2,q3,q5,h4)`.

| vertex | row | degree vector | power terms | Bernstein coeffs | min index | exact lower bound |
|---|---:|---:|---:|---:|---:|---|
| k1 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `47126790814803/67108864000000` |
| k1 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `247218486298387/67108864000000` |
| k1 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,0,1,0,0)` | `151806035206706854825405893273/4503599627370496000000000000` |
| k1 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,0,0,1,0)` | `566633010407279022746021245156467935755780887/1511157274518286468382720000000000000000000` |
| k1 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(0,2,0,0,0,2)` | `362069735008569289389891944743049852953999067044719273919841/324518553658426726783156020576256000000000000000000000000` |
| k2 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `34836230856617/26843545600000` |
| k2 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `169547303063401/26843545600000` |
| k2 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,1,0,0,0)` | `28504380733928418800039088993/720575940379279360000000000` |
| k2 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,2,0,1)` | `80300078822481580813612103788183818516820233/1511157274518286468382720000000000000000000` |
| k2 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `2555717497165035248056403481295336216863211077739550999/507060240091291760598681282150400000000000000000000000000` |
| k3 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `34836230856617/26843545600000` |
| k3 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `169547303063401/26843545600000` |
| k3 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,0,0,0,0)` | `51790312184288357378012493521/720575940379279360000000000` |
| k3 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(0,0,0,2,0,0)` | `190513824004338138425719788016613207279073761/483570327845851669882470400000000000000000` |
| k3 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `168645253737801754458602366476953803538488367168438379550999/507060240091291760598681282150400000000000000000000000000` |
| k4 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `47126790814803/67108864000000` |
| k4 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `247218486298387/67108864000000` |
| k4 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,1,1,0,0)` | `66922456618584698799787114409/4503599627370496000000000000` |
| k4 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,0,1,1)` | `157528560250597191163246519837049175538340103/1511157274518286468382720000000000000000000` |
| k4 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,0,0,0)` | `299270148594503426754390864210660341253530858025261827897049/507060240091291760598681282150400000000000000000000000000` |

All twenty Hurwitz lower bounds are strictly positive.  The smallest Hurwitz lower bound is

```text
k2, Delta4 at index (4,2,2,2,2,2):
2555717497165035248056403481295336216863211077739550999/507060240091291760598681282150400000000000000000000000000
> 0.
```

### Direct P5 Frequency Certificate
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

Certificate type: exact rational compactified tensor-Bernstein subdivision, parameter variable order `(alpha,q1,q2,q3,q5,h4,v)`, per-slab degree vector `(1,1,1,1,1,1,5)`, and 384 Bernstein coefficients per slab.

Endpoint strictness:

```text
k1: t=0 lower bound 424141117333227/6710886400000000 at index (1,0,0,0,1,0,0); t=infinity lower bound 1.
k2: t=0 lower bound 313526077709553/2684354560000000 at index (0,0,0,0,0,0,0); t=infinity lower bound 1.
k3: t=0 lower bound 313526077709553/2684354560000000 at index (0,0,0,0,0,0,0); t=infinity lower bound 1.
k4: t=0 lower bound 424141117333227/6710886400000000 at index (1,0,0,0,1,0,0); t=infinity lower bound 1.
```

Per-vertex compactified subdivision ledger:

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
    lower = 774317807542162510773/1759218604441600000.
  [3/8,7/16], depth 4,
    min_index = (1,1,1,1,1,1,5),
    lower = 139660770131090731215689/1407374883553280000000.
  [7/16,15/32], depth 5,
    min_index = (1,1,1,1,1,1,5),
    lower = 3970875777504928327857381/225179981368524800000000.
  [15/32,31/64], depth 6,
    min_index = (1,1,1,1,1,1,5),
    lower = 11916864605330045488511701/7205759403792793600000000.
  [31/64,125/256], depth 8,
    min_index = (1,1,1,1,1,1,5),
    lower = 2284210380755301906825502223/7378697629483820646400000000.
  [125/256,251/512], depth 9,
    min_index = (1,1,1,1,1,1,5),
    lower = 8839641294600137219878703033/236118324143482260684800000000.
  [251/512,503/1024], depth 10,
    min_index = (1,1,1,1,1,1,5),
    lower = 2256948883377158730659159641/1511157274518286468382720000000.
  [503/1024,63/128], depth 10,
    min_index = (1,1,1,1,1,1,1),
    lower = 928034546787550274483592661/944473296573929042739200000000.
  [63/128,1/2], depth 7,
    min_index = (1,1,1,1,1,1,0),
    lower = 59651655173825774653593/1844674407370955161600000.
  [1/2,1], depth 1,
    min_index = (0,0,0,0,0,0,5),
    lower = 1.

k3:
  [0,1/4], depth 2,
    min_index = (0,0,0,0,0,0,0),
    lower = 313526077709553/2684354560000000.
  [1/4,5/16], depth 4,
    min_index = (1,1,1,1,1,1,5),
    lower = 152269459431749390252663/7036874417766400000000.
  [5/16,21/64], depth 6,
    min_index = (1,1,1,1,1,1,5),
    lower = 37279799351007441425361831/7205759403792793600000000.
  [21/64,43/128], depth 7,
    min_index = (1,1,1,1,1,1,5),
    lower = 2188368428671778167416269/1844674407370955161600000.
  [43/128,11/32], depth 7,
    min_index = (1,1,1,1,1,1,4),
    lower = 268946630792798666916861/4503599627370496000000000.
  [11/32,3/8], depth 5,
    min_index = (1,1,1,1,1,1,0),
    lower = 34767597334685028692153/225179981368524800000000.
  [3/8,1/2], depth 3,
    min_index = (1,1,1,1,1,1,0),
    lower = 47539117623130791477/1759218604441600000.
  [1/2,1], depth 1,
    min_index = (0,0,0,0,0,0,5),
    lower = 1.

k4:
  [0,1/2], depth 1,
    min_index = (1,0,0,0,1,0,0),
    lower = 424141117333227/6710886400000000.
  [1/2,5/8], depth 3,
    min_index = (1,1,1,1,1,1,5),
    lower = 16571904982044867804521/219902325555200000000.
  [5/8,3/4], depth 3,
    min_index = (1,1,1,1,1,1,1),
    lower = 27519614674098186570571/549755813888000000000.
  [3/4,1], depth 2,
    min_index = (0,0,0,0,0,0,5),
    lower = 1.

```

Subdivision summary:

| vertex | accepted slabs | Bernstein checks | smallest vertex lower bound |
|---|---:|---:|---|
| k1 | 1 | 1 | `[0,1]`, depth 0, `424141117333227/6710886400000000` |
| k2 | 11 | 21 | `[503/1024,63/128]`, depth 10, `928034546787550274483592661/944473296573929042739200000000` |
| k3 | 8 | 15 | `[43/128,11/32]`, depth 7, `268946630792798666916861/4503599627370496000000000` |
| k4 | 4 | 7 | `[0,1/2]`, depth 1, `424141117333227/6710886400000000` |

The smallest frequency lower bound is

```text
k2, slab [503/1024,63/128], depth 10, index (1,1,1,1,1,1,1):
928034546787550274483592661/944473296573929042739200000000
> 0.
```

The smallest lower bound across both the Hurwitz and frequency ledgers is

```text
frequency, k2, slab [503/1024,63/128], depth 10, index (1,1,1,1,1,1,1):
928034546787550274483592661/944473296573929042739200000000
> 0.
```

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = BTINY_ENLARGED_DIRECT_P5_PASS
  CERTIFIED_BOX = B_wide_h
  CERTIFICATE = exact rational tensor-Bernstein Hurwitz rows plus compactified direct-P5 frequency subdivision
  VERTICES = k1,k2,k3,k4
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  SHRINK_NEEDED = NO
  FIRST_FAILING_OR_INCONCLUSIVE_ROW = NONE
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On the closed rational box `B_wide_h` displayed above, all accepted Kharitonov vertices pass the fifth-order Hurwitz rows and the fixed selector has positive compactified direct-`P^5` frequency numerator for every `t>=0`.
  - Since `B_wide_h` strictly contains `B_tiny`, this is a certified enlargement of the already certified positive direct-`P^5` `B_tiny` subbox.
- Remaining proof obligations:
  - The interval-family vertex/source bridge, selected-leaf bridge, final cell assembly, and any full transition-band or global theorem claim remain outside this local computation audit.
  - Any further enlargement beyond `B_wide_h` requires a fresh declared box and fresh exact replay.

## Recommendation
PASS_AUDIT.

Output status: `BTINY_ENLARGED_DIRECT_P5_PASS`.

COMPUTATION_AUDITOR_DONE
