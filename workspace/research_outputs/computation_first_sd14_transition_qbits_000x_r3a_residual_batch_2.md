# Computation Audit

Classification: `restartable-local-computation-packet`.

This is an immediate staged checkpoint for `000x` `R3_A` residual batch 2.
It is written before any successful new exact replay completed in this turn.
It is intentionally conservative: no new fourth-level q-child is promoted,
emptied, or classified here unless an exact checker result is recorded below.

Scope is restricted to the 85 third-level residual boxes produced by
`research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_1.md`,
using the `R3_A` endpoint convention from
`research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md`.
This packet does not process `R2`, `R2_mid_*`, `R2_top_*`, `R3_B*`, or `R3_C*`.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Checker Status

Intended checker: `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
No new successful checker replay was completed before this checkpoint was
written, so the exact new-count table below is zero-progress by design.

Selector intended for promoted positive boxes:

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

Hurwitz rows are to use `k2,Delta4` empty checks and all-vertex `Delta4`
positive checks with degree `(4,2,2,2,2,2,0)`.  Frequency rows are to use the
compactified `hat F(u)` with degree `(1,1,1,1,1,1,5)`.

## Exact Counts In This Checkpoint

No new fourth-level children were successfully checked in batch 2 before this
file was written.

```text
LLLH: 0 third-level residual boxes processed -> 0 q-children:
      0 promoted positive, 0 empty, 0 residual, 0 frequency failures.

HLLL: 0 third-level residual boxes processed -> 0 q-children:
      0 promoted positive, 0 empty, 0 residual, 0 frequency failures.

HLLH: 0 third-level residual boxes processed -> 0 q-children:
      0 promoted positive, 0 empty, 0 residual, 0 frequency failures.

Batch-2 checkpoint subtotal: 0 third-level residual boxes processed -> 0 q-children:
      0 promoted positive, 0 empty, 0 residual, 0 frequency failures.
```

## Promoted Positive Pattern

No new promoted positive boxes are recorded in this checkpoint.

## Hurwitz-Empty Pattern

No new Hurwitz-empty boxes are recorded in this checkpoint.

## Residual Pattern

No new fourth-level residual pattern is recorded in this checkpoint because no
new fourth-level exact replay completed.

The active residual input queue remains exactly the 85 third-level residuals
from batch 1, grouped below.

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

## Representative Exact Blocker Rows Carried Forward

The following rows are carried forward from batch 1 as the exact blockers for
the still-active third-level queue.  They are not new batch-2 fourth-level
blocker rows.

```text
LLLH/HHHL/HHHH:
  blocker lower: k2,Delta4, idx (4,2,2,2,2,2,0),
  -465520948716029668360152958453254046865816102787105060618223277583697/1208925819614629174706176000000000000000000000000000000000000000000000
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

## Remaining Queue

All 85 third-level residual boxes from batch 1 remain to be split and checked
in batch 2.  By parent:

```text
LLLH: 3 remaining third-level residual boxes.
HLLL: 33 remaining third-level residual boxes.
HLLH: 49 remaining third-level residual boxes.

Total remaining in this priority queue: 85 third-level residual boxes.
```

After these are processed, continue with unprocessed `R3_A` second-level
parents with small residual counts.  Do not switch to `R2`, `R2_mid/top`,
`R3_B`, or `R3_C` in this batch.
