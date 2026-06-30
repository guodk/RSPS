# Computation / Sketch Diagnostic

Classification: `finite-support-hard-core-selector-diagnostic`.

This packet follows
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_1.md`.
It attempts a multi-parameter selector retuning on the fifteen peel-3 hard-core
frequency residuals.  It is local first-SD14 transition-band evidence only.  It
is not a global proof, not a counterexample, not a no-selector theorem, not a
Farkas certificate, and not branch exhaustion.

## Finite Support

The support consists of all tensor-Bernstein frequency rows on:

```text
15 peel-3 hard-core residual boxes,
all four accepted vertices,
the coarse active frequency slab [31/64,1/2],
degree (1,1,1,1,1,1,5).
```

The selector leading coefficient is fixed to `1`.  The five free coordinates
are the coefficients of

```text
s^4, s^3, s^2, s, 1.
```

The finite support contains:

```text
nonzero linear inequalities: 23040.
```

## Projection Search

The initial selector was `b_0001`:

```text
s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000.
```

Its worst support row was:

```text
raw worst ~= -0.49236239476855126,
box = P11_q31_h41_q31_h41,
vertex = k2,
slab = [31/64,1/2],
index = (1,1,1,1,1,1,2).
```

A floating cyclic halfspace projection was run for 120 epochs.  It substantially
reduced the finite-support worst row but did not make the support feasible:

```text
epoch 0:
  x ~= (2206.3522406507323, 9880.041320667753,
        11821.887077319188, 3131.3147970341124,
        2190.6734014647677)
  worst ~= -0.003889150996648456,
  same box P11_q31_h41_q31_h41.

epoch 60:
  x ~= (2172.463668300173, 9879.832714273212,
        11832.511283749649, 3106.311700849455,
        2203.1146510477856)
  worst ~= -0.0005205811722472668,
  same box P11_q31_h41_q31_h41.

final after 120 epochs:
  x ~= (2171.671950382586, 9880.480220935215,
        11831.8338171589, 3107.125681890963,
        2203.408429396205)
  worst ~= -0.0005136003959258255,
  box = P11_q31_h41_q31_h41,
  vertex = k2,
  slab = [31/64,1/2],
  index = (1,1,1,1,1,1,0).
```

The projection drifted toward a very large constant coefficient.  Since the
finite support still remained infeasible, no selector-Hurwitz or full-frequency
certificate is claimed from this candidate.

## Exact Candidate Replays on the Finite Support

Rounded integer/rationalized candidates also failed on the same hard box.

```text
rounded candidate:
  x = (2172, 9880, 11832, 3107, 199528350313/90554410)
  support counts:
    negative=1920, zero=0, positive=21120.
  worst =
    -543168570632754928720621987187343/
     1593050027862324674560000000000000000,
  box = P11_q31_h41_q31_h41,
  vertex = k2,
  slab = [31/64,1/2],
  index = (1,1,1,1,1,1,3).

million-denominator rationalization:
  x =
    (1692959444/779565,
     5489970269/555638,
     2368035052/200141,
     2250975843/724456,
     1941438591/881107)
  support counts:
    negative=2880, zero=0, positive=20160.
  worst =
    -546128500858829769610733483507811829815428766458588981897/
     1063333488886014234043880896259239584217432064000000000000000,
  box = P11_q31_h41_q31_h41,
  vertex = k2,
  slab = [31/64,1/2],
  index = (1,1,1,1,1,1,0).

base b_0001 replay:
  support counts:
    negative=1920, zero=0, positive=21120.
  worst =
    -554350774402723104458117257577831/
     1125899906842624000000000000000000,
  box = P11_q31_h41_q31_h41,
  vertex = k2,
  slab = [31/64,1/2],
  index = (1,1,1,1,1,1,2).
```

## Diagnostic Conclusion

This finite-support attempt did not produce a selector certificate.  It also
did not produce a Farkas certificate, so it is not infeasibility evidence for
the original residual.

The useful route-level conclusions are:

```text
1. The hard-core obstruction concentrates at P11_q31_h41_q31_h41.
2. A multi-parameter projection can reduce the active-row defect by roughly
   three orders of magnitude on the coarse support, but the support still
   remains infeasible under the tested projection.
3. The candidate drift toward a very large constant coefficient suggests that
   unconstrained frequency-row fitting is poorly conditioned and should be
   combined with selector-Hurwitz constraints or a true rational LP/Farkas
   formulation.
```

Restartable next step:

```text
Either:
  (a) formulate a bounded rational LP with selector-Hurwitz-side constraints
      and a declared finite support, then seek a feasible point or Farkas
      certificate; or
  (b) isolate P11_q31_h41_q31_h41 further and derive a local active-row
      obstruction/retuning certificate for that single hard box.
```

FINITE_SUPPORT_HARD_CORE_SELECTOR_DIAGNOSTIC output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_2.md
