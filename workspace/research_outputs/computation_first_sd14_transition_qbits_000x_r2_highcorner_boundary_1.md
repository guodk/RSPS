# Computation Diagnostic

Classification: `local-boundary-diagnostic`.

This packet diagnoses the R2 highest-corner residuals left by
`research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_5.md`.
It is local first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Inputs

- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_5.md`
- `tools/rspr_bernstein.py`

No network query was used.  The diagnostic used exact `Fraction` arithmetic and
the local Bernstein checker.

## Residuals Diagnosed

Common q box:

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[5407/1048576,169/32768],
q2=[1567/1048576,49/32768],
q3=[1055/1048576,33/32768],
q5=[1087/1048576,17/16384].
```

The two h slices are:

```text
hL=[3941/625000,4035591/640000000],
hH=[4035591/640000000,2017799/320000000].
```

## Exact `k2,Delta4` Endpoint Diagnosis

For `hL`, the tensor-Bernstein lower and upper rows are exactly endpoint
rows:

```text
lower idx (4,2,2,2,2,2,0) =
-1585540964185750865000167536840899449165367412495022001511886950706793/922337203685477580800000000000000000000000000000000000000000000000000000000.

upper idx (0,0,0,0,0,0,0) =
276102275415640564157755027209033867914069721980194255252199379824678360203185599/75557863725914323419136000000000000000000000000000000000000000000000000000000000000.
```

Among the 64 coordinate endpoints, only two are negative:

```text
(alpha high, q1 high, q2 high, q3 high, q5 high, h4 high),
(alpha low,  q1 high, q2 high, q3 high, q5 high, h4 high).
```

The all-high q corner changes sign across the hL slice:

```text
alpha high, all q high, h4 low:
313560756782159140234467082493944662423628690678777836812055449293207/922337203685477580800000000000000000000000000000000000000000000000000000000 > 0.

alpha high, all q high, h4 high:
-1585540964185750865000167536840899449165367412495022001511886950706793/922337203685477580800000000000000000000000000000000000000000000000000000000 < 0.
```

For `hH`, the lower and upper rows are:

```text
lower idx (4,2,2,2,2,2,0) =
-3484642693957250944204086308872691605685271779705281974235829350706793/922337203685477580800000000000000000000000000000000000000000000000000000000.

upper idx (0,0,0,0,0,0,0) =
275946701752530620636744384327962323083969155624422059412039602909223179403185599/75557863725914323419136000000000000000000000000000000000000000000000000000000000000.
```

Among the 64 coordinate endpoints, four are negative; they are exactly the
all-high q endpoints with alpha low/high and h4 low/high.

## Consequence

The repeated q-only split is mathematically expected to keep making local
progress but not to give a conceptually clean terminal certificate quickly:
every round promotes the non-high q children and leaves the single all-high q
child, because the obstruction is concentrated at the all-high q face and high
h side of `k2,Delta4`.

The next useful route is not another blind q-only split.  It is one of:

```text
1. Prove a local sign/shape certificate for k2,Delta4 on this q/h box, then
   cover the sign boundary by a small staircase or h-tail set of rectangles.
2. Split h4 at an exact rational threshold and use q splits only on the high-h
   suffix.
3. If a purely rectangular finite cover is retained, record it as an explicit
   finite q/h staircase certificate rather than as indefinite q-only
   recursion.
```

## Failed/Stopped Explorations

A naive adaptive rectangular classifier using repeated exact Bernstein checks
was started and stopped after it failed to provide a useful finite cover at
small cost.  The first split chose q1 and produced one Hurwitz-positive child
and one mixed child, confirming that directional q splitting is useful.  The
implementation then repeatedly reclassified leaves too expensively and was
terminated without producing a certificate.

This stopped attempt is not negative evidence against a finite cover; it only
shows that the naive classifier was the wrong tool.  A future attempt should
cache substituted Bernstein rows and split directly in Bernstein form.

## Recommended Next Step

Build a specialized local `k2,Delta4` shape checker for this R2 residual:

```text
1. Substitute the current R2 q/h box into k2,Delta4 once.
2. Use exact Bernstein subdivision directly on the cached coefficient tensor.
3. Split only q1,q2,q3,q5,h4; do not split alpha unless the shape rows require
   it.
4. Promote boxes as either k2,Delta4<=0 empty or all-vertex Hurwitz-positive.
5. Only on Hurwitz-positive boxes run the b_7299 frequency replay.
```

This is the smallest blocker where a finite boundary certificate could replace
the current q-only recurrence.

DIAGNOSTIC_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_1.md
