# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet processes the next three `000x` `R3_A` `LLLH` fifth-level
residual boxes left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_4.md`,
immediately after the three boxes processed in batch 9.  Batch 9 carried
six unprocessed fifth-level residual boxes; this packet processes only the
next three of those six.  It uses the same endpoint convention and selector
as batches 1, 3, 4, 5, 6, 7, 8, and 9.  It does not process the seven
sixth-level residuals left by batch 5, the eleven sixth-level residuals
left by batch 6, the eighteen sixth-level residuals left by batch 7, the
nine sixth-level residuals left by batch 8, the twenty-eight sixth-level
residuals left by batch 9, the remaining 3 `LLLH` fifth-level residuals,
`HLLL`, `HLLH`, unprocessed second-level `R3_A` boxes, `R2`, `R2_mid_*`,
`R2_top_*`, `R3_B*`, `R3_C*`, `100x`, or tail residuals.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The replay imported the existing checker API and kept all cache state inside
the RSPR workspace.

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
batch 9 in the batch-4 `LLLH` ledger.

```text
LLLH/HHHH/HHHH/HHHH/LHHH:
  q1=[2695/524288,5391/1048576]
  q2=[1551/1048576,97/65536]
  q3=[1039/1048576,65/65536]
  q5=[1055/1048576,33/32768]

LLLH/HHHH/HHHH/HHHH/HLHL:
  q1=[5391/1048576,337/65536]
  q2=[775/524288,1551/1048576]
  q3=[1039/1048576,65/65536]
  q5=[527/524288,1055/1048576]

LLLH/HHHH/HHHH/HHHH/HLHH:
  q1=[5391/1048576,337/65536]
  q2=[775/524288,1551/1048576]
  q3=[1039/1048576,65/65536]
  q5=[1055/1048576,33/32768]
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
LLLH/HHHH/HHHH/HHHH/LHHH: 16 sixth-level children:
      8 selector-positive, 0 Hurwitz-empty, 8 residual, 0 frequency failures.

LLLH/HHHH/HHHH/HHHH/HLHL: 16 sixth-level children:
      14 selector-positive, 0 Hurwitz-empty, 2 residual, 0 frequency failures.

LLLH/HHHH/HHHH/HHHH/HLHH: 16 sixth-level children:
      14 selector-positive, 0 Hurwitz-empty, 2 residual, 0 frequency failures.

Batch-10 subtotal: 3 fifth-level boxes -> 48 sixth-level children:
      36 selector-positive, 0 Hurwitz-empty, 12 residual, 0 frequency failures.
```

## Selector-Positive Children

For each group below, all listed sixth-level labels passed all-vertex
`Delta4>0` and compactified frequency positivity with `b_7299`.  The displayed
rows are the exact minimum rows over the selector-positive labels in that group.

```text
LLLH/HHHH/HHHH/HHHH/LHHH:
  selector-positive labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH.
  least Hurwitz row over selector-positive labels:
    child LLHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    42128885838912574320035196057175974870169281243536778348991908610168603/247588007857076054979824844800000000000000000000000000000000000000000000000
  least frequency row over selector-positive labels:
    child LLHL, vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [503/1024,2013/4096], depth 12, stats (44,24,20,12),
    628876531783990675240015525433181/151115727451828646838272000000000000000

LLLH/HHHH/HHHH/HHHH/HLHL:
  selector-positive labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over selector-positive labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    483736559716883206410664490357061670646734071662453136764567126032127/1980704062856608439838598758400000000000000000000000000000000000000000000
  least frequency row over selector-positive labels:
    child LHHH, vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [503/1024,2013/4096], depth 12, stats (44,24,20,12),
    672164427630931770302156843789841/151115727451828646838272000000000000000

LLLH/HHHH/HHHH/HHHH/HLHH:
  selector-positive labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over selector-positive labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    38866412210680883444186099306634596264651954784786934052361136195123/396140812571321687967719751680000000000000000000000000000000000000000000
  least frequency row over selector-positive labels:
    child LHHH, vertex k2, hatF, idx (1,1,1,1,1,1,2), slab [4025/8192,2013/4096], depth 13, stats (46,25,21,13),
    157866352859002884017273088438807877/19342813113834066795298816000000000000000
```

## Empty Ledger

No Hurwitz-empty sixth-level child was classified in this batch.

## Residual Ledger

Every residual below remains mixed at the exact `k2,Delta4` gate unless
explicitly marked as a frequency residual: the all-vertex positive lower
row is nonpositive, while the `k2,Delta4` empty upper row is positive.

```text
LLLH/HHHH/HHHH/HHHH/LHHH/LHHL:
  q1=[2695/524288,10781/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[1055/1048576,2111/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -499147016661456377638619468784893708904474122848636078308589764225915001/1237940039285380274899124224000000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    19183465908050156447265800028895280423336659236219169084139276143392200443564031/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/LHHH/LHHH:
  q1=[2695/524288,10781/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2111/2097152,33/32768]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -117917120902553530912356365044500731732312317474810075272020642134672613/247588007857076054979824844800000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    19159757531506617923850915068170089793169478377891488304618014002526020690776063/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/LHHH/HLHL:
  q1=[10781/2097152,5391/1048576]
  q2=[1551/1048576,3103/2097152]
  q3=[2079/2097152,65/65536]
  q5=[1055/1048576,2111/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -7181260942636234385450854655929041582611064753899202649153614335354909/61897001964269013744956211200000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    493482626047954489617395164885961581436305942321617975662921420105007181982807/8307674973655724205648794126752153600000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/LHHH/HLHH:
  q1=[10781/2097152,5391/1048576]
  q2=[1551/1048576,3103/2097152]
  q3=[2079/2097152,65/65536]
  q5=[2111/2097152,33/32768]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -2340639657640217650165201290203877475073089711994060017758376020732217/12379400392853802748991242240000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    492875690541002985214837934746876503828125485858482505933117903918528046951511/8307674973655724205648794126752153600000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/LHHH/HHLL:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[1039/1048576,2079/2097152]
  q5=[1055/1048576,2111/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -872059705169394598823690173301454753058849932307577024885198580076061/61897001964269013744956211200000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    308955978820859182691094144282324531403918768659486318074466453579185865972121703/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/LHHH/HHLH:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[1039/1048576,2079/2097152]
  q5=[2111/2097152,33/32768]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -1078798023896007149593515572796314166775040391974736282291898667182393/12379400392853802748991242240000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    308576644710450352949561131694161934521830069974523566063173344472779108542447719/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/LHHH/HHHL:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[1055/1048576,2111/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -47192779601847488706782264324392155147091938768563906166580787407276061/61897001964269013744956211200000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    305070496504624424379463904975347957801715894414038233600531278891807198093721703/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/LHHH/HHHH:
  q1=[10781/2097152,5391/1048576]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2111/2097152,33/32768]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -10342942112975600636078218658384099261133891642720466721262696432622393/12379400392853802748991242240000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    304691162348185613465237572819702567570505926690154584804944507753528440664047719/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/HLHL/HHHL:
  q1=[10783/2097152,337/65536]
  q2=[3101/2097152,1551/1048576]
  q3=[2079/2097152,65/65536]
  q5=[527/524288,2109/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -81147559378361917052287106354517161527507167698555042684260663201/1934281311383406679529881600000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    308811539661668266322459587427088770085869831264783783947822804143982881656299119/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/HLHL/HHHH:
  q1=[10783/2097152,337/65536]
  q2=[3101/2097152,1551/1048576]
  q3=[2079/2097152,65/65536]
  q5=[2109/2097152,1055/1048576]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -222458398166557603025322760145388187238643571921994982002087028769/1934281311383406679529881600000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    308432204173265913834837543543547220203240937775365534464811146905170178617400943/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/HLHH/HHHL:
  q1=[10783/2097152,337/65536]
  q2=[3101/2097152,1551/1048576]
  q3=[2079/2097152,65/65536]
  q5=[1055/1048576,2111/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -363769237389407877994723714631407563351402811345434921319913394337/1934281311383406679529881600000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    308052868683696794319214861032794466145551615746431389173799489666357475578502767/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH/HLHH/HHHH:
  q1=[10783/2097152,337/65536]
  q2=[3101/2097152,1551/1048576]
  q3=[2079/2097152,65/65536]
  q5=[2111/2097152,33/32768]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -101016015409382548392097993962515057973156977193774972127547951981/386856262276681335905976320000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    307673533192960907775591539894830507912801865177981348074787832427544772539604591/5192296858534827628530496329220096000000000000000000000000000000000000000000000000
```

All residuals keep the common `alpha` and `h4` intervals displayed in the
input section.

## Carry Forward

These three batch-4 `LLLH` fifth-level residual boxes are now replaced by the
12 sixth-level residuals listed above.  The seven sixth-level residuals
from batch 5, the eleven sixth-level residuals from batch 6, the eighteen
sixth-level residuals from batch 7, the nine sixth-level residuals from
batch 8, and the twenty-eight sixth-level residuals from batch 9 are carried
unchanged.  The other batch-4 residual boxes are unchanged.

```text
LLLH:
  3 fifth-level residual boxes from batch 4 remain unprocessed.
  85 sixth-level residual boxes are now carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7,
    9 from batch 8,
    28 from batch 9,
    12 new residual boxes listed in this packet.

HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

Next local computation can continue the same q-first treatment on the remaining
three `LLLH` fifth-level residuals, or revisit the carried sixth-level residuals
if a shape split becomes preferable.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_10.md
