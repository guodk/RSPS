# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible non-all-high `q5/h4` continuation for one
carried lower-`h4` `100x` mixed residual left by split 8 and carried through
splits 9, 10, 11, and 12.  It is local to
`/home/gdk/guodk/RSPR/workspace`.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Inputs Used

- `research_outputs/synthesis_first_sd14_transition_branch_queue_31.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_8.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_9.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_11.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_12.md`
- `tools/rspr_bernstein.py`

Selector definitions were checked as the accepted local selectors
`b_7299`, `b_001`, and `b_0001`.  No file outside
`/home/gdk/guodk/RSPR/workspace` was intentionally read or written.  The only
intended report artifact from this packet is:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, and direct compactified
frequency numerator are the same as in splits 8 through 12.

```text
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

Full Hurwitz checks used rows `a5,Delta1,Delta2,Delta3,Delta4` at all four
accepted vertices.  Hurwitz Bernstein checks used variable order
`(alpha,q1,q2,q3,q5,h4)` and degree vectors

```text
a5      (1,0,0,0,1,0)
Delta1  (1,1,0,0,0,0)
Delta2  (2,1,1,1,0,0)
Delta3  (3,2,1,2,1,1)
Delta4  (4,2,2,2,2,2)
```

Frequency checks used variable order `(alpha,q1,q2,q3,q5,h4,u)` and degree
vector `(1,1,1,1,1,1,5)` with adaptive exact dyadic subdivision in `u`.

## Selectors Checked

The accepted selectors were:

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100,
b_001(s) =s^5+7520s^4+10010s^3+10010s^2+7299s+1/100,
b_0001(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000.
```

Their exact selector Hurwitz rows are:

| selector | Delta1 | Delta2 | Delta3 | Delta4 | a5 |
|---|---:|---:|---:|---:|---:|
| `b_7299` | `7520` | `75265190` | `1703215914884/5` | `24862867910779553919/10000` | `9/100` |
| `b_001` | `7520` | `75265190` | `1703215911876/5` | `24863470546599505999/10000` | `1/100` |
| `b_0001` | `7520` | `75265190` | `42580397787594/125` | `248635451227822250599999/100000000` | `1/10000` |

All 4 Hurwitz-positive children below passed exact compactified-frequency
checks with all three accepted selectors.  The selected ledger witness is
`b_7299`, following the earlier `100x` split convention.  The worst frequency
lower bounds across these children were:

```text
b_7299: S13_Q5_00_01_H4_01_02, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 1),
  13857914976873675228186431208808367277/10384593717069655257060992658440192000000000.
b_001: S13_Q5_00_01_H4_01_02, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 2),
  3572157571889486409524831038742102173/2596148429267413814265248164610048000000000.
b_0001: S13_Q5_00_01_H4_01_02, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 2),
  353802618170305701517789460056221640693/259614842926741381426524816461004800000000000.
```

No constant/vertex-average selector was used because the accepted selectors
certified every Hurwitz-positive child.

## Target Residual

The processed residual is the carried split-8 child

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_01_02_S8_Q5_01_02_H4_02_03.
```

It is not the all-high split-8 child `S8_Q5_03_04_H4_03_04` processed in
split 9, not the split-10 parent `S8_Q5_02_03_H4_01_02`, not the split-11
parent `S8_Q5_03_04_H4_01_02`, and not the split-12 parent
`S8_Q5_00_01_H4_02_03`.

Its fixed coordinates are:

```text
q1=[339/65536,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[2061/2097152,1031/1048576],
h4=[1002481/160000000,2005301/320000000].
```

The split-13 child segment maps are:

```text
Q5_00_01=[2061/2097152,8245/8388608]
Q5_01_02=[8245/8388608,4123/4194304]
Q5_02_03=[4123/4194304,8247/8388608]
Q5_03_04=[8247/8388608,1031/1048576]

H4_00_01=[1002481/160000000,8020187/1280000000]
H4_01_02=[8020187/1280000000,4010263/640000000]
H4_02_03=[4010263/640000000,1604173/256000000]
H4_03_04=[1604173/256000000,2005301/320000000]
```

## Classification Counts

```text
children checked: 16
selector-positive children: 4
Hurwitz-empty children: 0
residual children: 12
  k2,Delta4-mixed residuals: 12
  Hurwitz-positive but frequency-unclosed residuals: 0
```

## Certified Positive Boxes

Each row below passed all 20 Hurwitz rows over the four accepted vertices and
then exact compactified-frequency positivity with all three accepted selectors.
The displayed frequency witness is `b_7299`.

| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |
|---|---|---|---|---|
| `S13_Q5_00_01_H4_00_01` | `[2061/2097152,8245/8388608]` | `[1002481/160000000,8020187/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `854568135546048727503009812963496443887014586442047/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `346699472293617067754376855964360263/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S13_Q5_00_01_H4_01_02` | `[2061/2097152,8245/8388608]` | `[8020187/1280000000,4010263/640000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `64513507637419543064719120116023274149764214867263/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[32203/65536,8051/16384]`, depth `16`, idx `(1, 1, 1, 1, 1, 1, 1)`, lower `13857914976873675228186431208808367277/10384593717069655257060992658440192000000000`, stats `(52, 28, 24, 16)` |
| `S13_Q5_01_02_H4_00_01` | `[8245/8388608,4123/4194304]` | `[1002481/160000000,8020187/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `282580404393011317104242754766747031709990549667761/7922816251426433759354395033600000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `193292174412526601706591467926774823/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S13_Q5_02_03_H4_00_01` | `[4123/4194304,8247/8388608]` | `[1002481/160000000,8020187/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `275753481803453391668678608196656636552947612228997/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `39884876531436135658806079889189383/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No split-13 child had an exact Hurwitz-row Bernstein upper bound below zero.

## Residual Ledger

The rows below are the exact residual children.  Each failed at the Hurwitz
gate through mixed `k2,Delta4`; each has negative exact lower bound and
positive exact upper bound.  Frequency selectors were not applied to these
children because the Hurwitz gate did not pass.

| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|---|
| `S13_Q5_00_01_H4_02_03` | `[2061/2097152,8245/8388608]` | `[4010263/640000000,1604173/256000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1160865934326132244263738084538471055179066286417/25353012004564588029934064107520000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11550070549544489963012216492555430925337232991218753162753/664613997892457936451903530140172288000000000000000000000000` |
| `S13_Q5_00_01_H4_03_04` | `[2061/2097152,8245/8388608]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1515596014227707859685656455894206607023027345191617/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `460677380435493150365326671252071137966821541738945501737/26584559915698317458076141205606891520000000000000000000000` |
| `S13_Q5_01_02_H4_01_02` | `[8245/8388608,4123/4194304]` | `[8020187/1280000000,4010263/640000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-112446907340058679833637491363308540440984716119631/7922816251426433759354395033600000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46284271787033935000372535711174669018793691477678131889353/2658455991569831745807614120560689152000000000000000000000000` |
| `S13_Q5_01_02_H4_02_03` | `[8245/8388608,4123/4194304]` | `[4010263/640000000,1604173/256000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-20298970536577607296686004101836454781667004722343/316912650057057350374175801344000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46151727648028818542405763071108144667792486390778186024137/2658455991569831745807614120560689152000000000000000000000000` |
| `S13_Q5_01_02_H4_03_04` | `[8245/8388608,4123/4194304]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-902501663830133190646295078781061455592080656149071/7922816251426433759354395033600000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `1840767339765819722745281429035679171492347874574744141873/106338239662793269832304564822427566080000000000000000000000` |
| `S13_Q5_02_03_H4_01_02` | `[4123/4194304,8247/8388608]` | `[8020187/1280000000,4010263/640000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-514301137220197411644551683476092482313703079345787/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `23117858618051068901968701163418583495673445619505212631239/1329227995784915872903807060280344576000000000000000000000000` |
| `S13_Q5_02_03_H4_02_03` | `[4123/4194304,8247/8388608]` | `[4010263/640000000,1604173/256000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-52174233797058849049961868210157444603191361728947/633825300114114700748351602688000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `23051586548921170343856550593284543582264337208340679698631/1329227995784915872903807060280344576000000000000000000000000` |
| `S13_Q5_02_03_H4_03_04` | `[4123/4194304,8247/8388608]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-2094410641315368052144806457136874261745295279404667/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `919412578894086691113636906823027326164557463096853138399/53169119831396634916152282411213783040000000000000000000000` |
| `S13_Q5_03_04_H4_00_01` | `[8247/8388608,1031/1048576]` | `[1002481/160000000,8020187/1280000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1706730675207375014551361380876979589260734359691/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46319706807769272821127584892394180767345368718591267888723/2658455991569831745807614120560689152000000000000000000000000` |
| `S13_Q5_03_04_H4_01_02` | `[8247/8388608,1031/1048576]` | `[8020187/1280000000,4010263/640000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-100463557497852576608388872766550366268179590806539/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46187162685133004062452709957074186494192724600342718635603/2658455991569831745807614120560689152000000000000000000000000` |
| `S13_Q5_03_04_H4_02_03` | `[8247/8388608,1031/1048576]` | `[4010263/640000000,1604173/256000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-7968815816233026184545379016614422687381089251651/79228162514264337593543950336000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46054618547618526287970880316604551191557496042584532770387/2658455991569831745807614120560689152000000000000000000000000` |
| `S13_Q5_03_04_H4_03_04` | `[8247/8388608,1031/1048576]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-297977244399126609030288169327307582338303655813899/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `1836882975809033579907283838839410994377587321812668411723/106338239662793269832304564822427566080000000000000000000000` |

## Remaining Ledger After Split 13

The processed carried split-8 residual is replaced by:

```text
4 certified positive boxes,
0 certified Hurwitz-empty boxes,
12 residual boxes.
```

The split-9 all-high residuals are carried unchanged.  The two split-10
residuals, seven split-11 residuals, and six split-12 residuals are carried
unchanged.  The other five carried split-8 residuals, nine carried split-7
residuals, and 37 carried split-6 residuals are also carried unchanged and
were not processed in this packet.

The local high-side mixed ledger count changes as follows:

```text
before split 13: 83 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 6 carried split-8 residuals + 9 carried split-7 residuals
                     + 37 carried split-6 residuals
after split 13:  94 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 12 new split-13 residuals + 5 carried split-8 residuals
                     + 9 carried split-7 residuals + 37 carried split-6 residuals
```

The certified-positive count in this local `100x` area increases by 4:

```text
124 = 120 prior local positives + 4 split-13 positives.
```

## Restartable Next Steps

```text
1. Continue lower-h carried split-8 or split-7 residuals before returning to
   the split-9 all-high block.
2. Inside this processed parent, the remaining children are concentrated in
   the higher h4/q5 side of this local rectangle; a finer local h4 split or
   Delta4-threshold certificate is the natural continuation there.
3. This packet does not reprocess or replace the split-9, split-10, split-11,
   or split-12 parents.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_4_NEW_SPLIT_13_SELECTOR_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  4 boxes listed in the certified-positive table

POSITIVE_SELECTORS_CHECKED =
  b_7299, b_001, b_0001

SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =
  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  NONE

NEW_MIXED_RESIDUALS =
  12 rows listed in the residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md
