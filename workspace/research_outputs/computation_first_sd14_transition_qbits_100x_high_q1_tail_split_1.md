# Computation Audit

## Inputs Read

- `research_outputs/synthesis_first_sd14_transition_branch_queue_4.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_q1_hurwitz_failure_diagnosis_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_q1_ladder_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_ladder_enlarge_1.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`

No helper script, scratch file, checkpoint, or log was written. The exact
replays used stdin-only `uv run python -B -` with Python `Fraction` arithmetic.
The requested written path for this task is this file.

## Finite Universe

Alpha and the local chart are the accepted first-SD14 chart:

```text
P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
alpha in [4817457/102400000,12043643/256000000],

h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
U=(15/4,15/2,15/2,15/4,3/4),

l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Hurwitz rows are:

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 =
  a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
  - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

The fixed selector was tried first on every positive candidate:

```text
b_fixed(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
```

Where the fixed selector gave an exact compactified-frequency
`FAIL/INCONCLUSIVE` row, I tried the nearby selector used in the center local
packets:

```text
b_center(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

Frequency certificates use the audited direct-`P^5` numerator

```text
F_a(t)
  = t^5
    + (b1 a1-a2-b2)t^4
    + (b4-b3 a1+b2 a2-b1 a3+a4)t^3
    + (b5 a1-b4 a2+b3 a3-b2 a4+b1 a5)t^2
    + (-b5 a3+b4 a4-b3 a5)t
    + b5 a5,
```

with `hat F_a(u)=(1-u)^5 F_a(u/(1-u))`, `0<=u<=1`.

Certificate arithmetic:

```text
Hurwitz variable order = (alpha,q1,q2,q3,q5,h4)
Delta4 degree vector = (4,2,2,2,2,2)
frequency variable order = (alpha,q1,q2,q3,q5,h4,u)
frequency degree vector = (1,1,1,1,1,1,5)
```

The frequency slab schedule is the same accepted local schedule from the
qbits-`100x` ladder packets.

## Target Tails

The target qbit `1000` high-`q1` tail is:

```text
T1000:
  q1 [1356/262144,85/16384],
  q2 [3/2048,49/32768],
  q3 [1/1024,33/32768],
  q5 [1/1024,33/32768],
  h4 [247018/40000000,251044/40000000],
```

with the prior certified high-corner collar excluded by priority:

```text
q2 [6271/4194304,49/32768],
q3 [4223/4194304,33/32768],
q5 [4223/4194304,33/32768],
h4 [251043/40000000,251044/40000000].
```

The target qbit `1001` high-`q1` tail is:

```text
T1001:
  q1 [1354/262144,85/16384],
  q2 [3/2048,49/32768],
  q3 [1/1024,33/32768],
  q5 [33/32768,17/16384],
  h4 [247018/40000000,251044/40000000],
```

with the prior certified high-corner collar excluded by priority:

```text
q2 [25087/16777216,49/32768],
q3 [16895/16777216,33/32768],
q5 [17407/16777216,17/16384],
h4 [251043/40000000,251044/40000000].
```

Closed certificate boxes are allowed to overlap on split faces. The ownership
priority used below is: Hurwitz-empty collars first, then positive boxes in
the displayed order, then the unresolved residual boxes.

## Certified Positive Boxes

Each box below passed all four accepted vertices, all Hurwitz rows, and all
compactified-frequency slabs with `b_center`. In each case `b_fixed` was tried
first and gave an exact compactified-frequency `FAIL/INCONCLUSIVE` row.

### Qbit 1000

```text
P1000_L0:
  q1 [1356/262144,85/16384],
  q2 [3/2048,49/32768],
  q3 [1/1024,33/32768],
  q5 [1/1024,33/32768],
  h4 [247018/40000000,248332/40000000].
```

`b_fixed` first blocker, with subdivision cap 16:

```text
vertex k2, slab [251/512,503/1024],
terminal subslab [2059883/4194304,32958129/67108864],
index (1,1,1,1,1,1,5),
lower =
-193472501761317452160906244785508485917125209/
 4567192616659071619386515102238384436424789196800000.
```

`b_center` certificate:

```text
worst Hurwitz row: k2,Delta4, index (4,2,2,2,2,2),
lower =
248374137013298941923799621450634711264742728323/
61897001964269013744956211200000000000000000000000000;

worst frequency row: k2, slab [503/1024,63/128],
terminal subslab [32203/65536,8051/16384],
depth 6, index (1,1,1,1,1,1,1),
lower =
894035416758652765424304296525973/
633825300114114700748351602688000000000;

terminal frequency slabs = 30, splits = 6, max depth = 6.
```

```text
P1000_Q2_AWAY:
  q1 [1356/262144,85/16384],
  q2 [3/2048,6232/4194304],
  q3 [1/1024,33/32768],
  q5 [1/1024,33/32768],
  h4 [248332/40000000,251044/40000000].
```

`b_fixed` first blocker:

```text
vertex k2, slab [251/512,503/1024],
terminal subslab [16479293/33554432,32958587/67108864],
depth 16, index (1,1,1,1,1,1,5),
lower =
-26040404533574989598647733231275734361780897631/
 2283596308329535809693257551119192218212394598400000000.
```

`b_center` certificate:

```text
worst Hurwitz row: k2,Delta4, index (4,2,2,2,2,2),
lower =
2652088277689474956722097868832347855976049424213707/
15845632502852867518708790067200000000000000000000000000;

worst frequency row: k2, slab [503/1024,63/128],
terminal subslab [4025/8192,2013/4096],
depth 3, index (1,1,1,1,1,1,2),
lower =
2950691546202696425476810690567/
77371252455336267181195264000000000;

terminal frequency slabs = 27, splits = 3, max depth = 3.
```

```text
P1000_Q3_AWAY:
  q1 [1356/262144,85/16384],
  q2 [6232/4194304,49/32768],
  q3 [1/1024,4189/4194304],
  q5 [1/1024,33/32768],
  h4 [248332/40000000,251044/40000000].
```

`b_fixed` first blocker:

```text
vertex k2, slab [251/512,503/1024],
terminal subslab [32959183/67108864,2059949/4194304],
depth 16, index (1,1,1,1,1,1,5),
lower =
-34895346248784950983841132440448673297791/
 1115037259926531157076785913632418075299020800000.
```

`b_center` certificate:

```text
worst Hurwitz row: k2,Delta4, index (4,2,2,2,2,2),
lower =
20783228693795660917392528943394148486807650198147/
61897001964269013744956211200000000000000000000000000;

worst frequency row: k2, slab [503/1024,63/128],
terminal subslab [503/1024,2013/4096],
depth 2, index (1,1,1,1,1,1,3),
lower =
272042347060883822484302155157/
7737125245533626718119526400000000;

terminal frequency slabs = 26, splits = 2, max depth = 2.
```

### Qbit 1001

```text
P1001_L0:
  q1 [1354/262144,85/16384],
  q2 [3/2048,49/32768],
  q3 [1/1024,33/32768],
  q5 [33/32768,17/16384],
  h4 [247018/40000000,247339/40000000].
```

`b_fixed` first blocker:

```text
vertex k2, slab [251/512,503/1024],
terminal subslab [8239525/16777216,32958101/67108864],
depth 16, index (1,1,1,1,1,1,5),
lower =
-73528303438201794529973501091058285144339942779/
 1141798154164767904846628775559596109106197299200000000.
```

`b_center` certificate:

```text
worst Hurwitz row: k2,Delta4, index (4,2,2,2,2,2),
lower =
55436339410951230724865288483395393709596786771/
30948500982134506872478105600000000000000000000000000;

worst frequency row: k2, slab [503/1024,63/128],
terminal subslab [32203/65536,8051/16384],
depth 6, index (1,1,1,1,1,1,1),
lower =
726063757320408595367282305223631/
1267650600228229401496703205376000000000;

terminal frequency slabs = 30, splits = 6, max depth = 6.
```

```text
P1001_Q2_AWAY:
  q1 [1354/262144,85/16384],
  q2 [3/2048,24872/16777216],
  q3 [1/1024,33/32768],
  q5 [33/32768,17/16384],
  h4 [247339/40000000,251044/40000000].
```

`b_fixed` first blocker:

```text
vertex k2, slab [251/512,503/1024],
terminal subslab [4119761/8388608,32958089/67108864],
depth 16, index (1,1,1,1,1,1,5),
lower =
-1956436191924350922527444481659831482640730423/
 14615016373309029182036848327162830196559325429760000.
```

`b_center` certificate:

```text
worst Hurwitz row: k2,Delta4, index (4,2,2,2,2,2),
lower =
2040868365444237787198330540862207331480241377299131/
126765060022822940149670320537600000000000000000000000000;

worst frequency row: k2, slab [503/1024,63/128],
terminal subslab [4025/8192,8051/16384],
depth 4, index (1,1,1,1,1,1,4),
lower =
33565034210680606552844590699477/
19807040628566084398385987584000000000;

terminal frequency slabs = 28, splits = 4, max depth = 4.
```

```text
P1001_Q3_AWAY:
  q1 [1354/262144,85/16384],
  q2 [24872/16777216,49/32768],
  q3 [1/1024,16709/16777216],
  q5 [33/32768,17/16384],
  h4 [247339/40000000,251044/40000000].
```

`b_fixed` first blocker:

```text
vertex k2, slab [251/512,503/1024],
terminal subslab [2059893/4194304,32958289/67108864],
depth 16, index (1,1,1,1,1,1,5),
lower =
-98794249052041004937837715197264771445911167447/
 935361047891777867650358292938421132579796827504640000.
```

`b_center` certificate:

```text
worst Hurwitz row: k2,Delta4, index (4,2,2,2,2,2),
lower =
1750427667399871285757357855025608107934700392531/
30948500982134506872478105600000000000000000000000000;

worst frequency row: k2, slab [503/1024,63/128],
terminal subslab [4025/8192,8051/16384],
depth 4, index (1,1,1,1,1,1,4),
lower =
23009571789851972311812196206505557/
1267650600228229401496703205376000000000;

terminal frequency slabs = 28, splits = 4, max depth = 4.
```

## Hurwitz-Empty Collars

The qbit `1000` prior high-corner collar extends downward in `h4` for the same
width-one q-collar:

```text
E1000_TOP_COLLAR_EXTENDED:
  q1 [1356/262144,85/16384],
  q2 [6271/4194304,49/32768],
  q3 [4223/4194304,33/32768],
  q5 [4223/4194304,33/32768],
  h4 [250932/40000000,251044/40000000].
```

The exact tensor-Bernstein `Delta4(k2)` upper bound is:

```text
max index (0,0,0,0,0,0),
max =
-944373754136789279982072616717263236840120514189026461/
 332306998946228968225951765070086144000000000000000000000000
< 0.
```

This width-one h4 extension is tight for this certificate search: lowering the
h4 lower endpoint to `250931/40000000` gives

```text
max index (0,0,0,0,0,0),
max =
619592329411935914226293290761703735972421349973859171/
332306998946228968225951765070086144000000000000000000000000
> 0.
```

The equal-width-two q-collar on the original top h4 slab was also tested in
the prior replay and has positive maximum:

```text
8665615764607358815769644152658034376951904801436939683/
41538374868278621028243970633760768000000000000000000000000
> 0.
```

For qbit `1001`, the prior width-one high-corner collar remains the best
empty collar found:

```text
E1001_TOP_COLLAR:
  q1 [1354/262144,85/16384],
  q2 [25087/16777216,49/32768],
  q3 [16895/16777216,33/32768],
  q5 [17407/16777216,17/16384],
  h4 [251043/40000000,251044/40000000].
```

The exact tensor-Bernstein `Delta4(k2)` upper bound is:

```text
max index (0,0,0,0,0,0),
max =
-6870159135598475999538292892417312419993561624458398243/
 1701411834604692317316873037158841057280000000000000000000000
< 0.
```

Lowering the h4 lower endpoint to `251042/40000000` gives:

```text
max index (0,0,0,0,0,0),
max =
1137229281906887675345044825465871768547516027427517917/
1701411834604692317316873037158841057280000000000000000000000
> 0.
```

The equal-width-two q-collar on the original top h4 slab was also tested in
the prior replay and has positive maximum:

```text
38159991628412527601269169748518820956372625635587746269/
212676479325586539664609129644855132160000000000000000000000
> 0.
```

## Coverage Split

For qbit `1000`, the certified and residual pieces cover `T1000` by the
following priority rule:

```text
1. E1000_TOP_COLLAR_EXTENDED is Hurwitz-empty.
2. P1000_L0 owns h4 <= 248332/40000000.
3. P1000_Q2_AWAY owns the upper h4 region with
   q2 <= 6232/4194304.
4. P1000_Q3_AWAY owns the upper h4 region with
   q2 >= 6232/4194304 and q3 <= 4189/4194304.
5. The remaining nonempty-priority residual is R1000 below.
```

For qbit `1001`, the certified and residual pieces cover `T1001` by the
following priority rule:

```text
1. E1001_TOP_COLLAR is Hurwitz-empty.
2. P1001_L0 owns h4 <= 247339/40000000.
3. P1001_Q2_AWAY owns the upper h4 region with
   q2 <= 24872/16777216.
4. P1001_Q3_AWAY owns the upper h4 region with
   q2 >= 24872/16777216 and q3 <= 16709/16777216.
5. The remaining nonempty-priority residual is R1001 below.
```

## Prioritized Unresolved Residuals

The remaining residual boxes are not closed by this audit. They are mixed for
the exact `k2,Delta4` Bernstein row: the lower coefficient is negative, so the
Hurwitz gate blocks positive-selector use on the whole closed box, while the
upper coefficient is positive, so the same whole-box `k2,Delta4<=0` empty
certificate also fails.

```text
R1000_NEAR_Q2Q3:
  q1 [1356/262144,85/16384],
  q2 [6232/4194304,49/32768],
  q3 [4189/4194304,33/32768],
  q5 [1/1024,33/32768],
  h4 [248332/40000000,251044/40000000],
  excluding E1000_TOP_COLLAR_EXTENDED by priority.
```

First blocker:

```text
k2,Delta4 lower index (4,2,2,2,2,2),
lower =
-789801998495768501763048048644517908257275321654653/
 61897001964269013744956211200000000000000000000000000
< 0.
```

Whole-box empty-certificate blocker:

```text
k2,Delta4 upper index (0,0,0,0,0,0),
upper =
53492354742260104347397077517753798441310437604115381/
1267650600228229401496703205376000000000000000000000000
> 0.
```

Additional split attempts:

```text
q5-away alone over the full upper h4 range: no positive k2,Delta4 cut found.
q1-away alone over the full upper h4 range: no positive k2,Delta4 cut found.
For the first q1 unit [1356/262144,1357/262144], the same row has
lower =
-4099087403683177924688881071472485137286352345204277/
 990352031428304219919299379200000000000000000000000000.
```

```text
R1001_NEAR_Q2Q3:
  q1 [1354/262144,85/16384],
  q2 [24872/16777216,49/32768],
  q3 [16709/16777216,33/32768],
  q5 [33/32768,17/16384],
  h4 [247339/40000000,251044/40000000],
  excluding E1001_TOP_COLLAR by priority.
```

First blocker:

```text
k2,Delta4 lower index (4,2,2,2,2,2),
lower =
-539604780817506584862493840896601363203087524380589/
 30948500982134506872478105600000000000000000000000000
< 0.
```

Whole-box empty-certificate blocker:

```text
k2,Delta4 upper index (0,0,0,0,0,0),
upper =
2952496895807454445742149646932897024604889399538391691/
51922968585348276285304963292200960000000000000000000000
> 0.
```

Additional split attempts:

```text
q5-away alone over the full upper h4 range: no positive k2,Delta4 cut found.
q1-away alone over the full upper h4 range: no positive k2,Delta4 cut found.
For the first q1 unit [1354/262144,1355/262144], the same row has
lower =
-1518895860186910778073149342677599744711574871382259/
 495176015714152109959649689600000000000000000000000000.
```

Recommended next exact splits:

```text
1. Split R1000_NEAR_Q2Q3 jointly in h4 and q5, not q5 alone.
2. Split R1001_NEAR_Q2Q3 jointly in h4 and q5, not q5 alone.
3. If those remain mixed, split q2/q3 collars more aggressively before
   searching new selectors.
4. Do not use the fixed-selector failures as no-common-P5 evidence; they are
   local compactified-frequency certificate failures only.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_TWO_PRIORITIZED_UNRESOLVED_NEAR_Q2Q3_RESIDUALS

CERTIFIED_POSITIVE_BOXES =
  P1000_L0,
  P1000_Q2_AWAY,
  P1000_Q3_AWAY,
  P1001_L0,
  P1001_Q2_AWAY,
  P1001_Q3_AWAY

POSITIVE_SELECTOR_USED =
  s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

FIXED_SELECTOR_TRIED_FIRST =
  YES, exact compactified-frequency FAIL/INCONCLUSIVE rows recorded above

CERTIFIED_HURWITZ_EMPTY_BOXES =
  E1000_TOP_COLLAR_EXTENDED,
  E1001_TOP_COLLAR

REMAINING_UNRESOLVED_BOXES =
  R1000_NEAR_Q2Q3,
  R1001_NEAR_Q2Q3

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

## Remaining Obligations

- Close or further split `R1000_NEAR_Q2Q3` and `R1001_NEAR_Q2Q3`.
- For the residuals, the first exact blocker is `k2,Delta4`, so positive
  selector replay must wait for a Hurwitz-positive subbox or a different exact
  treatment of the mixed Hurwitz row.
- If the certified positive boxes are reused, they still need selected-leaf
  bookkeeping, overlap ownership, fixed-numerator vertex bridge, and final
  local transition-band checksum.
- No global theorem, no target obstruction, no no-common-`P^5` claim, and no
  branch exhaustion is asserted by this local packet.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_high_q1_tail_split_1.md
