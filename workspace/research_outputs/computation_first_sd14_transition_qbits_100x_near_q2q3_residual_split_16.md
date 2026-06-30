# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible lower-side split-7 `q5/h4`
continuation for another carried `100x` mixed residual left by split 7.
It is local to `/home/gdk/guodk/RSPR/workspace`. It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and
not branch exhaustion.

## Inputs Used

- `research_outputs/synthesis_first_sd14_transition_branch_queue_37.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_15.md`
- `tools/rspr_bernstein.py`

Selector definitions were checked as the accepted local selectors
`b_7299`, `b_001`, and `b_0001`. No file outside
`/home/gdk/guodk/RSPR/workspace` was intentionally read or written.
The only intended report artifact from this packet is:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, and direct compactified
frequency numerator are the same as in splits 7 through 15.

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

Full Hurwitz checks used rows `a5,Delta1,Delta2,Delta3,Delta4` at all
four accepted vertices. Hurwitz Bernstein checks used variable order
`(alpha,q1,q2,q3,q5,h4)` and degree vectors

```text
a5      (1,0,0,0,1,0)
Delta1  (1,1,0,0,0,0)
Delta2  (2,1,1,1,0,0)
Delta3  (3,2,1,2,1,1)
Delta4  (4,2,2,2,2,2)
```

Frequency checks used variable order `(alpha,q1,q2,q3,q5,h4,u)` and
degree vector `(1,1,1,1,1,1,5)` with adaptive exact dyadic subdivision
in `u`.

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

All 0 Hurwitz-positive children below passed exact compactified-frequency
checks with all three accepted selectors. The selected ledger witness is
`b_7299`, following the earlier `100x` split convention.

The worst frequency lower bounds across these children were:

```text
b_7299: NONE
b_001: NONE
b_0001: NONE
```

No constant/vertex-average selector was used because the accepted selectors
certified every Hurwitz-positive child.

## Target Residual

The processed residual is the remaining carried split-7 child

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_03_04.
```

It is not the split-9 all-high block, not the split-14 parent
`S7_Q5_02_03_H4_01_02`, and not the split-15 parent
`S7_Q5_00_01_H4_02_03`.

Its fixed coordinates are:

```text
q1=[339/65536,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[1/1024,513/524288],
h4=[501749/80000000,62761/10000000].
```

The split-16 child segment maps are:

```text
Q5_00_01=[1/1024,2049/2097152]
Q5_01_02=[2049/2097152,1025/1048576]
Q5_02_03=[1025/1048576,2051/2097152]
Q5_03_04=[2051/2097152,513/524288]

H4_00_01=[501749/80000000,401467/64000000]
H4_01_02=[401467/64000000,1003837/160000000]
H4_02_03=[1003837/160000000,2008013/320000000]
H4_03_04=[2008013/320000000,62761/10000000]
```

## Classification Counts

```text
parent: RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_03_04
children checked: 16
certified positives: 0
Hurwitz-empty: 0
mixed residuals: 16
frequency residuals: 0
```

## Certified Positive Boxes

Each row below passed all 20 Hurwitz rows over the four accepted vertices
and then exact compactified-frequency positivity with all three accepted
selectors. The displayed frequency witness is `b_7299`.

| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |
|---|---|---|---|---|

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No split-16 child had an exact Hurwitz-row Bernstein upper bound below
zero.

## Residual Ledger

The rows below are the exact residual children whose Hurwitz gate did not
close. Frequency selectors were not applied to mixed-Hurwitz children.

| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|---|
| `S16_Q5_00_01_H4_00_01` | `[1/1024,2049/2097152]` | `[501749/80000000,401467/64000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-62959850843748945838317061056892283657358184762469/158456325028528675187087900672000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5591936409074921060674759223450863136114320192935430341/324518553658426726783156020576256000000000000000000000000` |
| `S16_Q5_00_01_H4_01_02` | `[1/1024,2049/2097152]` | `[401467/64000000,1003837/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-2364053644139078989761241856045713153634659911274973/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `221088695757075700677221767267130436479281755429474189/12980742146337069071326240823050240000000000000000000000` |
| `S16_Q5_00_01_H4_02_03` | `[1/1024,2049/2097152]` | `[1003837/160000000,2008013/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-3154111371914926378729616106089497271433086292700637/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5462498349719861989188370731410266052141594845121020101/324518553658426726783156020576256000000000000000000000000` |
| `S16_Q5_00_01_H4_03_04` | `[1/1024,2049/2097152]` | `[2008013/320000000,62761/10000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-3944169454421265812863049276553659444829233763338717/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5397779276453829477448238872646878556592973071087926469/324518553658426726783156020576256000000000000000000000000` |
| `S16_Q5_01_02_H4_00_01` | `[2049/2097152,1025/1048576]` | `[501749/80000000,401467/64000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-7453613869342968019652848053675480324591569704673/15845632502852867518708790067200000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11403731233918818065955905750066230921453427201594294711493/664613997892457936451903530140172288000000000000000000000000` |
| `S16_Q5_01_02_H4_01_02` | `[2049/2097152,1025/1048576]` | `[401467/64000000,1003837/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1326730411305570293233203270346414020803699179190749/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `450847467755077319013505573748388786526499135309405273997/26584559915698317458076141205606891520000000000000000000000` |
| `S16_Q5_01_02_H4_02_03` | `[2049/2097152,1025/1048576]` | `[1003837/160000000,2008013/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1721759266308515606592329994193582028832312689903581/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11138642094322211821491554116754644286941191805837422539973/664613997892457936451903530140172288000000000000000000000000` |
| `S16_Q5_01_02_H4_03_04` | `[2049/2097152,1025/1048576]` | `[2008013/320000000,62761/10000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-2116788298676706942533986178250939064659786745222621/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11006097435254654604417650069201004792789567470901166781637/664613997892457936451903530140172288000000000000000000000000` |
| `S16_Q5_02_03_H4_00_01` | `[1025/1048576,2051/2097152]` | `[501749/80000000,401467/64000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-86112426578717318433985115681710930258473209330991/158456325028528675187087900672000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5677588350951425809725834334401590130657630524028414042309/332306998946228968225951765070086144000000000000000000000000` |
| `S16_Q5_02_03_H4_01_02` | `[1025/1048576,2051/2097152]` | `[401467/64000000,1003837/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-2942868001973374780152701616967283115180136805488023/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `224452643296844877916065765232808941995125305749623704461/13292279957849158729038070602803445760000000000000000000000` |
| `S16_Q5_02_03_H4_02_03` | `[1025/1048576,2051/2097152]` | `[1003837/160000000,2008013/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-3732925694209308644620834262312171029496164466913687/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5545043784134400054463544516939574910133465884433497956549/332306998946228968225951765070086144000000000000000000000000` |
| `S16_Q5_02_03_H4_03_04` | `[1025/1048576,2051/2097152]` | `[2008013/320000000,62761/10000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-4522983741175734554254025828077436999409913217551767/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5478771456091260129411535492759644211423630246107130077381/332306998946228968225951765070086144000000000000000000000000` |
| `S16_Q5_03_04_H4_00_01` | `[2051/2097152,513/524288]` | `[501749/80000000,401467/64000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-24422178624902965137671741622940166173757680403813/39614081257132168796771975168000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11306622169737538992749195645838215722347629294519361457743/664613997892457936451903530140172288000000000000000000000000` |
| `S16_Q5_03_04_H4_01_02` | `[2051/2097152,513/524288]` | `[401467/64000000,1003837/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-808068795556445392705031771217269593588218813148637/990352031428304219919299379200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `446963105426328345442828049514770426300823463689089543847/26584559915698317458076141205606891520000000000000000000000` |
| `S16_Q5_03_04_H4_02_03` | `[2051/2097152,513/524288]` | `[1003837/160000000,2008013/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1005583214172939668259534731966129546731925888505053/990352031428304219919299379200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11041533042066042216164388009301741474763206131896569286223/664613997892457936451903530140172288000000000000000000000000` |
| `S16_Q5_03_04_H4_03_04` | `[2051/2097152,513/524288]` | `[2008013/320000000,62761/10000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1203097721472056955105302422820084013775063236164573/990352031428304219919299379200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `10908988388961039733030255960135658174075487913527353527887/664613997892457936451903530140172288000000000000000000000000` |

## Remaining Ledger After Split 16

The processed carried split-7 residual is replaced by:

```text
0 certified positive boxes,
0 certified Hurwitz-empty boxes,
16 mixed residual boxes,
0 frequency residual boxes.
```

The split-9 all-high residuals are carried unchanged. The split-10,
split-11, split-12, split-13, split-14, and split-15 residuals are
carried unchanged. The five carried split-8 residuals, the other six carried
split-7 residuals, and the 37 carried split-6 residuals are also carried
unchanged and were not processed in this packet.

The local high-side mixed ledger count changes as follows:

```text
before split 16: 104 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 12 split-13 residuals + 5 carried split-8 residuals
                     + 4 split-14 residuals + 8 split-15 residuals
                     + 7 carried split-7 residuals
                     + 37 carried split-6 residuals
after split 16:  119 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 12 split-13 residuals + 5 carried split-8 residuals
                     + 4 split-14 residuals + 8 split-15 residuals
                     + 16 new split-16 residuals
                     + 6 carried split-7 residuals + 37 carried split-6 residuals
```

The certified-positive count in this local `100x` area updates as:

```text
144 = 144 prior local positives + 0 split-16 positives.
```

## Restartable Next Steps

```text
1. Continue another remaining lower-side split-7 residual before returning
   to the split-9 all-high block.
2. The split-16 residuals, if any, remain k2,Delta4 mixed children; a
   local h4 split or Delta4-threshold certificate is the natural
   continuation there.
3. This packet does not reprocess or replace the split-8 through split-14
   parents.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_SPLIT_16_SELECTOR_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  0 boxes listed in the certified-positive table

POSITIVE_SELECTORS_CHECKED =
  b_7299, b_001, b_0001

SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =
  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  0 boxes

NEW_MIXED_RESIDUALS =
  16 rows listed in the residual ledger

NEW_FREQUENCY_RESIDUALS =
  0 rows listed in the frequency residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md
