# Computation / Sketch Diagnostic

Classification: `finite-support-weak-selector-diagnostic`.

This packet follows
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_2.md`
on the remaining R2 frequency-boundary residual.  It tests a finite-support
weak-selector search with `b5=0` on a fixed 64-slab frequency partition.  It is
local first-SD14 transition-band evidence only.  It is not a global proof, not
a counterexample, not a no-selector theorem, not a Farkas certificate, and not
branch exhaustion.

## Input Residual

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[1384447/268435456,2768895/536870912],
q2=[401407/268435456,802815/536870912],
q3=[17301503/17179869184,33/32768],
q5=[69631/67108864,17/16384],
h4=[64569561/10240000000,2017799/320000000].
```

The selector leading coefficient was fixed to `1`, the constant coefficient
was fixed to `0`, and the four free coordinates were the coefficients of
`s^4,s^3,s^2,s`.  The finite support consisted of all nonzero tensor-Bernstein
frequency rows on all four vertices and the 64 slabs
`[j/64,(j+1)/64]`.

```text
nonzero linear inequalities collected: 98048
Bernstein degree: (1,1,1,1,1,1,5)
free coordinates: (b1,b2,b3,b4) in
  s^5 + b1 s^4 + b2 s^3 + b3 s^2 + b4 s.
```

## Starting Point

The nominal weak boundary candidate was

```text
s^5+7520s^4+10010s^3+10010s^2+7299s.
```

Its worst exact row on this finite support is the same active row reported in
`boundary_wspr_2`:

```text
worst row:
  vertex=k2,
  slab=[31/64,1/2],
  index=(1,1,1,1,1,1,2),
  lower =
    -138587680883416553506369833761/281474976710656000000000000000.

row counts on the 98048 inequalities:
  negative=128,
  zero=0,
  positive=97920.
```

## Projection Search

A pure-Python cyclic halfspace projection was run for 80 epochs on the 98048
floating linear inequalities, starting from the nominal point.  This was only
a search heuristic to locate a candidate for exact replay.

The iterates kept improving the raw worst row but remained blocked by the
same active `k2` slab:

```text
epoch 0:
  x ~= (5931.393836274629, 10192.755136209476,
        10416.008748007513, 5665.114434392701)
  raw worst ~= -0.4159747230647064
  scaled worst ~= -0.026427736963239724
  worst row = k2, [31/64,1/2], index (1,1,1,1,1,1,2).

epoch 40:
  x ~= (2504.2274730525405, 9386.900087991811,
        9158.069924462325, 3214.324050026793)
  raw worst ~= -0.12166404923676356
  scaled worst ~= -0.010245693288704307
  worst row = k2, [31/64,1/2], index (1,1,1,1,1,1,2).

epoch 70:
  x ~= (2224.5481722576105, 8349.89875617717,
        8143.560488794197, 2858.4624793889593)
  raw worst ~= -0.10837387423297319
  scaled worst ~= -0.010262950333483345
  worst row = k2, [31/64,1/2], index (1,1,1,1,1,1,2).

final after 80 epochs:
  x ~= (2146.9700901299097, 8062.252962379085,
        7862.153548431113, 2759.752785555466)
  raw worst ~= -0.10468741518861015
  scaled worst ~= -0.010268525780284435
  worst row = k2, [31/64,1/2], index (1,1,1,1,1,1,2).
```

## Exact Replays of Candidate Points

The rounded integer candidate

```text
s^5+2147s^4+8062s^3+7862s^2+2760s
```

has exact finite-support replay:

```text
negative=192,
zero=0,
positive=97856,
worst row:
  vertex=k2,
  slab=[31/64,1/2],
  index=(1,1,1,1,1,1,2),
  lower =
    -294212041563815721724153633/2814749767106560000000000000.
```

The million-denominator rationalized float candidate

```text
(b1,b2,b3,b4)=
(1029774881/479641,
 7267210011/901387,
 2996250993/381098,
 2441423581/884653)
```

has exact finite-support replay:

```text
negative=194,
zero=0,
positive=97854,
worst row:
  vertex=k2,
  slab=[31/64,1/2],
  index=(1,1,1,1,1,1,2),
  lower =
    -1227166351821914794356265361096451388453355944615251/
     11722195543857552220137483970300346368000000000000000.
```

## Diagnostic Conclusion

This finite-support search did not find a weak `b5=0` selector candidate on
the 64-slab Bernstein support.  It also did not produce a Farkas certificate;
therefore it is not an infeasibility proof.

The useful conclusion is route-level:

```text
The all-box weak-selector route remains blocked by the same
k2, [31/64,1/2], index (1,1,1,1,1,1,2) active row.
The next R2 boundary work should either produce a genuine rational LP/Farkas
certificate for a selected finite support, or continue q3/h4 peeling while
carrying the closed endpoint active-row ledger from boundary_wspr_2.
```

FINITE_SUPPORT_WEAK_SELECTOR_DIAGNOSTIC output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_finite_support_lp_1.md
