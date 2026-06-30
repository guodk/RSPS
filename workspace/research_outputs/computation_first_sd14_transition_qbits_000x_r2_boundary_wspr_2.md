# Computation / Sketch Diagnostic

Classification: `restartable-weak-boundary-diagnostic`.

This packet continues the R2 frequency-boundary residual left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_1.md`.
It tests whether the remaining closed upper q3/h4 corner has a replayable
weak-SPR or selector-domain certificate.  It is local first-SD14
transition-band evidence only.  It is not a global proof, not a counterexample,
not a no-selector result, and not branch exhaustion.

## Input Residual

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[1384447/268435456,2768895/536870912],
q2=[401407/268435456,802815/536870912],
q3=[17301503/17179869184,33/32768],
q5=[69631/67108864,17/16384],
h4=[64569561/10240000000,2017799/320000000].
```

The all-vertex `Delta4>0` gate remains the one recorded in the previous
packet:

```text
H lower =
  608019230338762004886005834425292897547706810558413142314078781301945615654062689/4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000.
```

All checks below use exact `Fraction` arithmetic with the Bernstein/frequency
encoding from `tools/rspr_bernstein.py`.  The strict replay uses `>0`.
The weak replay used here accepts Bernstein lower coefficients `>=0` and
records the zero rows.

## Natural `b5=0` Boundary Candidate

The natural weak closure of the previous constant-selector family is

```text
b_7299,0(s)=s^5+7520s^4+10010s^3+10010s^2+7299s.
```

Its own Hurwitz ledger is boundary, not strict:

```text
Delta1 = 7520
Delta2 = 75265190
Delta3 = 340643182300
Delta4 = 2486354587607700
Delta5 = 0
```

Thus `b_7299,0` is a plausible weak-closure numerator but not a strict
`P^5` selector.

A strict replay fails immediately at the frequency origin:

```text
selector=b_7299,0, max_depth=24
failed row: vertex=k1, slab=[0,1/16777216],
index=(0,0,0,0,0,0,0), lower=0.
```

The relevant weak replay is more informative.  On the 64-slab frequency
partition, the exact nonpositive ledger is:

```text
negative row:
  vertex=k2,
  slab=[31/64,1/2],
  Bernstein index=(1,1,1,1,1,1,2),
  lower =
    -138587680883416553506369833761/281474976710656000000000000000
    ~= -0.49236234958775266.

zero rows:
  vertex=k1, slab=[0,1/64], index=(0,0,0,0,0,0,0), lower=0.
  vertex=k2, slab=[0,1/64], index=(0,0,0,0,0,0,0), lower=0.
  vertex=k3, slab=[0,1/64], index=(0,0,0,0,0,0,0), lower=0.
  vertex=k4, slab=[0,1/64], index=(0,0,0,0,0,0,0), lower=0.
```

So the observed `b5 -> 0` trend is real but does not by itself give a weak
domain certificate for the closed residual.  The exact weak obstruction for
this candidate is the simultaneous boundary pattern:

```text
k1,u=0 is active because b5=0,
and k2,u in [31/64,1/2] has a strictly negative Bernstein row.
```

The `k2` row is also hostile to a one-parameter strict perturbation in the
constant term.  With the leading coefficient fixed to `1` and all other
coefficients fixed as in `b_7299,0`, the derivative of the above active
Bernstein row with respect to the constant term `b5` is

```text
-50869056890432637922533831/112589990684262400000000000000
  ~= -0.00045180798560580225.
```

Thus making `b5>0` repairs the `u=0` zero but worsens the already negative
`k2` row unless other selector coefficients are retuned at the same time.

## Strict Constant Selectors Replayed

The earlier strict constant selectors continue to fail on the same `k2`
frequency slab at depth 24:

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100
  failed row: k2, slab=[4121995/8388608,8243991/16777216],
  index=(1,1,1,1,1,1,5),
  lower ~= -0.005348397078.

b_001(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+1/100
  failed row: k2, slab=[4122009/8388608,8244019/16777216],
  index=(1,1,1,1,1,1,5),
  lower ~= -0.003445506626.

b_0001(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000
  failed row: k2, slab=[4122011/8388608,8244023/16777216],
  index=(1,1,1,1,1,1,5),
  lower ~= -0.003360080637.
```

This is consistent with the floating search trend: reducing the constant term
does not remove the interior `k2` activity; it exposes the `u=0` weak boundary
at the same time.

## Active-Row Retuning Attempts

For the negative `b_7299,0` row

```text
A = (vertex=k2, slab=[31/64,1/2],
     index=(1,1,1,1,1,1,2)),
```

the exact single-coordinate changes needed to make only row `A` zero are:

```text
delta b1 ~= -1010.6220614712898
delta b2 ~=  -967.2729576029789
delta b3 ~=  1046.0210187830178
delta b4 ~=  1011.0856641492413
```

Exact 64-slab weak replays of these one-coordinate repairs did not close:

```text
b4 += 1012:
  worst ~= -175.56755622167043,
  vertex=k3, slab=[23/64,3/8],
  index=(1,1,1,1,1,1,1),
  counts=(negative 13, zero 4, positive 239).

b3 += 1047:
  worst ~= -3.0422712889137933,
  vertex=k2, slab=[1/2,33/64],
  index=(1,1,1,1,1,1,1),
  counts=(negative 2, zero 4, positive 250).

b2 -= 968:
  worst ~= -90.56976172269883,
  vertex=k3, slab=[23/64,3/8],
  index=(1,1,1,1,1,1,1),
  counts=(negative 12, zero 4, positive 240).

b1 -= 1011:
  worst ~= -2.8498891955202708,
  vertex=k2, slab=[1/2,33/64],
  index=(1,1,1,1,1,1,1),
  counts=(negative 2, zero 4, positive 250).
```

A two-row exact solve using `(b3,b4)` to zero both row `A` and the migrated
left `k3` row

```text
B = (vertex=k3, slab=[23/64,3/8],
     index=(1,1,1,1,1,1,1))
```

uses

```text
delta b3 =
  1732383930225289952029478942098867220853091848247809936190129/
  2286137185149767107198122078311097847927763331884601422259
  ~= 757.7777665655702,

delta b4 =
  636955333254697102954335926343403715423002961087797684553197/
  2286137185149767107198122078311097847927763331884601422259
  ~= 278.6164091079991.
```

This exact rational selector also did not close the 64-slab weak replay:

```text
worst ~= -3.9363160647334907,
vertex=k3,
slab=[11/32,23/64],
index=(1,1,1,1,1,1,2),
counts=(negative 5, zero 4, positive 247).
```

The nearby integer rounded selector

```text
s^5+7520s^4+10010s^3+10768s^2+7578s
```

has the same qualitative failure:

```text
worst ~= -3.9895007526366975,
vertex=k3,
slab=[11/32,23/64],
index=(1,1,1,1,1,1,2),
counts=(negative 5, zero 4, positive 247).
```

Other exact two-row solves using the right-side `k2` row

```text
C = (vertex=k2, slab=[1/2,33/64],
     index=(1,1,1,1,1,1,1))
```

also left migrated negative rows, with worst values between approximately
`-3.0799` and `-5.7890` in the 64-slab weak replay.

## Diagnostic Conclusion

No replayable weak selector-domain certificate was obtained in this packet.
The natural `b5=0` closed-boundary candidate is exact and restartable, but it
is not a weak certificate because of the negative `k2` Bernstein row above.
The active-row ledger explains the floating behavior:

```text
1. b5 -> 0 creates the unavoidable weak zero at u=0.
2. The same limit still has an interior k2 frequency row active near
   u ~= 0.491.
3. A direct b5>0 strict perturbation worsens that k2 row.
4. One- and two-row coefficient retunings move the failure to neighboring
   k2/k3 slabs instead of producing a margin.
```

Therefore this packet does not support conversion to a strict positive-real
small-box certificate.  A strict bridge would first need either a full weak
nonnegative certificate with an audited perturbation direction, or a direct
strict rational selector with positive Bernstein margins on a smaller open
cover excluding the active boundary point.

## Minimal Restartable Next Steps

1. Build a finite-support rational LP over the normalized selector variables
   `(b1,b2,b3,b4)` with `b5=0`, starting from the active rows
   `A`, `B`, `C`, the migrated `k3` rows on `[11/32,23/64]` and
   `[21/64,11/32]`, and the four `u=0` zero rows.  The first goal is not a
   theorem of infeasibility, but either a rational feasible weak selector or a
   Farkas certificate for this finite support only.

2. If the finite LP is feasible, replay the resulting rational selector on a
   deterministic refinement such as 128 or 256 frequency slabs, then attempt a
   coupled strict lift with `b5=epsilon>0` and exact coefficient retuning.
   The active-row derivative above shows that the strict lift cannot be a
   constant-term perturbation alone.

3. If the LP remains unstable, continue q3/h4 peeling with an exact rule:
   split the closed upper q3/h4 corner, certify lower-side strips by the
   existing strict selectors where possible, and carry the closed endpoint
   separately with the active ledger above.  This avoids treating the
   `b5=0` endpoint as a strict certificate.

RESTARTABLE_BOUNDARY_WSPR_DIAGNOSTIC output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_2.md
