# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible non-all-high `q5/h4` continuation for
one carried lower-`h4` `100x` mixed residual left by split 7 and carried
through splits 8 through 13. It is local to
`/home/gdk/guodk/RSPR/workspace`. It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Inputs Used

- `research_outputs/synthesis_first_sd14_transition_branch_queue_36.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_8.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_9.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_11.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_12.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md`
- `tools/rspr_bernstein.py`

Selector definitions were checked as the accepted local selectors
`b_7299`, `b_001`, and `b_0001`. No file outside
`/home/gdk/guodk/RSPR/workspace` was intentionally read or written. The
only intended report artifact from this packet is:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, and direct compactified
frequency numerator are the same as in splits 7 through 13.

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
accepted vertices. Hurwitz Bernstein checks used variable order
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

All 12 Hurwitz-positive children below passed exact compactified-frequency
checks with all three accepted selectors. The selected ledger witness is
`b_7299`, following the earlier `100x` split convention.

The worst frequency lower bounds across these children were:

```text
b_7299: S14_Q5_00_01_H4_03_04, k2, slab [4025/8192,8051/16384], depth 14,
  idx (1, 1, 1, 1, 1, 1, 4),
  23078607909115317086985449344268903/20282409603651670423947251286016000000000.
b_001: S14_Q5_00_01_H4_03_04, k2, slab [4025/8192,8051/16384], depth 14,
  idx (1, 1, 1, 1, 1, 1, 4),
  24102746991572041664211439856987567/20282409603651670423947251286016000000000.
b_0001: S14_Q5_00_01_H4_03_04, k2, slab [4025/8192,8051/16384], depth 14,
  idx (1, 1, 1, 1, 1, 1, 4),
  2422948420302606133064315618293650167/2028240960365167042394725128601600000000000.
```

No constant/vertex-average selector was used because the accepted selectors
certified every Hurwitz-positive child.

## Target Residual

The processed residual is the carried split-7 child

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_02_03_H4_01_02.
```

It is not the split-8 parent processed in split 8, not the split-9 all-high
block, and not any split-10 through split-13 parent.

Its fixed coordinates are:

```text
q1=[339/65536,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[257/262144,515/524288],
h4=[501071/80000000,50141/8000000].
```

The split-14 child segment maps are:

```text
Q5_00_01=[257/262144,2057/2097152]
Q5_01_02=[2057/2097152,1029/1048576]
Q5_02_03=[1029/1048576,2059/2097152]
Q5_03_04=[2059/2097152,515/524288]

H4_00_01=[501071/80000000,2004623/320000000]
H4_01_02=[2004623/320000000,1002481/160000000]
H4_02_03=[1002481/160000000,2005301/320000000]
H4_03_04=[2005301/320000000,50141/8000000]
```

## Classification Counts

```text
children checked: 16
selector-positive children: 12
Hurwitz-empty children: 0
residual children: 4
  k2,Delta4-mixed residuals: 4
  Hurwitz-positive but frequency-unclosed residuals: 0
```

## Certified Positive Boxes

Each row below passed all 20 Hurwitz rows over the four accepted vertices and
then exact compactified-frequency positivity with all three accepted selectors.
The displayed frequency witness is `b_7299`.

| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |
|---|---|---|---|---|
| `S14_Q5_00_01_H4_00_01` | `[257/262144,2057/2097152]` | `[501071/80000000,2004623/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `2431191210833193107404808763528623778705467010145083/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `74264167581818043955065654314463/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S14_Q5_00_01_H4_01_02` | `[257/262144,2057/2097152]` | `[2004623/320000000,1002481/160000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1641136817791428222922931216063826975216125311631163/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `6675392893341878763984482461587/99035203142830421991929937920000000`, stats `(44, 24, 20, 12)` |
| `S14_Q5_00_01_H4_02_03` | `[257/262144,2057/2097152]` | `[1002481/160000000,2005301/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `851082070019171293275994748178652116129062523904827/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `18271925364852229775708537692904127/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S14_Q5_00_01_H4_03_04` | `[257/262144,2057/2097152]` | `[2005301/320000000,50141/8000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `2441078700656892738559974394923968057771145878643/158456325028528675187087900672000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `23078607909115317086985449344268903/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S14_Q5_01_02_H4_00_01` | `[2057/2097152,1029/1048576]` | `[501071/80000000,2004623/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1070891932655069937299756862358877245130967161519279/1980704062856608439838598758400000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `59276982512117177474148199987551/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S14_Q5_01_02_H4_01_02` | `[2057/2097152,1029/1048576]` | `[2004623/320000000,1002481/160000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `675864745019165876183878489801202894256895992262319/1980704062856608439838598758400000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `18389779397008527339004957981023/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S14_Q5_01_02_H4_02_03` | `[2057/2097152,1029/1048576]` | `[1002481/160000000,2005301/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `280837380018015792485470657033339515583964278399151/1980704062856608439838598758400000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `8683969590908124803486833525538367/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S14_Q5_02_03_H4_00_01` | `[1029/1048576,2059/2097152]` | `[501071/80000000,2004623/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1852376518896914044813088294279545016218401635932033/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `44289797442416310993230745660639/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S14_Q5_02_03_H4_01_02` | `[1029/1048576,2059/2097152]` | `[2004623/320000000,1002481/160000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1062322161395062684831452351513644416211458657418113/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `3402594327307660858087503654111/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S14_Q5_02_03_H4_02_03` | `[1029/1048576,2059/2097152]` | `[1002481/160000000,2005301/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `272267449162719279684757488327365760606794589691777/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `470988755353557116407412632620181863/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S14_Q5_03_04_H4_00_01` | `[2059/2097152,515/524288]` | `[501071/80000000,2004623/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `390742292898378904511383118053498839143717237206377/990352031428304219919299379200000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `29302612372715444512313291333727/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S14_Q5_03_04_H4_01_02` | `[2059/2097152,515/524288]` | `[2004623/320000000,1002481/160000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `193228707965405255078504332949385714577281332577897/990352031428304219919299379200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `15682567421290470367071212849988927/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No split-14 child had an exact Hurwitz-row Bernstein upper bound below zero.

## Residual Ledger

The rows below are the exact residual children. Each failed at the Hurwitz
gate through mixed `k2,Delta4`; each has negative exact lower bound and
positive exact upper bound. Frequency selectors were not applied to these
children because the Hurwitz gate did not pass.

| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|---|
| `S14_Q5_01_02_H4_03_04` | `[2057/2097152,1029/1048576]` | `[2005301/320000000,50141/8000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-4567606493935212551818665437788515635513119202809/79228162514264337593543950336000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11678016661875183274250012487361207686344616565671379278573/664613997892457936451903530140172288000000000000000000000000` |
| `S14_Q5_02_03_H4_03_04` | `[1029/1048576,2059/2097152]` | `[2005301/320000000,50141/8000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-20711504712004646825079851811171638023823622689879/158456325028528675187087900672000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5814731056879030275655228938256977755955480160358156325849/332306998946228968225951765070086144000000000000000000000000` |
| `S14_Q5_03_04_H4_02_03` | `[2059/2097152,515/524288]` | `[1002481/160000000,2005301/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-4284965650191405645639182259821923888584844353687/990352031428304219919299379200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11713451718643686689725160814792135042037230163553930196087/664613997892457936451903530140172288000000000000000000000000` |
| `S14_Q5_03_04_H4_03_04` | `[2059/2097152,515/524288]` | `[2005301/320000000,50141/8000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1614389823587288621288379420592992610031050348707/7922816251426433759354395033600000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11580907565491591648172667323964789458647838475761246024823/664613997892457936451903530140172288000000000000000000000000` |

## Remaining Ledger After Split 14

The processed carried split-7 residual is replaced by:

```text
12 certified positive boxes,
0 certified Hurwitz-empty boxes,
4 residual boxes.
```

The split-9 all-high residuals are carried unchanged. The split-10,
split-11, split-12, and split-13 residuals are carried unchanged. The five
carried split-8 residuals, the other eight carried split-7 residuals, and
the 37 carried split-6 residuals are also carried unchanged and were not
processed in this packet.

The local high-side mixed ledger count changes as follows:

```text
before split 14: 94 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 12 split-13 residuals + 5 carried split-8 residuals
                     + 9 carried split-7 residuals + 37 carried split-6 residuals
after split 14:  97 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 12 split-13 residuals + 5 carried split-8 residuals
                     + 4 new split-14 residuals + 8 carried split-7 residuals
                     + 37 carried split-6 residuals
```

The certified-positive count in this local `100x` area increases by 12:

```text
136 = 124 prior local positives + 12 split-14 positives.
```

## Restartable Next Steps

```text
1. Continue a remaining lower-side split-7 residual before returning to the
   split-9 all-high block.
2. The processed parent leaves four high-h4 children as k2,Delta4 mixed
   residuals; a local h4 split or Delta4-threshold certificate is the
   natural continuation there.
3. This packet does not reprocess or replace the split-8 through split-13
   parents.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_12_NEW_SPLIT_14_SELECTOR_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  12 boxes listed in the certified-positive table

POSITIVE_SELECTORS_CHECKED =
  b_7299, b_001, b_0001

SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =
  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  NONE

NEW_MIXED_RESIDUALS =
  4 rows listed in the residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md
