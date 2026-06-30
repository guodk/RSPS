# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible non-all-high `q5/h4` continuation for one
carried lower-`h4` `100x` mixed residual left by split 8 and carried through
splits 9 and 10.  It is local to `/home/gdk/guodk/RSPR/workspace`.  It
is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Inputs Used

- `research_outputs/synthesis_first_sd14_transition_branch_queue_28.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_8.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_9.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md`
- `tools/rspr_bernstein.py`

Selector definitions were cross-checked against local RSPR reports defining
`b_7299`, `b_001`, and `b_0001`.  No file outside
`/home/gdk/guodk/RSPR/workspace` was intentionally read or written.  The only
intended report artifact from this packet is:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_11.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, and direct compactified
frequency numerator are the same as in splits 8, 9, and 10.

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

All 9 Hurwitz-positive children below passed exact compactified-frequency
checks with all three accepted selectors.  The selected ledger witness is
`b_7299`, following the earlier `100x` split convention.  The worst frequency
lower bounds across these children were:

```text
b_7299: S11_Q5_03_04_H4_01_02, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 1),
  7554288424383309762412254235302848397/10384593717069655257060992658440192000000000.
b_001: S11_Q5_03_04_H4_01_02, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 1),
  8012497351495556045374669958497018533/10384593717069655257060992658440192000000000.
b_0001: S11_Q5_03_04_H4_01_02, k2, slab [32203/65536,8051/16384], depth 16,
  idx (1, 1, 1, 1, 1, 1, 2),
  197248379895025900910134043162682922453/259614842926741381426524816461004800000000000.
```

No constant/vertex-average selector was used because the accepted selectors
certified every Hurwitz-positive child.

## Target Residual

The processed residual is the carried split-8 child

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_01_02_S8_Q5_03_04_H4_01_02.
```

It is not the all-high split-8 child `S8_Q5_03_04_H4_03_04` processed in
split 9, and it is not the split-10 parent `S8_Q5_02_03_H4_01_02`.

Its fixed coordinates are:

```text
q1=[339/65536,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[2063/2097152,129/131072],
h4=[2004623/320000000,1002481/160000000].
```

The split-11 child segment maps are:

```text
Q5_00_01=[2063/2097152,8253/8388608]
Q5_01_02=[8253/8388608,4127/4194304]
Q5_02_03=[4127/4194304,8255/8388608]
Q5_03_04=[8255/8388608,129/131072]

H4_00_01=[2004623/320000000,8018831/1280000000]
H4_01_02=[8018831/1280000000,801917/128000000]
H4_02_03=[801917/128000000,8019509/1280000000]
H4_03_04=[8019509/1280000000,1002481/160000000]
```

## Classification Counts

```text
children checked: 16
selector-positive children: 9
Hurwitz-empty children: 0
residual children: 7
  k2,Delta4-mixed residuals: 7
  Hurwitz-positive but frequency-unclosed residuals: 0
```

## Certified Positive Boxes

Each row below passed all 20 Hurwitz rows over the four accepted vertices and
then exact compactified-frequency positivity with all three accepted selectors.
The displayed frequency witness is `b_7299`.

| child suffix | q5 interval | h4 interval | worst Hurwitz row | worst `b_7299` frequency row |
|---|---|---|---|---|
| `S11_Q5_00_01_H4_00_01` | `[2063/2097152,8253/8388608]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1699526997883264329118451695675458826975850572857943/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `4152593189675045838371515050436767/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S11_Q5_00_01_H4_01_02` | `[2063/2097152,8253/8388608]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `36378910409801628573818461117890396652748800419823/633825300114114700748351602688000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `375817487114767485149126467346124103/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S11_Q5_00_01_H4_02_03` | `[2063/2097152,8253/8388608]` | `[801917/128000000,8019509/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `119418433924194088281206630113966491762159175830103/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[16101/32768,8051/16384]`, depth `15`, idx `(1, 1, 1, 1, 1, 1, 3)`, lower `185050947406872157594636266141627261/162259276829213363391578010288128000000000`, stats `(50, 27, 23, 15)` |
| `S11_Q5_01_02_H4_00_01` | `[8253/8388608,4127/4194304]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `705059825786468139805772903320663986783808862875709/7922816251426433759354395033600000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1, 1, 1, 1, 1, 1, 2)`, lower `1755604246189019595316089008595327/316912650057057350374175801344000000000`, stats `(46, 25, 21, 13)` |
| `S11_Q5_01_02_H4_01_02` | `[8253/8388608,4127/4194304]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `12401308367544037108021716790009821766915740067781/316912650057057350374175801344000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `222410189233677019101341079308538663/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S11_Q5_02_03_H4_00_01` | `[4127/4194304,8255/8388608]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `1120712305040065080859357319700362073759384878644893/15845632502852867518708790067200000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `487795023975877934979233263165102343/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S11_Q5_02_03_H4_01_02` | `[4127/4194304,8255/8388608]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `13226323051472793888457102125875488558914159851301/633825300114114700748351602688000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `69002891352586553053555691270953223/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S11_Q5_03_04_H4_00_01` | `[8255/8388608,129/131072]` | `[2004623/320000000,8018831/1280000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `12989139973197667700966972419571267617986750492787/247588007857076054979824844800000000000000000000000000` | `k2`, slab `[4025/8192,8051/16384]`, depth `14`, idx `(1, 1, 1, 1, 1, 1, 4)`, lower `334387726094787468931447875127516903/20282409603651670423947251286016000000000`, stats `(48, 26, 22, 14)` |
| `S11_Q5_03_04_H4_01_02` | `[8255/8388608,129/131072]` | `[8018831/1280000000,801917/128000000]` | `k2,Delta4`, idx `(4, 2, 2, 2, 2, 2, 0)`, lower `5156341746736836222060833610806036649990123647/1980704062856608439838598758400000000000000000000000` | `k2`, slab `[32203/65536,8051/16384]`, depth `16`, idx `(1, 1, 1, 1, 1, 1, 1)`, lower `7554288424383309762412254235302848397/10384593717069655257060992658440192000000000`, stats `(52, 28, 24, 16)` |

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No split-11 child had an exact Hurwitz-row Bernstein upper bound below zero.

## Residual Ledger

The rows below are the exact residual children.  Each failed at the Hurwitz
gate through mixed `k2,Delta4`; each has negative exact lower bound and
positive exact upper bound.  Frequency selectors were not applied to these
children because the Hurwitz gate did not pass.

| residual suffix | q5 interval | h4 interval | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|---|
| `S11_Q5_00_01_H4_03_04` | `[2063/2097152,8253/8388608]` | `[8019509/1280000000,1002481/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-670635981079275549074312997824421446693831931138473/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `11552369538167105565850985873595752309451054139570711848843/664613997892457936451903530140172288000000000000000000000000` |
| `S11_Q5_01_02_H4_02_03` | `[8253/8388608,4127/4194304]` | `[801917/128000000,8019509/1280000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-84994451750577790050319428872720155387736995638211/7922816251426433759354395033600000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `1851738707535702609789723629548012557725176825691095071897/106338239662793269832304564822427566080000000000000000000000` |
| `S11_Q5_01_02_H4_03_04` | `[8253/8388608,4127/4194304]` | `[8019509/1280000000,1002481/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-480021657031068013446814142548233111898082629122499/7922816251426433759354395033600000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46160923599984630568136954212470268874039874990473380768497/2658455991569831745807614120560689152000000000000000000000000` |
| `S11_Q5_02_03_H4_02_03` | `[4127/4194304,8255/8388608]` | `[801917/128000000,8019509/1280000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-459396241149048397727766943511682159713107158382947/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `924898262698522353253681419431273011709494488197940603411/53169119831396634916152282411213783040000000000000000000000` |
| `S11_Q5_02_03_H4_03_04` | `[4127/4194304,8255/8388608]` | `[8019509/1280000000,1002481/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-1249450647267539653958226170275346047298498585351523/15845632502852867518708790067200000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `23056184523631751163910202972566025020284083511331957070811/1329227995784915872903807060280344576000000000000000000000000` |
| `S11_Q5_03_04_H4_02_03` | `[8255/8388608,129/131072]` | `[801917/128000000,8019509/1280000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-11700055922179443196877775424761860235167817585773/247588007857076054979824844800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `1847854343256893341423019688760060350324506471100667341747/106338239662793269832304564822427566080000000000000000000000` |
| `S11_Q5_03_04_H4_03_04` | `[8255/8388608,129/131072]` | `[8019509/1280000000,1002481/160000000]` | idx `(4, 2, 2, 2, 2, 2, 0)`, `-24044655948366975472939166458766576831262998632157/247588007857076054979824844800000000000000000000000000` | idx `(0, 0, 0, 0, 0, 0, 0)`, `46063814494505037542454298692368352737389092654854447514747/2658455991569831745807614120560689152000000000000000000000000` |

## Remaining Ledger After Split 11

The processed carried split-8 residual is replaced by:

```text
9 certified positive boxes,
0 certified Hurwitz-empty boxes,
7 residual boxes.
```

The split-9 all-high residuals are carried unchanged.  The two split-10
residuals are carried unchanged.  The other 7 carried split-8 residuals, 9
carried split-7 residuals, and 37 carried split-6 residuals are also carried
unchanged and were not processed in this packet.

The local high-side mixed ledger count changes as follows:

```text
before split 11: 72 = 16 split-9 residuals + 2 split-10 residuals
                     + 8 carried split-8 residuals + 9 carried split-7 residuals
                     + 37 carried split-6 residuals
after split 11:  78 = 16 split-9 residuals + 2 split-10 residuals
                     + 7 new split-11 residuals + 7 carried split-8 residuals
                     + 9 carried split-7 residuals + 37 carried split-6 residuals
```

The certified-positive count in this local `100x` area increases by 9:

```text
110 = 101 prior local positives + 9 split-11 positives.
```

## Restartable Next Steps

```text
1. Continue lower-h carried split-8 residuals before returning to the split-9
   all-high block.
2. The remaining children inside this processed parent form the usual
   high-h4/high-q5 staircase; a finer local h4 split or Delta4-threshold
   certificate is the natural continuation there.
3. This packet does not reprocess or replace the split-10 parent or any
   split-9 all-high child.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_9_NEW_SPLIT_11_SELECTOR_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  9 boxes listed in the certified-positive table

POSITIVE_SELECTORS_CHECKED =
  b_7299, b_001, b_0001

SELECTED_POSITIVE_SELECTOR_FOR_LEDGER =
  b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  NONE

NEW_MIXED_RESIDUALS =
  7 rows listed in the residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_11.md
