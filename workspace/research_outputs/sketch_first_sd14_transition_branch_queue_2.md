# First-SD14 Transition Branch Queue After B_wide_h And Tail Bisections

Classification: `restartable-branch-queue`.

This is a Sketcher route/obligation sketch, not a proof, not an obstruction,
not Generator-ready, and not Verifier-ready. It records local first-SD14
transition-band coverage after the positive `B_wide_h` direct-`P^5` packet and
the merged-tail Hurwitz-empty bisection packets. It does not edit
`/home/gdk/guodk/RSPR/workspace`.

## Current Local Coverage Classes

Parent first-SD14 universe:

```text
alpha in [4817457/102400000,12043643/256000000],
P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
q1 in [21/4096,85/16384],
q2 in [3/2048,25/16384],
q3 in [1/1024,17/16384],
q5 in [1/1024,17/16384],
0 <= h4 <= 23/1000.
```

The current whole-parent h4 ledger remains:

| h4 range | Local class | Evidence |
|---|---|---|
| `[0,11/2000]` | low positive slab | fixed WSPR seed `x=(125/34,229/51,67/76,5/12)` plus `epsilon=1/1000` lift from the prior low-slab packet |
| `(11/2000,tau)` | transition band | partially covered by the local boxes and q-half tails below |
| `[tau,23/1000]` | high Hurwitz-empty slab | `k2,Delta4<=0` exact Bernstein upper bound |

where

```text
tau = eta_8 = 37320846802807/5368709120000000.
```

New positive box inside the transition band:

```text
B_wide_h:
q1 in [1351/262144,1353/262144],
q2 in [391/262144,393/262144],
q3 in [263/262144,265/262144],
q5 in [263/262144,265/262144],
h4 in [249021/40000000,249041/40000000],
b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
```

Local status: direct-`P^5` positive, with all four accepted vertices Hurwitz
and compactified all-frequency `F_SPR5(t)>0` replayed on the closed box. This
strictly contains the earlier `B_tiny` box, but it is still only a local
subcell.

New q-upper empty box inside the transition band:

```text
q1 in [10827/2097152,85/16384],
q2 in [3147/2097152,25/16384],
q3 in [2123/2097152,17/16384],
q5 in [2123/2097152,17/16384],
h4 in [24903/4000000,55037586898807/8589934592000000].
```

Local status: Hurwitz-empty by exact `k2,Delta4<0` Bernstein upper bound on
the closed box. The nearest tested wider q-collar failed this certificate only;
that failure is not positive evidence.

For q-half tails, bits are ordered `(q1,q2,q3,q5)` with

```text
q1_0=[21/4096,169/32768],     q1_1=[169/32768,85/16384],
q2_0=[3/2048,49/32768],       q2_1=[49/32768,25/16384],
q3_0=[1/1024,33/32768],       q3_1=[33/32768,17/16384],
q5_0=[1/1024,33/32768],       q5_1=[33/32768,17/16384].
```

Updated merged-tail Hurwitz-empty thresholds, each certified on
`[sigma,tau]` by `k2,Delta4<=0`:

| qbits | certified lower threshold `sigma` |
|---|---|
| `0010` | `965160341063795262687/144115188075855872000000` |
| `0011` | `307705930294902904088197/46116860184273879040000000` |
| `0100` | `62089813576786698477139/9223372036854775808000000` |
| `0101` | `61860768229789486672777/9223372036854775808000000` |
| `0110` | `298717228386231481615227/46116860184273879040000000` |
| `0111` | `14878594841416006509823/2305843009213693952000000` |
| `1010` | `75804854878116663815533/11529215046068469760000000` |
| `1011` | `151037008312857341115447/23058430092136939520000000` |
| `1100` | `60963477583484428333503/9223372036854775808000000` |
| `1101` | `30367213714119568958611/4611686018427387904000000` |
| `1110` | `293085571253053794321557/46116860184273879040000000` |
| `1111` | `72985053911527275800097/11529215046068469760000000` |

The qbits `0000,0001,1000,1001` still have no q-half tail certified by the
coarse `k2,Delta4` route.

## Remaining Unresolved Parts

- qbits `0000,0001,1000,1001`: no h4 eighth-slice or merged-tail
  `k2,Delta4` pass is available. Treat these as positive-selector-first
  candidates, not as empty-tail candidates.
- Lower sides below the twelve tail thresholds: for every qbit listed above,
  the region below its `sigma` and above `11/2000` remains unresolved except
  where a separate local box, such as `B_wide_h` or the q-upper empty box,
  explicitly covers it. The first lower bisection rows are certificate failures
  or inconclusive rows only.
- Gaps around but outside `B_wide_h`: the direct selector is certified only on
  the displayed closed box. Immediate q-neighborhoods, h4-neighborhoods,
  asymmetric collars toward q-upper, and adjacent q-half cells are still open
  until fresh Hurwitz and all-frequency replays pass.
- q-upper complement: outside the displayed q-upper collar, including the
  small gap between `B_wide_h` and the q-upper empty lower q faces, no
  q-upper-style empty certificate is recorded.
- Assembly gaps: none of the local packets supplies deterministic overlap
  ownership, a full transition-band checksum, source bridges, or final
  verification.

## Ranked Next Computation Branches

| Rank | Branch | Owner | Needed evidence | Status |
|---|---|---|---|---|
| 1 | Center positive-box enlargement | Computation Auditor | Enlarge `B_wide_h` in q and h4, possibly asymmetrically, with all-four-vertex Hurwitz persistence and exact compactified direct-`P^5` positivity for the current selector or a nearby rational selector | active |
| 2 | `000x/100x` positive selector cells | Computation Auditor | For qbits `0000,0001,1000,1001`, search local direct-`P^5` cells around representative points; empty-tail `k2,Delta4` has no coarse pass there | queued |
| 3 | Lower-bracket empty/positive splits | Computation Auditor | For each of the twelve tail qbits, split below the recorded `sigma`; either extend `k2,Delta4` emptiness by smaller boxes or switch to positive selectors on the lower side | queued |
| 4 | q-upper collar refinement | Computation Auditor | Decide whether the q-upper empty collar can be widened, bridged to tail `1111`, or separated from the center positive box by deterministic subcells | queued |
| 5 | Source theorem or global search | Source Theorem Scout or Synthesis | Only after the local selector/decomposition branches stall, look for a non-circular theorem or global route beyond the known low-order/segment packages | queued-late |

The current route should not ask for a global source-theorem rescue while
`B_wide_h` enlargement, `000x/100x` selector search, and lower-bracket
subdivision remain unattempted.

## Promotion Prerequisites

Before any part of this local branch queue is moved into
`/home/gdk/guodk/RSPR/workspace`:

- Record the exact finite universe: alpha polynomial and isolating interval,
  q-box, q-half convention, h4 thresholds, strict-coordinate map, accepted
  Kharitonov vertices, and closed/open overlap ownership.
- For every positive direct-`P^5` cell, provide one fixed exact-order-five
  numerator, all-four-vertex Hurwitz determinant certificates on the closed
  cell, compactified `F_SPR5(t)>0` certificates on `[0,infty)`, and strict
  checks at `t=0` and infinity.
- For every WSPR-based positive slab, provide the strict common WSPR seed,
  exact WSPR certificate, one common positive epsilon or direct SPR replay,
  and the finite-family WSPR-to-SPR lift preconditions.
- For every Hurwitz-empty cell, identify the failing accepted vertex and the
  exact determinant or coefficient sign certificate on the whole closed cell.
- Provide deterministic non-overlap rules and a checksum for any promoted
  transition-band decomposition.
- Source-audit or cite already accepted packages for Definition 11.1 exact
  `P^5`, accepted Kharitonov vertices, robust-Hurwitz reduction, fixed-`b`
  SPR vertex-to-interval bridge, and any WSPR-to-SPR perturbation theorem.
- Keep endpoint no-common-WSPR, selector-template failure, widened-box
  Bernstein failure, and out-of-domain Hurwitz-boundary evidence non-terminal.
- Require fresh structural and detailed Verifier packets before any local
  certificate is described as proof, obstruction, branch exhaustion, or merged
  workspace coverage.

SKETCH_COMPLETE
