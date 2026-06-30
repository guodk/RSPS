# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet processes the four `000x` `R3_A` `LLLH` seventh-level
frequency residual boxes left by sixth-batch 3.  It splits each box
once in the four q coordinates and replays the existing selector set
`b_7299`, `b_001`, and `b_0001`.  It does not process any other
`R3_A` branch, `R2`, `100x`, or tail residual.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Input Residual Source

Input residuals come from `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3.md`.  They are exactly the four
seventh-level residuals marked with frequency blockers in that packet's
residual ledger.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The one-off replay helper is
`research_outputs/run_r3a_lllh_sixth_batch_3_frequency_closure_1.py`.

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
b_001 =s^5+7520s^4+10010s^3+10010s^2+7299s+1/100.
b_0001=s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000.
```

For each eighth-level child, the replay first checked `k2,Delta4`
emptiness, then all-vertex `Delta4` positivity with degree
`(4,2,2,2,2,2,0)`, and finally compactified frequency positivity with
`b_7299` at `max_depth=16`, then `b_001` and `b_0001` at
`max_depth=18` when needed.

## Selected Seventh-Level Frequency Residuals

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
```

```text
LLLH/HHHH/HHHL/HHHH/LHHH/HHHL/LHHH:
  q1=[10781/2097152,21563/4194304]
  q2=[6207/4194304,97/65536]
  q3=[4159/4194304,65/65536]
  q5=[4205/4194304,2103/2097152]

LLLH/HHHH/HHHL/HHHH/HHHL/HLHH/LHHH:
  q1=[10783/2097152,21567/4194304]
  q2=[6205/4194304,3103/2097152]
  q3=[4159/4194304,65/65536]
  q5=[4203/4194304,1051/1048576]

LLLH/HHHH/HHHL/HHHH/HHHH/LHHL/LLHL:
  q1=[5391/1048576,21565/4194304]
  q2=[3103/2097152,6207/4194304]
  q3=[4159/4194304,65/65536]
  q5=[1051/1048576,4205/4194304]

LLLH/HHHH/HHHL/HHHH/HHHH/HLHH/HLHH:
  q1=[21567/4194304,337/65536]
  q2=[1551/1048576,6205/4194304]
  q3=[4159/4194304,65/65536]
  q5=[4207/4194304,263/262144]
```

## Split Strategy

Each selected seventh-level residual was split once in each q coordinate.
An eighth-level label `F in {L,H}^4` means that `q1,q2,q3,q5` use
the lower or upper half of the displayed seventh-level intervals
according to the four bits of `F`; `alpha` and `h4` remain unchanged.

## Classification Counts

```text
LLLH/HHHH/HHHL/HHHH/LHHH/HHHL/LHHH: 16 eighth-level children:
      15 positive, 0 Hurwitz-empty, 1 frequency residual, 0 mixed residual.

LLLH/HHHH/HHHL/HHHH/HHHL/HLHH/LHHH: 16 eighth-level children:
      15 positive, 0 Hurwitz-empty, 1 frequency residual, 0 mixed residual.

LLLH/HHHH/HHHL/HHHH/HHHH/LHHL/LLHL: 16 eighth-level children:
      15 positive, 0 Hurwitz-empty, 1 frequency residual, 0 mixed residual.

LLLH/HHHH/HHHL/HHHH/HHHH/HLHH/HLHH: 16 eighth-level children:
      15 positive, 0 Hurwitz-empty, 1 frequency residual, 0 mixed residual.

Sixth-batch-3 frequency-closure-1 subtotal: 4 seventh-level boxes -> 64 eighth-level children:
      60 positive, 0 Hurwitz-empty, 4 frequency residual, 0 mixed residual.
Selector positives: b_7299: 60.
```

## Positive Children

For each group below, all listed eighth-level labels passed all-vertex
`Delta4>0` and compactified frequency positivity with the displayed
selector.  The displayed rows are the exact minimum rows over the
positive labels in that group.

```text
LLLH/HHHH/HHHL/HHHH/LHHH/HHHL/LHHH:
  positive eighth-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL.
  selector counts: b_7299: 15.
  least Hurwitz row over positive labels:
    child HHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    98468808576821638293487023361053177755469814464453423499585912247509559/4951760157141521099596496896000000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HHHL, selector b_7299, vertex k2, hatF, idx (1,1,1,1,1,1,4), slab [4025/8192,8051/16384], depth 14, stats (48,26,22,14),
    1149180541050597120260211810040678677/618970019642690137449562112000000000000000

LLLH/HHHH/HHHL/HHHH/HHHL/HLHH/LHHH:
  positive eighth-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL.
  selector counts: b_7299: 15.
  least Hurwitz row over positive labels:
    child HHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    103482003220351839549208271034656823027056230700977160962181198159097551/4951760157141521099596496896000000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HHHL, selector b_7299, vertex k2, hatF, idx (1,1,1,1,1,1,4), slab [4025/8192,8051/16384], depth 14, stats (48,26,22,14),
    1415462896741231837747136146840159383/618970019642690137449562112000000000000000

LLLH/HHHH/HHHL/HHHH/HHHH/LHHL/LLHL:
  positive eighth-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL.
  selector counts: b_7299: 15.
  least Hurwitz row over positive labels:
    child HHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    100975524406167345782122726459683685294866809424925132018014383862801863/4951760157141521099596496896000000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HHHL, selector b_7299, vertex k2, hatF, idx (1,1,1,1,1,1,4), slab [4025/8192,8051/16384], depth 14, stats (48,26,22,14),
    128232171889591447900367397844041903/61897001964269013744956211200000000000000

LLLH/HHHH/HHHL/HHHH/HHHH/HLHH/HLHH:
  positive eighth-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL.
  selector counts: b_7299: 15.
  least Hurwitz row over positive labels:
    child HHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    22220971488161354180373943102800973474883215205822933487855409524881/1208925819614629174706176000000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HHHL, selector b_7299, vertex k2, hatF, idx (1,1,1,1,1,1,4), slab [4025/8192,8051/16384], depth 14, stats (48,26,22,14),
    192212253524382018376302123324470223/154742504910672534362390528000000000000000
```

## Empty Ledger

No Hurwitz-empty eighth-level child was classified in this closure.

## Residual Ledger

Every residual below remains mixed at the exact `k2,Delta4` gate unless
explicitly marked as a frequency residual.

```text
LLLH/HHHH/HHHL/HHHH/LHHH/HHHL/LHHH/HHHH:
  q1=[43125/8388608,21563/4194304]
  q2=[12415/8388608,97/65536]
  q3=[8319/8388608,65/65536]
  q5=[8411/8388608,2103/2097152]
  frequency blocker:
    best tested selector b_0001, vertex k2, hatF, idx (1,1,1,1,1,1,5), slab [32203/65536,128813/262144], depth 18, stats (31,12,18,18)
    -1485054097094437223311139483644698143419981/25961484292674138142652481646100480000000000000000
  tested selectors:
    b_7299: -77398511509556114905871052495203432047/39614081257132168796771975168000000000000000 at k2, [32203/65536,8051/16384], depth 16
    b_001: -69670693769851902215350518951134441493437/519229685853482762853049632922009600000000000000 at k2, [32203/65536,128813/262144], depth 18
    b_0001: -1485054097094437223311139483644698143419981/25961484292674138142652481646100480000000000000000 at k2, [32203/65536,128813/262144], depth 18
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    4830771303511668970108357312522065396935941319013313504940509055479566064051551031/83076749736557242056487941267521536000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHL/HHHH/HHHL/HLHH/LHHH/HHHH:
  q1=[43133/8388608,21567/4194304]
  q2=[12411/8388608,3103/2097152]
  q3=[8319/8388608,65/65536]
  q5=[8407/8388608,1051/1048576]
  frequency blocker:
    best tested selector b_0001, vertex k2, hatF, idx (1,1,1,1,1,1,5), slab [128813/262144,64407/131072], depth 18, stats (32,13,18,18)
    -3464331370742641727525237497248838098149/6490371073168534535663120411525120000000000000
  tested selectors:
    b_7299: -58933160659835428043085060385315310467/39614081257132168796771975168000000000000000 at k2, [32203/65536,8051/16384], depth 16
    b_001: -76079843851472476737704947550883241831/129807421463370690713262408230502400000000000 at k2, [128813/262144,64407/131072], depth 18
    b_0001: -3464331370742641727525237497248838098149/6490371073168534535663120411525120000000000000 at k2, [128813/262144,64407/131072], depth 18
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    193234411746806587063064976652265201912884332064780591900103796530070286001015999/3323069989462289682259517650700861440000000000000000000000000000000000000000000000

LLLH/HHHH/HHHL/HHHH/HHHH/LHHL/LLHL/HHHH:
  q1=[43129/8388608,21565/4194304]
  q2=[12413/8388608,6207/4194304]
  q3=[8319/8388608,65/65536]
  q5=[8409/8388608,4205/4194304]
  frequency blocker:
    best tested selector b_0001, vertex k2, hatF, idx (1,1,1,1,1,1,5), slab [128813/262144,64407/131072], depth 18, stats (32,13,18,18)
    -1229615914254208581278017653979924075667/1622592768292133633915780102881280000000000000
  tested selectors:
    b_7299: -68165836084695771474478056440259371257/39614081257132168796771975168000000000000000 at k2, [32203/65536,8051/16384], depth 16
    b_001: -105227246999544957627270999746178273493/129807421463370690713262408230502400000000000 at k2, [128813/262144,64407/131072], depth 18
    b_0001: -1229615914254208581278017653979924075667/1622592768292133633915780102881280000000000000 at k2, [128813/262144,64407/131072], depth 18
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    193232632023149166050060787986514251762231777908779293470650433593761454505029079/3323069989462289682259517650700861440000000000000000000000000000000000000000000000

LLLH/HHHH/HHHL/HHHH/HHHH/HLHH/HLHH/HHHH:
  q1=[43135/8388608,337/65536]
  q2=[12409/8388608,6205/4194304]
  q3=[8319/8388608,65/65536]
  q5=[8415/8388608,263/262144]
  frequency blocker:
    best tested selector b_0001, vertex k2, hatF, idx (1,1,1,1,1,1,5), slab [32203/65536,128813/262144], depth 18, stats (31,12,18,18)
    -8802058060884308190345782152127346373815119/12980742146337069071326240823050240000000000000000
  tested selectors:
    b_7299: -99455952059503793065241058248600034037/39614081257132168796771975168000000000000000 at k2, [32203/65536,8051/16384], depth 16
    b_001: -391272401310564898020518039866535515402751/519229685853482762853049632922009600000000000000 at k2, [32203/65536,128813/262144], depth 18
    b_0001: -8802058060884308190345782152127346373815119/12980742146337069071326240823050240000000000000000 at k2, [32203/65536,128813/262144], depth 18
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    4830651079193389158608930995025712184597001427366041930596331107371275150689970991/83076749736557242056487941267521536000000000000000000000000000000000000000000000000
```

All residuals keep the common `alpha` and `h4` intervals displayed in
the input section.

## Carry Forward

The four batch-3 `LLLH` seventh-level frequency residual boxes are now
replaced by 4 eighth-level residual boxes listed above.
The 122 seventh-level mixed residual boxes from sixth-batch 3 are
carried unchanged.

```text
LLLH:
  0 fifth-level residual boxes remain unprocessed.
  77 sixth-level residual boxes are still carried unchanged:
    9 from batch 8,
    28 from batch 9,
    12 from batch 10,
    28 from batch 11.
  21 seventh-level mixed residual boxes from sixth-batch 1 are carried unchanged.
  57 seventh-level mixed residual boxes from sixth-batch 2 are carried unchanged.
  122 seventh-level mixed residual boxes from sixth-batch 3 are carried unchanged.
  4 eighth-level residual boxes are newly carried from this closure:
    4 frequency residual,
    0 mixed residual.

HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

This packet does not assert any global closure or branch exhaustion.

COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_1.md
