# HB Slot To Numerator Bridge Plan

## Inputs Read
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/fifth_order_vertex_bridge_plan_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/regulator_after_bridge_hb_1.md`
- `routes/source_theorem_packet_1.md`
- `routes/counterexample_search_1.md`

No local `memory.md` was found under `/home/gdk/data/RSPR/workspace`.

## Decision

The HB route should target common WSPR first, not direct common `P^5` SPR first.

Reason: the Hermite-Biehler sidecar supplies root-slot information for the
denominator even/odd pieces

```text
E_i(t)=a_{1i}t^2-a_{3i}t+a_{5i},
O_i(t)=t^2-a_{2i}t+a_{4i}.
```

The WSPR numerator chart has the matching decomposition

```text
c(s)=s^4+x1s^3+x2s^2+x3s+x4,
C(t)=t^2-x2t+x4,
L(t)=x3-x1t,
c(j omega)=C(t)+j omega L(t),
```

and the exact WSPR condition for vertex `i` is

```text
F_WSPR5_i(t)=C(t)E_i(t)+tL(t)O_i(t)>0 for all t>=0.
```

The direct `P^5` SPR variables have the larger affine inequality package
`F_SPR5_i(t)>0`; the HB slot theorem does not currently provide a natural
direct parameterization of those six numerator coefficients. Direct `P^5`
SPR remains the right fallback for obstruction computation, but not the first
HB-positive bridge target.

This WSPR-first choice is non-terminal. It can support the accepted target
only after a simultaneous WSPR-to-SPR lift gives one common exact `P^5`
numerator for the four vertices, followed by the fixed-numerator
vertex-to-interval bridge.

## Exact Bridge Obligation

Let the four accepted Kharitonov vertices be

```text
a_i(s)=s^5+a_{1i}s^4+a_{2i}s^3+a_{3i}s^2+a_{4i}s+a_{5i},
i=1,2,3,4.
```

For each vertex define `E_i,O_i` as above, and write their positive roots as

```text
E_i(t)=a_{1i}(t-e_{i1})(t-e_{i2}),
O_i(t)=(t-o_{i1})(t-o_{i2}),
0<e_{i1}<o_{i1}<e_{i2}<o_{i2}.
```

The HB source packet supports the global root-slot separation

```text
max_i e_{i1} < min_i o_{i1},
max_i o_{i1} < min_i e_{i2},
max_i e_{i2} < min_i o_{i2}.
```

The missing bridge is:

```text
From these global slot inequalities, construct one real tuple
(x1,x2,x3,x4) such that, for every i=1,2,3,4,

F_WSPR5_i(t)
  = (a_{1i}-x1)t^4
    + (x3-a_{1i}x2+a_{2i}x1-a_{3i})t^3
    + (a_{1i}x4-a_{2i}x3+a_{3i}x2-a_{4i}x1+a_{5i})t^2
    + (-a_{3i}x4+a_{4i}x3-a_{5i}x2)t
    + a_{5i}x4
  > 0

for all t>=0.
```

Equivalently, construct one monic quartic `c(s)` such that
`c(s)/a_i(s)` is WSPR for all four vertices. This is not the final target.
The final target additionally needs one common perturbation to an exact
quintic numerator `b(s) in P^5` with

```text
F_SPR5_i(t)>0 for all t>=0 and all i=1,2,3,4.
```

## Conditional HB-WSPR Template

A plausible non-terminal template is available, but its central inequality is
open.

Choose slot parameters

```text
max_i e_{i1} < r1 < min_i o_{i1},
max_i o_{i1} < r2 < min_i e_{i2},
max_i e_{i2} < r3 < min_i o_{i2},
lambda > 0.
```

Set

```text
C(t)=(t-r1)(t-r3)=t^2-(r1+r3)t+r1r3,
L(t)=lambda(r2-t),
x1=lambda,
x2=r1+r3,
x3=lambda r2,
x4=r1r3.
```

Then the proposed WSPR numerator is

```text
c(s)=s^4+lambda s^3+(r1+r3)s^2+lambda r2 s+r1r3.
```

The exact open inequality is

```text
C(t)E_i(t)+tL(t)O_i(t)>0
for all t>=0 and i=1,2,3,4,
```

possibly with the additional leading-coefficient condition
`0<lambda<min_i a_{1i}`. The slot placement gives the intended sign pattern,
but it does not by itself prove the needed dominance in intervals where
`C(t)E_i(t)` and `tL(t)O_i(t)` have opposite signs. No current artifact
supplies the required uniform choice of `lambda` or the required positivity
certificate.

## Conditional DAG

This is a restartable conditional DAG only. It is not generator-ready because
the central node `core:slot_template_WSPR_positivity` is unsourced and
unaudited.

```text
src:def_WSPR5_and_SPR5
src:kharitonov_vertices_and_stability
src:HB_quintic_even_odd
    -> hb:global_slot_separation

hb:global_slot_separation
cmp:WSPR5_encoding
    -> tpl:slot_root_WSPR_template
    -> core:slot_template_WSPR_positivity       [OPEN]

core:slot_template_WSPR_positivity
src:WSPR_to_SPR_perturbation
cmp:SPR5_encoding
    -> lift:simultaneous_WSPR_to_SPR
    -> bridge:four_vertices_to_interval
    -> thm:main_positive_target
```

### `src:def_WSPR5_and_SPR5`
- Supplies Definition 11.1 and Definition 11.2 conventions.
- Source: `sketch/target_contract.md`, `routes/source_theorem_packet_1.md`.
- Required audit: `P^5` is exact order for SPR; WSPR uses `P^4`; no monicity is
  imposed on terminal SPR except valid positive scaling after `b0>0`.

### `src:kharitonov_vertices_and_stability`
- Supplies the four quintic Kharitonov vertices and robust-Hurwitz reduction.
- Source: `sketch/target_contract.md`, `routes/source_theorem_packet_1.md`.
- Required audit: exact fifth-order vertex sign pattern before terminal use.

### `src:HB_quintic_even_odd`
- Supplies Hermite-Biehler for monic quintics in the `t=omega^2` convention.
- Source: `routes/source_theorem_hb_interlacer_1.md`.

### `hb:global_slot_separation`
- Statement: robust stability of the interval family implies the strict global
  root-slot inequalities for the four vertex pairs `(E_i,O_i)`.
- Source dependencies: Hermite-Biehler plus compactness/strictness as recorded
  in `routes/source_theorem_hb_interlacer_1.md`.
- Status: usable as denominator geometry.

### `tpl:slot_root_WSPR_template`
- Statement: define `r1,r2,r3,lambda`, `C`, `L`, and `c(s)` as above.
- Dependencies: `hb:global_slot_separation`.
- Status: a precise construction template, not a proof of WSPR.

### `core:slot_template_WSPR_positivity`
- Statement needed:
  for all robustly stable fifth-order interval families, the template admits
  choices of `r1,r2,r3,lambda` such that
  `C(t)E_i(t)+tL(t)O_i(t)>0` on `[0,infty)` for all four vertices.
- Status: blocked. This is the missing HB-slot-to-numerator bridge.
- Non-circularity issue: stated without proof or exact certificate, this is
  essentially a common-WSPR existence theorem under renamed slot variables.

### `lift:simultaneous_WSPR_to_SPR`
- Conditional statement:
  if one common WSPR numerator `c(s)` works for the four vertices with strict
  margins, choose one monic quintic direction
  `alpha(s)=s^5+alpha1s^4+...+alpha5`; by source Theorem 11.4, each vertex
  admits a small positive perturbation
  `b(s)=c(s)+epsilon alpha(s)` into its SPR region. Since there are finitely
  many vertices, one `epsilon>0` smaller than the four admissible bounds gives
  one common exact `P^5` numerator.
- Source dependency: Theorem 11.4 as summarized in
  `routes/source_theorem_packet_1.md`.
- Computation sidecar: exact `F_SPR5` positivity or exact perturbation bounds
  for the selected `alpha` and `epsilon`.
- Status: plausible conditional bridge, but only after common WSPR is proved.

### `bridge:four_vertices_to_interval`
- Statement: after one common `P^5` SPR numerator is obtained for the four
  vertices, source Lemma 11.4 gives the same numerator for all denominators in
  `K`.
- Source dependency: `routes/source_theorem_packet_1.md`.
- Status: conditional on a common SPR numerator.

## Required Computation Sidecars

If the HB route is resumed, the smallest sidecar specific to this template is
not a generic proof Generator task. It is an exact symbolic audit of
`core:slot_template_WSPR_positivity`:

- Prove or refute the semialgebraic implication from the slot inequalities to
  the existence of `r1,r2,r3,lambda` satisfying the four strict quartic
  inequalities on `[0,infty)`.
- Acceptable evidence: exact sign-table proof, Sturm certificates,
  Markov-Lukacs/SOS identities with rational or algebraic margins, CAD/QE
  certificate, or an exact counterexample to the template.
- Floating slot plots, sampled-frequency checks, or solver status are not
  terminal.

If that template audit is not selected, the regulator-preferred next fallback
is Computation Auditor on the direct `P^5` obstruction portfolio:
`routes/direct_spr_farkas_search_1.md`.

## Strictness And Margins

- HB slots must remain strict. A terminal use should record a positive slot
  gap such as
  `delta=min(min o1 - max e1, min e2 - max o1, min o2 - max e2)>0`.
- WSPR positivity must be strict for all `t>=0`. A reusable exact certificate
  should prove, for each vertex,
  `F_WSPR5_i(t)-eta_i(1+t)^4>=0` on `[0,infty)` with `eta_i>0`.
- The WSPR-to-SPR lift must choose one perturbation parameter `epsilon` for all
  four vertices, not four unrelated perturbations.
- The lifted `P^5` SPR certificate should prove
  `F_SPR5_i(t)-eta'_i(1+t)^5>=0` on `[0,infty)` with `eta'_i>0`, or give an
  equivalent exact strictness certificate.

## Warnings Preserved

- WSPR is non-terminal unless lifted to one common exact `P^5` SPR numerator.
- Empty common WSPR is not a counterexample to the accepted target.
- Pairwise segment synthesis does not imply a four-way intersection for the
  four Kharitonov vertices.
- Source Lemma 11.4 is a fixed-numerator vertex-to-interval bridge, not a
  numerator existence theorem.
- No Generator or Verifier should be dispatched on this HB branch now: there
  is neither a proof artifact nor an exact obstruction/certificate. A later
  Generator route would require a separately established non-circular bridge
  obligation and fresh orchestration; a later Verifier route would require a
  proof artifact or exact obstruction.

## Disposition

No non-circular HB-slot-to-numerator bridge DAG is currently available. The
available HB results supply denominator geometry only. The missing
`core:slot_template_WSPR_positivity` node is a new common-numerator existence
claim and currently has neither an independent source nor an exact computation
certificate.

HB_BRIDGE_BLOCKED next_owner=ComputationAuditor target=routes/direct_spr_farkas_search_1.md
