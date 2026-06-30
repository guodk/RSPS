# Brainstorm Routes

## Constraint
`bypass-current-dag`, with the Synthesis 5 rank-5 hard exclusions:
preserve the exact fifth-order interval-family target and do not repackage
deterministic one-pole endpoint rules, the refuted HB WSPR slot template,
generic Helly/KKM/gluing, common-`P` KYP evidence, fixed-denominator-only
Bezoutian/Hermite criteria, repeated finite-support rational LSIP row
searches, sampled or floating SDP/LP/tangency evidence, WSPR-only/low-order/
pairwise/local examples, or Candidate 4 as an obstruction.

## Inputs Read
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_5.md`
- `recovery/branch_recovery_after_synthesis_4.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- `routes/synthesis_4.md`
- `routes/regulator_after_synthesis_4_1.md`
- `routes/positive_basis_spr5_constructor_1.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `/data/guodk/project/InformalProver/memory.md`

Accepted target preserved in this packet: either prove that every robustly
Hurwitz stable monic quintic interval family admits one fixed real exact-order
five numerator `b(s) in P^5` making `b(s)/a(s)` SPR for every denominator in
the family, or produce one exact robustly Hurwitz interval-family obstruction
ruling out every common `P^5` numerator under Definition 11.1.

## Candidate Routes

### Route 1: T-System Moment Cone for Full SPR5 Rows
- Polarity: obstruction-oriented first, with a possible positive fallback.
- Summary: Replace rational finite-row LSIP replay by an exact moment-space
  analysis of the continuous row curves
  `alpha=(i,t) -> (v_i(t),q_i(t))` from the normalized `F_SPR5` system.
- Key idea: Try to prove that the six functions carried by each row family
  form an extended Chebyshev, Markov, or oriented-matroid system after the HB
  denominator-slot constraints are imposed. If so, any no-common numerator
  certificate has a rigid alternating algebraic support pattern; if that
  pattern is impossible on the robust-Hurwitz domain, this gives positive
  evidence, and if it is possible it gives an algebraic obstruction format.
- Candidate lemmas:
  - `F_SPR5` rows for a fixed Kharitonov quadruple define a compact moment
    problem after `u=t/(1+t)`.
  - Under declared denominator-slot hypotheses, every extreme dual measure has
    an alternating support pattern with algebraic support equations, not an
    arbitrary rational row set.
  - Either the alternating support equations are incompatible with exact
    robust Hurwitz determinant inequalities, or they produce a replayable
    algebraic finite-support obstruction.
- Required sources or definitions:
  - Exact compact strict LSIP alternative from
    `routes/source_theorem_lsip_farkas_spr5_1.md`.
  - Source theorem package for extended Chebyshev systems, moment spaces, and
    alternating principal representations.
  - Accepted `F_SPR5` row notation and `b0=1` scaling bridge from
    `routes/computation_spr5_encoding_1.md`.
- New idea distinguishing it from failed branches: prior LSIP work searched
  rational finite rows; this route changes the certificate format to algebraic
  extreme measures controlled by a row-curve invariant.
- Exact artifact target path: `routes/source_theorem_tsystem_spr5_row_cone_1.md`
  for the theorem audit; if usable, `routes/algebraic_extreme_measure_spr5_obstruction_1.md`
  for the exact computation/certificate sidecar.
- Next owner shape: SourceTheoremScout first; ComputationAuditor only after a
  precise T-system or moment-space theorem statement is recorded.
- Minimum evidence required before Generator or Verifier could be unblocked:
  - For a positive route: a specialist-owned lemma proving that no dual
    certificate can exist for any robust-Hurwitz Kharitonov quadruple, plus the
    fixed-numerator vertex-to-interval bridge.
  - For an obstruction route: one explicit rational or algebraic interval box,
    exact Hurwitz determinants, algebraic support frequencies with isolating
    data, exact nonnegative multipliers canceling all five numerator variables,
    and nonpositive exact constant.
- Main failure mode and stop condition: stop if the source theorem is only the
  generic LSIP/Farkas alternative already recorded, if the row family fails the
  required Chebyshev/oriented-matroid hypotheses, or if the computation falls
  back to rational support grids, sampled LP, or floating near-circuits.
- Counterexample or obstruction risks: an algebraic extreme-measure certificate
  may exist only outside the robust-Hurwitz endpoint domain; then the route is
  non-terminal.
- Difference from current route: it does not replay Candidates 1-3, does not
  use Candidate 4, and does not search finite rational rows.
- Verifier checkability: medium if the T-system theorem and algebraic support
  data are exact; low if only qualitative moment geometry is supplied.

### Route 2: Cauer-Routh Interval Ladder Completion
- Polarity: positive.
- Summary: Search for a common exact `P^5` numerator through positive-real
  continued-fraction or Routh-ladder parameters rather than through one-pole
  anchors, HB WSPR slots, or pointwise frequency rows.
- Key idea: In classical network synthesis, strict positive realness can be
  certified by positive Cauer/Brune or Euclidean-algorithm coefficients. The
  proposed new invariant is a shared finite ladder certificate whose recurrence
  produces `b(s)` and whose positivity can be checked over the four Kharitonov
  vertices by interval inequalities in Routh ratios.
- Candidate lemmas:
  - Same-degree quintic `b/a` SPR is equivalent to positivity of a specified
    finite Cauer/Routh ladder, with no monic restriction on `b` except
    positive scaling.
  - Robust Hurwitz interval data imply a nonempty common admissible ladder
    parameter region for the four vertices.
  - A ladder parameter point produces one exact `P^5` numerator and exact
    `F_i(t)>0` certificates for all four vertices.
- Required sources or definitions:
  - Exact positive-real continued-fraction theorem matching Definition 11.1.
  - Audit of exact order-five numerator convention in the ladder variables.
  - Routh determinant or Euclidean coefficient inequalities for quintic
    denominator data.
- New idea distinguishing it from failed branches: this is a synthesis
  certificate in continued-fraction coordinates, not an interpolation theorem
  at HB critical frequencies and not a fixed-denominator-only criterion.
- Exact artifact target path: `routes/source_theorem_cauer_routh_spr5_completion_1.md`;
  if it returns usable theorem content, next bridge target
  `sketch/cauer_routh_spr5_bridge_plan_1.md`.
- Next owner shape: SourceTheoremScout first.
- Minimum evidence required before Generator or Verifier could be unblocked:
  an exact theorem statement, all preconditions, a non-circular interval
  feasibility lemma for the shared ladder parameters, and a construction of
  one numerator with exact strict margins or Sturm/SOS certificates.
- Main failure mode and stop condition: stop if the sources give only
  fixed-denominator Cauer tests, free-denominator PR synthesis, low-order
  results, WSPR-only procedures, or numerical ladder tuning.
- Counterexample or obstruction risks: the common ladder region may be empty
  even when a common `P^5` numerator exists; that would be a certificate-family
  failure, not an obstruction.
- Difference from current route: it introduces Routh/Cauer ladder variables
  as the common object, rather than one-pole `rho`, two-quadratic HB root
  steering, or PR interpolation at finitely many critical frequencies.
- Verifier checkability: medium after a precise theorem package; high for a
  concrete ladder with exact positivity certificates.

### Route 3: Proper-Position Stable-Pair Lift
- Polarity: positive, with obstruction diagnostics if extension fails.
- Summary: Audit whether Definition 11.1 SPR for `b/a` is equivalent to a
  real-stability or proper-position condition on a polynomial pencil involving
  `a` and `b`, then ask for a common proper-position partner for the four
  Kharitonov vertices.
- Key idea: Use multivariate real stability, Hermite-Kakeya-Obreschkoff, or
  Borcea-Branden proper-position theory at the full exact `P^5` level. This
  treats common numerator synthesis as a stable-pair extension problem, not as
  WSPR slot fitting or convex four-way gluing.
- Candidate lemmas:
  - Exact equivalence between `b/a` SPR and a declared stable-pair or pencil
    stability condition, including strictness and same-degree normalization.
  - Robustly Hurwitz interval-family vertices form an interlacing/stable
    family with a common proper-position extension of degree five.
  - The extension polynomial is a real exact-order-five numerator and preserves
    Definition 11.1 for each vertex.
- Required sources or definitions:
  - Proper-position theorem for real-rooted or Hurwitz-stable polynomials
    after the correct half-plane/Cayley transform.
  - Object bridge from stable-pair language back to `F_SPR5(t)>0`.
  - Audit that the theorem is not merely pairwise and not low-order.
- New idea distinguishing it from failed branches: this route invokes a
  different structural invariant, stable-pair extendability, rather than
  pairwise segment synthesis, common WSPR, common storage matrices, or
  fixed-denominator encodings.
- Exact artifact target path: `routes/source_theorem_proper_position_spr5_1.md`.
- Next owner shape: SourceTheoremScout, with DefinitionAuditor only if the
  half-plane transform or proper-position convention is ambiguous.
- Minimum evidence required before Generator or Verifier could be unblocked:
  a sourced exact equivalence, a theorem or locally derived lemma that produces
  one common extension for all four vertices, and an explicit bridge to the
  fixed-numerator Kharitonov reduction.
- Main failure mode and stop condition: stop if available theorems are only
  real-rooted, pairwise, WSPR, low-order, or state exactly the desired common
  numerator theorem in new language.
- Counterexample or obstruction risks: a failure of a proper-position
  extension theorem may indicate a bad interval family, but it is not terminal
  unless converted into a no-common-`P^5` certificate under Definition 11.1.
- Difference from current route: it is not generic Helly/KKM gluing and does
  not cite Obreschkoff merely for denominator slot interlacing.
- Verifier checkability: low until a precise theorem is found; medium if the
  theorem gives finite algebraic preconditions.

### Route 4: Degenerate-Limit Obstruction With Stability-Interior Perturbation
- Polarity: obstruction-oriented.
- Summary: Engineer an exact one-parameter family of robustly Hurwitz interval
  boxes approaching a boundary configuration where the common `P^5` numerator
  cone can be analyzed symbolically, then prove infeasibility persists for a
  small exact positive perturbation.
- Key idea: Instead of floating tangencies or Candidate 4, use a controlled
  limiting family with repeated or shared denominator factors only as a
  source of exact asymptotic inequalities. The terminal object must be an
  interior robustly Hurwitz box, not the limiting low-order or boundary case.
- Candidate lemmas:
  - A declared limiting Kharitonov quadruple has an exact symbolic no-common
    `P^5` certificate, for example via sign, moment, or resultant identities.
  - There is an exact perturbation parameter `epsilon>0` for which all four
    Kharitonov vertices are Hurwitz with determinant margins.
  - The no-common certificate is stable under perturbation, or an exact
    certificate is transported to the perturbed box.
- Required sources or definitions:
  - Accepted quintic Kharitonov vertex pattern and Hurwitz determinant
    checklist.
  - Exact continuity/semialgebraic openness lemma for infeasibility
    certificates, or direct exact certificate at the perturbed parameter.
  - Definition audit that boundary/degenerate evidence is only a construction
    guide, not terminal.
- New idea distinguishing it from failed branches: the obstruction signature
  is produced by an exact degeneration and persistence argument, not by
  sampled tangency, rational finite-row replay, one-pole failure, WSPR failure,
  or Candidate 4.
- Exact artifact target path: `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`.
- Next owner shape: CounterexampleHunter first; ComputationAuditor only after
  the packet gives an exact parameter family and certificate signature.
- Minimum evidence required before Generator or Verifier could be unblocked:
  explicit exact endpoints for an interior robustly Hurwitz interval family,
  exact Hurwitz determinant margins, and an exact no-common normalized `P^5`
  certificate for all numerator coefficients.
- Main failure mode and stop condition: stop if the obstruction exists only in
  the limiting boundary family, only rules out one-pole/WSPR/lower-order
  numerators, or relies on sampled/floating persistence.
- Counterexample or obstruction risks: boundary configurations can silently
  strengthen or change the target; the perturbation bridge must be explicit.
- Difference from current route: it does not use projective closure contact
  without a no-interior bridge; the perturbation certificate is part of the
  route definition.
- Verifier checkability: medium if exact perturbation and certificate data are
  supplied; otherwise low.

### Route 5: Routh-Ratio Full-P5 Cell Cover
- Polarity: positive.
- Summary: Build a finite exact cell cover in invariant Routh-ratio
  coordinates and assign a full `P^5` two-quadratic numerator template on each
  cell.
- Key idea: Prior one-pole cell work was restricted to `b=(s+rho)^5`, and
  prior two-quadratic work found no global slot rule. This route changes the
  cell variables to normalized Routh ratios or Hurwitz determinant ratios,
  where robust stability inequalities may have a simpler sign structure, and
  uses full `B_e,B_o` templates rather than one-pole anchors.
- Candidate lemmas:
  - The robust-Hurwitz endpoint domain admits an exact finite stratification
    by Routh-ratio inequalities sufficient to control the signs of all four
    `F_i(t)`.
  - On each cell, a declared rational or algebraic template for
    `B_e(t),B_o(t)` yields one exact `P^5` numerator.
  - Sturm-Habicht, Markov-Lukacs/SOS, or CAD projection certificates cover the
    cell cross `[0,infty)`.
- Required sources or definitions:
  - Routh-Hurwitz determinant ratios for monic quintics.
  - Exact `F_i=B_eE_i+tB_oO_i` formula from
    `routes/direct_hb_two_quadratic_spr5_audit_1.md`.
  - Certificate format for parametric half-line positivity.
- New idea distinguishing it from failed branches: the finite cover is not a
  one-pole endpoint rule or local cell and not an HB slot-only rule; it uses
  full `P^5` templates in a new invariant coordinate system.
- Exact artifact target path: `routes/computation_routh_ratio_spr5_cell_cover_1.md`.
- Next owner shape: ComputationAuditor.
- Minimum evidence required before Generator or Verifier could be unblocked:
  projection/cell data covering the full robust-Hurwitz endpoint domain,
  exact template choices per cell, exact positivity certificates, and a final
  fixed-numerator vertex-to-interval bridge ledger.
- Main failure mode and stop condition: stop if only local cells, stress-box
  successes, denominator-anchored scans, or tool-absence reports are produced.
- Counterexample or obstruction risks: uncovered cells are proof obligations,
  not exceptions; a failed template only refutes that template family.
- Difference from current route: it continues full two-quadratic evidence but
  changes the invariant and certificate format materially.
- Verifier checkability: high if a readable finite certificate exists; low
  if the cover is not independently replayable.

### Route 6: Herglotz-Moment Positive-Real Completion
- Polarity: positive.
- Summary: Translate same-degree SPR functions into a Herglotz or positive
  measure representation after a half-plane transform, then seek a common
  numerator through a truncated moment-extension theorem with denominator
  recurrence constraints.
- Key idea: The common object is a finite positive moment functional whose
  recurrence with each denominator produces the same numerator coefficients.
  This differs from KYP storage matrices and fixed-denominator Bezoutian tests
  because the load-bearing theorem would be a simultaneous truncated moment
  completion, not per-vertex membership.
- Candidate lemmas:
  - Definition 11.1 SPR for a quintic ratio has an exact truncated
    Herglotz/moment representation compatible with real coefficients and
    exact degree five.
  - The four denominator recurrences define affine constraints on one
    positive moment functional or on a finite family with a common numerator
    projection.
  - Robust Hurwitz interval data force feasibility of the simultaneous moment
    extension.
- Required sources or definitions:
  - Positive-real/Herglotz representation theorem in a polynomial-rational
    form with boundary strictness.
  - Truncated Hamburger/Stieltjes moment extension theorem with exact finite
    degree bounds.
  - Bridge from moment feasibility back to `F_SPR5(t)>0`.
- New idea distinguishing it from failed branches: it introduces a moment
  extension theorem as the common certificate rather than common `P` KYP,
  fixed-denominator Bezoutian, WSPR, or frequency-row search.
- Exact artifact target path: `routes/source_theorem_herglotz_moment_spr5_completion_1.md`.
- Next owner shape: SourceTheoremScout.
- Minimum evidence required before Generator or Verifier could be unblocked:
  exact theorem statements, denominator-dependent recurrence preconditions,
  a non-circular simultaneous moment-feasibility lemma, and explicit strict
  margin handling at `t=0` and infinity.
- Main failure mode and stop condition: stop if sources only construct one
  free positive-real function, give only fixed-denominator membership, impose
  a common KYP/storage matrix, or lose exact `P^5` degree.
- Counterexample or obstruction risks: infeasibility of the proposed moment
  extension is not a target obstruction unless it is proved equivalent to
  no common `P^5` numerator.
- Difference from current route: it uses positive-measure completion rather
  than interpolation, Cauer ladder parameters, or conic finite rows.
- Verifier checkability: low until a precise theorem package is found; medium
  if the theorem reduces to finite Hankel/moment matrices with exact entries.

## Ranked Recommendation
1. SourceTheoremScout to `routes/source_theorem_tsystem_spr5_row_cone_1.md`.
   This is the best active redesign because it directly addresses the known
   obstruction-certificate failure mode while avoiding another rational
   finite-row LSIP replay. It can fail early if the T-system hypotheses are
   absent, and it can produce either a positive no-dual route or an algebraic
   obstruction certificate format.
2. SourceTheoremScout to `routes/source_theorem_cauer_routh_spr5_completion_1.md`.
   This is the most natural positive-theorem restart: it uses classical
   positive-real synthesis coordinates but asks for a common synthesis
   certificate, not a fixed-denominator test.
3. SourceTheoremScout to `routes/source_theorem_proper_position_spr5_1.md`.
   This is a structurally different stable-polynomial route; keep it below
   Cauer-Routh because the object bridge from proper position to Definition
   11.1 may be delicate.
4. CounterexampleHunter to `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`.
   This is the cleanest new obstruction mechanism if theorem audits do not
   produce a route; it must include an exact interior perturbation and cannot
   stop at boundary or low-order evidence.
5. ComputationAuditor to `routes/computation_routh_ratio_spr5_cell_cover_1.md`.
   This is a high-certifiability positive computation route, but it should
   wait until either a Routh/Cauer theorem suggests the right cells or the
   Orchestrator deliberately invests in exact global cell tooling.
6. SourceTheoremScout to
   `routes/source_theorem_herglotz_moment_spr5_completion_1.md`.
   This is a lower-priority theorem search because it risks returning only
   fixed-denominator or free-function representation theorems.
7. If ranks 1-6 return only source gaps, local examples, certificate formats
   without certificates, or owner-ambiguous blockers, recommend Regulator at
   `routes/regulator_after_synthesis_5_1.md` for branch-budget/recovery
   classification. Do not claim terminal exhaustion from this Brainstormer
   packet.

## Search or Audit Needs
- SourceTheoremScout: extended Chebyshev/moment-space support theorems for
  affine semi-infinite systems and their applicability to the exact `SPR5`
  row curves.
- SourceTheoremScout: Cauer/Routh/Brune positive-real completion theorem for
  same-degree quintic rational functions, including strictness and exact
  numerator degree.
- SourceTheoremScout or DefinitionAuditor: proper-position/stable-pair
  equivalence to Definition 11.1 SPR under the correct half-plane transform.
- CounterexampleHunter: exact degenerating interval-family templates with
  symbolic no-common signatures, followed by interior perturbation data.
- ComputationAuditor: only after a new theorem or declared invariant supplies
  algebraic support equations, Routh-ratio cells, or a full parametric
  certificate format. No repeated rational-row LSIP replay.

BRAINSTORM_DONE output=routes/brainstorm_after_synthesis_5_redesign_1.md
