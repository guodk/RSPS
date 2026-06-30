# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible non-all-high `q5/h4` continuation for one
carried `100x` mixed residual left by split 8 and carried through split 9.  It
is local to `/home/gdk/guodk/RSPR/workspace`.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Inputs Used

- `research_outputs/synthesis_first_sd14_transition_branch_queue_26.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_8.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_9.md`
- `tools/rspr_bernstein.py`

Selector definitions were cross-checked against local RSPR reports defining
`b_7299`, `b_001`, and `b_0001`.  No file outside
`/home/gdk/guodk/RSPR/workspace` was intentionally read or written.  The only
intended report artifact from this packet is:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, and direct compactified
frequency numerator are the same as in splits 8 and 9.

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
vector `(1,1,1,1,1,1,5)`.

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

All are strictly positive.  The 14 Hurwitz-positive children below passed exact
compactified-frequency checks with all three accepted selectors.  The selected
ledger witness is `b_7299`, following the earlier `100x` split convention.
The worst frequency lower bounds across the 14 children were:

```text
b_7299: k2, slab [4025/8192,2013/4096], depth 13,
  idx (1,1,1,1,1,1,2),
  5954788593433204419994177482687/316912650057057350374175801344000000000.

b_001: k2, slab [4025/8192,2013/4096], depth 13,
  idx (1,1,1,1,1,1,2),
  20189076393926648361905128348743/316912650057057350374175801344000000000.

b_0001: k2, slab [4025/8192,2013/4096], depth 13,
  idx (1,1,1,1,1,1,2),
  2195056950923771204971660851841743/31691265005705735037417580134400000000000.
```

No constant/vertex-average selector was used because the accepted selectors
certified every Hurwitz-positive child.

## Target Residual

The processed residual is the carried split-8 child

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_01_02_S8_Q5_02_03_H4_01_02.
```

It is not the all-high split-8 child `S8_Q5_03_04_H4_03_04` processed in
split 9.

Its fixed coordinates are:

```text
q1=[1356/262144,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[1031/1048576,2063/2097152],
h4=[2004623/320000000,1002481/160000000].
```

The split-10 child segment maps are:

```text
Q5_00_01=[1031/1048576,8249/8388608]
Q5_01_02=[8249/8388608,4125/4194304]
Q5_02_03=[4125/4194304,8251/8388608]
Q5_03_04=[8251/8388608,2063/2097152]

H4_00_01=[2004623/320000000,8018831/1280000000]
H4_01_02=[8018831/1280000000,801917/128000000]
H4_02_03=[801917/128000000,8019509/1280000000]
H4_03_04=[8019509/1280000000,1002481/160000000]
```

## Classification Counts

```text
children checked: 16
selector-positive children: 14
Hurwitz-empty children: 0
residual children: 2
  k2,Delta4-mixed residuals: 2
  Hurwitz-positive but frequency-unclosed residuals: 0
```

## Certified Positive Boxes

Each row below passed all 20 Hurwitz rows over the four accepted vertices and
then exact compactified-frequency positivity with `b_7299`.

| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |
|---|---|---|---|---|
| `S10_Q5_00_01_H4_00_01` | `[1031/1048576,8249/8388608]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `2857156380899145034693249272743631776608781961284043/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `13740548963619150810593219217802527/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_00_01_H4_01_02` | `[1031/1048576,8249/8388608]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `82684085019638586306805532106639390568418081556867/633825300114114700748351602688000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `7196921619051511933586272303007007/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_00_01_H4_02_03` | `[1031/1048576,8249/8388608]` | `[801917/128000000,8019509/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `1277047781400161269355762602483243237912691844256203/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `653294274483873056579325388211487/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_00_01_H4_03_04` | `[1031/1048576,8249/8388608]` | `[8019509/1280000000,1002481/160000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `486993348626734869750122172195407197715501377287627/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1,1,1,1,1,1,4)`, lower `151862413392546585488912875708167623/20282409603651670423947251286016000000000`, stats `(48,26,22,14)` |
| `S10_Q5_01_02_H4_00_01` | `[8249/8388608,4125/4194304]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `1283874517739494791083736887668420554400274557088759/7922816251426433759354395033600000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `11343560020133124567537793175961087/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_01_02_H4_01_02` | `[8249/8388608,4125/4194304]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `35553895690265967914137860116931122436750380636303/316912650057057350374175801344000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `4799932675565485690530846261165567/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_01_02_H4_02_03` | `[8249/8388608,4125/4194304]` | `[801917/128000000,8019509/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `493820222432492098977523753125588310487529338574839/7922816251426433759354395033600000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1,1,1,1,1,1,4)`, lower `417247248134747501366805059564731303/20282409603651670423947251286016000000000`, stats `(48,26,22,14)` |
| `S10_Q5_01_02_H4_03_04` | `[8249/8388608,4125/4194304]` | `[8019509/1280000000,1002481/160000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `98793008267023494455968638275351303106584025090551/7922816251426433759354395033600000000000000000000000000` | `k2`, slab `[16101/32768,8051/16384]`, depth `15`, idx `(1,1,1,1,1,1,3)`, lower `516489069489951274592303505712035741/162259276829213363391578010288128000000000`, stats `(50,27,23,15)` |
| `S10_Q5_02_03_H4_00_01` | `[4125/4194304,8251/8388608]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `2278341689836290980396415680023215394592316267070993/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `8946571076647098324482367134119647/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_02_03_H4_01_02` | `[4125/4194304,8251/8388608]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `11906299546504711875986920888962339464516688197669/126765060022822940149670320537600000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `2402943732079459447475420219324127/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_02_03_H4_02_03` | `[4125/4194304,8251/8388608]` | `[801917/128000000,8019509/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `698233108107263977309049812112274957637425510043153/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1,1,1,1,1,1,4)`, lower `263839950253657035319019671527145863/20282409603651670423947251286016000000000`, stats `(48,26,22,14)` |
| `S10_Q5_03_04_H4_00_01` | `[8251/8388608,2063/2097152]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `497233585992762307345018746700688658496020854991117/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `6549582133161072081426941092278207/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_03_04_H4_01_02` | `[8251/8388608,2063/2097152]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `11988801018903364240445546184871936978916530176021/158456325028528675187087900672000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `5954788593433204419994177482687/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `S10_Q5_03_04_H4_02_03` | `[8251/8388608,2063/2097152]` | `[801917/128000000,8019509/1280000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `102206442781750151854442380016634561974948085734157/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1,1,1,1,1,1,4)`, lower `110432652372566569271234283489560423/20282409603651670423947251286016000000000`, stats `(48,26,22,14)` |

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No split-10 child had an exact Hurwitz-row Bernstein upper bound below zero.

## Residual Ledger

The two rows below are the exact residual children.  Both failed at the
Hurwitz gate through mixed `k2,Delta4`; each has negative exact lower bound
and positive exact upper bound.  Frequency selectors were not applied to these
two children because the Hurwitz gate did not pass.

| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|---|
| `S10_Q5_02_03_H4_03_04` | `[4125/4194304,8251/8388608]` | `[8019509/1280000000,1002481/160000000]` | idx `(4,2,2,2,2,2,0)`, `-91821315781184041171530217000837031689165276925423/15845632502852867518708790067200000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `23153293628961998009394622550966027278105400246950890324561/1329227995784915872903807060280344576000000000000000000000000` |
| `S10_Q5_03_04_H4_03_04` | `[8251/8388608,2063/2097152]` | `[8019509/1280000000,1002481/160000000]` | idx `(4,2,2,2,2,2,0)`, `-95307162079739555125070077114802928997874651007987/3961408125713216879677197516800000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `46258032705314877413621373790870271131861191726092314022247/2658455991569831745807614120560689152000000000000000000000000` |

## Remaining Ledger After Split 10

The processed carried split-8 residual is replaced by:

```text
14 certified positive boxes,
0 certified Hurwitz-empty boxes,
2 mixed residual boxes.
```

The split-9 all-high residuals are carried unchanged.  The other 8 carried
split-8 residuals, 9 carried split-7 residuals, and 37 carried split-6
residuals are also carried unchanged and were not processed in this packet.

The local high-side mixed ledger count changes as follows:

```text
before split 10: 71 = 16 split-9 residuals + 9 carried split-8 residuals
                     + 9 carried split-7 residuals + 37 carried split-6 residuals
after split 10:  72 = 16 split-9 residuals + 2 new split-10 residuals
                     + 8 carried split-8 residuals + 9 carried split-7 residuals
                     + 37 carried split-6 residuals
```

The certified-positive count in this local `100x` area increases by 14:

```text
101 = 87 prior local positives + 14 split-10 positives.
```

## Restartable Next Steps

```text
1. For finite positive progress, continue with another lower-h carried
   split-8 or split-7 residual rather than the split-9 all-high block.
2. Inside this processed parent, only the two h4-high children with
   q5 segments Q5_02_03 and Q5_03_04 remain mixed; a finer local h4 or
   Delta4-threshold split is the natural continuation there.
3. This packet does not reprocess or replace any split-9 all-high child.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_14_NEW_SPLIT_10_SELECTOR_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  14 boxes listed in the certified-positive table

POSITIVE_SELECTORS_CHECKED =
  b_7299, b_001, b_0001

SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =
  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  NONE

NEW_MIXED_RESIDUALS =
  2 rows listed in the residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md
