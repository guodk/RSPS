# Initial Plan

## Reading Status
The target is clear enough for a route queue but not for a generator-ready proof DAG. It is the first open interval-family case beyond the source's fourth-order theorem. Any complete route must prove a genuinely fifth-order statement or produce a genuine fifth-order counterexample under Definition 11.1.

Normalized target:

`For every robustly Hurwitz stable monic fifth-order interval family K, there exists one fixed real polynomial b(s) in P^5 such that b(s)/a(s) is SPR for every a(s) in K.`

Using the source's interval SPR reduction, after audit this can be treated as the common-numerator problem for the four fifth-order Kharitonov vertices.

## Non-Generator-Ready Blockers
- `block:source-L11.4`: exact source-theorem audit for Lemma 11.4, the reduction from all `a(s) in K` to the four Kharitonov vertices for a fixed numerator.
- `block:def-P5`: confirm `P^5` is exact fifth order for `b(s)` and does not impose monicity.
- `block:vertex-signs`: source-audit the explicit fifth-order Kharitonov vertex formulas.
- `block:SPR5-inequalities`: derive or source an exact polynomial or semialgebraic characterization of `b(s)/a(s) in SPR` for quintic denominators and quintic numerators.
- `block:core-positive-or-counterexample`: no currently accepted lemma proves common numerator existence for every robustly stable fifth-order Kharitonov quadruple, and no explicit counterexample is available.

## Conditional Positive-Proof DAG
This is a conditional skeleton only; `lem:common_vertex_n5` is the open core and is not generator-ready.

```text
def:SPR5
def:Kharitonov5
src:Kharitonov_stability
src:SPR_vertex_reduction
    -> lem:vertex_normal_form
lem:common_vertex_n5
    -> lem:vertex_to_interval_bridge
    -> thm:main
```

### `def:SPR5`
- Statement: record Definition 11.1 for `n=5`: `b in P^5`, `a in H^5`, and `Re[b(j omega)/a(j omega)]>0` for all real `omega`.
- Status: reading/definition obligation, not a proof lemma.

### `def:Kharitonov5`
- Statement: record the four fifth-order Kharitonov vertices with the accepted alternating endpoint pattern.
- Status: source-audit needed because the chapter display uses an ellipsis.

### `src:Kharitonov_stability`
- Statement: `K` is robustly Hurwitz stable iff the four Kharitonov vertices lie in `H^5`.
- Status: accepted for target reading; cite exact theorem in a final proof.

### `src:SPR_vertex_reduction`
- Statement: for a fixed numerator `b`, `b/a` is SPR for every `a in K` iff `b/k_i` is SPR for the four Kharitonov vertices.
- Status: load-bearing source-theorem obligation before generator use.

### `lem:vertex_normal_form`
- Statement: the original target is equivalent, under the two source reductions, to: every robustly stable fifth-order Kharitonov quadruple arising from an interval family admits one common `b in P^5` that is SPR for all four vertices.
- Dependencies: `def:SPR5`, `def:Kharitonov5`, `src:Kharitonov_stability`, `src:SPR_vertex_reduction`.
- Status: generator-ready only after source audits.

### `lem:common_vertex_n5`
- Statement: every four-vertex quintic Kharitonov set whose interval family is robustly stable has a nonempty common SPR numerator region in `P^5`.
- Dependencies: `lem:vertex_normal_form`.
- Status: not generator-ready; this is essentially the open fifth-order content.

### `lem:vertex_to_interval_bridge`
- Statement: a common `b in P^5` for the four vertices works for every denominator in the interval family.
- Dependencies: `src:SPR_vertex_reduction`.
- Status: generator-ready only after source audit.

### `thm:main`
- Statement: assemble the witness `b` from `lem:common_vertex_n5` and bridge it back to all of `K`.
- Status: blocked by `lem:common_vertex_n5`.

## Route Queue

### Route 1: Counterexample-Oriented Feasibility Search
- Goal: find explicit intervals defining a robustly stable quintic interval family for which the common SPR numerator feasibility problem is empty.
- Candidate DAG:
  ```text
  def:Kharitonov5 + src:Kharitonov_stability
      -> lem:candidate_robust_stable
  def:SPR5 + block:SPR5-inequalities
      -> lem:no_common_P5_numerator
  src:SPR_vertex_reduction
      -> lem:counterexample_bridge
      -> thm:counterexample
  ```
- Needed evidence:
  - explicit endpoints;
  - certified Hurwitz stability of all four vertices;
  - certified infeasibility for all real exact-order-five `b`;
  - proof that the infeasibility is for SPR, not only WSPR or a chosen algorithm.
- Non-generator-ready blocker: no candidate interval family and no audited infeasibility certificate yet.
- Likely next owners: Counterexample Hunter, then Computation Auditor, then Verifier.

### Route 2: Positive WSPR-Intersection Route
- Goal: prove that for every robustly stable quintic interval family, the four monic WSPR regions have nonempty intersection, then lift a common WSPR numerator to a `P^5` SPR numerator.
- Supporting source pattern: the low-order proof constructs points in common WSPR regions and then adds a small leading fifth-order term in analogous examples.
- Critical warning: empty WSPR intersection would not refute the target, because the target is SPR with `b in P^5`.
- Non-generator-ready blocker: the nonempty WSPR-intersection assertion is not sourced for `n=5` and may be as hard as the open problem.
- Likely next owners: Source Theorem Scout for WSPR-to-SPR lift and region characterizations; Brainstormer/Synthesis before any Generator.

### Route 3: Segment-to-Interval Reduction Route
- Goal: exploit source results for arbitrary-order stable convex combinations of two polynomials and try to reduce a robustly stable fifth-order interval family to compatible segment problems whose common numerators intersect.
- Supporting source context: the chapter says arbitrary-order stable convex combinations are solved, while the higher-order interval-family relation is open.
- Non-generator-ready blocker: the source explicitly says the analogous higher-order interval relationship is unknown; a new compatibility/intersection lemma is required.
- Likely next owners: Brainstormer/Synthesis, possibly Source Theorem Scout.

### Route 4: Direct Semialgebraic/Convex Feasibility Route
- Goal: express the common SPR condition for four quintic vertices as explicit inequalities in the coefficients of `b(s)` and prove feasibility from the Hurwitz inequalities defining robust stability.
- Needed evidence:
  - exact SPR5 inequalities;
  - relation between the robust-stability inequalities for the interval family and the common numerator feasibility region;
  - no hidden compactness or boundary assumption that weakens strict positivity.
- Non-generator-ready blocker: the symbolic inequality system is not yet derived or audited.
- Likely next owners: Computation Auditor for derivation/certificates; Source Theorem Scout for complete-discrimination-system statements.

## Recommended Next Dispatch
1. Source Theorem Scout: audit Definition 11.1 degree convention, Lemma 11.4 fixed-numerator interval reduction, fifth-order Kharitonov vertex formulas, and any WSPR-to-SPR lift theorem.
2. Brainstormer/Synthesis: compare the counterexample, WSPR-intersection, segment-reduction, and semialgebraic routes after the source audit.
3. Counterexample Hunter: begin a feasibility search only with audited SPR5 inequalities and robust-stability checks.

## Load-Bearing Ledger
| Ledger item | Owner route or lemma | Status |
|-------------|----------------------|--------|
| Exact admissible numerator class `P^5` | `def:SPR5` / Source Theorem Scout | open audit |
| Exact four quintic Kharitonov vertices | `def:Kharitonov5` / Source Theorem Scout | open audit |
| Stability reduction to vertices | `src:Kharitonov_stability` | accepted, cite exact source |
| SPR reduction from full interval to vertices | `src:SPR_vertex_reduction` | open audit |
| Core positive fifth-order common-numerator theorem | `lem:common_vertex_n5` | open, not generator-ready |
| Counterexample infeasibility certificate | Route 1 | no candidate yet |
| WSPR-to-SPR perturbation if used | Route 2 | open audit |
| Strict inequality and boundary handling | all routes | open audit |
