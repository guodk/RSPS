# Brainstorm Routes

## Constraint
`max-verifiability`, with exact-certificate focus after Synthesis 5.

The non-repeating variant used here is: prefer routes whose success or failure
is checked by explicit algebraic data, not by theorem-name availability,
sampling, floating solvers, local examples, or another rational finite-row
LSIP replay.

Hard exclusions enforced in this packet:
- no repeated rational finite-support rows from prior LSIP replay;
- no sampled or floating SDP/LP/tangency evidence;
- no tool-absence reports as mathematical evidence;
- no deterministic one-pole endpoint rules already refuted;
- no local/stress-box examples as universal proof;
- no Candidate 4 obstruction use.

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_5.md`
- `routes/regulator_after_synthesis_5_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- `routes/direct_hb_two_quadratic_cell_audit_1.md`
- `routes/synthesis_5.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`

Accepted target preserved: for every robustly Hurwitz stable monic quintic
interval family, produce one fixed real exact-order-five numerator
`b(s) in P^5` that is SPR for every denominator in the family, or produce one
exact robustly Hurwitz interval-family obstruction ruling out every common
exact `P^5` numerator under Definition 11.1.

## Candidate Routes

### Route 1: Algebraic LSIP Extreme-Support Certificate
- Route name: Algebraic LSIP extreme-support certificate.
- Summary: Replace the failed rational-row LSIP replay with an algebraic
  support search for the compact strict affine LSIP alternative already
  audited in `routes/source_theorem_lsip_farkas_spr5_1.md`.
- Key idea: A no-common normalized `SPR5` obstruction can be replayed by
  finitely many exact rows `(i_j,t_j)` and multipliers `lambda_j`. Prior work
  searched rational rows. This route treats the support frequencies and
  multipliers as algebraic unknowns and derives them from cancellation,
  active-row, and nonnegativity equations.
- Exact certificate shape: one rational or algebraic endpoint box; four exact
  Kharitonov vertices; exact Hurwitz determinant table; algebraic support
  frequencies `t_j >= 0` with defining polynomials and isolating intervals;
  algebraic multipliers `lambda_j >= 0`; exact identities
  `sum lambda_j v_{i_j}(t_j)=0` in all five numerator variables and
  `sum lambda_j q_{i_j}(t_j)<=0`.
- Input data needed: `F_SPR5` row formula, `b0=1` normalization bridge,
  compact LSIP/Farkas finite-support theorem, and a new endpoint box or active
  support pattern not obtained by replaying prior rational rows.
- Next owner and file target: ComputationAuditor to
  `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`.
- Replay format: a table of rows with vertex labels, algebraic `t_j`,
  isolating intervals, algebraic `lambda_j`, exact sign certificates for
  `lambda_j`, five cancellation identities, the constant inequality, and the
  four-vertex Hurwitz determinant table.
- Candidate lemmas: none as proof text; only the already audited LSIP
  alternative and exact row encoding are used.
- Required sources or definitions: `routes/computation_spr5_encoding_1.md`,
  `routes/source_theorem_lsip_farkas_spr5_1.md`, Definition 11.1, accepted
  Kharitonov vertex pattern and fixed-numerator vertex bridge.
- Likely blockers: algebraic supports may not exist for the tested boxes; the
  active equations may be too underdetermined; a certificate may require more
  support rows than the chosen algebraic ansatz.
- Failure mode: no algebraic support data is found, or the output falls back
  to rational grids, floating LP near-circuits, or already replayed rows. That
  is non-terminal search failure, not evidence for the universal theorem.
- Generator/Verifier gate: Generator remains blocked unless Synthesis turns
  an exact certificate or exact positive atlas into a proof/obstruction plan.
  Verifier may be unblocked only after the packet contains the full endpoint
  box, Hurwitz table, algebraic support data, cancellation identities, and
  interval-to-vertex bridge ledger.
- Counterexample or obstruction risks: high if a box is selected from
  heuristic near-circuits without exact support equations.
- Difference from current route: it keeps the LSIP certificate theorem but
  changes the support data from repeated rational rows to algebraic supports.
- Verifier checkability: high if the algebraic data and isolating intervals
  are supplied.

### Route 2: Markov-Lukacs Moment-Dual Ansatz With Exact PSD Replay
- Route name: Markov-Lukacs moment-dual ansatz with exact PSD replay.
- Summary: Use the all-frequency SOS dual format already audited, but make the
  new work an exact low-rank or structured moment search over rational or
  algebraic fields, not a floating SDP run.
- Key idea: Each vertex contributes a degree-five moment vector `y_i`. A
  target obstruction is a finite algebraic certificate in the dual cone of
  polynomials nonnegative on `[0,infty)`, with all numerator coefficients
  canceled. Structured rank constraints or sparse support patterns can make
  the PSD conditions algebraic and replayable.
- Exact certificate shape: endpoint box; Hurwitz determinant table; four
  exact moment vectors `y_i=(y_i0,...,y_i5)`; PSD certificates for the Hankel
  and localizing matrices `M0(y_i), M1(y_i)` by principal minors or Gram
  factors; exact cancellation of all five numerator variables; exact
  normalization `sum_i <y_i,(1+t)^5>=1`; exact inequality
  `sum_i <y_i,q_i> <= 0`.
- Input data needed: SOS dual coefficient pairing from
  `routes/sos_dual_common_spr5_obstruction_1.md`, the normalized
  `F_SPR5` rows, and new rational/algebraic endpoint boxes not already
  certified positive.
- Next owner and file target: ComputationAuditor to
  `routes/exact_sos_moment_dual_spr5_ansatz_1.md`.
- Replay format: matrix entries for `M0(y_i),M1(y_i)`, exact PSD proof for
  each matrix, coefficient-pairing table for `q_i`, `v_i`, and `(1+t)^5`,
  plus the endpoint and Hurwitz certificates.
- Candidate lemmas: Markov-Lukacs nonnegativity on `[0,infty)` and the
  duality calculation already recorded in the SOS packet.
- Required sources or definitions: `routes/sos_dual_common_spr5_obstruction_1.md`
  and `routes/computation_spr5_encoding_1.md`.
- Likely blockers: exact PSD constraints may force high-degree algebraic
  entries; weak infeasibility may fail even when strict infeasibility is true;
  no endpoint box may support the ansatz.
- Failure mode: no exact PSD dual data satisfying all equations. A floating
  dual ray, missing SDP software, or an infeasible ansatz is non-terminal.
- Generator/Verifier gate: Generator remains blocked. Verifier may be
  unblocked only for a complete obstruction packet with exact PSD replay and
  no reliance on floating SDP status.
- Counterexample or obstruction risks: medium; this certificate is
  target-preserving when complete, but a failed ansatz says nothing about the
  target.
- Difference from current route: the prior SOS packet recorded the format but
  no certificate; this route asks for actual exact moment/PSD data.
- Verifier checkability: high.

### Route 3: Separate-Storage KYP Margin-Dual Certificate
- Route name: Separate-storage KYP margin-dual certificate.
- Summary: Search for exact semidefinite Farkas data for the complete
  fixed-family KYP formulation with four independent storage matrices.
- Key idea: Common-`P` KYP evidence is rejected, but separate `P_i` KYP is a
  target-preserving fixed-instance formulation. A strict margin-dual
  certificate can rule out every common numerator without reducing to sampled
  frequencies.
- Exact certificate shape: endpoint box; four Kharitonov vertices; exact
  companion matrices `A_i`, shared `B`, and affine rows `C_i(b)`; exact PSD
  dual matrices `U_i in S^5_+`, `V_i in S^6_+`; coefficient-cancellation table
  for every entry of every `P_i` and all five numerator variables; exact
  identity `sum_i <U_i,G_i>+sum_i <V_i,H_i>=gamma0-gamma1 rho` with
  `gamma0<=0`, `gamma1>0`.
- Input data needed: KYP fixed-vertex equivalence and dual format from
  `routes/kyp_separate_pi_obstruction_dual_1.md`, plus a new endpoint box or
  structured exact dual ansatz.
- Next owner and file target: ComputationAuditor to
  `routes/exact_kyp_margin_dual_spr5_certificate_1.md`.
- Replay format: exact matrices, PSD certificates by Gram factors or principal
  minors, affine coefficient-cancellation table, margin coefficients, and
  robust Hurwitz determinant replay.
- Candidate lemmas: strict KYP equivalence and margin-dual contradiction in
  the prior KYP packet.
- Required sources or definitions: `routes/kyp_separate_pi_obstruction_dual_1.md`
  and `routes/source_theorem_kyp_order5_1.md`.
- Likely blockers: matrix dual data may be large; exact PSD rationalization
  may fail; weak-dual data without a strict margin may not decide strict
  infeasibility.
- Failure mode: no exact PSD matrices or only common-storage/common-`P`
  infeasibility. That is rejected as target evidence.
- Generator/Verifier gate: Generator remains blocked. Verifier may be
  unblocked only after a complete separate-storage exact margin-dual packet is
  written and proof-review accepts the obstruction shape.
- Counterexample or obstruction risks: medium; this is complete for fixed
  vertices only when the strictness and fixed-numerator vertex bridge are
  explicitly included.
- Difference from current route: it requires actual exact margin-dual matrices,
  not just the KYP certificate format or common-`P` diagnostics.
- Verifier checkability: high if matrix sizes remain readable.

### Route 4: CAD/Sturm-Habicht Common-SPR Decision Atlas
- Route name: CAD/Sturm-Habicht common-SPR decision atlas.
- Summary: Build an exact finite decision atlas for the normalized
  four-vertex common `SPR5` feasibility problem over a declared endpoint or
  Routh-ratio domain.
- Key idea: Instead of searching for one global closed-form rule, produce a
  finite cell decomposition. On every cell either give a certified common
  numerator with all-frequency positivity, or give an exact no-common
  certificate. This is the most literal max-verifiability route.
- Exact certificate shape: finite cells covering the robust-Hurwitz endpoint
  domain or a declared exact subdomain-to-be-extended; projection polynomials;
  algebraic sample points with isolating intervals; per-cell numerator
  coefficients or dual data; Sturm-Habicht tables proving
  `F_i(t)>0` on `[0,infty)` or exact infeasibility identities.
- Input data needed: endpoint-domain inequalities, Kharitonov compatibility,
  `F_SPR5(t)`, and either direct endpoint coordinates or Routh-ratio
  coordinates from `routes/computation_routh_ratio_spr5_cell_cover_1.md`.
- Next owner and file target: ComputationAuditor to
  `routes/qe_cad_common_spr5_decision_atlas_1.md`.
- Replay format: a CAD projection list, cell adjacency/coverage table,
  sample-point certificates, Sturm-Habicht sign tables for each cell and
  vertex, plus exact numerator or exact dual rows/matrices for each terminal
  cell.
- Candidate lemmas: cell coverage implies universal statement after the
  fixed-numerator vertex-to-interval bridge; no mathematical proof text should
  be generated until the atlas exists.
- Required sources or definitions: `routes/computation_spr5_encoding_1.md`,
  target contract, and fixed-numerator Kharitonov bridge.
- Likely blockers: full ten-endpoint CAD may be too large; a partial atlas is
  not terminal; degenerate interval cells and Hurwitz-boundary approach cannot
  be dropped.
- Failure mode: only local cells, stress boxes, unverified CAD output, or
  uncovered cells. This is a restartable computation failure, not proof.
- Generator/Verifier gate: Generator can be considered only if the atlas
  covers the full domain and Synthesis/Sketcher extracts a proof DAG from the
  exact data. Verifier may review only a complete atlas or complete
  obstruction subpacket, not a partial cover.
- Counterexample or obstruction risks: low for statement drift if coverage is
  explicit; high for feasibility if the atlas is partial.
- Difference from current route: previous Routh-ratio and one-pole packets
  recorded coordinates and local cells but no finite atlas. This route names
  the atlas and replay data as the certificate itself.
- Verifier checkability: high for a small atlas; medium if the atlas is large
  but mechanically indexed and independently replayable.

### Route 5: Bernstein-Subdivision Positive Cover In Compactified Frequency
- Route name: Bernstein-subdivision positive cover in compactified frequency.
- Summary: Search for a proof-producing positive finite cover using
  Bernstein coefficients on compact boxes in endpoint or Routh-ratio variables
  and compactified frequency `u=t/(1+t)`.
- Key idea: For a proposed full-`P^5` numerator selector on a cell, positivity
  of the compactified polynomial can be certified by exact Bernstein lower
  bounds after subdivision. This can create a replayable proof tree without
  global CAD projection.
- Exact certificate shape: finite dyadic or algebraic boxes covering the
  robust-Hurwitz domain; exact numerator selector on each box; compactified
  polynomials `(1-u)^5 F_i(u/(1-u))`; Bernstein coefficient tables proving a
  strict positive lower bound on every box; separate Hurwitz determinant
  Bernstein certificates for the vertices if endpoint-domain coverage is
  direct.
- Input data needed: exact endpoint or Routh-ratio domain, full `P^5`
  numerator templates, compactified `F_SPR5` rows, and an exact coverage tree.
- Next owner and file target: ComputationAuditor to
  `routes/bernstein_subdivision_spr5_positive_cover_1.md`.
- Replay format: subdivision tree, box definitions, Bernstein coefficient
  lists, certified rational margins, per-box numerator formula, and coverage
  checksum. No sampled minima or floating interval arithmetic counts.
- Candidate lemmas: exact Bernstein positivity on boxes and compactified
  half-line positivity.
- Required sources or definitions: standard Bernstein positivity certificate,
  `routes/computation_spr5_encoding_1.md`, and the fixed-numerator vertex
  bridge.
- Likely blockers: numerator selectors may be discontinuous or hard to guess;
  the tree may not terminate; boundary-near cells may need algebraic rather
  than rational boxes.
- Failure mode: uncovered boxes, margins certified only numerically, or
  positive local boxes presented as universal. Non-terminal.
- Generator/Verifier gate: Generator remains blocked until the finite cover
  and selector ledger are complete. Verifier may review a complete cover with
  exact Bernstein margins and explicit bridge obligations.
- Counterexample or obstruction risks: low; this is a positive route. Failed
  subdivision does not imply falsehood.
- Difference from current route: it avoids deterministic one-pole rules and
  uses exact full-`P^5` selectors plus a replayable finite positivity tree.
- Verifier checkability: high if the tree is not too large and all margins are
  rational or algebraic.

### Route 6: Algebraic Active-Set Counterexample Generator
- Route name: Algebraic active-set counterexample generator.
- Summary: Generate endpoint boxes and active frequency patterns directly
  from exact no-common conditions, then hand them to LSIP/SOS/KYP replay.
- Key idea: Counterexample generation should no longer start from stress-box
  searches or sampled tangencies. Instead, solve a symbolic active-set system:
  endpoint variables, support frequencies, multipliers, cancellation
  equations, robust Hurwitz margins, and nonpositive constant are all imposed
  before a box is proposed.
- Exact certificate shape: an algebraic endpoint family or one isolated
  algebraic endpoint box; active row labels and support frequencies; exact
  multipliers; robust Hurwitz determinants; optional SOS/KYP dual sidecar if
  the active rows do not by themselves certify infeasibility.
- Input data needed: LSIP row formula, exact Hurwitz determinant inequalities,
  and hard exclusion list preventing Candidate 4 and prior rational rows.
- Next owner and file target: CounterexampleHunter to
  `routes/counterexample_algebraic_active_set_spr5_1.md`.
- Replay format: endpoint defining polynomials and isolating boxes; sign
  certificates for interval ordering and Hurwitz determinants; algebraic
  active frequencies and multipliers; exact cancellation and constant checks;
  declared handoff to ComputationAuditor for replay if the packet is only a
  candidate.
- Candidate lemmas: none; this is candidate generation with an exact replay
  obligation.
- Required sources or definitions: target contract, exact `F_SPR5` encoding,
  LSIP/SOS/KYP certificate formats.
- Likely blockers: the algebraic system may have no robust-Hurwitz solutions;
  candidates may still be feasible with a common numerator; active rows may
  be only necessary, not complete.
- Failure mode: an algebraic candidate without exact no-common certificate is
  non-terminal and must go to ComputationAuditor, not Verifier.
- Generator/Verifier gate: Generator is blocked. Verifier is blocked unless a
  later ComputationAuditor/ProofReview packet records a complete exact
  no-common `P^5` certificate.
- Counterexample or obstruction risks: high, because target obstruction needs
  both robust stability and full normalized common-numerator infeasibility.
- Difference from current route: it does not use sampled projective
  tangencies, phasor spans, one-pole failures, or Candidate 4. It builds
  candidate boxes from certificate equations.
- Verifier checkability: high after exact replay; low at candidate-only stage.

## Ranked Recommendation
1. ComputationAuditor to
   `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`. This is
   the recommended active next owner because it is closest to an accepted
   fixed-instance certificate theorem while avoiding the repeated rational
   finite-row LSIP replay.
2. ComputationAuditor to
   `routes/exact_sos_moment_dual_spr5_ansatz_1.md`. This is the strongest
   all-frequency obstruction format if exact PSD moment data can be produced.
3. ComputationAuditor to
   `routes/exact_kyp_margin_dual_spr5_certificate_1.md`. Keep it below the SOS
   moment-dual route because the matrix certificate is larger, but it remains
   target-preserving only with separate `P_i`.
4. ComputationAuditor to
   `routes/bernstein_subdivision_spr5_positive_cover_1.md`. This is the best
   positive exact-certificate alternate because it can produce a finite replay
   tree without theorem-name dependence.
5. ComputationAuditor to
   `routes/qe_cad_common_spr5_decision_atlas_1.md`. This is the most complete
   exact route but likely the largest computational object.
6. CounterexampleHunter to
   `routes/counterexample_algebraic_active_set_spr5_1.md`. Use this if the
   active need is new endpoint data before exact conic replay.

## Search or Audit Needs
- ComputationAuditor: algebraic LSIP support solver with isolating data and
  exact multiplier/cancellation replay; no rational-row replay unless the rows
  are new algebraic-specialized supports with exact derivation.
- ComputationAuditor: exact Markov-Lukacs/SOS moment-dual ansatz and PSD
  replay by Gram factors or principal minors.
- ComputationAuditor: exact separate-storage KYP margin-dual ansatz; common
  storage matrix evidence is rejected.
- ComputationAuditor: finite exact positive covers by CAD/Sturm-Habicht or
  Bernstein subdivision, preserving degenerate intervals and Hurwitz-boundary
  approach.
- CounterexampleHunter: algebraic active-set endpoint generation only if it
  produces replay-ready endpoint/support data and excludes Candidate 4.

BRAINSTORM_DONE output=routes/brainstorm_after_synthesis_5_exact_computation_1.md
