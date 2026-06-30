# Computation Audit

Classification: `restartable-local-computation-packet`.

This is a partial replay packet for `batch9 shard 1/4`: the first seven
carried `000x` `R3_A` `LLLH` sixth-level residual boxes left by batch
9.  It is not the complete batch9 replay.  It has
classified 1 of 7 selected sixth-level
boxes.  Re-running the helper resumes the same deterministic replay
from the source ledger and rewrites this packet.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Input Residual Source

Input residuals come from `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_9.md`.  The helper parses that packet's
residual ledger, asserts exactly 28 source
sixth-level residual boxes, and selects boxes 1
through 7 for `batch9 shard 1/4` before classification.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The one-off replay helper is
`research_outputs/run_r3a_lllh_sixth_batch_5.py`; it only imports the existing checker API, parses the
source residual ledger, and writes this report.

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

For each seventh-level child, the replay first checked `k2,Delta4`
emptiness, then all-vertex `Delta4` positivity with degree
`(4,2,2,2,2,2,0)`, and finally compactified frequency positivity with
degree `(1,1,1,1,1,1,5)` and `max_depth=16`.

## Selected Sixth-Level Residuals

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
```

```text
LLLH/HHHH/HHHH/HHHL/HHHL/LLHL:
  q1=[5391/1048576,10783/2097152]
  q2=[1551/1048576,3103/2097152]
  q3=[2079/2097152,65/65536]
  q5=[263/262144,2105/2097152]

LLLH/HHHH/HHHH/HHHL/HHHL/LLHH:
  q1=[5391/1048576,10783/2097152]
  q2=[1551/1048576,3103/2097152]
  q3=[2079/2097152,65/65536]
  q5=[2105/2097152,1053/1048576]

LLLH/HHHH/HHHH/HHHL/HHHL/LHLH:
  q1=[5391/1048576,10783/2097152]
  q2=[3103/2097152,97/65536]
  q3=[1039/1048576,2079/2097152]
  q5=[2105/2097152,1053/1048576]

LLLH/HHHH/HHHH/HHHL/HHHL/LHHL:
  q1=[5391/1048576,10783/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[263/262144,2105/2097152]

LLLH/HHHH/HHHH/HHHL/HHHL/LHHH:
  q1=[5391/1048576,10783/2097152]
  q2=[3103/2097152,97/65536]
  q3=[2079/2097152,65/65536]
  q5=[2105/2097152,1053/1048576]

LLLH/HHHH/HHHH/HHHL/HHHL/HLHL:
  q1=[10783/2097152,337/65536]
  q2=[1551/1048576,3103/2097152]
  q3=[2079/2097152,65/65536]
  q5=[263/262144,2105/2097152]

LLLH/HHHH/HHHH/HHHL/HHHL/HLHH:
  q1=[10783/2097152,337/65536]
  q2=[1551/1048576,3103/2097152]
  q3=[2079/2097152,65/65536]
  q5=[2105/2097152,1053/1048576]
```

## Split Strategy

Each selected sixth-level residual was split once in each q coordinate.
A seventh-level label `F in {L,H}^4` means that `q1,q2,q3,q5` use the
lower or upper half of the displayed sixth-level intervals according
to the four bits of `F`; `alpha` and `h4` remain unchanged.

## Classification Counts

```text
LLLH/HHHH/HHHH/HHHL/HHHL/LLHL: 16 seventh-level children:
      14 positive, 0 Hurwitz-empty, 0 frequency residual, 2 mixed residual.

LLLH/HHHH/HHHH/HHHL/HHHL/LLHH: pending.

LLLH/HHHH/HHHH/HHHL/HHHL/LHLH: pending.

LLLH/HHHH/HHHH/HHHL/HHHL/LHHL: pending.

LLLH/HHHH/HHHH/HHHL/HHHL/LHHH: pending.

LLLH/HHHH/HHHH/HHHL/HHHL/HLHL: pending.

LLLH/HHHH/HHHH/HHHL/HHHL/HLHH: pending.

Sixth-batch-5 batch9 shard 1/4 partial subtotal: 1 of 7 sixth-level boxes -> 16 classified seventh-level children:
      14 positive, 0 Hurwitz-empty, 0 frequency residual, 2 mixed residual.
```

## Positive Children

For each completed group below, all listed seventh-level labels passed
all-vertex `Delta4>0` and compactified frequency positivity with
`b_7299`.  The displayed rows are the exact minimum rows over the
positive labels in that group.

```text
LLLH/HHHH/HHHH/HHHL/HHHL/LLHL:
  positive seventh-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
  least Hurwitz row over positive labels:
    child LHHH, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    706612223654794825990133771072249922296825016506881057808291035624688711/4951760157141521099596496896000000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HLHH, vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [503/1024,2013/4096], depth 12, stats (44,24,20,12),
    3322661132132554316276920521694941/151115727451828646838272000000000000000
```

## Empty Ledger

No Hurwitz-empty seventh-level child was classified in this batch.

## Residual Ledger

Every residual below remains mixed at the exact `k2,Delta4` gate unless
explicitly marked as a frequency residual.

```text
LLLH/HHHH/HHHH/HHHL/HHHL/LLHL/HHHL:
  q1=[21565/4194304,10783/2097152]
  q2=[6205/4194304,3103/2097152]
  q3=[4159/4194304,65/65536]
  q5=[263/262144,4209/4194304]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -96366453286670301626662910318857797450173596793820910632478206588797/247588007857076054979824844800000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    1217137579408139343057888566726875133639416296792664798346670055486007511255706919/20769187434139310514121985316880384000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH/HHHL/HHHL/LLHL/HHHH:
  q1=[21565/4194304,10783/2097152]
  q2=[6205/4194304,3103/2097152]
  q3=[4159/4194304,65/65536]
  q5=[4209/4194304,2105/2097152]
  blocker lower:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    -45701220487896861771727928065192330610126134163239537778491988268118897/1237940039285380274899124224000000000000000000000000000000000000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    243275782026636735910314139056691986513721338772127042864583660666518585473989691/4153837486827862102824397063376076800000000000000000000000000000000000000000000000
```

All residuals keep the common `alpha` and `h4` intervals displayed in
the input section.

## Carry Forward

This partial packet does not replace the batch9 shard 1/4 sixth-level
residual set.  Completed seventh-level residuals are listed above, and
the remaining 6 shard source boxes are still pending in this
same replay.  The other twenty-one batch-9 source boxes remain outside
this shard.

```text
completed sixth-level boxes: 1
pending sixth-level boxes: 6
classified seventh-level children: 16
current residual children: 2
```

COMPUTATION_PARTIAL output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5.md
