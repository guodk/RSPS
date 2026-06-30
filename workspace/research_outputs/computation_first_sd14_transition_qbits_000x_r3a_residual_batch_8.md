# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet processes the next three `000x` `R3_A` `LLLH` fifth-level
residual boxes left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_4.md`,
immediately after the three boxes processed in batch 7.  It uses the same
endpoint convention and selector as batches 1, 3, 4, 5, 6, and 7.  It does
not process the seven sixth-level residuals left by batch 5, the eleven
sixth-level residuals left by batch 6, the eighteen sixth-level residuals
left by batch 7, the remaining 9 `LLLH` fifth-level residuals, `HLLL`,
`HLLH`, unprocessed second-level `R3_A` boxes, `R2`, `R2_mid_*`,
`R2_top_*`, `R3_B*`, `R3_C*`, `100x`, or tail residuals.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The one-off replay helper is
`research_outputs/run_r3a_residual_batch_8.py`; it only imports the
existing checker API and writes this report.

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

For each sixth-level child, the replay first checked `k2,Delta4` emptiness,
then all-vertex `Delta4` positivity with degree `(4,2,2,2,2,2,0)`, and
finally compactified frequency positivity with degree `(1,1,1,1,1,1,5)`
and `max_depth=16`.  No `max_depth=18` replay was needed.

## Input Boxes

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
```

The processed fifth-level boxes are exactly the next three residuals after
batch 7 in the batch-4 `LLLH` ledger.

```text
LLLH/HHHH/HHHH/LHHH/HHHH:
  q1=[5389/1048576,2695/524288]
  q2=[1551/1048576,97/65536]
  q3=[1039/1048576,65/65536]
  q5=[1055/1048576,33/32768]

LLLH/HHHH/HHHH/HHHL/LHHL:
  q1=[2695/524288,5391/1048576]
  q2=[1551/1048576,97/65536]
  q3=[1039/1048576,65/65536]
  q5=[263/262144,1053/1048576]

LLLH/HHHH/HHHH/HHHL/LHHH:
  q1=[2695/524288,5391/1048576]
  q2=[1551/1048576,97/65536]
  q3=[1039/1048576,65/65536]
  q5=[1053/1048576,527/524288]
```

## Split Strategy

Each input fifth-level residual was split once in each q coordinate.  A sixth
label `F in {L,H}^4` means that `q1,q2,q3,q5` use the lower or upper half of
the displayed fifth-level intervals according to the four bits of `F`;
`alpha` and `h4` remain unchanged.

For the completed three inputs, every Hurwitz-positive child passed the
`b_7299` frequency replay.  There were no Hurwitz-empty children and no
frequency residuals.

## Counts

```text
LLLH/HHHH/HHHH/LHHH/HHHH: 16 sixth-level children:
      14 selector-positive, 0 Hurwitz-empty, 2 residual, 0 frequency failures.

LLLH/HHHH/HHHH/HHHL/LHHL: 16 sixth-level children:
      13 selector-positive, 0 Hurwitz-empty, 3 residual, 0 frequency failures.

LLLH/HHHH/HHHH/HHHL/LHHH: 16 sixth-level children:
      12 selector-positive, 0 Hurwitz-empty, 4 residual, 0 frequency failures.

Batch-8 subtotal: 3 fifth-level boxes -> 48 sixth-level children:
      39 selector-positive, 0 Hurwitz-empty, 9 residual, 0 frequency failures.
```

## Selector-Positive Children

For each group below, all listed sixth-level labels passed all-vertex
`Delta4>0` and compactified frequency positivity with `b_7299`.  The displayed
rows are the exact minimum rows over the selector-positive labels in that group.

```text
LLLH/HHHH/HHHH/LHHH/HHHH:
  selector-positive labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over selector-positive labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    59966140510577413325395652837420676821111227234470618452562969482909131/247588007857076054979824844800000000000000000000000000000000000000000000000
  least frequency row over selector-positive labels:
    child LHHH, vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [503/1024,2013/4096], depth 12, stats (44,24,20,12),
    585588635937049580177874207076521/151115727451828646838272000000000000000

LLLH/HHHH/HHHH/HHHL/LHHL:
  selector-positive labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, HLLL,
    HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over selector-positive labels:
    child LHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    43484504604653607789205028497972160240239759215849710000490914458773383/1237940039285380274899124224000000000000000000000000000000000000000000000000
  least frequency row over selector-positive labels:
    child HLHH, vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [503/1024,2013/4096], depth 12, stats (44,24,20,12),
    1014154226368367697123279315047181/151115727451828646838272000000000000000

LLLH/HHHH/HHHH/HHHL/LHHH:
  selector-positive labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH,
    HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over selector-positive labels:
    child HLHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    6384551010604646123372462995873512518540502305914089669761182969563619/61897001964269013744956211200000000000000000000000000000000000000000000000
  least frequency row over selector-positive labels:
    child HLHH, vertex k2, hatF, idx (1,1,1,1,1,1,2), slab [4025/8192,2013/4096], depth 13, stats (46,25,21,13),
    198279723919233285443546573223118993/19342813113834066795298816000000000000000
```

## Empty Ledger

No Hurwitz-empty sixth-level child was classified in this batch.

## Residual Ledger

Every residual below remains mixed at the exact `k2,Delta4` gate unless
explicitly marked as a frequency residual: the all-vertex positive lower
row is nonpositive, while the `k2,Delta4` empty upper row is positive.

```text
LLLH/HHHH/HHHH/LHHH/HHHH/HHHL:
  q1=[10779/2097152,2695/524288]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[1055/1048576,2111/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -3402421465871230006835436355584134098705538358907733807627211416849377/77371252455336267181195264000000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    308800411285720378889885288200144209751476721670807181304057170754028858112046039/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/LHHH/HHHH/HHHH:
  q1=[10779/2097152,2695/524288]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2111/2097152,33/32768]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -1810966248699399306043938940174990274023914423657297352880104755597101/15474250491067253436239052800000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    308421077392765957054835301612583499817336901928205045154963553384589863452505047/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/LHHL/LHHH:
  q1=[2695/524288,10781/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2105/2097152,1053/1048576]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -46954081577584047387914573270268123974616018141564588051022531988674681/1237940039285380274899124224000000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    19302007789674004975589626119510729660053411772061420661745586847723099207503871/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/LHHL/HHHL:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[263/262144,2105/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -20061194115752285670686772586361799665517367352733341528184618872260637/61897001964269013744956211200000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    307346501418755182276808486737785011512706701427506314406051905721479742671765607/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/LHHL/HHHH:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2105/2097152,1053/1048576]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -24583124995329119056993463820421657546983302439371768967917313628096541/61897001964269013744956211200000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    306967167269316973530585986345406846331859304940718040458465134583200985242091623/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/LHHH/LHHL:
  q1=[2695/524288,10781/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[1053/1048576,2107/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -27478533607600127904541593496680670489302082005395777220507195687224549/247588007857076054979824844800000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    19278299413495081148424940729789040334592614832332457322224324706856919454715903/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/LHHH/LHHH:
  q1=[2695/524288,10781/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2107/2097152,527/524288]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -227831254776596168615175154141433525175443416440393184154049424883570809/1237940039285380274899124224000000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    3850918207448646876402043085173330149638108221776750098940612513198147940385587/64903710731685345356631204115251200000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/LHHH/HHHL:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[1053/1048576,2107/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -5821011177762979858236768935345252528260233650482039281530001676786489/12379400392853802748991242240000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    306587833118711997756362847325817476975951479914413870702878363444922227812417639/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/LHHH/HHHH:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2107/2097152,527/524288]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -33626986796209626373257915155275614948470964791848623847382703139768349/61897001964269013744956211200000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    61241699793388050990827813935803380688996645269718761027858318461328694076548731/1038459371706965525706099265844019200000000000000000000000000000000000000000000000
```

All residuals keep the common `alpha` and `h4` intervals displayed in the
input section.

## Carry Forward

These three batch-4 `LLLH` fifth-level residual boxes are now replaced by the
9 sixth-level residuals listed above.  The seven sixth-level residuals
from batch 5, the eleven sixth-level residuals from batch 6, and the
eighteen sixth-level residuals from batch 7 are carried unchanged.  The other
batch-4 residual boxes are unchanged.

```text
LLLH:
  9 fifth-level residual boxes from batch 4 remain unprocessed.
  45 sixth-level residual boxes are now carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7,
    9 new residual boxes listed in this packet.

HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

Next local computation can continue the same q-first treatment on the remaining
`LLLH` fifth-level residuals, or revisit the carried sixth-level residuals if a
shape split becomes preferable.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_8.md
