# Brainstorm Routes

## Constraint
User-assigned constraint: proof-positive route portfolio for the fifth-order interval-family robust SPR synthesis problem, with 3-5 materially different strategies. No final proof, no counterexample claim, no spawned agents, and no proof text.

Nearest standard diversity constraints: `construction-first`, `known-theorem`, `bypass-current-dag`, and `max-verifiability`.

## Inputs Read
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `sources/interval_systems_robust_spr_synthesis.md`
- `logs/orchestrator_2026-06-02.md`

No target contract, decomposition file, route history, or review packet exists yet in this workspace beyond the initial status and orchestrator log.

## Candidate Routes

### Route 1: Direct Fifth-Order WSPR Intersection
- Summary: Prove that the four Kharitonov vertex denominators have a common monic fourth-degree WSPR numerator, then perturb it to an SPR numerator.
- Core idea: Reduce the target to proving nonemptiness of
  `Omega^W_{1a_1} cap ... cap Omega^W_{1a_4}` for the four Kharitonov vertices. For `a(s)=s^5+a_1s^4+a_2s^3+a_3s^2+a_4s+a_5` and `c(s)=s^4+x_1s^3+x_2s^2+x_3s+x_4`, specialize the condition `Re(c(jw)/a(jw))>0` to positivity on `t=w^2 >= 0` of the quartic
  `F_a(t)=(a_1-x_1)t^4+(a_2x_1+x_3-a_1x_2-a_3)t^3+(a_5+a_3x_2+a_1x_4-a_2x_3-a_4x_1)t^2+(a_4x_3-a_3x_4-a_5x_2)t+a_5x_4`.
- Key idea: Find an interval-defined box, simplex, curve, or monotone slice in `(x_1,x_2,x_3,x_4)` that lies in all four quartic-positivity regions under the fifth-order Hurwitz inequalities forced by robust interval stability.
- Candidate lemmas:
  - Exact fifth-order WSPR quartic formula and equivalence to source Definition 11.2.
  - A tractable quartic positivity criterion on `[0,infty)` suitable for symbolic inequalities.
  - Kharitonov-pattern monotonicity or inclusion lemmas among the four WSPR regions.
  - A small-parameter perturbation lemma turning a common WSPR numerator into a common SPR numerator for all four vertices.
- Required sources or definitions:
  - Source Definitions 11.1 and 11.2 for SPR/WSPR degree conventions.
  - Source Lemma 11.3 for Kharitonov stability.
  - Source Lemma 11.4 reducing interval-family SPR to the four Kharitonov vertices.
  - Source Theorems 11.4 and 11.5 for WSPR-to-SPR perturbation and coefficient-space characterization.
- Source theorem dependencies:
  - Kharitonov theorem as used in Lemma 11.3.
  - Complete-discrimination or equivalent real-polynomial positivity criterion for quartics.
- Where fifth order is used:
  - The WSPR numerator has degree four, and the positivity test becomes a quartic in `t`.
  - The Kharitonov vertices have alternating fifth-order coefficient signs, leaving exactly four vertex inequalities to coordinate.
- Likely blockers:
  - The quartic positivity inequalities may be too large for hand management.
  - Monotonicity of the WSPR regions may fail outside a carefully chosen slice.
- Counterexample or obstruction risks:
  - Pairwise or edgewise common WSPR numerators need not imply a four-way common WSPR numerator.
  - The common SPR numerator might exist even if the common WSPR route fails, so WSPR emptiness is not a terminal obstruction.
- Difference from current route:
  - Gives a concrete fifth-order algebraic target instead of only asking for a target contract or general route portfolio.
- Next owner:
  - Sketcher for the lemma DAG; Computation Auditor for the quartic positivity reduction; Source Theorem Scout for exact positivity/discrimination references.
- Verifier checkability: high if the inequalities reduce cleanly; medium otherwise.

### Route 2: Four-Vertex Separating-Hyperplane Contradiction
- Summary: Generalize the source segment proof by assuming the four vertex regions do not intersect and deriving a Hurwitz-boundary polynomial inside the interval family.
- Core idea: Work in the fifth-order WSPR coefficient space used in the proof of source Theorem 11.10. If the four Kharitonov WSPR regions have empty intersection, find a minimal separating hyperplane or supporting configuration. Use the fifth-order tangency equations from the source segment geometry to convert that supporting configuration into an interval coefficient vector whose Hurwitz determinant vanishes, contradicting robust Hurwitz stability.
- Key idea: Replace "two regions cannot be separated along a stable segment" by "the four Kharitonov regions cannot be separated inside a robustly stable interval box."
- Candidate lemmas:
  - Convexity and continuity of the relevant fifth-order WSPR regions or their source-defined geometric cores.
  - A minimal-empty-intersection lemma producing a common supporting hyperplane touching a small subfamily of boundary quadrics.
  - Fifth-order tangency equations for a support hyperplane, including the source-specialized relations `u_3=-u_1u_2`, `u_4=-u_2^2`, and the scalar tangency equation.
  - A Kharitonov-sign lemma converting the resulting tangency equation into an interval-family polynomial on the Hurwitz boundary.
- Required sources or definitions:
  - Source Lemmas 11.17-11.20 and Theorem 11.10 for the arbitrary-order segment geometry.
  - Source Lemma 11.3 for Kharitonov stability and Lemma 11.4 for vertex reduction.
  - Source Theorem 11.4 for strict perturbation after finding a WSPR numerator.
- Source theorem dependencies:
  - Convex separation or Helly-type theorem for convex sets.
  - Routh-Hurwitz boundary characterization for fifth-order monic polynomials.
- Where fifth order is used:
  - The segment tangency formula has a particularly explicit two-parameter form in order five.
  - The contradiction should map to the fifth-order Hurwitz determinant rather than to a higher-order resultant.
- Likely blockers:
  - Multi-set separation is more delicate than the two-set separation used in the source segment theorem.
  - The source's geometric core may not equal the whole WSPR region unless an additional equivalence lemma is proved.
- Counterexample or obstruction risks:
  - Empty intersection might occur without a single support hyperplane carrying the required interval sign pattern.
- Difference from current route:
  - It bypasses a full symbolic quartic positivity proof by using robust-stability contradiction geometry.
- Next owner:
  - Sketcher for the separation-contradiction DAG; Source Theorem Scout for the exact separation theorem; Computation Auditor for checking the fifth-order tangency-to-Hurwitz algebra.
- Verifier checkability: medium.

### Route 3: Hermite-Biehler Common Interlacer Construction
- Summary: Translate fifth-order Hurwitz stability and SPR positivity into interlacing conditions for quadratic even/odd parts, then build a common numerator from a common interlacer.
- Core idea: For a fifth-order denominator,
  `a(jw)` has real part `a_1t^2-a_3t+a_5` and imaginary part `w(t^2-a_2t+a_4)`, with `t=w^2`. Hermite-Biehler turns Hurwitz stability into a root-location and interlacing statement for these two quadratics. Try to show that robust interval stability forces the four vertex quadratic pairs to admit a common separator/interlacer, and choose the numerator even/odd parts so that `Re(c(jw)/a(jw))>0` for all vertices.
- Key idea: Exploit the fact that in order five the even and odd pieces reduce to quadratics, so common interlacing is a one-dimensional root-order problem.
- Candidate lemmas:
  - Exact Hermite-Biehler criterion for monic fifth-order Hurwitz polynomials in the source's coefficient convention.
  - Common-interlacer lemma for the four Kharitonov quadratic pairs.
  - Conversion lemma from a common interlacer to a common WSPR numerator.
  - Perturbation lemma from WSPR to SPR and vertex-to-interval extension.
- Required sources or definitions:
  - Source Definitions 11.1 and 11.2.
  - Source Lemmas 11.3 and 11.4.
  - Source Theorem 11.4.
- Source theorem dependencies:
  - Hermite-Biehler theorem, preferably in a coefficient-normalized real-polynomial form.
  - Possibly Obreschkoff/interlacing theory for common interlacers of real-rooted quadratic families.
- Where fifth order is used:
  - The even part and the odd part divided by `w` are both quadratic in `t`, unlike higher orders where the root-order problem has higher-dimensional combinatorics.
- Likely blockers:
  - Robust Hurwitz stability may not by itself give real-rootedness of every intermediate quadratic piece in the needed direction without careful sign conventions.
  - A common interlacer for the denominator pieces may be insufficient to enforce the numerator positivity inequality.
- Counterexample or obstruction risks:
  - The route might prove only a sufficient subclass unless the interlacer-to-WSPR conversion is exact.
- Difference from current route:
  - Uses root geometry rather than coefficient-region intersection.
- Next owner:
  - Source Theorem Scout for exact Hermite-Biehler and common-interlacing references; Sketcher for the conversion DAG.
- Verifier checkability: medium to high if the interlacing lemmas are stated cleanly.

### Route 4: Positive-Real Lemma and Interval LMI Projection
- Summary: Use the KYP positive-real lemma to formulate common-numerator SPR synthesis as an LMI feasibility problem, then prove feasibility from robust fifth-order stability with a low-degree parameter-dependent certificate.
- Core idea: Put `b(s)/a(s)` in a canonical realization. For each denominator `a`, the positive-real lemma gives a storage matrix certificate for SPR. Keep `b` fixed but allow the storage matrix to depend affinely or quadratically on the interval parameters. Then use interval/edge checking to reduce the certificate to finitely many vertex or edge LMIs.
- Key idea: Avoid direct quartic positivity by projecting a structured convex feasibility certificate onto numerator coefficients.
- Candidate lemmas:
  - Exact KYP/positive-real lemma under the source's strict convention.
  - Canonical realization formula where denominator dependence is affine and numerator coefficients are decision variables.
  - A fifth-order parameter-dependent storage ansatz that is sufficient for every robustly Hurwitz stable interval family.
  - Vertex/edge reduction for the structured LMI over the interval coefficient box.
- Required sources or definitions:
  - Source Definition 11.1.
  - Source Lemmas 11.3 and 11.4 if the proof still reduces to Kharitonov vertices.
  - External strict positive-real lemma/KYP theorem.
- Source theorem dependencies:
  - KYP positive-real lemma with strict inequalities.
  - Robust LMI or parameter-dependent Lyapunov theorem for interval companion matrices.
  - Edge theorem if the LMI check is reduced to coefficient-box edges.
- Where fifth order is used:
  - The state dimension is five, making a full symbolic or structured storage ansatz plausible.
  - Degree five may be the first case where a parameter-dependent but still finite certificate can be explicitly eliminated.
- Likely blockers:
  - A common or low-degree parameter-dependent KYP certificate may be stronger than the desired existence statement.
  - Projection from LMI feasibility to an explicit symbolic proof could be difficult.
- Counterexample or obstruction risks:
  - Numerical feasibility would not be proof; this route needs a theorem explaining why the chosen certificate class is complete for order five.
- Difference from current route:
  - Uses systems/convex-certification machinery rather than source coefficient geometry.
- Next owner:
  - Source Theorem Scout for strict KYP and robust LMI references; Computation Auditor for symbolic or rational SDP experiments; Sketcher only after the certificate class is justified.
- Verifier checkability: low to medium until the certificate class is made exact.

### Route 5: Segment Synthesis Plus Kharitonov-Square Patching
- Summary: Combine arbitrary-order segment synthesis with a topological or convex patching argument over the four Kharitonov vertices.
- Core idea: Since the whole interval coefficient box is robustly Hurwitz stable, every segment between any two polynomials in the box is stable. Source Theorem 11.10 gives a common SPR numerator for each pair of Kharitonov vertices. Try to upgrade these pairwise segment numerators to one numerator for all four vertices by viewing the four vertices as a Kharitonov square and proving that the continuous family of open convex SPR regions has no monodromy or obstruction around the square.
- Key idea: Use the source's strongest high-order theorem, then add a fifth-order patching lemma rather than rebuilding all WSPR inequalities.
- Candidate lemmas:
  - Pairwise common-numerator regions for all Kharitonov vertex pairs are nonempty and vary continuously along stable segments.
  - A KKM, nerve, or planar Helly-type lemma applicable to the Kharitonov square after restricting to a source-defined low-dimensional numerator slice.
  - Compatibility of edge numerators on adjacent edges.
  - Final vertex-to-interval reduction via Lemma 11.4.
- Required sources or definitions:
  - Source Theorem 11.10 for arbitrary-order stable segments.
  - Source Proposition 11.2 for open convex SPR regions.
  - Source Lemma 11.4 for interval reduction.
- Source theorem dependencies:
  - KKM theorem, topological Helly theorem, or continuous selection theorem.
  - Possibly Michael selection or a finite-dimensional nerve theorem, if the patching is not elementary.
- Where fifth order is used:
  - The source's order-five segment geometry gives explicit low-dimensional slices that might make the patching theorem applicable.
  - The interval problem has exactly four Kharitonov vertices; the patching domain is a square rather than a large polytope.
- Likely blockers:
  - Pairwise intersections of convex sets do not imply four-way intersection in general.
  - The required low-dimensional slice may not be preserved by the segment construction.
- Counterexample or obstruction risks:
  - The patching step is the mathematical risk; failure would not refute the target because a different global numerator might still exist.
- Difference from current route:
  - It starts from the known arbitrary-order segment theorem and asks only for the missing interval-family gluing principle.
- Next owner:
  - Synthesis to compare patching variants; Source Theorem Scout for exact topological/convex intersection tools; Sketcher if a concrete patching lemma is selected.
- Verifier checkability: medium if reduced to a named finite-dimensional theorem; low if it remains topological intuition.

## Ranked Recommendation
1. Route 2: Best match to the source's strongest proof mechanism and most fifth-order-specific; it targets a contradiction with robust Hurwitz stability rather than a large standalone inequality search.
2. Route 1: Most mechanically checkable and gives Computation Auditor a precise algebraic target; useful even if it only supplies evidence or sublemmas for Route 2.
3. Route 3: Promising because fifth order reduces the Hermite-Biehler pieces to quadratics; worth a source audit before investment.
4. Route 5: Attractive if a clean KKM/Helly patching theorem fits, but pairwise-to-global is a known weak point.
5. Route 4: Potentially powerful but highest risk unless a complete fifth-order KYP certificate class is sourced or discovered.

## Search or Audit Needs
- Definition Auditor: confirm the exact degree convention for fixed `b(s)` under source Definition 11.1 and how WSPR perturbation is allowed in the target contract.
- Source Theorem Scout: exact statements for Hermite-Biehler, KYP/strict positive-real lemma, KKM/Helly/selection tools, and the cited fifth-order convex-combination SPR paper in source reference [59].
- Computation Auditor: derive and independently check the fifth-order WSPR quartic formula, quartic positivity criteria on `[0,infty)`, and the fifth-order tangency-to-Hurwitz boundary algebra.

BRAINSTORM_DONE output=routes/brainstorm_positive_1.md
