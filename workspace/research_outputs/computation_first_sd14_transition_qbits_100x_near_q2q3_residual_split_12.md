# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible non-all-high `q5/h4` continuation for one
carried lower-`h4` `100x` mixed residual left by split 8 and carried through
splits 9, 10, and 11.  It is local to `/home/gdk/guodk/RSPR/workspace`.  It
is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Inputs Used

- `research_outputs/synthesis_first_sd14_transition_branch_queue_29.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_8.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_9.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_11.md`
- `tools/rspr_bernstein.py`

Selector definitions were checked as the accepted local selectors
`b_7299`, `b_001`, and `b_0001`.  No file outside
`/home/gdk/guodk/RSPR/workspace` was intentionally read or written.  The only
intended report artifact from this packet is:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_12.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, and direct compactified
frequency numerator are the same as in splits 8 through 11.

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

All 10 Hurwitz-positive children below passed exact compactified-frequency
checks with all three accepted selectors.  The selected ledger witness is
`b_7299`, following the earlier `100x` split convention.  The worst frequency
lower bounds across these children were:

```text
b_7299: S12_Q5_00_01_H4_01_02, k2, slab [4025/8192,2013/4096], depth 13,
  idx (1, 1, 1, 1, 1, 1, 2),
  198323788669166370001892978556447/316912650057057350374175801344000000000.
b_001: S12_Q5_00_01_H4_01_02, k2, slab [4025/8192,2013/4096], depth 13,
  idx (1, 1, 1, 1, 1, 1, 2),
  213353537464251432585649696704423/316912650057057350374175801344000000000.
b_0001: S12_Q5_00_01_H4_01_02, k2, slab [4025/8192,2013/4096], depth 13,
  idx (1, 1, 1, 1, 1, 1, 2),
  21521346887764320908038959057523503/31691265005705735037417580134400000000000.
```

No constant/vertex-average selector was used because the accepted selectors
certified every Hurwitz-positive child.

## Target Residual

The processed residual is the carried split-8 child

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_01_02_S8_Q5_00_01_H4_02_03.
```

It is not the all-high split-8 child `S8_Q5_03_04_H4_03_04` processed in
split 9, not the split-10 parent `S8_Q5_02_03_H4_01_02`, and not the
split-11 parent `S8_Q5_03_04_H4_01_02`.

Its fixed coordinates are:

```text
q1=[339/65536,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[515/524288,2061/2097152],
h4=[1002481/160000000,2005301/320000000].
```

The split-12 child segment maps are:

```text
Q5_00_01=[515/524288,8241/8388608]
Q5_01_02=[8241/8388608,4121/4194304]
Q5_02_03=[4121/4194304,8243/8388608]
Q5_03_04=[8243/8388608,2061/2097152]

H4_00_01=[1002481/160000000,8020187/1280000000]
H4_01_02=[8020187/1280000000,4010263/640000000]
H4_02_03=[4010263/640000000,1604173/256000000]
H4_03_04=[1604173/256000000,2005301/320000000]
```

## Classification Counts

```text
children checked: 16
selector-positive children: 10
Hurwitz-empty children: 0
residual children: 6
  k2,Delta4-mixed residuals: 6
  Hurwitz-positive but frequency-unclosed residuals: 0
```

## Certified Positive Boxes

Each row below passed all 20 Hurwitz rows over the four accepted vertices and
then exact compactified-frequency positivity with all three accepted selectors.
The displayed frequency witness is `b_7299`.

| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |
|---|---|---|---|---|
| `S12_Q5_00_01_H4_00_01` | `[515/524288,8241/8388608]` | `[1002481/160000000,8020187/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `2012197440360721608228281047615155501755148534868147/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `6741951133236805247008839893351967/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S12_Q5_00_01_H4_01_02` | `[515/524288,8241/8388608]` | `[8020187/1280000000,4010263/640000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1222142794682135661539869552418234230276698803293363/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `198323788669166370001892978556447/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S12_Q5_00_01_H4_02_03` | `[515/524288,8241/8388608]` | `[4010263/640000000,1604173/256000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `17283522412837068142407733084648737795952751976619/633825300114114700748351602688000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `122744398571396168094163264326403783/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S12_Q5_01_02_H4_00_01` | `[8241/8388608,4121/4194304]` | `[1002481/160000000,8020187/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `861395057245434055957443567906246653444057523880811/7922816251426433759354395033600000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `4344962189750779003953413851510527/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S12_Q5_01_02_H4_01_02` | `[8241/8388608,4121/4194304]` | `[8020187/1280000000,4010263/640000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `466367736627385677894502920601467030422482578093419/7922816251426433759354395033600000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `388129233313597083972055448182967463/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S12_Q5_01_02_H4_02_03` | `[8241/8388608,4121/4194304]` | `[4010263/640000000,1604173/256000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `2853614866721031767437196329765606018047699846179/316912650057057350374175801344000000000000000000000000` | `k2`, slab `[16101/32768,8051/16384]`, depth `15`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `283545047192333000986671754009854621/162259276829213363391578010288128000000000`, stats `(50, 27, 23, 15)` |
| `S12_Q5_02_03_H4_00_01` | `[4121/4194304,8243/8388608]` | `[1002481/160000000,8020187/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1433382788398471466356210626102996065621081560655097/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `1947973246264752760897987809669087/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S12_Q5_02_03_H4_01_02` | `[4121/4194304,8243/8388608]` | `[8020187/1280000000,4010263/640000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `643328151604863900792859532080798845013231509080313/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `234721935432506617924270060145382023/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S12_Q5_03_04_H4_00_01` | `[8243/8388608,2061/2097152]` | `[1002481/160000000,8020187/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `285993865520882917888062879621665944488512018387143/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `500106770174707533802162244001945703/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S12_Q5_03_04_H4_01_02` | `[8243/8388608,2061/2097152]` | `[8020187/1280000000,4010263/640000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `88480207433103324137857656262957145695374465493447/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `81314637551416151876484672107796583/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No split-12 child had an exact Hurwitz-row Bernstein upper bound below zero.

## Residual Ledger

The rows below are the exact residual children.  Each failed at the Hurwitz
gate through mixed `k2,Delta4`; each has negative exact lower bound and
positive exact upper bound.  Frequency selectors were not applied to these
children because the Hurwitz gate did not pass.

| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|---|
| `S12_Q5_00_01_H4_03_04` | `[515/524288,8241/8388608]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-357966762722905265710747628290891854378491476765517/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `115654890601978093644099007170532167842755798529995841703/6646139978924579364519035301401722880000000000000000000000` |
| `S12_Q5_01_02_H4_03_04` | `[8241/8388608,4121/4194304]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-323687037632645595168275469165733986469812721936021/7922816251426433759354395033600000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `1848536067661470466797488296423985860262333108098895602173/106338239662793269832304564822427566080000000000000000000000` |
| `S12_Q5_02_03_H4_02_03` | `[4121/4194304,8243/8388608]` | `[4010263/640000000,1604173/256000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-5869062954854667042470251681859715579761952591903/633825300114114700748351602688000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `23148695649182116418093197406086223179669861956534332952381/1329227995784915872903807060280344576000000000000000000000000` |
| `S12_Q5_02_03_H4_03_04` | `[4121/4194304,8243/8388608]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-936781388030220264207636846278879137900759410978567/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `923296942844898986743705059351218948126139391858928868549/53169119831396634916152282411213783040000000000000000000000` |
| `S12_Q5_03_04_H4_02_03` | `[8243/8388608,2061/2097152]` | `[4010263/640000000,1604173/256000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-4361338913013280897406549984881011262904826219041/158456325028528675187087900672000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46248836748289764616642409883909824265198011138971839277887/2658455991569831745807614120560689152000000000000000000000000` |
| `S12_Q5_03_04_H4_03_04` | `[8243/8388608,2061/2097152]` | `[1604173/256000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-306547175254423121831001338033281337315473344521273/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `1844651703716632018375349581563870793453929803336819872023/106338239662793269832304564822427566080000000000000000000000` |

## Remaining Ledger After Split 12

The processed carried split-8 residual is replaced by:

```text
10 certified positive boxes,
0 certified Hurwitz-empty boxes,
6 residual boxes.
```

The split-9 all-high residuals are carried unchanged.  The two split-10
residuals and seven split-11 residuals are carried unchanged.  The other six
carried split-8 residuals, nine carried split-7 residuals, and 37 carried
split-6 residuals are also carried unchanged and were not processed in this
packet.

The local high-side mixed ledger count changes as follows:

```text
before split 12: 78 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 7 carried split-8 residuals
                     + 9 carried split-7 residuals + 37 carried split-6 residuals
after split 12:  83 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 new split-12 residuals
                     + 6 carried split-8 residuals + 9 carried split-7 residuals
                     + 37 carried split-6 residuals
```

The certified-positive count in this local `100x` area increases by 10:

```text
120 = 110 prior local positives + 10 split-12 positives.
```

## Restartable Next Steps

```text
1. Continue lower-h carried split-8 or split-7 residuals before returning to
   the split-9 all-high block.
2. Inside this processed parent, the remaining children form the usual
   high-h4/high-q5 staircase; a finer local h4 split or Delta4-threshold
   certificate is the natural continuation there.
3. This packet does not reprocess or replace the split-9, split-10, or
   split-11 parents.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_10_NEW_SPLIT_12_SELECTOR_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  10 boxes listed in the certified-positive table

POSITIVE_SELECTORS_CHECKED =
  b_7299, b_001, b_0001

SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =
  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  NONE

NEW_MIXED_RESIDUALS =
  6 rows listed in the residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_12.md
