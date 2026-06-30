# First-SD14 Transition Branch Queue After WSPR-Region-First Pivot

Classification: `restartable-branch-queue`.

This is a Sketcher route/obligation sketch, not a proof, not an obstruction,
not Generator-ready, and not Verifier-ready. It records local first-SD14
coverage after the WSPR-region-first pivot and ranks next owners for the
remaining transition band. It does not create lemma directories and does not
edit `/home/gdk/guodk/RSPR/workspace`.

## Inputs Read

- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/source_theorem_wspr_region_first_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/sketch_wspr_region_first_route_plan_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_2.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_fixed_seed_transition_refine_1.md`
- Endpoint diagnostic audits used only for obstruction hygiene:
  `computation_high_h4_corner_hurwitz_endpoint_audit_1.md`,
  `computation_wspr_high_h4_corner_farkas_1.md`, and
  `computation_direct_p5_high_h4_corner_farkas_1.md`.

## Accepted Target Reading

Original-problem level target: for every robustly Hurwitz stable monic
fifth-order interval family `K`, there must exist one fixed real exact-order
five numerator `b(s) in P^5`, depending on `K` but independent of
`a(s) in K`, such that `b(s)/a(s)` is Definition 11.1 SPR for every
`a(s) in K`.

Progress means a verified local certificate, source package, or decomposition
that closes a declared subcell of the endpoint/Routh-ratio domain, supplies a
common WSPR seed plus SPR lift, supplies a direct common `P^5` selector, or
proves local Hurwitz emptiness. Local progress is not a proof unless it is
embedded in a complete exact cover with source bridges and final verification.

A proof would require either a universal argument or a finite exact cover of
the robust-Hurwitz endpoint domain. Each covered positive cell must provide
one admissible fixed `P^5` numerator for the four accepted Kharitonov vertices,
then pass the fixed-`b` Kharitonov SPR bridge back to the interval family.

An obstruction would require one explicit interval family satisfying the
robust Hurwitz hypothesis, plus an exact proof that no admissible fixed
`b(s) in P^5` works. Empty common monic WSPR alone, failure of a selector
template, or evidence at a non-Hurwitz endpoint is not a target obstruction.

## Current First-SD14 Ledger

First SD14 child universe:

```text
q1 in [21/4096,85/16384],
q2 in [3/2048,25/16384],
q3 in [1/1024,17/16384],
q5 in [1/1024,17/16384],
0 <= h4 <= H,  H=23/1000.
```

With

```text
tau = 37320846802807/5368709120000000,
```

the current h4 ledger is:

| h4 interval | Status | Evidence | Promotion caveat |
|---|---|---|---|
| `[0,11/2000]` | local positive slab | fixed WSPR seed `x=(125/34,229/51,67/76,5/12)` plus `epsilon=1/1000` lift passes exact compactified Bernstein replay | needs standalone Hurwitz persistence on the enlarged slab, source bridges, and final verification before workspace promotion |
| `(11/2000,tau)` | open transition band | fixed seed and tested small-epsilon lifts fail above `11/2000`; point probes show mixed behavior | next branch owner must decompose jointly in `q` and `h4` or find new selectors |
| `[tau,23/1000]` | local Hurwitz-empty slab | `k2,Delta4<=0` certified by exact rational tensor Bernstein upper bound | local bookkeeping only; not a target obstruction |

The previous high threshold `[279/40000,23/1000]` is superseded by the refined
certified high slab `[tau,23/1000]`.

## High-Corner Diagnostic Is Not A Target Obstruction

The high-corner endpoint

```text
q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384,
h4=23/1000
```

has endpoint-only no-common-WSPR and no-common-normalized-direct-`P^5`
finite-frequency Farkas certificates. Those packets are diagnostic only. The
endpoint Hurwitz audit proves that the accepted vertex `k2` fails the Hurwitz
check, with `Delta4(k2)<0` and in fact `Delta4(k2)<-3` under the accepted
alpha isolation. Hence the endpoint family is outside the robust-Hurwitz
hypothesis of the original target. Evidence outside the target hypothesis
cannot refute the target theorem.

Separately, empty common monic WSPR is not a no-common-`P^5` obstruction even
inside the robust-Hurwitz domain, because WSPR-region-first is only a sufficient
route to SPR after a perturbation lift.

## Ranked Next Branches

1. Low-slab Hurwitz audit.
   Owner: Computation Auditor.
   Goal: replay all four accepted-vertex coefficient and Hurwitz determinant
   signs on the closed slab `[0,11/2000]` over the full first-SD14 q-box. This
   is the smallest missing prerequisite for promoting the positive low slab.

2. Joint `q/h4` decomposition of the transition band.
   Owner: Computation Auditor.
   Goal: split `(11/2000,tau)` using both h4 and the q-coordinates, with
   deterministic overlap ownership. The point probe at the same h4 level found
   one q-upper Hurwitz-empty point and one q-mid direct-`P^5` positive point,
   so an h4-only classification is unlikely to be the right next unit.

3. Direct `P^5` selector neighborhoods.
   Owner: Computation Auditor.
   Goal: use the point selector
   `s^5+7530s^4+10000s^3+10000s^2+7293s+9/100` as a seed for exact
   neighborhood/subcell certificates, or find nearby rational selectors.
   Required certificates are robust Hurwitz, strict all-frequency SPR
   positivity, endpoint/infinity checks, and cell checksum data.

4. WSPR region intersection with variable selector.
   Owner: Computation Auditor, with Source Theorem Scout only for new theorem
   inputs.
   Goal: replace the failed fixed WSPR seed by a variable monic WSPR selector
   over transition subcells, then use the sourced finite-family
   WSPR-to-SPR lift. Empty WSPR on a subcell should be recorded only as failure
   of this sufficient branch unless upgraded to a no-common-`P^5` certificate
   inside a robust-Hurwitz cell.

5. Global source theorem search.
   Owner: Source Theorem Scout.
   Goal: only after local selector/decomposition branches stall, search for a
   non-circular theorem giving four-way quintic WSPR-region intersection,
   common direct `P^5` selector existence, or a valid reduction beyond the
   known fourth-order and two-polynomial segment results. This is ranked last
   because the current source package already says the universal fifth-order
   interval theorem is not supplied by the known low-order theory.

## Obligations Before Promotion Into `/home/gdk/guodk/RSPR/workspace`

- Record the exact first-SD14 finite universe: alpha polynomial and isolating
  interval, q-box, h-coordinate map, accepted Kharitonov vertices, and endpoint
  ownership conventions.
- For every positive cell, provide exact robust Hurwitz certificates for all
  four accepted vertices on the whole closed cell.
- For every direct `P^5` positive cell, provide one fixed exact-order-five
  numerator and exact `F_SPR5(t)>0` certificates on `[0,infty)`, including
  `t=0` and infinity.
- For every WSPR-based positive cell, provide a strict common monic WSPR seed,
  an exact WSPR certificate on `[0,infty)`, one common positive epsilon or a
  direct exact SPR replay, and the finite-family lift preconditions.
- For every Hurwitz-empty cell, identify the failing accepted vertex and
  determinant or coefficient sign certificate on the whole closed cell.
- Provide deterministic open/closed overlap rules and a checksum for any
  decomposition promoted as coverage.
- Source-audit or cite already accepted packages for Definition 11.1 exact
  `P^5`, accepted Kharitonov vertices, robust-Hurwitz reduction, fixed-`b`
  SPR vertex-to-interval bridge, and any WSPR-to-SPR perturbation theorem used.
- Do not promote endpoint no-common-WSPR, endpoint no-common-`P^5`, fixed-seed
  failure, or out-of-domain high-corner evidence as a target obstruction.
- Require fresh structural and detailed Verifier packets before any local
  certificate is merged, and before any branch is described as proof,
  obstruction, or branch exhaustion.

SKETCH_COMPLETE
