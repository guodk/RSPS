# Brainstorm Routes

## Constraint
obstruction-first

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `/home/gdk/data/RSPR/workspace/sources/interval_systems_robust_spr_synthesis.md`

No target-contract, decomposition, or route-history file was present beyond `STATUS.md`; `routes/` contained no prior route artifacts.

## Candidate Routes

### Route 1: Exact Empty SPR Intersection for the Four Kharitonov Vertices
- Summary: Search directly for a robustly Hurwitz fifth-order interval family whose four Kharitonov vertex SPR regions have empty common intersection.
- Key idea: By the source Lemma 11.4 reading, a fixed numerator for the whole interval family should be reducible to the four Kharitonov vertex tests. A counterexample candidate can therefore be certified by robust stability of those vertices plus infeasibility of one common real degree-five numerator for all four vertex denominators.
- Search variables: interval endpoints `a_i^- < a_i^+` for `i=1,...,5`; the four induced Kharitonov vertices; normalized numerator coefficients for `b(s)=s^5+x_1s^4+x_2s^3+x_3s^2+x_4s+x_5`, with additional charts for lower leading coefficient or non-monic scaling if needed.
- Feasibility certificate needed: an exact infeasibility certificate for the semialgebraic system
  `Re(b(jw)/a_k(jw)) > 0` for all real `w` and `k=1,...,4`, together with exact Routh-Hurwitz or Kharitonov stability inequalities for the interval family. A certificate could be CAD output, a rational Positivstellensatz/SOS certificate for the univariate positivity reductions, or a verifier-checkable discriminant-cell proof.
- Why it specifically targets fifth order: for `n=5`, the SPR positivity numerator becomes an even degree-ten polynomial, equivalently a quintic in `t=w^2`. This is the first interval order not covered by the planar/elliptic geometry used in the source for `n<=4`.
- Candidate lemmas:
  - Vertex-reduction lemma: for this interval reading, common SPR on the four Kharitonov vertices is equivalent to common SPR on the whole interval family.
  - Quintic-positivity encoding lemma: each vertex SPR constraint is equivalent to a finite semialgebraic condition in the numerator and vertex coefficients.
  - Infeasibility-certificate lemma: the chosen exact certificate proves the four vertex SPR regions have empty intersection.
- Required sources or definitions: Definition 11.1; Lemma 11.3; Lemma 11.4; Theorem 11.5; the exact Kharitonov vertex convention for fifth-order coefficient intervals.
- Likely blockers: numerical searches may find only approximate emptiness; strict inequalities require margin control; monic normalization may miss valid non-monic degree-five numerators unless all scaling charts are audited.
- Counterexample or obstruction risks: a false obstruction can occur if empty WSPR evidence is accidentally substituted for empty SPR evidence; another risk is certifying only sampled frequencies rather than all real frequencies.
- Difference from current route: the status queue asks for a general route portfolio; this route is a direct obstruction certificate for the original target, not a constructive proof attempt.
- Verifier checkability: medium
- Next owner: Counterexample Hunter for candidate generation, then Computation Auditor for exact infeasibility certificate, then Verifier.

### Route 2: Empty Common WSPR Region as a Certified Algorithmic Failure
- Summary: Search for a stable fifth-order interval family whose four monic WSPR regions have empty intersection, then decide whether this can be upgraded to a true SPR obstruction.
- Key idea: The source synthesis algorithm first looks for a common `q(s)=s^4+x_1s^3+x_2s^2+x_3s+x_4` in the bounded WSPR regions and then perturbs it to an SPR numerator. Empty common WSPR intersection is a natural fifth-order obstruction to the chapter's constructive method, even though it is not by itself a final counterexample to the target.
- Search variables: interval endpoints; Kharitonov vertex coefficients; WSPR variables `(x_1,x_2,x_3,x_4)` constrained by the four vertex WSPR inequalities and by the necessary Hurwitz constraints on `q(s)` and the residual polynomials from Theorem 11.2.
- Feasibility certificate needed: exact emptiness of
  `cap_{k=1}^4 Omega^W_{1,a_k}` in `R^4`, ideally using the bounded box from Theorem 11.2 plus a quartic-in-`t` positivity encoding. To certify failure of the original problem, this route also needs either a separate empty-SPR certificate or a theorem that any common fifth-order SPR numerator for fifth-order interval vertices yields a common WSPR point.
- Why it specifically targets fifth order: for `n=4`, the source reduces WSPR search to two-dimensional regions with line/ellipse geometry and proves nonempty intersection. For `n=5`, the WSPR region lives in `R^4`, and the reduced positivity polynomial is quartic in `t=w^2`, so the fourth-order geometric intersection proof no longer applies.
- Candidate lemmas:
  - WSPR bounded-box lemma specialized to `n=5`.
  - WSPR emptiness certificate lemma for four Kharitonov vertices.
  - Optional upgrade lemma: common SPR implies common WSPR for fifth-order interval vertices under additional hypotheses, or else no-upgrade note marking this as non-terminal.
- Required sources or definitions: Definitions 11.2 and 11.4; Theorems 11.2, 11.3, 11.4, and 11.5; Example 11.10 as a warning that empty WSPR intersection need not imply empty SPR intersection in general polytopic settings.
- Likely blockers: the upgrade from empty WSPR to no common SPR may be false or unavailable; a computation-only empty-WSPR result would be an obstruction to the algorithm, not a settlement of the theorem.
- Counterexample or obstruction risks: this route must not be reported as a final obstruction unless the SPR upgrade is supplied and verified.
- Difference from current route: it targets the bounded WSPR region machinery emphasized by the source instead of the unbounded degree-five SPR cones directly.
- Verifier checkability: high for WSPR emptiness if exact, low for final target unless an upgrade theorem is found.
- Next owner: Computation Auditor for exact WSPR feasibility testing; Counterexample Hunter only if an SPR-upgrade path is identified.

### Route 3: Four-Vertex Obstruction With Every Segment Still Feasible
- Summary: Look for a genuinely multi-vertex obstruction: every pair or segment of relevant denominators has a common SPR numerator, but the four Kharitonov vertices do not.
- Key idea: The source proves arbitrary-order polynomial segments are SPR-synthesizable when the segment is Hurwitz stable. Therefore a fifth-order interval counterexample cannot be detected on a single edge or pair; it must arise from incompatibility among at least three, and likely all four, Kharitonov vertex regions.
- Search variables: interval endpoints; four vertex denominators; separate witness numerators for all two-vertex intersections or selected three-vertex intersections; one global numerator variable for the four-way intersection to be shown infeasible.
- Feasibility certificate needed: exact robust stability of the interval family; exact feasible certificates for all pairwise common SPR problems as sanity checks; exact infeasibility for the four-way SPR or WSPR intersection. A stronger variant would certify nonempty triple intersections but empty four-way intersection.
- Why it specifically targets fifth order: two-point obstructions are ruled out in all orders by the source Theorem 11.10, and `n<=4` interval families have a positive four-vertex theorem. Fifth order is the first place where a purely multi-vertex interval obstruction is not already excluded by the cited results.
- Candidate lemmas:
  - Segment-sanity lemma: each pair of chosen denominators lies in a stable segment and hence has a common SPR numerator.
  - Four-way incompatibility lemma: the four Kharitonov vertex SPR regions have empty intersection despite all pairwise feasibility.
  - Minimality lemma: the obstruction disappears when any one vertex constraint is removed, if a minimal counterexample is desired.
- Required sources or definitions: Lemma 11.2; Lemma 11.4; Theorem 11.10; Theorem 11.9 for contrast with the fourth-order case.
- Likely blockers: all pairwise feasibility can distract from the real certificate, which is still four-way infeasibility; exact triple/four-way certificates may be large.
- Counterexample or obstruction risks: pairwise or triple feasibility is not required for a counterexample and should not become an unnecessary proof obligation unless used to demonstrate minimality.
- Difference from current route: it uses the known arbitrary-order segment theorem to shape the search space, rather than searching arbitrary infeasible vertex sets.
- Verifier checkability: medium
- Next owner: Counterexample Hunter to find a minimal multi-vertex candidate; Computation Auditor to certify the feasibility and infeasibility claims.

### Route 4: Boundary-Limit Trap Near Hurwitz and WSPR Tangencies
- Summary: Search for a one-parameter robustly stable family approaching a boundary configuration where common numerator constraints collapse to incompatible equalities.
- Key idea: Theorem 11.2 shows monic WSPR regions are bounded and tangent to boundary hyperplanes such as `x_1=a_1`. A fifth-order interval family might force any common WSPR or SPR-derived limiting numerator onto several incompatible tangency faces as a parameter tends to a stable boundary.
- Search variables: a rational or algebraic parameter `delta>0`; interval endpoints depending on `delta`; candidate limiting numerator coefficients; boundary equalities from zero coefficients or repeated roots in the positivity polynomial `Re(b(jw)/a_k(jw))`.
- Feasibility certificate needed: for every sufficiently small positive `delta`, the Kharitonov vertices remain Hurwitz; in the limit, any common numerator must satisfy an explicit finite set of equalities and inequalities with no solution; a compactness or normalization argument must transfer infeasibility from the limit to nearby strict families.
- Why it specifically targets fifth order: fifth-order Hurwitz stability has an additional Routh-Hurwitz determinant layer beyond the fourth-order geometric proof, giving more ways for vertex constraints and positivity-polynomial boundary conditions to become incompatible without leaving the stable interval box.
- Candidate lemmas:
  - Stable-approach lemma: the parameterized Kharitonov vertices stay strictly Hurwitz for all small `delta>0`.
  - Boundary-forcing lemma: any common numerator sequence has a normalized convergent subsequence satisfying the limiting tangency equations.
  - Limit-infeasibility lemma: the limiting tangency system is inconsistent.
- Required sources or definitions: Theorem 11.2 for WSPR boundedness; Theorem 11.3 for non-isolated WSPR intersections; Routh-Hurwitz criteria for fifth-order polynomials; Definition 11.1 strictness convention.
- Likely blockers: compactness is easy for WSPR but harder for unbounded SPR regions; a limiting empty WSPR intersection may not exclude nearby common SPR numerators.
- Counterexample or obstruction risks: a boundary limit can produce only a heuristic obstruction unless strict positive margins and normalization are controlled.
- Difference from current route: it searches near degenerate boundary geometry rather than random interior coefficient boxes.
- Verifier checkability: low to medium
- Next owner: Counterexample Hunter for parameterized families; Definition Auditor if the strict/boundary SPR convention becomes load-bearing; Verifier only after exact limiting and perturbation certificates exist.

### Route 5: Quantifier-Elimination Feasibility Map for Fifth-Order Endpoint Boxes
- Summary: Build a full semialgebraic decision problem for fifth-order endpoint boxes and use it to discover or certify obstruction cells.
- Key idea: Instead of guessing a single family first, encode robust Hurwitz stability and common SPR/WSPR feasibility symbolically, then project the numerator variables away to identify endpoint regions where feasibility fails.
- Search variables: endpoint parameters, possibly reduced by affine normalization or fixing several coefficients; numerator coefficients for SPR and WSPR variants; auxiliary variables for univariate positivity certificates in `t=w^2`.
- Feasibility certificate needed: a quantifier-elimination, CAD, or rational SOS/Positivstellensatz certificate for a cell of endpoint space satisfying robust stability and failing common SPR feasibility. A weaker preliminary certificate may mark cells where common WSPR feasibility is empty.
- Why it specifically targets fifth order: the fifth-order case is still small enough for reduced symbolic experiments, but it is the first order where the low-order formulas no longer collapse to conic/planar geometry. The SPR constraints involve quintic positivity, which is exactly where discriminant-cell decomposition may reveal new obstruction patterns.
- Candidate lemmas:
  - Reduced-normal-form lemma: chosen endpoint normalizations preserve the existence or nonexistence of common SPR numerators.
  - Projection-certificate lemma: the eliminated cell conditions imply robust stability and no common SPR numerator.
  - Rational-lift lemma: an approximate cell sample can be replaced by exact rational endpoint data.
- Required sources or definitions: Theorem 11.5; Kharitonov theorem as recorded in the problem accepted reading; Routh-Hurwitz criteria; univariate positivity over `[0,infty)`.
- Likely blockers: CAD may be computationally infeasible in the full parameter space; reductions may accidentally exclude all realistic counterexamples; certificate output may be too large for direct human verification.
- Counterexample or obstruction risks: solver "unknown" or floating infeasibility is not evidence; any reduced normal form needs a separate audit before it can support the target.
- Difference from current route: this is a computation-audited search program for obstruction cells rather than a hand-designed candidate family.
- Verifier checkability: medium if the final certificate is rational and localized; low if only numerical.
- Next owner: Computation Auditor for formulation and exact certificate tooling; Counterexample Hunter to extract a human-readable candidate from any infeasible cell.

## Ranked Recommendation
1. Route 1: It is the most direct path to a terminal counterexample because it certifies empty common SPR intersection for the four Kharitonov vertices, not just failure of a sufficient construction.
2. Route 3: It uses the source's arbitrary-order segment theorem to enforce that any obstruction is genuinely interval/multi-vertex, matching what must happen in the first open case.
3. Route 2: It is likely computationally tractable and closely tied to the chapter algorithm, but it should be treated as non-terminal unless upgraded to empty SPR.
4. Route 5: It is useful if direct candidate search stalls, especially for finding exact rational endpoint boxes from symbolic cells.
5. Route 4: It is conceptually targeted but has the highest risk of becoming a boundary heuristic without a clean strict-family transfer.

## Search or Audit Needs
- Definition audit for the exact degree/scaling convention in Definition 11.1 before excluding non-monic or lower-degree numerators.
- Computation audit for any CAD, SOS, interval arithmetic, or discriminant-sequence certificate.
- Source-theorem audit for the use of Lemma 11.4 as a four-Kharitonov-vertex reduction for robust SPR synthesis over the whole interval family.
- Counterexample search should preserve exact rational data whenever possible.

BRAINSTORM_DONE output=routes/brainstorm_obstruction_1.md
