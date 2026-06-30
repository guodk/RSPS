# Computation Audit

Classification: `restartable-local-computation-packet`.

This is an immediate staged checkpoint for the `000x` `R3_A` residual batch
only.  It starts from the 193 second-level `R3_A` q residual boxes listed in
`research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md`.
It does not process `R2 HHHH_hL/hH`, `R2_mid_*`, `R2_top_*`, `R3_B*`, or
`R3_C*`.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The selector for promoted positive boxes was

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

Hurwitz rows used `k2,Delta4` with degree `(4,2,2,2,2,2,0)`.
Frequency rows used the compactified `hat F(u)` with degree
`(1,1,1,1,1,1,5)`.  In the completed run for the three parents below, every
Hurwitz-positive q-grandchild passed the `b_7299` frequency replay at
`max_depth=16`; there were no frequency residuals.

## Endpoint Convention

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
q1LL=[21/4096,673/131072], q1LH=[673/131072,337/65536],
q1HL=[337/65536,675/131072], q1HH=[675/131072,169/32768]
q2LL=[3/2048,193/131072], q2LH=[193/131072,97/65536],
q2HL=[97/65536,195/131072], q2HH=[195/131072,49/32768]
q3LL=[1/1024,129/131072], q3LH=[129/131072,65/65536],
q3HL=[65/65536,131/131072], q3HH=[131/131072,33/32768]
q5LL=[1/1024,129/131072], q5LH=[129/131072,65/65536],
q5HL=[65/65536,131/131072], q5HH=[131/131072,33/32768]
```

A label `P/C/G` means: start from the second-level box `P/C` from split 4,
then split each q coordinate once more by the bits of `G`.  Thus coordinate
`q_i` uses the lower half of `q_i(P_i C_i)` if `G_i=L`, and the upper half if
`G_i=H`.  The displayed alpha and h4 intervals are unchanged.

## Completed Parent Counts

Only the three small-priority parents were processed in this checkpoint:
`LLLH`, `HLLL`, and `HLLH`.

```text
LLLH: 2 second-level residual boxes -> 32 q-grandchildren:
      29 promoted positive, 0 empty, 3 residual, 0 frequency failures.

HLLL: 5 second-level residual boxes -> 80 q-grandchildren:
      47 promoted positive, 0 empty, 33 residual, 0 frequency failures.

HLLH: 7 second-level residual boxes -> 112 q-grandchildren:
      63 promoted positive, 0 empty, 49 residual, 0 frequency failures.

Batch subtotal: 14 second-level residual boxes split into 224 q-grandchildren:
      139 promoted positive, 0 empty, 85 residual, 0 frequency failures.
```

Relative to the 193 input `R3_A` second-level residual boxes, this packet
leaves 179 input second-level boxes unprocessed and 85 new third-level
q-grandchild residual boxes from the processed parents.

## Promoted Positive Boxes

All boxes in this section are promoted positive with `b_7299`.

```text
LLLH/HHHL: all grandchildren except HHHH.
LLLH/HHHH: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
           HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.

HLLL/LHHL: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH,
           HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
HLLL/LHHH: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH,
           HLLL, HLLH, HLHL, HLHH, HHLL, HHLH.
HLLL/HLHH: all grandchildren except HHHH.
HLLL/HHHL: LLLL, LLLH, HLLL, HLLH.
HLLL/HHHH: LLLL, LLLH, HLLL, HLLH.

HLLH/LHHL: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HHLL.
HLLH/LHHH: LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH.
HLLH/HLHL: all grandchildren except HHHL, HHHH.
HLLH/HLHH: all grandchildren except HHHL, HHHH.
HLLH/HHLH: all grandchildren except HHHL, HHHH.
HLLH/HHHL: LLLL, LLLH.
HLLH/HHHH: LLLL, LLLH.
```

No Hurwitz-empty q-grandchild was promoted in these three parents.

## Residual Pattern

All residuals below are still blocked at the exact Hurwitz-positive gate by
`k2,Delta4`: the Bernstein lower row has negative coefficient at index
`(4,2,2,2,2,2,0)`, while the Bernstein upper row remains positive at index
`(0,0,0,0,0,0,0)`.  Thus these are mixed `Delta4` boxes, not empty boxes.

```text
LLLH/HHHL: HHHH.
LLLH/HHHH: HHHL, HHHH.

HLLL/LHHL: LHHL, LHHH, HHHL, HHHH.
HLLL/LHHH: LHHL, LHHH, HHHL, HHHH.
HLLL/HLHH: HHHH.
HLLL/HHHL: LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
           HLHL, HLHH, HHLL, HHLH, HHHL, HHHH.
HLLL/HHHH: LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
           HLHL, HLHH, HHLL, HHLH, HHHL, HHHH.

HLLH/LHHL: LHHL, LHHH, HLHL, HLHH, HHLH, HHHL, HHHH.
HLLH/LHHH: LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH.
HLLH/HLHL: HHHL, HHHH.
HLLH/HLHH: HHHL, HHHH.
HLLH/HHLH: HHHL, HHHH.
HLLH/HHHL: LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
           HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH.
HLLH/HHHH: LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
           HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH.
```

Representative exact blocker rows:

```text
LLLH/HHHL/HHHH:
  blocker lower: k2,Delta4, idx (4,2,2,2,2,2,0),
  -465520948716029668360152958453254046865816102787105060618223277583697/1208925819614629174706176000000000000000000000000000000000000000000000000
  upper row: idx (0,0,0,0,0,0,0),
  5834876293163680541834630084465286193060950371035360670528211193343424536929319/81129638414606681695789005144064000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHH:
  blocker lower: k2,Delta4, idx (4,2,2,2,2,2,0),
  -375725064720913081758441784939927334600308935218286794251565881939421/241785163922925834941235200000000000000000000000000000000000000000000000
  upper row: idx (0,0,0,0,0,0,0),
  5740042066553663493098440433615200375043290641932228503006792569055045127660583/81129638414606681695789005144064000000000000000000000000000000000000000000000000

HLLL/HHHH/HHHH:
  blocker lower: k2,Delta4, idx (4,2,2,2,2,2,0),
  -3237425971739876872941257554281247077218748962968036719216503652718657/302231454903657293676544000000000000000000000000000000000000000000000000
  upper row: idx (0,0,0,0,0,0,0),
  999447027645127850491993262552944761288354450662908984502048086150651336251059/16225927682921336339157801028812800000000000000000000000000000000000000000000000

HLLH/HHHH/HHHH:
  blocker lower: k2,Delta4, idx (4,2,2,2,2,2,0),
  -788797198824542864111245847567544545567486187091752772064283777218573/60446290980731458735308800000000000000000000000000000000000000000000000
  upper row: idx (0,0,0,0,0,0,0),
  4807564581779354907229221296773868178920041113956030539820046436026078291308927/81129638414606681695789005144064000000000000000000000000000000000000000000000000
```

## Carry Forward

Next local computation should continue q-first from the 85 third-level
residuals above, then return to the unprocessed `R3_A` parents.  The all-16
parents and the other `R3_A` parents were not started in this checkpoint.
