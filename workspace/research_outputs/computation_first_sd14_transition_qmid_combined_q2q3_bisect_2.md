# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_frequency_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_q2q3_boundary_bisect_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_bwider_direct_p5_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. The exact replay
used stdin-only Python standard-library `Fraction` arithmetic via
`uv run python -B -`. No helper script, checkpoint, temp file, scratch artifact,
or log was created. The only written path is this assigned output file:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_bisect_2.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: center combined q2/q3 fixed-selector frequency bisection.
- Computation artifacts: imported exact Hurwitz certificate at outer width `(11/2)/1048576`, exact compactified direct-`P^5` frequency replays below.
- Output file: this file.

## Finite Universe
- Alpha interval:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Fixed non-bisected coordinates:
  ```text
  q1 in [1351/262144,1353/262144],
  q5 in [263/262144,265/262144],
  h4 in [249021/40000000,249041/40000000].
  ```
- Combined q2/q3 width convention:
  ```text
  q2 in [49/32768 - W/1048576, 49/32768 + W/1048576],
  q3 in [33/32768 - W/1048576, 33/32768 + W/1048576].
  ```
- Best tested full pass:
  ```text
  W = 2755849/524288,
  q2 in [819327735/549755813888, 824839433/549755813888],
  q3 in [550892279/549755813888, 556403977/549755813888].
  ```
- First tested dyadic fail/inconclusive immediately above that pass:
  ```text
  W = 1377925/262144 = 2755850/524288,
  q2 in [819327734/549755813888, 824839434/549755813888],
  q3 in [550892278/549755813888, 556403978/549755813888].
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
  - All boxes are closed rational boxes.
  - The compactified frequency variable is `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0`, and `u=1` is the leading-coefficient boundary.
  - A strictly positive tensor-Bernstein lower bound certifies positivity on the corresponding closed box or slab. A negative Bernstein coefficient at max depth is only a certificate failure/inconclusive row, not an exhibited parameter/frequency counterexample.

## Exhaustiveness
- Argument:
  - The known `4/1048576` full pass and `(11/2)/1048576` frequency failure were first replayed exactly as regression checks. The `4/1048576` controlling row reproduced
    ```text
    k2, slab [503/1024,63/128], depth 10,
    index (1,1,1,1,1,1,1),
    lower =
    928034546787550274483592661/
    944473296573929042739200000000 > 0.
    ```
    The `(11/2)/1048576` failure row reproduced
    ```text
    k2, slab [515017/1048576,257509/524288], depth 20,
    index (1,1,1,1,1,1,5),
    lower =
    -7870269888225729371888820602159608834213/
    2126764793255865396646091296448551321600000000.
    ```
  - Hurwitz stability for every tested width is imported from the exact all-four-vertex Hurwitz replay at the larger width `(11/2)/1048576` in `computation_first_sd14_transition_qmid_combined_q2q3_frequency_1.md`. Every tested box below is a closed subbox of that outer box.
  - For direct-`P^5` frequency, I formed the accepted compactified numerator
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u))
    ```
    and used exact dyadic subdivision in `u`, left-to-right depth-first, with max depth `20`, parameter variable order `(alpha,q1,q2,q3,q5,h4,v)`, per-slab degree vector `(1,1,1,1,1,1,5)`, and `384` Bernstein coefficients per slab.
  - Tested widths, in chronological replay order:
    ```text
    17/4 PASS, 9/2 PASS, 19/4 PASS, 5 PASS, 21/4 PASS,
    43/8 FAIL_OR_INCONCLUSIVE,
    85/16 FAIL_OR_INCONCLUSIVE,
    169/32 FAIL_OR_INCONCLUSIVE,
    337/64 FAIL_OR_INCONCLUSIVE,
    673/128 FAIL_OR_INCONCLUSIVE,
    1345/256 PASS,
    2691/512 PASS,
    5383/1024 FAIL_OR_INCONCLUSIVE,
    10765/2048 PASS,
    21531/4096 FAIL_OR_INCONCLUSIVE,
    43061/8192 FAIL_OR_INCONCLUSIVE,
    86121/16384 FAIL_OR_INCONCLUSIVE,
    172241/32768 FAIL_OR_INCONCLUSIVE,
    344481/65536 PASS,
    688963/131072 FAIL_OR_INCONCLUSIVE,
    1377925/262144 FAIL_OR_INCONCLUSIVE,
    2755849/524288 PASS.
    ```
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - NONE for the listed tested widths under the fixed selector and certificate method.
  - Widths strictly between `2755849/524288` and `1377925/262144` were not tested.
  - This packet is local computation evidence only. It does not certify a selected leaf, full SD14 child, transition-band cover, atlas region, or global theorem.

## Evidence

### Imported Hurwitz Certificate

For `a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`, the imported checked rows are

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
         - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

The following exact lower bounds are imported from the all-four-vertex replay
on `B_q2q3_width_11_2`; hence they apply to every tested subbox in this audit.

| vertex | row | exact lower bound |
|---|---|---|
| k1 | a5 | `47126790814803/67108864000000` |
| k1 | Delta1 | `247218486298387/67108864000000` |
| k1 | Delta2 | `1214446482485056296283276657707/36028797018963968000000000000` |
| k1 | Delta3 | `36264443166371736764075446255664894290547440143/96714065569170333976494080000000000000000000` |
| k1 | Delta4 | `23172417647476203995129526014039093958440004144719374809825449/20769187434139310514121985316880384000000000000000000000000` |
| k2 | a5 | `34836230856617/26843545600000` |
| k2 | Delta1 | `169547303063401/26843545600000` |
| k2 | Delta2 | `45606919245045087162546817143/1152921504606846976000000000` |
| k2 | Delta3 | `5139123442774105260442566180934369040568283377/96714065569170333976494080000000000000000000` |
| k2 | Delta4 | `27789158764229529187135104084425000740029862578216941231/32451855365842672678315602057625600000000000000000000000000` |
| k3 | a5 | `34836230856617/26843545600000` |
| k3 | Delta1 | `169547303063401/26843545600000` |
| k3 | Delta2 | `414322047828104944436521321939/5764607523034234880000000000` |
| k3 | Delta3 | `12192847960969874191678204249925130452692002329/30948500982134506872478105600000000000000000` |
| k3 | Delta4 | `10793200172072145075759456767230282000708485668247504936941231/32451855365842672678315602057625600000000000000000000000000` |
| k4 | a5 | `47126790814803/67108864000000` |
| k4 | Delta1 | `247218486298387/67108864000000` |
| k4 | Delta2 | `107075570756015809615665285359/7205759403792793600000000000` |
| k4 | Delta3 | `10081777790843704196788137630246572694155843727/96714065569170333976494080000000000000000000` |
| k4 | Delta4 | `19153192874323434106050163161616402061770402479646893946255041/32451855365842672678315602057625600000000000000000000000000` |

All imported Hurwitz lower bounds are strictly positive. The smallest imported
Hurwitz row is `k2,Delta4`, displayed above.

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

For every completed pass below, the recorded `k1` and `k4` lower bounds were

```text
k1: slab [0,1], depth 0, index (1,0,0,0,1,0,0),
    lower = 424141117333227/6710886400000000.
k4: slab [0,1/2], depth 1, index (1,0,0,0,1,0,0),
    lower = 424141117333227/6710886400000000.
```

The nonconstant controlling pass lower bounds are:

```text
W=4:
  k2: accepted=11, checks=21, slab [503/1024,63/128], depth 10,
      index (1,1,1,1,1,1,1),
      lower = 928034546787550274483592661/944473296573929042739200000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 268946630792798666916861/4503599627370496000000000.

W=17/4:
  k2: accepted=11, checks=21, slab [503/1024,63/128], depth 10,
      index (1,1,1,1,1,1,1),
      lower = 52522056503834856176486006559/75557863725914323419136000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 170730398068464667200323/2882303761517117440000000.

W=9/2:
  k2: accepted=11, checks=21, slab [503/1024,63/128], depth 10,
      index (1,1,1,1,1,1,1),
      lower = 15400674632332845197142300119/37778931862957161709568000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 2116686905369227344673187/36028797018963968000000000.

W=19/4:
  k2: accepted=11, checks=21, slab [503/1024,63/128], depth 10,
      index (1,1,1,1,1,1,1),
      lower = 9080642025496524612083193917/75557863725914323419136000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 4198487669765292698684673/72057594037927936000000000.

W=5:
  k2: accepted=12, checks=23, slab [503/1024,1007/2048], depth 11,
      index (1,1,1,1,1,1,1),
      lower = 26650734760984883093534071587/302231454903657293676544000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 1040900382198032677005743/18014398509481984000000000.

W=21/4:
  k2: accepted=16, checks=31, slab [16097/32768,8049/16384], depth 15,
      index (1,1,1,1,1,1,1),
      lower = 61206774015843441218597314901256309/10141204801825835211973625643008000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 4128715387818968717361271/72057594037927936000000000.

W=1345/256:
  k2: accepted=16, checks=31, slab [16097/32768,8049/16384], depth 15,
      index (1,1,1,1,1,1,1),
      lower = 1001951875545942099136434343521544513/649037107316853453566312041152512000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 264202898679440835920459643/4611686018427387904000000000.

W=2691/512:
  k2: accepted=17, checks=33, slab [16097/32768,32195/65536], depth 16,
      index (1,1,1,1,1,1,2),
      lower = 1175444275792081804700703810732254379/10384593717069655257060992658440192000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 105674182243581701970051517/1844674407370955161600000000.

W=10765/2048:
  k2: accepted=19, checks=37, slab [128777/262144,64389/131072], depth 18,
      index (1,1,1,1,1,1,4),
      lower = 36678375133189639211028533504345314549/21267647932558653966460912964485513216000000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 2113448758730660877410368639/36893488147419103232000000000.

W=344481/65536:
  k2: accepted=21, checks=41, slab [515111/1048576,64389/131072], depth 20,
      index (1,1,1,1,1,1,1),
      lower = 183275406833300040466253447634013924860829/55751862996326557853839295681620903764951040000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 67630325393240174915141134747/1180591620717411303424000000000.

W=2755849/524288:
  k2: accepted=21, checks=41, slab [515111/1048576,64389/131072], depth 20,
      index (1,1,1,1,1,1,1),
      lower = 487997016746146977701523650284725268952421/446014903970612462830714365452967230119608320000000.
  k3: accepted=8, checks=15, slab [43/128,11/32], depth 7,
      index (1,1,1,1,1,1,4),
      lower = 21641702730391217046365536651/377789318629571617095680000000.
```

The first tested dyadic fail/inconclusive immediately above the best pass is:

```text
W = 1377925/262144 = 2755850/524288
FREQUENCY_STATUS = FAIL_OR_INCONCLUSIVE_CERTIFICATE
vertex = k2
slab = [515111/1048576, 64389/131072]
depth = 20
index = (1,1,1,1,1,1,1)
exact lower =
-49020922117410636832698028050266086098179/
44601490397061246283071436545296723011960832000000
checks before stop = 33
accepted positive k2 slabs before stop = 12
```

Earlier fail/inconclusive probes above the final bracket were:

```text
W=43/8: k2, slab [515045/1048576,257523/524288], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -3154392477681544133261794561302332823/
           2722258935367507707706996859454145691648000.
W=85/16: k2, slab [257533/524288,515067/1048576], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -1315164173369281173659734743989672430090069/
           544451787073501541541399371890829138329600000000.
W=169/32: k2, slab [515081/1048576,257541/524288], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -51588620216439204638122155627081532237527/
           34028236692093846346337460743176821145600000000.
W=337/64: k2, slab [128773/262144,515093/1048576], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -288846323722768047740612510082364682236447/
           2177807148294006166165597487563316553318400000000.
W=673/128: k2, slab [515103/1048576,16097/32768], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -664078760757235950889429026048583/
           25961484292674138142652481646100480000000.
W=5383/1024: k2, slab [515107/1048576,128777/262144], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -7471887956272881871741551640949071200637/
           34028236692093846346337460743176821145600000000.
W=21531/4096: k2, slab [128777/262144,515109/1048576], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -3034076518919145472062652124077587931463169/
           27875931498163278926919647840810451882475520000000.
W=43061/8192: k2, slab [515109/1048576,257555/524288], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -651392485655356438697462245472459424508733/
           8711228593176024664662389950253266213273600000000.
W=86121/16384: k2, slab [515109/1048576,257555/524288], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -80027240489218531427490192800216933838481/
           17422457186352049329324779900506532426547200000000.
W=172241/32768: k2, slab [257555/524288,515111/1048576], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -107996817066493965312375950864002103253673/
           8920298079412249256614287309059344602392166400000.
W=688963/131072: k2, slab [257555/524288,515111/1048576], depth 20,
  index (1,1,1,1,1,1,5),
  lower = -118961274971810964815388827751578635524171/
           35681192317648997026457149236237378409568665600000.
```

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = COMBINED_Q2Q3_BISECTED_CERTIFICATE_BRACKET
  BEST_FULL_PASS_WIDTH = (2755849/524288)/1048576
  FIRST_TESTED_FAIL_OR_INCONCLUSIVE_WIDTH = (1377925/262144)/1048576
  WIDTH_UNIT_BRACKET = [2755849/524288 pass, 1377925/262144 fail_or_inconclusive]
  HURWITZ_STATUS_ON_BRACKET = PASS by imported outer all-four-vertex certificate
  FREQUENCY_STATUS_AT_BEST_PASS = PASS
  FREQUENCY_STATUS_AT_FIRST_FAIL = FAIL_OR_INCONCLUSIVE_CERTIFICATE
  FIRST_FAIL_ROW = k2, slab [515111/1048576,64389/131072], depth 20
  FIRST_FAIL_INDEX = (1,1,1,1,1,1,1)
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - The combined q2/q3 box with half-width `(2755849/524288)/1048576` passes all imported Hurwitz rows and all four compactified direct-`P^5` frequency rows for the fixed selector.
  - The immediately higher tested dyadic width `(1377925/262144)/1048576` has imported Hurwitz positivity but fails the compactified frequency certificate at the exact `k2` row recorded above.
  - The negative Bernstein coefficient is not an actual nonpositive value of `F_k2`; it is a certificate failure/inconclusive row.
- Remaining proof obligations:
  - Widths strictly between the final bracket endpoints were not tested.
  - To promote a larger combined q2/q3 box, either increase or repair the frequency certificate method beyond the depth-20 row, or search a different selector.
  - This packet is local computation evidence only. It does not claim a global theorem, proof, obstruction, or actual counterexample.

## Recommendation
PASS_AUDIT for the promoted best tested combined q2/q3 width
`(2755849/524288)/1048576`.

NEEDS_MORE_EVIDENCE for any enlargement at or beyond
`(1377925/262144)/1048576` with this fixed selector and depth-20 compactified
Bernstein certificate route.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_bisect_2.md
