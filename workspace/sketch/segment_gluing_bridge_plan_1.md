# Segment Gluing Bridge Plan

## Scope
Active branch: segment theorem plus four-vertex gluing.

Accepted target: for every robustly Hurwitz stable monic fifth-order interval
family `K`, there exists one fixed real numerator `b(s) in P^5` such that
`b(s)/a(s)` is SPR for every `a(s) in K`, under source Definition 11.1.

This file is a narrow DAG and readiness assessment. It does not write a proof
of the target and does not prove the new gluing lemma.

## Inputs Read
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `routes/source_theorem_packet_1.md`
- `routes/synthesis_2.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/fifth_order_vertex_bridge_plan_1.md`
- `routes/qe_endpoint_cell_search_1.md`
- `routes/positive_seed_sturm_1.md`
- `/data/guodk/project/InformalProver/prompts/sketcher.md`
- `/data/guodk/project/InformalProver/memory.md`

No agents were spawned. `proof.tex` and `STATUS.md` were not edited.

## Notation
Let `K` be a robustly Hurwitz stable monic quintic interval family and let
`k_1,...,k_4` be its accepted Kharitonov vertices. For a vertex `k_i`, define
the vertex SPR numerator region

```text
Omega_i = { b in P^5 : b(s)/k_i(s) is SPR under Definition 11.1 }.
```

In the normalized computation chart, after proving the positive-scaling
justification from `routes/computation_spr5_encoding_1.md`, this can be
represented by `b0=1` and

```text
F_{k_i,b}(t)>0 for every t>=0.
```

The normalization is a chart only. The terminal target remains existence of an
exact-order-five real numerator in `P^5`, not a monic-only substitute and not a
WSPR quartic numerator.

## Sourced Segment Input
The usable sourced theorem is the arbitrary-order two-polynomial segment
theorem from `routes/source_theorem_packet_1.md`:

```text
For two monic nth-order Hurwitz polynomials p and q, if every polynomial in
the segment lambda p + (1-lambda) q, 0<=lambda<=1, is Hurwitz, then there
exists a polynomial c such that c/p and c/q are both SPR.
```

For vertices of a robustly stable interval family, every segment
`[k_i,k_j]` lies inside the interval coefficient box and is therefore Hurwitz
stable. Thus the segment theorem can supply

```text
Omega_i cap Omega_j != empty
```

for each selected pair `i,j` for which the theorem's exact numerator convention
and preconditions are recorded. This is pairwise evidence only.

## Narrow Dependency DAG
The branch separates the sourced two-polynomial theorem from the genuinely new
four-way gluing assertion:

```text
src:def_SPR5_P5
src:kharitonov5_vertices
src:kharitonov_stability_n5
src:fixed_numerator_vertex_reduction
cmp:SPR5_encoding
    -> red:four_vertex_target_reduction

src:segment_two_polynomial_SPR
src:kharitonov_segments_inside_K
src:kharitonov_stability_n5
    -> pair:vertex_pair_intersections

pair:vertex_pair_intersections
red:four_vertex_target_reduction
    -> glue:four_vertex_common_numerator      [NEW, OPEN, BLOCKED]

glue:four_vertex_common_numerator
src:fixed_numerator_vertex_reduction
    -> bridge:one_common_vertex_b_to_interval_K
    -> thm:main_positive_target
```

### `src:def_SPR5_P5`
- Statement: Definition 11.1 for order five: `b(s) in P^5`,
  `a(s) in H^5`, and `Re(b(j omega)/a(j omega))>0` for every real `omega`.
- Status: sourced as target reading, with exact-order and no-numerator-monicity
  warnings retained.

### `src:kharitonov5_vertices`
- Statement: the four accepted quintic Kharitonov vertices are the alternating
  endpoint vertices listed in `sketch/target_contract.md`.
- Status: provisionally accepted; terminal use still needs exact source-audit
  of the sign pattern.

### `src:kharitonov_stability_n5`
- Statement: robust Hurwitz stability of `K` gives Hurwitz stability of all
  polynomials in `K`, in particular the four vertices and every segment between
  vertices.
- Status: accepted from the target reading and Kharitonov theorem context.

### `src:fixed_numerator_vertex_reduction`
- Statement: one fixed numerator works for every denominator in `K` iff it
  works for the four Kharitonov vertices.
- Status: source Lemma 11.4 support recorded in
  `routes/source_theorem_packet_1.md`; terminal use must restate exact
  preconditions and Definition 11.1 compatibility.

### `cmp:SPR5_encoding`
- Statement: for a fixed Hurwitz quintic denominator `a`, `b/a` is SPR iff
  the audited polynomial `F_{a,b}(t)` is strictly positive for all `t>=0`.
- Status: `PASS_AUDIT` in `routes/computation_spr5_encoding_1.md`.

### `red:four_vertex_target_reduction`
- Statement: the target reduces to proving
  `Omega_1 cap Omega_2 cap Omega_3 cap Omega_4 != empty`.
- Status: conditional reduction only; not an existence proof.

### `src:segment_two_polynomial_SPR`
- Statement: the arbitrary-order segment theorem supplies a common SPR
  numerator for two endpoints of a Hurwitz segment.
- Status: sourced for two-polynomial segments only.

### `src:kharitonov_segments_inside_K`
- Statement: for any two vertices `k_i,k_j`, the coefficient segment
  `lambda k_i + (1-lambda) k_j` lies inside the interval box `K`.
- Status: elementary coefficient-box bridge, but terminal use should state it
  explicitly because it is the bridge from robust stability to the segment
  theorem precondition.

### `pair:vertex_pair_intersections`
- Statement: for the selected vertex pairs, usually all six pairs, the segment
  theorem gives a numerator `b_ij` with
  `b_ij in Omega_i cap Omega_j`.
- Status: conditionally generator-ready as a theorem-application node after
  the segment theorem's exact numerator convention is recorded.
- Limitation: the numerators `b_ij` may depend on the pair. This node supplies
  no common numerator for three or four vertices.

### `glue:four_vertex_common_numerator`
- Statement needed: see the next section.
- Status: blocked. This is the new theorem-shaped content.

### `bridge:one_common_vertex_b_to_interval_K`
- Statement: if one numerator `b` lies in all four `Omega_i`, then the same
  `b` is SPR for every denominator in `K`.
- Status: conditional on `src:fixed_numerator_vertex_reduction`.

## Exact Four-Way Gluing Lemma Needed
The branch would need the following lemma, or a strictly stronger independently
sourced/computed substitute.

```text
Lemma G4-P5-SPR, pairwise form.
Let K be a robustly Hurwitz stable monic fifth-order interval polynomial
family with accepted Kharitonov vertices k_1,...,k_4. For each i, let
Omega_i be the set of exact-order-five real numerators b in P^5 such that
b/k_i is SPR under Definition 11.1.

Assume that for every pair 1<=i<j<=4 the segment [k_i,k_j] is Hurwitz stable,
and hence, by the sourced segment theorem, Omega_i cap Omega_j is nonempty.
Then

    Omega_1 cap Omega_2 cap Omega_3 cap Omega_4 != empty.

Equivalently, the pair-dependent segment numerators b_ij can be replaced by
one real b(s) in P^5 that works simultaneously for all four Kharitonov
vertices.
```

An edgewise version would replace "every pair" by a specified four-edge
Kharitonov graph and would be even stronger as a gluing principle, because it
would use less intersection data. Either version must output one fixed
exact-order-five numerator and must not output only pairwise numerators, only a
WSPR numerator, or a monic-only artifact without the audited scaling bridge.

If a WSPR route is used inside the proof of the gluing lemma, the lemma must
include a simultaneous finite-family lift:

```text
one common WSPR point for all four vertices
    -> one epsilon>0 and one exact P^5 numerator
       that is SPR for all four vertices.
```

Four unrelated perturbations or four unrelated pairwise lifts do not satisfy
the target.

## Readiness Assessment
`glue:four_vertex_common_numerator` is not generator-ready.

Reasons:
- The sourced theorem is only a two-polynomial/segment theorem. It gives
  `Omega_i cap Omega_j != empty`, not
  `Omega_1 cap Omega_2 cap Omega_3 cap Omega_4 != empty`.
- Generic convexity or openness of SPR numerator regions does not upgrade
  pairwise intersections to a four-way intersection. Pairwise intersections of
  convex sets can be nonempty while the total intersection is empty.
- No source theorem package currently supplies a Helly, KKM, selection,
  nerve, or SPR-specific gluing theorem with the exact hypotheses above.
- The exact local examples in `routes/qe_endpoint_cell_search_1.md` and
  `routes/positive_seed_sturm_1.md` certify feasible cells/examples only; they
  do not prove a universal gluing principle.
- The lemma is close to the reduced fifth-order core target. Sending it to a
  Generator now would ask the Generator to invent the central missing theorem.

Classification:
- `src:segment_two_polynomial_SPR`: source-supported for pairwise use.
- `pair:vertex_pair_intersections`: conditionally generator-ready as a narrow
  theorem application.
- `glue:four_vertex_common_numerator`: `BLOCKED`.
- Possible ways to unblock:
  - `source-needed` if a precise independent Helly/KKM/selection theorem is
    proposed with hypotheses that imply Lemma G4-P5-SPR.
  - `computation-needed` if the next branch seeks exact WSPR/SPR intersection
    structure or a certificate exposing why the gluing principle should hold
    or fail.
  - proof recovery after the queued computation diagnostics are exhausted.

## Preserved Non-Terminal Warnings
- Pairwise segment synthesis does not imply a four-way intersection.
- Edgewise common numerators do not imply one common numerator for all four
  Kharitonov vertices without a genuine gluing theorem.
- WSPR is non-terminal unless it is lifted to one common exact `P^5` SPR
  numerator for the same four vertices.
- Empty WSPR evidence is not a counterexample to the accepted SPR target.
- Local positive examples and exact feasible cells do not prove the universal
  fifth-order interval-family target.
- Numerical, sampled-frequency, solver-status, monic-only, or opaque CAD
  evidence remains non-terminal until converted to exact target-preserving
  certificates.

## Handoff
Do not dispatch a Generator on this segment-gluing branch.

The next smallest queued action from `routes/synthesis_2.md`, after the
completed non-terminal QE and seed certificates and this blocked gluing sketch,
is WSPR-only algorithm/intersection diagnostics:

```text
next_owner = ComputationAuditor
target = routes/wspr_algorithm_failure_1.md
```

That artifact should keep WSPR explicitly non-terminal, record exact common
WSPR intersection status or algorithm failure, and identify any simultaneous
WSPR-to-SPR lift obligation if a positive WSPR point appears. If that queued
branch also fails to produce a generator-ready proof route, exact obstruction
route, or precise next owner, the next handoff should be proof recovery at
`recovery/branch_recovery_after_synthesis_2.md`.

SEGMENT_GLUING_BLOCKED next_owner=ComputationAuditor target=routes/wspr_algorithm_failure_1.md
