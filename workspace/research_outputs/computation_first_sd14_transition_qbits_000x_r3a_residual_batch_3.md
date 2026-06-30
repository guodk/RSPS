# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet processes the first three `000x` `R3_A` third-level residual boxes
from
`research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_1.md`.
It uses the same endpoint convention and selector as batch 1 and batch 2.  It
does not process `R2`, `R2_mid_*`, `R2_top_*`, `R3_B*`, `R3_C*`, `100x`, or
tail residuals.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

For each fourth-level child, the replay first checked `k2,Delta4` emptiness,
then all-vertex `Delta4` positivity with degree `(4,2,2,2,2,2,0)`, and finally
compactified frequency positivity with degree `(1,1,1,1,1,1,5)` and
`max_depth=16`.

## Input Boxes

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
```

The processed third-level boxes are the first three residuals in the batch-1
queue.

```text
LLLH/HHHL/HHHH:
  q1=[1347/262144,337/65536]
  q2=[387/262144,97/65536]
  q3=[259/262144,65/65536]
  q5=[261/262144,131/131072]

LLLH/HHHH/HHHL:
  q1=[1347/262144,337/65536]
  q2=[387/262144,97/65536]
  q3=[259/262144,65/65536]
  q5=[131/131072,263/262144]

LLLH/HHHH/HHHH:
  q1=[1347/262144,337/65536]
  q2=[387/262144,97/65536]
  q3=[259/262144,65/65536]
  q5=[263/262144,33/32768]
```

## Split Strategy

Each input box was split once in each q coordinate.  A fourth label
`D in {L,H}^4` means that `q1,q2,q3,q5` use the lower or upper half of the
displayed third-level intervals according to the four bits of `D`; `alpha` and
`h4` remain unchanged.

## Counts

```text
LLLH/HHHL/HHHH: 16 fourth-level children:
      14 promoted positive, 0 empty, 2 residual, 0 frequency failures.

LLLH/HHHH/HHHL: 16 fourth-level children:
      14 promoted positive, 0 empty, 2 residual, 0 frequency failures.

LLLH/HHHH/HHHH: 16 fourth-level children:
      13 promoted positive, 0 empty, 3 residual, 0 frequency failures.

Batch-3 subtotal: 3 third-level boxes -> 48 fourth-level children:
      41 promoted positive, 0 empty, 7 residual, 0 frequency failures.
```

## Promoted Positives

For each group below, all listed fourth-level labels passed all-vertex
`Delta4>0` and compactified frequency positivity with `b_7299`.  The displayed
rows are the exact minimum rows over the promoted labels in that group.

```text
LLLH/HHHL/HHHH:
  promoted labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over promoted labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    81383723112173240661374995487066043044715359071773560543972474000192543/77371252455336267181195264000000000000000000000000000000000000000000000000
  least frequency row over promoted labels:
    child LHHL, vertex k2, hatF, idx (1,1,1,1,1,1,2),
    slab [503/1024,1007/2048], depth 11, stats (42,23,19,11),
    626877349944928934459531387679503/9444732965739290427392000000000000000

LLLH/HHHH/HHHL:
  promoted labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over promoted labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    36164446490695995980925235282885434351375122532743536889785975111103519/77371252455336267181195264000000000000000000000000000000000000000000000000
  least frequency row over promoted labels:
    child LLHL, vertex k2, hatF, idx (1,1,1,1,1,1,1),
    slab [503/1024,63/128], depth 10, stats (40,22,18,10),
    18064626907148546226214389328967/295147905179352825856000000000000000

LLLH/HHHH/HHHH:
  promoted labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over promoted labels:
    child LHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    13554807762688968204189666513452713619147082471228525062692725666559007/77371252455336267181195264000000000000000000000000000000000000000000000000
  least frequency row over promoted labels:
    child LHHL, vertex k2, hatF, idx (1,1,1,1,1,1,2),
    slab [4025/8192,2013/4096], depth 13, stats (46,25,21,13),
    155032199656795316071918034433909269/3868562622766813359059763200000000000000
```

No Hurwitz-empty fourth-level child was promoted in this batch.

## Residual Ledger

Every residual below remains mixed at the exact `k2,Delta4` gate: the
all-vertex positive lower row is negative at index `(4,2,2,2,2,2,0)`, while the
`k2,Delta4` empty upper row is positive at index `(0,0,0,0,0,0,0)`.

```text
LLLH/HHHL/HHHH/HHHL:
  blocker lower:
    -22448973172052091632254296854073430074490967892204566591664348911069/241785163922925834941235200000000000000000000000000000000000000000000000
  empty upper:
    21062857970971563054521573953227985628045640818149391299809947980282351196176383/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHL/HHHH/HHHH:
  blocker lower:
    -465520948716029668360152958453254046865816102787105060618223277583697/1208925819614629174706176000000000000000000000000000000000000000000000000
  empty upper:
    4193604820749025894654422488052000746511514318862129456483295031787156572549939/64903710731685345356631204115251200000000000000000000000000000000000000000000000

LLLH/HHHH/HHHL/HHHL:
  blocker lower:
    -818797035918344768522687439587624447375405718113187288278124810612049/1208925819614629174706176000000000000000000000000000000000000000000000000
  empty upper:
    20873190235351928864022012300080817662009073830956007457023002337589214529323007/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHL/HHHH:
  blocker lower:
    -1172073127467205758648874927673478351901223685439269515938026343640401/1208925819614629174706176000000000000000000000000000000000000000000000000000
  empty upper:
    20778356365791961226771273532690427416400147528085471823629529516242646195896319/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/LHHH:
  blocker lower:
    -1810966248699399306043938940174990274023914423657297352880104755597101/15474250491067253436239052800000000000000000000000000000000000000000000000
  empty upper:
    5263731366818451486702627810746641231182642399499988029613999318502432605135911/81129638414606681695789005144064000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL:
  blocker lower:
    -1525349223362612638738715422710815760443270004765351743597927876668753/1208925819614629174706176000000000000000000000000000000000000000000000000000
  empty upper:
    20683522495065226561519896138088832995730792685699040382236056694896077862469631/324518553658426726783156020576256000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHH:
  blocker lower:
    -375725064720913081758441784939927334600308935218286794251565881939421/241785163922925834941235200000000000000000000000000000000000000000000000
  empty upper:
    20588688623171724868267880116276034400001009303796713132842583873549509529042943/324518553658426726783156020576256000000000000000000000000000000000000000000000000
```

## Carry Forward

The first three batch-1 third-level residuals are now replaced by the seven
fourth-level residuals listed above.  The rest of the batch-1 priority queue is
unchanged:

```text
LLLH: 7 fourth-level residuals listed in this packet.
HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.

Mixed-level R3_A residual queue after this packet:
  82 unprocessed third-level residual boxes plus 7 fourth-level residual boxes.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

Next local computation should continue either from these seven fourth-level
LLLH residuals or from the next unprocessed third-level residuals in the HLLL
block.

COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_3.md
