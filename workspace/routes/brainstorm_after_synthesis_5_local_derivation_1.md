# Brainstorm Routes

## Constraint
`minimal-lemma` with the assigned focus `local-derivation/minimal-lemma`.

Hard exclusions applied in this packet:
- no broad theorem name is used as proof support without an exact bridge
  obligation;
- no route states the target-equivalent common numerator theorem in new
  language;
- no fixed-denominator-only criterion is treated as existence evidence;
- no WSPR-only, pairwise, low-order, local-example, or one-pole-only terminal
  route is proposed;
- no repeat PR interpolation, T-system, Cauer/Routh, proper-position, or
  Herglotz audit is proposed except through strictly narrower local lemmas.

Filled problem-specific inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Current decomposition: no generator-ready decomposition; reusable bridge
  ledger read from `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- Route history: `STATUS.md`, `recovery/branch_recovery_after_synthesis_5.md`,
  `routes/regulator_after_synthesis_5_1.md`, and the listed Synthesis-5
  branch packets
- Output file: `routes/brainstorm_after_synthesis_5_local_derivation_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_5.md`
- `routes/regulator_after_synthesis_5_1.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`
- `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- `routes/source_theorem_tsystem_spr5_row_cone_1.md`
- `routes/source_theorem_cauer_routh_spr5_completion_1.md`
- `routes/source_theorem_proper_position_spr5_1.md`
- `routes/source_theorem_herglotz_moment_spr5_completion_1.md`
- `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- `routes/computation_spr5_encoding_1.md`

Local `memory.md` was checked and is absent in this workspace.

## Candidate Routes

### Route 1: Bernstein Cell Certificate Bridge
- Summary: Replace theorem-name existence claims by a small certificate lemma
  for supplied numerators or supplied endpoint cells.
- Key idea: Use the compactification `u=t/(1+t)` and multiply by `(1-u)^5` to
  get a degree-five polynomial `hat F_i(u;b)` on `[0,1]`. If all Bernstein
  coefficients of every `hat F_i` are positive with exact margins, then
  `b/k_i` is SPR for the four vertices. On a coefficient cell, the Bernstein
  coefficients are affine in the denominator coefficients and in `b`, so a
  cell certificate is a finite list of exact linear inequalities plus the
  Hurwitz determinant checks.
- New local lemma: For fixed quintic vertices and a supplied exact `P^5`
  numerator, positive Bernstein coefficient margins for the four compactified
  `F_i` imply Definition 11.1 SPR at the vertices; with affine endpoint-cell
  bounds, the same certificate persists throughout the declared cell.
- Candidate lemmas:
  - Compactified Bernstein positivity lemma for one supplied `(k_i,b)`.
  - Endpoint-cell persistence lemma for affine Bernstein margins.
  - Final-use ledger tying the certificate to exact `P^5`, `b0>0`, and the
    fixed-numerator Kharitonov vertex-to-interval bridge.
- Why narrower than the target: The lemma certifies a supplied numerator or a
  declared cell. It does not assert that every robustly Hurwitz interval family
  has such a numerator or that the cells cover the full domain.
- Required sources or definitions: `F_SPR5` from
  `routes/computation_spr5_encoding_1.md`, Definition 11.1, the accepted
  vertex reduction, and elementary Bernstein positivity on `[0,1]`.
- Next owner and file target: Sketcher to
  `sketch/bernstein_cell_certificate_bridge_plan_1.md`; if selected after
  Synthesis, Computation Auditor sidecar to
  `routes/bernstein_cell_spr5_certificate_1.md`.
- Needed evidence: exact formula for the compactified Bernstein coefficients,
  exact positive margins, Hurwitz determinant margins for the four vertices or
  endpoint cells, and a finite cover ledger if the route is used globally.
- Likely blockers: the sufficient Bernstein cone may be too conservative; a
  cell cover may be unavailable; positivity may require degree elevation or a
  different basis.
- Failure mode: no cover or no feasible Bernstein margins is only a failure of
  this certificate family, not an obstruction to a common `P^5` numerator.
- Difference from current route: This is not PR interpolation, WSPR, Cauer,
  proper-position, Herglotz, or a fixed-denominator theorem. It is a finite
  exact local certificate bridge.
- Generator/Verifier gate: Generator can work only after Sketcher states the
  local Bernstein lemmas and Computation Auditor supplies exact certificate
  data or a finite cell plan. Verifier remains blocked until a complete proof
  candidate or exact obstruction packet is produced.
- Verifier checkability: high for a supplied finite certificate; medium for a
  full cell-cover certificate.

### Route 2: Certified Neighborhood Lift From Exact Witnesses
- Summary: Turn existing exact positive local witnesses into reusable
  neighborhoods with explicit perturbation radii.
- Key idea: If a vertex quadruple `k_i^0` and numerator `b^0` satisfy
  `F_i^0(t) >= eps_i(1+t)^5` on `[0,infty)`, then exact coefficient
  perturbation bounds give a neighborhood of endpoint boxes where the same
  numerator still works. This route asks for the small perturbation lemma, not
  for a universal numerator theorem.
- New local lemma: Given exact Sturm or SOS margins for a fixed quadruple and
  numerator, an explicit rational coefficient-neighborhood inequality implies
  the same numerator remains strict SPR for all vertices in that neighborhood,
  while the Hurwitz determinant margins keep the vertices Hurwitz.
- Candidate lemmas:
  - `F_SPR5` coefficient-sensitivity bound under denominator perturbation.
  - Strict-margin persistence on `[0,infty)` after compactification.
  - Local robust-Hurwitz persistence from exact determinant margins.
- Why narrower than the target: It is a local stability-of-certificate lemma
  around a supplied exact witness. It does not construct witnesses for all
  interval families and does not claim a global cover.
- Required sources or definitions: computation audit formula for `F_SPR5`,
  exact strictness margin formats, fifth-order Hurwitz determinant checklist,
  and the accepted final vertex bridge.
- Next owner and file target: Sketcher to
  `sketch/local_margin_neighborhood_bridge_plan_1.md`; Computation Auditor
  sidecar to `routes/local_margin_neighborhood_spr5_audit_1.md`.
- Needed evidence: exact seed witnesses, margin certificates, coefficient
  radius inequalities, determinant lower bounds, and a separate finite-cover
  or continuation ledger if global use is attempted.
- Likely blockers: certified neighborhoods may be small; existing seeds may
  cluster near easy centered cells; the cover problem may dominate the route.
- Failure mode: the perturbation radii may not cover any new region beyond the
  seed cells, or the exact cover may fail to close.
- Counterexample or obstruction risks: uncovered cells are proof obligations,
  not counterexamples. A failed neighborhood expansion is non-terminal.
- Difference from current route: Prior local examples were non-terminal
  witnesses. This route extracts a reusable local lemma that can be combined
  with exact cell or continuation work.
- Generator/Verifier gate: Generator can be assigned the perturbation lemma
  after Sketcher states it precisely. Verifier can only check a global proof
  after exact seeds plus a cover/continuation certificate are present.
- Verifier checkability: high for each neighborhood; medium for a global cover.

### Route 3: HB Ratio-Separation Certificate For A Supplied Full Numerator
- Summary: Keep the useful Hermite-Biehler denominator slots, but use them
  only as a fixed-candidate positivity certificate.
- Key idea: For a full exact numerator,
  `F_i(t)=B_e(t)E_i(t)+t B_o(t)O_i(t)`. A zero of `F_i` away from zeros of
  `B_o` would force a ratio equality between `-B_e/(tB_o)` and `O_i/E_i`.
  A local lemma can reduce all-frequency positivity for a supplied
  `B_e,B_o` to root-location, endpoint-sign, and resultant/Sturm separation
  checks on the finitely many HB slots.
- New local lemma: For one Hurwitz quintic denominator and one supplied exact
  `P^5` numerator, a declared list of HB-slot sign and ratio-separation
  inequalities implies `F_i(t)>0` on `[0,infty)`. For four vertices, apply the
  same fixed-candidate certificate to each vertex.
- Candidate lemmas:
  - Fixed-candidate HB slot partition and endpoint-sign lemma.
  - Ratio-separation or resultant exclusion lemma for each slot.
  - Strict endpoint handling at `t=0` and infinity for exact `P^5`.
- Why narrower than the target: The lemma verifies a supplied numerator. It
  does not say robust Hurwitz slots always produce one, and it does not revive
  the refuted HB WSPR slot template.
- Required sources or definitions: HB denominator slot data, the
  `B_eE+tB_oO` form from the PR interpolation packet, and the `F_SPR5`
  encoding.
- Next owner and file target: Sketcher to
  `sketch/hb_ratio_separation_bridge_plan_1.md`; Computation Auditor sidecar
  to `routes/hb_ratio_separation_candidate_audit_1.md`.
- Needed evidence: exact isolating intervals or algebraic descriptions for
  roots of `E_i,O_i,B_e,B_o`, finite sign inequalities, resultant or Sturm
  certificates excluding ratio crossings, and exact margins for all four
  vertices.
- Likely blockers: the separation conditions may be too restrictive; the
  direct two-quadratic audits may show candidate families that do not fit this
  certificate shape.
- Failure mode: no supplied numerator satisfies the separation inequalities,
  or the ratio-crossing exclusions require a full Sturm certificate instead.
- Counterexample or obstruction risks: failure of the ratio certificate does
  not refute SPR feasibility. It only rejects this verification bridge.
- Difference from current route: The earlier PR/HB audit asked for finite HB
  data to construct a common numerator. This route asks only for a local
  all-frequency certificate for a numerator already supplied by another owner.
- Generator/Verifier gate: Generator can receive the local ratio-separation
  lemma after Sketcher states the exact slot cases. Verifier remains blocked
  until candidate-specific exact data are supplied.
- Verifier checkability: medium-high if all roots and resultants are exact.

### Route 4: Reduced LSIP Support Pruning Lemma
- Summary: Use local linear algebra to make future obstruction searches more
  exact without redoing the failed T-system source audit.
- Key idea: The generic compact LSIP/Farkas package already gives finite
  no-common-`P^5` supports. The T-system packet showed that branchwise
  Chebyshev structure does not control the four-branch union. A smaller local
  lemma can still remove duplicate endpoint rows and forced affine
  redundancies, producing a shorter list of admissible support patterns for
  exact obstruction replay.
- New local lemma: If a normalized common `SPR5` infeasibility certificate
  exists for a fixed Kharitonov quadruple, then one exists with duplicate
  infinity rows removed, endpoint rows reduced by the explicit row
  equalities, and any declared affine-dependent rows pruned without losing
  nonnegative multipliers.
- Candidate lemmas:
  - Duplicate-infinity row removal in the compactified row system.
  - Zero-frequency and infinity endpoint affine-dependence pruning.
  - Support-size or support-pattern reduction compatible with the existing
    `<=6` LSIP/Farkas bound.
- Why narrower than the target: It does not prove feasibility or
  infeasibility. It only simplifies the certificate format for a fixed
  endpoint box.
- Required sources or definitions: `routes/source_theorem_lsip_farkas_spr5_1.md`
  as background if selected, `routes/computation_spr5_encoding_1.md`, and the
  row audit in `routes/source_theorem_tsystem_spr5_row_cone_1.md`.
- Next owner and file target: Sketcher to
  `sketch/reduced_lsip_support_pruning_plan_1.md`; if a precise pruning lemma
  is accepted, Computation Auditor to
  `routes/reduced_lsip_support_replay_spr5_1.md`.
- Needed evidence: exact compactified row formulas, endpoint row equalities,
  affine-dependence identities, and a certificate replay format that avoids
  the already failed rational-row searches unless new algebraic support data
  are supplied.
- Likely blockers: the pruning may not improve the generic `<=6` bound enough
  to produce new certificates; algebraic support solving may remain hard.
- Failure mode: endpoint pruning leaves the same effective certificate search
  as the existing LSIP/Farkas format, so no new route is opened.
- Counterexample or obstruction risks: absence of a reduced certificate is not
  evidence that a common numerator exists.
- Difference from current route: This is strictly narrower than a four-branch
  T-system theorem. It does not claim mixed Chebyshev or oriented-matroid
  structure.
- Generator/Verifier gate: This route cannot go to Generator for the target.
  It can go to Generator only for the support-pruning lemma, and to Verifier
  only after an exact endpoint obstruction certificate exists.
- Verifier checkability: medium for the pruning lemma; high for a fully exact
  finite obstruction certificate if one is later found.

### Route 5: One-Parameter Feasibility Continuation
- Summary: Try to connect certified cells by exact continuation rather than
  searching for one global endpoint rule.
- Key idea: Along a declared algebraic path of robust-Hurwitz vertex
  quadruples, strict feasibility of the common normalized `SPR5` inequalities
  can fail only when a compactified boundary system has a zero-margin
  certificate. A local continuation lemma would turn exact absence of such
  boundary events on one path into persistence of a common numerator along
  that path.
- New local lemma: For a fixed one-parameter semialgebraic path of
  Kharitonov quadruples with exact Hurwitz margins, if the boundary-resultant
  or CAD certificate excludes loss of strict common-`SPR5` feasibility, then a
  common numerator certificate can be transported along the path.
- Candidate lemmas:
  - One-parameter strict-feasibility continuation criterion for the compact
    affine LSIP system.
  - Exact boundary-event equation ledger using `F_i(t;b)=0` plus stationarity
    or finite-support dual conditions.
  - Local patching rule for overlapping certified paths or cells.
- Why narrower than the target: It is a path lemma. It does not assert that
  every robust-Hurwitz endpoint box lies on a certified path from a seed.
- Required sources or definitions: compact strict LSIP alternative, exact
  `F_SPR5` encoding, Hurwitz determinant checklist, and exact CAD/Sturm or
  resultant certificate formats.
- Next owner and file target: Sketcher to
  `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`; Computation
  Auditor sidecar to `routes/one_parameter_spr5_continuation_audit_1.md`.
- Needed evidence: exact path parametrizations, starting witnesses with
  margins, robust Hurwitz determinant margins along each path, and exact
  certificates excluding boundary loss.
- Likely blockers: the boundary equations may be too large; feasible regions
  may bifurcate; a path cover of the robust-Hurwitz domain may be unavailable.
- Failure mode: a boundary event cannot be excluded exactly on the selected
  path, or the certified paths do not cover the endpoint domain.
- Counterexample or obstruction risks: a path failure is not a target
  obstruction unless it yields an exact no-common-`P^5` certificate at a
  robust endpoint box.
- Difference from current route: This is not pairwise segment synthesis and
  not a local example. It is an exact one-parameter continuation bridge that
  must be paired with a cover or named paths.
- Generator/Verifier gate: Generator can receive only the abstract
  continuation lemma after Sketcher specifies it. Verifier needs exact path
  data and certificates before any terminal use.
- Verifier checkability: medium if the boundary-event certificates are exact.

## Ranked Recommendation
1. Sketcher to `sketch/bernstein_cell_certificate_bridge_plan_1.md`.
   Reason: Route 1 gives the smallest high-checkability bridge. It converts
   full-frequency SPR into finite exact inequalities for supplied numerators or
   cells, without asserting the universal common-numerator theorem.
2. Sketcher to `sketch/local_margin_neighborhood_bridge_plan_1.md`.
   Reason: Route 2 turns existing positive evidence into reusable certified
   neighborhoods and can share much of the same strict-margin machinery as
   Route 1.
3. Sketcher to `sketch/hb_ratio_separation_bridge_plan_1.md`.
   Reason: Route 3 salvages HB slot information only as a fixed-candidate
   certificate, avoiding the failed finite-data-to-common-numerator theorem.
4. Sketcher to `sketch/reduced_lsip_support_pruning_plan_1.md`.
   Reason: Route 4 is useful if Synthesis wants an obstruction sidecar with a
   narrower exact support format, but it does not move directly toward a
   positive proof.
5. Sketcher to `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`.
   Reason: Route 5 may be powerful after exact seed cells exist, but the
   boundary-event and path-cover evidence requirements are heavier.

Recommended active next owner: Sketcher, target
`sketch/bernstein_cell_certificate_bridge_plan_1.md`, with explicit
instructions to state only local certificate lemmas and to keep any global
cell cover or numerator construction as a Computation Auditor obligation.

Generator and Verifier should remain blocked until Synthesis 6 selects a
route and the selected Sketcher/Computation sidecars produce generator-ready
local statements or exact certificate data.

## Search or Audit Needs
- SourceTheoremScout: NONE for broad PR interpolation, T-system, Cauer/Routh,
  proper-position, or Herglotz theorem names. Those audits have already found
  source gaps for the common-numerator step.
- Sketcher: local bridge statements for Bernstein positivity, strict-margin
  persistence, HB ratio-separation, LSIP support pruning, or one-parameter
  continuation.
- Computation Auditor: exact formulas, margins, cell data, support data, or
  CAD/Sturm/SOS certificates only after a local bridge has been stated.
- Definition Auditor: only if a selected route changes the accepted
  Definition 11.1 convention; no such change is proposed here.

BRAINSTORM_DONE output=routes/brainstorm_after_synthesis_5_local_derivation_1.md
