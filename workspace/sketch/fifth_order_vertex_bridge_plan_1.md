# Fifth-Order Four-Vertex Bridge Plan

## Scope
Branch: user-assigned Synthesis Rank 3, positive fifth-order four-vertex bridge.

Accepted target: for every robustly Hurwitz stable monic fifth-order interval family
`K`, there should exist one fixed real numerator `b(s) in P^5` such that
`b(s)/a(s)` is SPR for every `a(s) in K`, under source Definition 11.1.

This file is a generator-readiness assessment and restartable plan. It does not
write a proof and does not settle the target.

## Generator-Readiness Assessment

Verdict: NOT GENERATOR-READY for a universal positive proof.

Reason: the source and computation packets reduce the target to a four-vertex
common numerator problem, but no artifact currently supplies a generator-ready
proof of the genuinely fifth-order core lemma:

```text
Every robustly stable fifth-order Kharitonov quadruple arising from an interval
family admits one common real P^5 SPR numerator.
```

The following components are usable as conditional DAG nodes or audited sidecar
inputs, but they do not prove common numerator existence:

- `src:Kharitonov_stability`: robust interval Hurwitz stability is checked on
  the four Kharitonov vertices.
- `src:fixed_numerator_vertex_reduction`: source Lemma 11.4 reduces a fixed
  numerator SPR condition on all of `K` to the four Kharitonov vertices.
- `cmp:SPR5_encoding`: the computation audit gives the exact quintic
  frequency-domain polynomial `F_SPR5(t)`.
- `cmp:WSPR5_encoding`: the computation audit gives the exact monic WSPR
  quartic chart, which is non-terminal unless lifted to SPR.
- `routes/counterexample_search_1.md`: no candidate obstruction was found, but
  this is not positive evidence strong enough to prove the target.

Generator dispatch would be appropriate only after one of the core mechanisms
below has been upgraded to a self-contained lemma with exact hypotheses,
theorem packages, and algebraic bridge obligations. At present, the next work
should go to Source Theorem Scout, Computation Auditor, Regulator, or Synthesis,
depending on which core mechanism is selected.

## Vertex and SPR Encoding

Let `l_i=a_i^-` and `u_i=a_i^+`. The accepted quintic Kharitonov vertices are
provisionally:

```text
k1 = s^5 + l1 s^4 + u2 s^3 + u3 s^2 + l4 s + l5
k2 = s^5 + u1 s^4 + l2 s^3 + l3 s^2 + u4 s + u5
k3 = s^5 + u1 s^4 + u2 s^3 + l3 s^2 + l4 s + u5
k4 = s^5 + l1 s^4 + l2 s^3 + u3 s^2 + u4 s + l5
```

The exact vertex sign pattern still belongs in the source-theorem dependency
ledger before terminal use.

For a fixed Hurwitz quintic

```text
a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5
```

and a real quintic numerator

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
```

the computation audit gives:

```text
F_a,b(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

For a Hurwitz denominator, `b/a` is SPR under Definition 11.1 exactly when
`F_a,b(t)>0` for every `t>=0`, with the accepted `P^5` convention. Strict SPR
forces `b0>0` in this encoding, so a search or obstruction certificate may use
the normalization `b0=1` only after explicitly citing the scaling argument in
`routes/computation_spr5_encoding_1.md`.

## Conditional Lemma DAG

This is the precise conditional DAG. The only genuinely new positive node is
`core:common_P5_four_vertices`.

```text
src:def_SPR5_P5
src:kharitonov5_vertices
src:kharitonov_stability_n5
src:fixed_numerator_vertex_reduction
cmp:SPR5_encoding
    -> red:four_vertex_target_reduction

red:four_vertex_target_reduction
cmp:SPR5_encoding
    -> core:common_P5_four_vertices      [NEW FIFTH-ORDER CORE, OPEN]

core:common_P5_four_vertices
src:fixed_numerator_vertex_reduction
src:def_SPR5_P5
    -> bridge:common_vertices_to_interval_family
    -> thm:main_positive_target
```

### `src:def_SPR5_P5`
- Statement: Definition 11.1 for order five: `b(s) in P^5`,
  `a(s) in H^5`, and `Re(b(j omega)/a(j omega))>0` for every real `omega`.
- Source status: partially sourced in `sketch/target_contract.md` and
  `routes/source_theorem_packet_1.md`; exact order versus degree-at-most and
  absence of numerator monicity should be restated in any terminal artifact.
- Added hypotheses: NONE.

### `src:kharitonov5_vertices`
- Statement: the four quintic vertex formulas are the accepted alternating
  endpoint formulas displayed above.
- Source status: accepted provisionally; exact sign pattern still needs a
  source-theorem audit because the source display uses an ellipsis.
- Added hypotheses: NONE.

### `src:kharitonov_stability_n5`
- Statement: a monic quintic interval family is robustly Hurwitz stable iff
  its four Kharitonov vertices are Hurwitz stable.
- Source status: accepted in the problem reading; terminal proof should cite
  exact Kharitonov theorem statement and preconditions.
- Added hypotheses: NONE.

### `src:fixed_numerator_vertex_reduction`
- Statement: for an interval polynomial family `K` with four Kharitonov
  vertices `k_i`, a fixed numerator `b` makes `b/a` SPR for every `a in K` iff
  `b/k_i` is SPR for `i=1,2,3,4`.
- Source status: source Lemma 11.4, supported by
  `routes/source_theorem_packet_1.md`; terminal use must restate that the same
  `b` is fixed and that the source SPR convention matches Definition 11.1.
- Added hypotheses: NONE.

### `cmp:SPR5_encoding`
- Statement: for each fixed Hurwitz quintic `a`, Definition 11.1 is equivalent
  to strict positivity of `F_a,b(t)` on `[0,infty)`.
- Source status: PASS_AUDIT in `routes/computation_spr5_encoding_1.md`.
- Added hypotheses: NONE.

### `red:four_vertex_target_reduction`
- Statement: under `src:def_SPR5_P5`, `src:kharitonov5_vertices`,
  `src:kharitonov_stability_n5`, `src:fixed_numerator_vertex_reduction`, and
  `cmp:SPR5_encoding`, the target is reduced to finding one real quintic
  `b(s)` such that `F_{k_i,b}(t)>0` for all `t>=0` and all four vertices.
- Status: generator-ready only after the source-theorem preconditions above
  are made explicit in the statement assigned to the Generator.
- Added hypotheses: NONE.

### `core:common_P5_four_vertices`
- Statement: for every robustly Hurwitz stable monic quintic interval family
  `K`, with accepted Kharitonov vertices `k_1,...,k_4`, there exist real
  coefficients `b0,...,b5` with `b0>0` such that
  `F_{k_i,b}(t)>0` for every `t>=0` and every `i=1,2,3,4`.
- Dependencies: `red:four_vertex_target_reduction`, `cmp:SPR5_encoding`.
- Status: not generator-ready. This is the new fifth-order content and is not
  supplied by the source packet, computation audit, segment theorem, WSPR
  algorithm, or no-candidate obstruction search.
- Added hypotheses: NONE.

### `bridge:common_vertices_to_interval_family`
- Statement: a numerator supplied by `core:common_P5_four_vertices` works for
  every denominator in `K`.
- Dependencies: `src:fixed_numerator_vertex_reduction`,
  `src:def_SPR5_P5`, `core:common_P5_four_vertices`.
- Status: conditional generator-ready after the source reduction is audited.
- Added hypotheses: NONE.

### `thm:main_positive_target`
- Statement: assemble the witness `b(s)` from the core lemma and the vertex
  bridge to prove the accepted universal target.
- Dependencies: all previous nodes.
- Status: blocked by `core:common_P5_four_vertices`.
- Added hypotheses: NONE.

## Candidate Core Statements and Mechanisms

The following are alternative ways to make `core:common_P5_four_vertices`
generator-ready. None is currently ready as a proof task.

### Core Candidate A: Direct Common `P^5` Feasibility
- Candidate statement: for every robustly stable quintic Kharitonov quadruple
  arising from an interval family, the semialgebraic set
  ```text
  {b in R^6 : b0>0 and F_{k_i,b}(t)>0 for all t>=0, i=1,...,4}
  ```
  is nonempty.
- Mechanism: direct semialgebraic feasibility, using the exact `F_SPR5`
  formula and fifth-order Hurwitz inequalities for the four vertices.
- Needed upgrade before Generator: a tractable universal certificate form,
  such as a constructive formula for `b`, an exact SOS/Sturm-parametric
  certificate, or a theorem reducing the universal feasibility problem to
  finitely many auditable inequalities.
- Current status: not generator-ready. The computation audit gives the
  encoding, not the universal feasibility proof.

### Core Candidate B: WSPR Quartic Intersection Plus Simultaneous SPR Lift
- Candidate statement B1: for every robustly stable quintic Kharitonov
  quadruple, the four monic WSPR regions in variables `x1,...,x4`,
  defined by `F_WSPR5,k_i(t)>0` on `[0,infty)`, have nonempty intersection.
- Candidate statement B2: from any common WSPR point with strict margins, an
  audited source perturbation produces one common exact `P^5` numerator that
  is SPR for all four vertices.
- Mechanism: prove nonempty intersection of four quartic positivity regions,
  then use the source WSPR-to-SPR perturbation theorem with a single small
  perturbation parameter chosen for the finite vertex set.
- Needed upgrade before Generator:
  - exact source statement for the WSPR-to-SPR perturbation and its degree
    convention;
  - exact proof that the WSPR intersection is nonempty for all robustly stable
    quintic interval families;
  - a strict-margin bridge producing one perturbation that works for all four
    vertices.
- Current status: not generator-ready. Common WSPR success alone is not the
  target, and empty common WSPR would not refute the target.

### Core Candidate C: Separation-to-Hurwitz-Boundary Contradiction
- Candidate statement: if the four relevant common numerator regions have
  empty intersection, then convex separation or a minimal empty intersection
  certificate yields fifth-order tangency data that constructs a polynomial in
  the interval box with a zero Hurwitz determinant, contradicting robust
  Hurwitz stability.
- Mechanism: adapt the positive brainstorm's segment-geometry idea:
  separation data for four vertex regions should map, through fifth-order
  tangency equations, to a Hurwitz-boundary point inside the coefficient box.
- Needed upgrade before Generator:
  - exact convexity and separation theorem for the chosen SPR or WSPR regions;
  - proof that the source-defined geometric core equals the region being
    separated, or a bridge from the core to the accepted SPR condition;
  - Computation Auditor check of the tangency-to-Hurwitz-determinant algebra;
  - endpoint/sign bridge showing the boundary polynomial lies in the original
    interval family.
- Current status: not generator-ready. Multi-set separation is the missing
  theorem-shaped step, and the algebraic boundary map has not been audited.

### Core Candidate D: Hermite-Biehler/Common-Interlacer Route
- Candidate statement D1: for every robustly stable quintic Kharitonov
  quadruple, the even/odd quadratic pieces in the Hermite-Biehler
  representation admit a common interlacer or separator with the orientation
  needed for positive real synthesis.
- Candidate statement D2: such common interlacer data construct one common
  WSPR numerator, or directly one common `P^5` SPR numerator, for all four
  vertices.
- Mechanism: exploit that order five reduces the Hermite-Biehler objects to
  quadratics in `t=omega^2`, making common root ordering a one-dimensional
  problem.
- Needed upgrade before Generator:
  - exact Hermite-Biehler theorem in the coefficient convention used here;
  - exact common-interlacer theorem for the four Kharitonov quadratic pairs;
  - bridge from interlacer data to the `F_WSPR5` or `F_SPR5` inequalities;
  - WSPR-to-SPR perturbation if the route produces only WSPR.
- Current status: not generator-ready. Source Theorem Scout is the appropriate
  next owner for this route.

### Core Candidate E: Segment Theorem Plus Four-Vertex Gluing
- Candidate statement E1: source Theorem 11.10 gives, for each pair of
  vertices, a common SPR numerator whenever the segment between the two
  vertices is Hurwitz stable.
- Candidate statement E2: under fifth-order Kharitonov interval hypotheses,
  the pairwise or edgewise numerator data glue to one numerator lying in the
  intersection of all four vertex SPR regions.
- Mechanism: combine the arbitrary-order two-polynomial segment theorem with a
  new Helly/KKM/selection/nerve-type theorem tailored to the four vertices.
- Needed upgrade before Generator:
  - exact source statement of the segment theorem and its numerator convention;
  - a genuine four-way gluing theorem. Pairwise intersections of convex sets
    are not enough in general;
  - strictness and final vertex-to-interval bridge.
- Current status: queued but not generator-ready. This is a separate branch
  from the present plan unless Synthesis selects it as the next positive route.

## Load-Bearing Obligation Ledger

| ID | Type | Owner in DAG | Exact obligation | Status / next owner |
|----|------|--------------|------------------|---------------------|
| O-src-1 | source theorem / definition | `src:def_SPR5_P5` | Definition 11.1 for `P^5`: exact fifth order, real coefficients, no monicity requirement, denominator in `H^5`, strict real-part inequality for all real frequencies. | Partially sourced; Source Theorem Scout or Definition Auditor if challenged. |
| O-src-2 | source theorem | `src:kharitonov5_vertices` | Exact fifth-order Kharitonov vertex sign pattern for the displayed monic quintic interval family. | Provisional; Source Theorem Scout before terminal proof. |
| O-src-3 | source theorem | `src:kharitonov_stability_n5` | Kharitonov stability theorem: robust Hurwitz stability iff the four vertices are Hurwitz. | Accepted reading; cite exact theorem/preconditions. |
| O-src-4 | source theorem | `src:fixed_numerator_vertex_reduction` and `bridge:common_vertices_to_interval_family` | Source Lemma 11.4: fixed numerator works on all of `K` iff it works on the four vertices, under the accepted SPR convention. | Supported by source packet; terminal use must restate preconditions. |
| O-src-5 | source theorem | Core Candidate B | WSPR-to-SPR perturbation theorem, including numerator degree convention and simultaneous finite-family epsilon bridge. | Open for terminal use; Source Theorem Scout. |
| O-src-6 | source theorem | Core Candidate C | Convexity/separation/minimal-empty-intersection theorem for the selected SPR or WSPR regions. | Open; Source Theorem Scout or Regulator to classify. |
| O-src-7 | source theorem | Core Candidate D | Hermite-Biehler and common-interlacer statements in the quintic coefficient convention. | Open; Source Theorem Scout. |
| O-src-8 | source theorem | Core Candidate E | Segment theorem plus a new four-way gluing theorem; segment theorem alone is insufficient. | Segment theorem sourced; gluing theorem open. |
| O-cmp-1 | computation | `cmp:SPR5_encoding` | Exact `F_SPR5(t)` formula and equivalence to SPR for a fixed Hurwitz denominator. | PASS_AUDIT in computation packet. |
| O-cmp-2 | computation | Core Candidate B | Exact `F_WSPR5(t)` quartic formula and positivity-on-`[0,infty)` criterion. | PASS_AUDIT as encoding; nonempty intersection still open. |
| O-cmp-3 | computation | Core Candidate C | Fifth-order tangency equations and their conversion to a Hurwitz-boundary determinant inside the interval box. | Open; Computation Auditor. |
| O-cmp-4 | computation | Core Candidate A or any constructive route | Exact positivity certificates for constructed `F_{k_i,b}`: Sturm, Markov-Lukacs/SOS, or equivalent exact certificate. | Open; Computation Auditor after a candidate construction. |
| O-strict-1 | strictness / margin | all terminal routes | Preserve strict `>0` on `[0,infty)`; do not replace by non-strict positivity without an exact margin. | Open in any future proof artifact. |
| O-strict-2 | strictness / margin | Core Candidate B | If using WSPR, produce one positive perturbation size that works for all four vertices, not four unrelated perturbations. | Open; Source Theorem Scout plus Computation Auditor if explicit. |
| O-strict-3 | strictness / normalization | obstruction or feasibility subroutes | Justify `b0=1` only as positive scaling after proving SPR forces `b0>0`; do not impose monicity on all coefficients. | Encoding packet supports; terminal artifacts must record it. |
| O-final-1 | final interval bridge | `bridge:common_vertices_to_interval_family` | Convert one common vertex numerator to one numerator for every denominator in `K`. | Conditional on O-src-4. |
| O-core-1 | new fifth-order lemma | `core:common_P5_four_vertices` | Prove universal nonempty four-way common `P^5` SPR numerator region. | Open; no Generator dispatch yet. |

Every load-bearing existence, strictness, source, computation, and final bridge
obligation has an owner above. The branch should be resketched if a future
mechanism introduces an unowned theorem, construction, or boundary passage.

## Explicit Non-Terminal Warnings

- Pairwise segment synthesis does not settle the target. Source Theorem 11.10
  supplies two-polynomial common numerators, not one common numerator for all
  four Kharitonov vertices.
- Pairwise, edgewise, or segment-region intersections do not imply a four-way
  intersection without a new gluing theorem.
- WSPR-only success does not settle the target unless an audited simultaneous
  WSPR-to-SPR lift produces one common exact `P^5` numerator.
- WSPR-only failure does not refute the target, because the target allows
  fifth-order SPR numerators.
- The no-candidate result in `routes/counterexample_search_1.md` does not
  prove the universal positive target. It only says that the sampled direct
  obstruction search found no exact counterexample candidate.
- Numerical feasibility, sampled-frequency margins, solver status, and
  floating roots are not terminal proof evidence.
- The low-order `n<=4` interval theorem and arbitrary-order segment theorem do
  not settle the fifth-order interval-family case.

## Recommended Next Owners

Do not dispatch a Generator for `core:common_P5_four_vertices` yet.

Recommended restartable branch targets:

1. `core-WSPR-quartic-intersection`
   - Next owner: Computation Auditor for exact region experiments and
     Source Theorem Scout for the simultaneous WSPR-to-SPR perturbation package.
   - Generator only after nonempty four-way WSPR intersection and the lift are
     stated with exact hypotheses.

2. `core-separation-Hurwitz-boundary`
   - Next owner: Computation Auditor for the fifth-order tangency-to-Hurwitz
     algebra; Source Theorem Scout for the separation theorem; Regulator if the
     selected region is unclear.
   - Generator only after the separation certificate and boundary bridge become
     precise lemma statements.

3. `core-HB-common-interlacer`
   - Next owner: Source Theorem Scout, matching the active sidecar queue in
     `STATUS.md`.
   - Generator only if exact Hermite-Biehler/common-interlacer statements and
     the interlacer-to-SPR/WSPR bridge are supplied.

4. `core-segment-four-way-gluing`
   - Next owner: Synthesis or Regulator to decide whether this should remain a
     separate branch; Source Theorem Scout if a named Helly/KKM/selection
     theorem is proposed.
   - Generator only after a genuine four-way gluing theorem is available.

5. `certify-positive-restart-seed`
   - Next owner: Computation Auditor only. This may produce useful exact
     feasibility examples or certificate practice, but examples do not prove the
     universal target.

Current branch disposition: restartable positive route portfolio, not a
generator-ready universal proof DAG.
