# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet processes the first three `000x` `R3_A` `LLLH` fifth-level
residual boxes left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_4.md`.
It uses the same endpoint convention and selector as batches 1, 3, and 4.  It
does not process the remaining 18 `LLLH` fifth-level residuals, `HLLL`,
`HLLH`, unprocessed second-level `R3_A` boxes, `R2`, `R2_mid_*`, `R2_top_*`,
`R3_B*`, `R3_C*`, `100x`, or tail residuals.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

For each sixth-level child, the replay first checked `k2,Delta4` emptiness,
then all-vertex `Delta4` positivity with degree `(4,2,2,2,2,2,0)`, and
finally compactified frequency positivity with degree `(1,1,1,1,1,1,5)` and
`max_depth=16`.

## Input Boxes

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
```

The processed fifth-level boxes are exactly the first three residuals in the
batch-4 `LLLH` ledger.

```text
LLLH/HHHL/HHHH/HHHL/HHHH:
  q1=[5391/1048576,337/65536]
  q2=[1551/1048576,97/65536]
  q3=[1039/1048576,65/65536]
  q5=[1045/1048576,523/524288]

LLLH/HHHL/HHHH/HHHH/HHHL:
  q1=[5391/1048576,337/65536]
  q2=[1551/1048576,97/65536]
  q3=[1039/1048576,65/65536]
  q5=[523/524288,1047/1048576]

LLLH/HHHL/HHHH/HHHH/HHHH:
  q1=[5391/1048576,337/65536]
  q2=[1551/1048576,97/65536]
  q3=[1039/1048576,65/65536]
  q5=[1047/1048576,131/131072]
```

## Split Strategy

Each input fifth-level residual was split once in each q coordinate.  A sixth
label `F in {L,H}^4` means that `q1,q2,q3,q5` use the lower or upper half of
the displayed fifth-level intervals according to the four bits of `F`;
`alpha` and `h4` remain unchanged.

A Hurwitz-only preflight on the first seven `LLLH` fifth-level residuals found
that q-splitting still produces many all-vertex `Delta4>0` children and no
`k2,Delta4` empty child.  Therefore this batch uses the q-first split for the
first three residuals rather than switching to an `h4` or `q5/h4` shape split.
For the completed three inputs, every Hurwitz-positive child passed the
`b_7299` frequency replay; there were no frequency residuals.

## Counts

```text
LLLH/HHHL/HHHH/HHHL/HHHH: 16 sixth-level children:
      14 promoted positive, 0 empty, 2 residual, 0 frequency failures.

LLLH/HHHL/HHHH/HHHH/HHHL: 16 sixth-level children:
      14 promoted positive, 0 empty, 2 residual, 0 frequency failures.

LLLH/HHHL/HHHH/HHHH/HHHH: 16 sixth-level children:
      13 promoted positive, 0 empty, 3 residual, 0 frequency failures.

Batch-5 subtotal: 3 fifth-level boxes -> 48 sixth-level children:
      41 promoted positive, 0 empty, 7 residual, 0 frequency failures.
```

## Promoted Positives

For each group below, all listed sixth-level labels passed all-vertex
`Delta4>0` and compactified frequency positivity with `b_7299`.  The displayed
rows are the exact minimum rows over the promoted labels in that group.

```text
LLLH/HHHL/HHHH/HHHL/HHHH:
  promoted labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over promoted labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    65953968058771769368832048735743299721106724123176663045395839501073027/247588007857076054979824844800000000000000000000000000000000000000000000000
  least frequency row over promoted labels:
    child LHHH, vertex k2, hatF, idx (1,1,1,1,1,1,3),
    slab [503/1024,2013/4096], depth 12, stats (44,24,20,12),
    2126699414274557667710929365532521/151115727451828646838272000000000000000

LLLH/HHHL/HHHH/HHHH/HHHL:
  promoted labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over promoted labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    148892549246660910235708959612782042943935731599637716151390509933388943/1237940039285380274899124224000000000000000000000000000000000000000000000000
  least frequency row over promoted labels:
    child LHHH, vertex k2, hatF, idx (1,1,1,1,1,1,2),
    slab [4025/8192,2013/4096], depth 13, stats (46,25,21,13),
    336162046775702435951445026444109757/19342813113834066795298816000000000000000

LLLH/HHHL/HHHH/HHHH/HHHH:
  promoted labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over promoted labels:
    child LHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    58453903305793536494972628912472398727578865299514916613596166147400847/1237940039285380274899124224000000000000000000000000000000000000000000000000
  least frequency row over promoted labels:
    child HLHH, vertex k2, hatF, idx (1,1,1,1,1,1,3),
    slab [503/1024,2013/4096], depth 12, stats (44,24,20,12),
    1784709615537121740889806894275181/151115727451828646838272000000000000000
```

No Hurwitz-empty sixth-level child was promoted in this batch.

## Residual Ledger

Every residual below remains mixed at the exact `k2,Delta4` gate: the
all-vertex positive lower row is negative at index `(4,2,2,2,2,2,0)`, while the
`k2,Delta4` empty upper row is positive at index `(0,0,0,0,0,0,0)`.

```text
LLLH/HHHL/HHHH/HHHL/HHHH/HHHL:
  q1=[10783/2097152,337/65536]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[1045/1048576,2091/2097152]
  blocker lower:
    -23925845825465950918371898060814723751650203629502276043346361298257/1208925819614629174706176000000000000000000000000000000000000000000000000
  empty upper:
    308927264807930581684336333514173015680545470065562411907130337401098510118411887/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHL/HHHH/HHHL/HHHH/HHHH:
  q1=[10783/2097152,337/65536]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2091/2097152,523/524288]
  blocker lower:
    -22448973172052091632254296854073430074490967892204566591664348911069/241785163922925834941235200000000000000000000000000000000000000000000000
  empty upper:
    308547930411342722250946428334667028653473925150715166625050412493979989918604911/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHL/HHHH/HHHH/HHHL/HHHL:
  q1=[10783/2097152,337/65536]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[523/524288,2093/2097152]
  blocker lower:
    -200563886166714083526899383414387295994273747292543389873297127812433/1208925819614629174706176000000000000000000000000000000000000000000000000
  empty upper:
    61633719202717619157911176905589967490268390339270405106994097517372293943759587/1038459371706965525706099265844019200000000000000000000000000000000000000000000000

LLLH/HHHL/HHHH/HHHH/HHHL/HHHH:
  q1=[10783/2097152,337/65536]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2093/2097152,1047/1048576]
  blocker lower:
    -288882906744826827015255595492875160617106927124063946788272511069521/1208925819614629174706176000000000000000000000000000000000000000000000000
  empty upper:
    307789261614666702300164702094021442074149549702472988636890562679742949518990959/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHL/HHHH/HHHH/HHHH/LHHH:
  q1=[5391/1048576,10783/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2095/2097152,131/131072]
  blocker lower:
    -31984742913252774203437494232732189745816615528607882924198177638587249/1237940039285380274899124224000000000000000000000000000000000000000000000000
  empty upper:
    15444777569794459050332977028459303876269448127518017294473298644355220666162243/259614842926741381426524816461004800000000000000000000000000000000000000000000000

LLLH/HHHL/HHHH/HHHH/HHHH/HHHL:
  q1=[10783/2097152,337/65536]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[1047/1048576,2095/2097152]
  blocker lower:
    -377201927594598688626340120505830744240954378955584503703247894326609/1208925819614629174706176000000000000000000000000000000000000000000000000
  empty upper:
    307409927214578541782772881032881842521896719169078055930810637772624429319183983/5192296858534827628530496329220096000000000000000000000000000000000000000000000000

LLLH/HHHL/HHHH/HHHH/HHHH/HHHH:
  q1=[10783/2097152,337/65536]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2095/2097152,131/131072]
  blocker lower:
    -465520948716029668360152958453254046865816102787105060618223277583697/1208925819614629174706176000000000000000000000000000000000000000000000000
  empty upper:
    307030592813323614237380421344531038794583460096167227416730712865505909119377007/5192296858534827628530496329220096000000000000000000000000000000000000000000000000
```

All seven residuals keep the common `alpha` and `h4` intervals displayed in the
input section.

## Carry Forward

The first three batch-4 `LLLH` fifth-level residual boxes are now replaced by
the seven sixth-level residuals listed above.  The other batch-4 residual boxes
are unchanged.

```text
LLLH:
  18 fifth-level residual boxes from batch 4 remain unprocessed.
  7 new sixth-level residual boxes are listed in this packet.

HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

Next local computation can continue the same q-first treatment on the remaining
`LLLH` fifth-level residuals.  A larger shape certificate may still be useful
for the persistent high-side `k2,Delta4` mixed boundary, but it was not needed
to promote positives in this small batch.

COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_5.md
