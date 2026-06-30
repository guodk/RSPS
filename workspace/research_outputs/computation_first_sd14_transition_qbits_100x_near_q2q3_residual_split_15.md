# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible lower-side split-7 `q5/h4`
continuation for one carried `100x` mixed residual left by split 7.
It is local to `/home/gdk/guodk/RSPR/workspace`. It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and
not branch exhaustion.

## Inputs Used

- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md`
- `tools/rspr_bernstein.py`

Selector definitions were checked as the accepted local selectors
`b_7299`, `b_001`, and `b_0001`. No file outside
`/home/gdk/guodk/RSPR/workspace` was intentionally read or written.
The only intended report artifact from this packet is:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_15.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, and direct compactified
frequency numerator are the same as in splits 7 through 14.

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

All 8 Hurwitz-positive children below passed exact compactified-frequency
checks with all three accepted selectors. The selected ledger witness is
`b_7299`, following the earlier `100x` split convention.

The worst frequency lower bounds across these children were:

```text
b_7299: S15_Q5_00_01_H4_02_03, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 1),
  2951965941612007204713480573320466957/10384593717069655257060992658440192000000000.
b_001: S15_Q5_00_01_H4_02_03, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 2),
  795598234157896992994849571912605693/2596148429267413814265248164610048000000000.
b_0001: S15_Q5_00_01_H4_02_03, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 2),
  76505891090582579264533680012540576853/259614842926741381426524816461004800000000000.
```

No constant/vertex-average selector was used because the accepted selectors
certified every Hurwitz-positive child.

## Target Residual

The processed residual is the remaining carried split-7 child

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_02_03.
```

It is not the split-9 all-high block and not the split-14 parent
`S7_Q5_02_03_H4_01_02`.

Its fixed coordinates are:

```text
q1=[339/65536,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[1/1024,513/524288],
h4=[50141/8000000,501749/80000000].
```

The split-15 child segment maps are:

```text
Q5_00_01=[1/1024,2049/2097152]
Q5_01_02=[2049/2097152,1025/1048576]
Q5_02_03=[1025/1048576,2051/2097152]
Q5_03_04=[2051/2097152,513/524288]

H4_00_01=[50141/8000000,2005979/320000000]
H4_01_02=[2005979/320000000,1003159/160000000]
H4_02_03=[1003159/160000000,2006657/320000000]
H4_03_04=[2006657/320000000,501749/80000000]
```

## Classification Counts

```text
parent: RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_02_03
children checked: 16
certified positives: 8
Hurwitz-empty: 0
mixed residuals: 8
frequency residuals: 0
```

## Certified Positive Boxes

Each row below passed all 20 Hurwitz rows over the four accepted vertices
and then exact compactified-frequency positivity with all three accepted
selectors. The displayed frequency witness is `b_7299`.

| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |
|---|---|---|---|---|
| `S15_Q5_00_01_H4_00_01` | `[1/1024,2049/2097152]` | `[50141/8000000,2005979/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1586229673782777277604745587867536601391655657667107/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `30612835678990375261832320903647/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S15_Q5_00_01_H4_01_02` | `[1/1024,2049/2097152]` | `[2005979/320000000,1003159/160000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `796173719659390114461665939925642761581834722303523/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `16452043421593403029398808054283967/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S15_Q5_00_01_H4_02_03` | `[1/1024,2049/2097152]` | `[1003159/160000000,2006657/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `6117410805510906153527371563370866174292697727523/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[32203/65536,8051/16384]`, depth `16`, idx `(1, 1, 1, 1, 1, 1, 1)`, lower `2951965941612007204713480573320466957/10384593717069655257060992658440192000000000`, stats `(52, 28, 24, 16)` |
| `S15_Q5_01_02_H4_00_01` | `[2049/2097152,1025/1048576]` | `[50141/8000000,2005979/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `648411203230465934824488445736590602356460205280291/1980704062856608439838598758400000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `3125130121857901756182973315347/99035203142830421991929937920000000`, stats `(44, 24, 20, 12)` |
| `S15_Q5_01_02_H4_01_02` | `[2049/2097152,1025/1048576]` | `[2005979/320000000,1003159/160000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `253383235053750734378009022940367733322149417598499/1980704062856608439838598758400000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `6864087647649298057177103886918207/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S15_Q5_02_03_H4_00_01` | `[1025/1048576,2051/2097152]` | `[50141/8000000,2005979/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1007415138248913864712077803451485622434185163454057/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `638465539588642299997412249823/495176015714152109959649689600000000`, stats `(44, 24, 20, 12)` |
| `S15_Q5_02_03_H4_01_02` | `[1025/1048576,2051/2097152]` | `[2005979/320000000,1003159/160000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `217359219665440226069239760208487986106762948090473/3961408125713216879677197516800000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `354516696068955446828414187093126503/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S15_Q5_03_04_H4_00_01` | `[2051/2097152,513/524288]` | `[50141/8000000,2005979/320000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `179501967286680815698512080950612463638862479086883/990352031428304219919299379200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `13862685478031643620761483211368767/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No split-15 child had an exact Hurwitz-row Bernstein upper bound below
zero.

## Residual Ledger

The rows below are the exact residual children whose Hurwitz gate did not
close. Frequency selectors were not applied to mixed-Hurwitz children.

| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|---|
| `S15_Q5_00_01_H4_03_04` | `[1/1024,2049/2097152]` | `[2006657/320000000,501749/80000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-783939252778860347319670117219279084830970416060893/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5656655395163947620421015856728072724538423766716746949/324518553658426726783156020576256000000000000000000000000` |
| `S15_Q5_01_02_H4_02_03` | `[2049/2097152,1025/1048576]` | `[1003159/160000000,2006657/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-141644910488210488650999860066044163511021914689501/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11668820135464080057508982100983561084244311565196981089477/664613997892457936451903530140172288000000000000000000000000` |
| `S15_Q5_01_02_H4_03_04` | `[2049/2097152,1025/1048576]` | `[2006657/320000000,501749/80000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-536673233395417734262538203282645088143053791583709/1980704062856608439838598758400000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11536275714447867093346353335824178061814038262414911124677/664613997892457936451903530140172288000000000000000000000000` |
| `S15_Q5_02_03_H4_02_03` | `[1025/1048576,2051/2097152]` | `[1003159/160000000,2006657/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-572697053648525457738657203454887705818380356485527/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5810132798742779438532486510666477115321119647546237231301/332306998946228968225951765070086144000000000000000000000000` |
| `S15_Q5_02_03_H4_03_04` | `[1025/1048576,2051/2097152]` | `[2006657/320000000,501749/80000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1362753681692983186711613087538641453341244750273943/3961408125713216879677197516800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `5743860589725311639936115127683674652471959525296962248901/332306998946228968225951765070086144000000000000000000000000` |
| `S15_Q5_03_04_H4_01_02` | `[2051/2097152,513/524288]` | `[2005979/320000000,1003159/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-18012007916698403399667229272774920007693234754013/990352031428304219919299379200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11704255414898513683417765946153696209246730853164451352143/664613997892457936451903530140172288000000000000000000000000` |
| `S15_Q5_03_04_H4_02_03` | `[2051/2097152,513/524288]` | `[1003159/160000000,2006657/320000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-215526071802700633789111269601256817553679220898013/990352031428304219919299379200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11571711059357691516422727999980433498210701424987967835727/664613997892457936451903530140172288000000000000000000000000` |
| `S15_Q5_03_04_H4_03_04` | `[2051/2097152,513/524288]` | `[2006657/320000000,501749/80000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-413040224371325875469820040034833228999095479345117/990352031428304219919299379200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11439166644304033286199871233208606669244334238772937870927/664613997892457936451903530140172288000000000000000000000000` |

## Remaining Ledger After Split 15

The processed carried split-7 residual is replaced by:

```text
8 certified positive boxes,
0 certified Hurwitz-empty boxes,
8 mixed residual boxes,
0 frequency residual boxes.
```

The split-9 all-high residuals are carried unchanged. The split-10,
split-11, split-12, split-13, and split-14 residuals are carried
unchanged. The five carried split-8 residuals, the other seven carried
split-7 residuals, and the 37 carried split-6 residuals are also carried
unchanged and were not processed in this packet.

The local high-side mixed ledger count changes as follows:

```text
before split 15: 97 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 12 split-13 residuals + 5 carried split-8 residuals
                     + 4 split-14 residuals + 8 carried split-7 residuals
                     + 37 carried split-6 residuals
after split 15:  104 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 split-11 residuals + 6 split-12 residuals
                     + 12 split-13 residuals + 5 carried split-8 residuals
                     + 4 split-14 residuals + 8 new split-15 residuals
                     + 7 carried split-7 residuals + 37 carried split-6 residuals
```

The certified-positive count in this local `100x` area updates as:

```text
144 = 136 prior local positives + 8 split-15 positives.
```

## Restartable Next Steps

```text
1. Continue another remaining lower-side split-7 residual before returning
   to the split-9 all-high block.
2. The split-15 residuals, if any, remain k2,Delta4 mixed children; a
   local h4 split or Delta4-threshold certificate is the natural
   continuation there.
3. This packet does not reprocess or replace the split-8 through split-14
   parents.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_SPLIT_15_SELECTOR_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  8 boxes listed in the certified-positive table

POSITIVE_SELECTORS_CHECKED =
  b_7299, b_001, b_0001

SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =
  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  0 boxes

NEW_MIXED_RESIDUALS =
  8 rows listed in the residual ledger

NEW_FREQUENCY_RESIDUALS =
  0 rows listed in the frequency residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_15.md
