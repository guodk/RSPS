# Computation Audit

Classification: `local-partial-computation-progress`.

This packet records a reproducible `q5/h4` high-side continuation for one of
the `100x` mixed residuals left by split 6.  It is local to
`/home/gdk/guodk/RSPR/workspace`.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Inputs Read

- `research_outputs/synthesis_first_sd14_transition_branch_queue_21.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_5.md`
- `tools/rspr_bernstein.py`

No file outside `/home/gdk/guodk/RSPR/workspace` was intentionally read or
written.  This packet writes only:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md
```

## Reproducible Setup

The alpha interval, local chart, accepted vertices, Hurwitz rows, and direct
compactified-frequency numerator are the same as in split 5 and split 6.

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

Promoted positive boxes passed all four accepted vertices and all Hurwitz rows
`a5,Delta1,Delta2,Delta3,Delta4`.  The reported Hurwitz row is the worst lower
row among these checks.  Frequency positivity used

```text
b_center(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

Hurwitz Bernstein checks used variable order

```text
(alpha,q1,q2,q3,q5,h4)
```

and degree vector

```text
(4,2,2,2,2,2).
```

Frequency checks used variable order

```text
(alpha,q1,q2,q3,q5,h4,u)
```

and degree vector

```text
(1,1,1,1,1,1,5).
```

This batch does not repeat the coarse `q2/q3` prefix probe from split 5.  It
fixes the split-6 `q1/q2/q3` coordinates of one residual and splits only its
high-side `q5/h4` rectangle into four equal exact subintervals in each
coordinate.

## Target Residual

The processed split-6 residual is:

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04.
```

Its fixed coordinates are:

```text
q1=[1356/262144,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456],
q5=[1/1024,129/131072],
h4=[125183/20000000,62761/10000000].
```

The split-7 child segment maps are:

```text
Q5_00_01=[1/1024,513/524288]
Q5_01_02=[513/524288,257/262144]
Q5_02_03=[257/262144,515/524288]
Q5_03_04=[515/524288,129/131072]

H4_00_01=[125183/20000000,501071/80000000]
H4_01_02=[501071/80000000,50141/8000000]
H4_02_03=[50141/8000000,501749/80000000]
H4_03_04=[501749/80000000,62761/10000000]
```

## Certified Positive Boxes

This split promoted 6 disjoint positive boxes.  The table records the exact
worst Hurwitz row and exact worst compactified-frequency row for each box.

| box | q5/h4 segment | worst Hurwitz row | worst frequency row |
|---|---|---|---|
| `PR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_00_01` | `Q5_00_01,H4_00_01` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `1167070513064231741820437680491131673380186963744803/990352031428304219919299379200000000000000000000000000` | `k2`, slab `[503/1024,1007/2048]`, depth `11`, idx `(1,1,1,1,1,1,2)`, lower `1245263429375679007767004189257/154742504910672534362390528000000000`, stats `(42,23,19,11)` |
| `PR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_01_02` | `Q5_00_01,H4_01_02` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `15080634152297480940217066442756213335439516824987/39614081257132168796771975168000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, lower `26538483584996425954223199929439/495176015714152109959649689600000000`, stats `(44,24,20,12)` |
| `PR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_01_02_H4_00_01` | `Q5_01_02,H4_00_01` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `438831576443412918099489105013252466397727458319139/495176015714152109959649689600000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, lower `130138555766627560571126350647903/495176015714152109959649689600000000`, stats `(44,24,20,12)` |
| `PR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_01_02_H4_01_02` | `Q5_01_02,H4_01_02` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `1752171294197163337689008000041419995321066270363/19807040628566084398385987584000000000000000000000000` | `k2`, slab `[4025/8192,2013/4096]`, depth `13`, idx `(1,1,1,1,1,1,2)`, lower `1685371760525779239902454201087807/316912650057057350374175801344000000000`, stats `(46,25,21,13)` |
| `PR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_02_03_H4_00_01` | `Q5_02_03,H4_00_01` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `588255789148729542652997173052517449810722869531753/990352031428304219919299379200000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, lower `14037963097564818929491306668051/99035203142830421991929937920000000`, stats `(44,24,20,12)` |
| `PR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_00_01` | `Q5_03_04,H4_00_01` | `k2,Delta4`, idx `(4,2,2,2,2,2,0)`, lower `74712105462485715295623642392292306106497705606307/247588007857076054979824844800000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, lower `10241075209020628723786716032607/495176015714152109959649689600000000`, stats `(44,24,20,12)` |

## Certified Hurwitz-Empty Boxes

```text
NONE
```

No child in this small batch had exact `k2,Delta4` Bernstein upper bound below
zero.

## Residual Ledger

The 10 rows below are the exact mixed blockers left inside the processed
split-6 residual after subtracting the 6 promoted positive boxes.  Each has a
negative `k2,Delta4` lower bound and a positive `k2,Delta4` upper bound.

| residual | q5/h4 segment | exact `k2,Delta4` lower | exact `k2,Delta4` upper |
|---|---|---|---|
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_02_03` | `Q5_00_01,H4_02_03` | idx `(4,2,2,2,2,2,0)`, `-413040224371325875469820040034833228999095479345117/990352031428304219919299379200000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `234032487163080615826881412223493827022467923502285709/12980742146337069071326240823050240000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_00_01_H4_03_04` | `Q5_00_01,H4_03_04` | idx `(4,2,2,2,2,2,0)`, `-1203097721472056955105302422820084013775063236164573/990352031428304219919299379200000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `5591936409074921060674759223450863136114320192935430341/324518553658426726783156020576256000000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_01_02_H4_02_03` | `Q5_01_02,H4_02_03` | idx `(4,2,2,2,2,2,0)`, `-351223721194538841545156545851937577827116323225821/495176015714152109959649689600000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `117882451666867315124047321102864039976275129366308417933/6646139978924579364519035301401722880000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_01_02_H4_03_04` | `Q5_01_02,H4_03_04` | idx `(4,2,2,2,2,2,0)`, `-746252434204990856862656132545666766732701481635549/495176015714152109959649689600000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `2814516909355720046462121670292834326137632985245473707717/166153499473114484112975882535043072000000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_02_03_H4_01_02` | `Q5_02_03,H4_01_02` | idx `(4,2,2,2,2,2,0)`, `-1614389823587288621288379420592992610031050348707/7922816251426433759354395033600000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `1515525439699029131836791144992111656114193315555067384261/83076749736557242056487941267521536000000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_02_03_H4_02_03` | `Q5_02_03,H4_02_03` | idx `(4,2,2,2,2,2,0)`, `-991854663967519878635327709882277824709369813558167/990352031428304219919299379200000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `57970134941170983056506804237496509952166092949723276429/3323069989462289682259517650700861440000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_02_03_H4_03_04` | `Q5_02_03,H4_03_04` | idx `(4,2,2,2,2,2,0)`, `-1781912018908596860269843673871943795555742690377623/990352031428304219919299379200000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `1382981188333847894532911425685585605633435815854003540421/83076749736557242056487941267521536000000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_01_02` | `Q5_03_04,H4_01_02` | idx `(4,2,2,2,2,2,0)`, `-4912060241673707101310668216596798946738159006949/9903520314283042199192993792000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `2982496322262430349725251710704679908184138411304508141647/166153499473114484112975882535043072000000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_02_03` | `Q5_03_04,H4_02_03` | idx `(4,2,2,2,2,2,0)`, `-320315472276663115526215973642510309041126745166173/247588007857076054979824844800000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `113998088073921228270262145174815779219674746432584687783/6646139978924579364519035301401722880000000000000000000000` |
| `RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04_S7_Q5_03_04_H4_03_04` | `Q5_03_04,H4_03_04` | idx `(4,2,2,2,2,2,0)`, `-517829793241975598684724162290478700011520604371037/247588007857076054979824844800000000000000000000000000` | idx `(0,0,0,0,0,0,0)`, `2717407843382286810876580265641852581078247878170540453967/166153499473114484112975882535043072000000000000000000000000` |

## Remaining Ledger After Split 7

The processed split-6 residual

```text
RR1000_R07_RES_LOW_RIGHT_Q5_00_01_H4_03_04
```

is replaced by:

```text
6 certified positive boxes listed above,
10 mixed residuals listed above.
```

New certified Hurwitz-empty boxes:

```text
NONE
```

The other 37 split-6 mixed residuals are carried unchanged.  Higher REM16 rows
and lower structured residual remainders not targeted in split 6 are also
carried unchanged from split 5.

## Restartable Next Steps

```text
1. Continue the same high-side q5/h4 staircase on the 10 residuals above,
   especially the all-high child S7_Q5_03_04_H4_03_04.
2. Process another split-6 residual with the same 4-by-4 q5/h4 replay if a
   finite ledger is preferred.
3. A sharper Delta4=0 threshold certificate may replace repeated staircase
   steps, but this packet records only the finite split certificates above.
```

## Conclusion Mapping

```text
OUTPUT_STATUS =
  PARTIAL_PASS_AUDIT_WITH_6_NEW_Q5_H4_POSITIVE_BOXES

CERTIFIED_POSITIVE_BOXES =
  6 boxes listed in the certified-positive table

POSITIVE_SELECTOR_USED =
  s^5+7520s^4+10010s^3+10010s^2+7299s+9/100

NEW_CERTIFIED_HURWITZ_EMPTY_BOXES =
  NONE

NEW_MIXED_RESIDUALS =
  10 rows listed in the residual ledger

TARGET_COUNTEREXAMPLE_CLAIM = 0
GLOBAL_PROOF_CLAIM = 0
BRANCH_EXHAUSTION_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md
