# Brainstorm Routes

## Constraint
`obstruction-first`

Filled problem-specific inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Current decomposition: no canonical decomposition is available; use `sketch/target_contract.md`, `recovery/branch_recovery_after_synthesis_5.md`, and route history as the current target-state inputs.
- Route history: `STATUS.md`, `routes/regulator_after_synthesis_5_1.md`, `routes/counterexample_after_synthesis_4_1.md`, `routes/counterexample_after_synthesis_4_replay_1.md`, `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`, `routes/projective_spr_region_tangency_obstruction_1.md`, `routes/source_theorem_lsip_farkas_spr5_1.md`, `routes/sos_dual_common_spr5_obstruction_1.md`, `routes/kyp_separate_pi_obstruction_dual_1.md`, `routes/computation_spr5_encoding_1.md`, and the additional route-history notes listed below.
- Diversity constraint: `obstruction-first`
- Output file: `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`

Accepted target preserved: one terminal obstruction must give an explicit real rational or algebraic monic quintic interval family whose four accepted Kharitonov vertices are Hurwitz stable and for which no real exact-order-five numerator `b(s) in P^5` can make all four vertex ratios strictly positive real under Definition 11.1. The normalized chart `b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5` may be used only with the audited `b0>0` scaling bridge.

Hard exclusions applied:
- Do not reuse Candidate 4 as an obstruction; it has the exact common one-pole witness `rho=2393/5000`.
- Do not replay Candidates 1-3 with the same rational support rows already checked.
- Do not use the same-frequency `E/O` rectangle straddle as terminal evidence.
- Do not use one-pole failure, WSPR failure, common-`P` KYP failure, sampled phasor spans, floating near-circuits, boundary/degenerate evidence, solver status, or tool absence as terminal evidence.
- Every obstruction route below requires exact replay by LSIP/Farkas, Markov-Lukacs/SOS, separate-`P_i` KYP, CAD/Sturm/resultants, or equivalent semialgebraic data.

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_5.md`
- `routes/regulator_after_synthesis_5_1.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/computation_spr5_encoding_1.md`
- Additional route-history context: `routes/brainstorm_after_recovery_obstruction_1.md` and `routes/brainstorm_after_synthesis_5_redesign_1.md`

## Candidate Routes

### Route 1: Dual-First Algebraic LSIP Circuit
- Summary: Generate the endpoint box and the finite-support obstruction certificate simultaneously by solving the LSIP dual equations before committing to endpoints.
- Key idea: Treat the exact LSIP obstruction rows
  ```text
  q_i(t)+v_i(t).(b1,b2,b3,b4,b5)>0
  ```
  as the design object. Choose a support skeleton with rows on at least three distinct frequencies and at least three vertices, then solve
  ```text
  sum_j lambda_j v_{i_j}(t_j)=0,
  sum_j lambda_j q_{i_j}(t_j)=-mu,  lambda_j >= 0,  mu >= 0,
  ```
  together with Kharitonov endpoint-compatibility and strict Hurwitz determinant inequalities. The support frequencies may be algebraic with isolating intervals; they should not be the previously replayed rational rows.
- Obstruction signature: a nonnegative six-row LSIP circuit, with seven rows retained as fallback, whose support is multi-frequency and whose constant term is nonpositive. The certificate must directly cancel all five normalized numerator variables.
- Exact endpoint-generation strategy: start from exact unknowns `(l_j,u_j,t_m,lambda_m,mu)`, impose the accepted vertex pattern
  ```text
  k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5),
  ```
  solve the dual-cancellation equations over a rational or algebraic cell, then choose an interior sample with `l_j <= u_j` and positive Hurwitz determinants. This reverses the old workflow: the dual circuit determines the box rather than a preselected box determining the rows.
- No-common certificate format: exact finite-support LSIP/Farkas data from `routes/source_theorem_lsip_farkas_spr5_1.md`: support rows `(i_j,t_j)`, exact nonnegative multipliers, cancellation of all five `b` variables, and exact nonpositive constant. Exact Hurwitz determinant tables for all four vertices are separate required data.
- Candidate lemmas:
  - Normalized common `SPR5` infeasibility is certified by the compact strict LSIP finite-support alternative.
  - A multi-frequency algebraic circuit satisfying the displayed cancellation equations rules out every normalized exact `P^5` numerator.
  - The chosen vertices are realized by one interval endpoint box and satisfy the strict Hurwitz determinant checklist.
- Required sources or definitions: Definition 11.1; exact `F_SPR5` row formula and `b0=1` scaling bridge from `routes/computation_spr5_encoding_1.md`; compact strict LSIP alternative from `routes/source_theorem_lsip_farkas_spr5_1.md`; accepted Kharitonov vertex pattern and fixed-numerator interval bridge.
- Likely blockers: the cancellation equations may force an interval box outside the Hurwitz region, or the only circuits may have negative multipliers. Algebraic supports can become too large to replay without a compact certificate.
- Counterexample or obstruction risks: a phasor-span explanation, floating circuit, or finite-grid infeasibility report is not evidence. The endpoint and circuit data must be exact.
- Next owner and file target: Counterexample Hunter to `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`, with required handoff to Computation Auditor at `routes/lsip_algebraic_multifrequency_replay_1.md` before proof-review.
- Failure mode: `NO_ALGEBRAIC_LSIP_BOX` if every exact circuit cell either violates Hurwitz stability, interval compatibility, nonnegative multipliers, or exact replay.
- Proof-review/Verifier gate: only after an exact endpoint box, Hurwitz table, LSIP support rows, multipliers, cancellation table, and fixed-numerator vertex-to-interval bridge are written. ProofReview should review the obstruction packet before any fresh Verifier.
- Why materially different from prior obstruction branches: it does not reuse Candidates 1-3 or their rational rows, does not use Candidate 4, and does not start from sampled phasor sectors or near-circuits. The obstruction is designed as an exact algebraic dual object first.
- Difference from current route: current completed branches have certificate formats or failed candidate replays; this route asks for a new inverse-design mechanism that couples endpoint generation to exact finite-support duality.
- Verifier checkability: high if support is rational; medium if algebraic supports require isolating intervals and signed-subresultant replay.

### Route 2: SOS Moment-Dual Inverse Endpoint Design
- Summary: Prescribe exact Markov-Lukacs/SOS dual moment functionals first, then solve for a robust endpoint box that makes them a no-common-`P^5` certificate.
- Key idea: Use the all-frequency dual format from `routes/sos_dual_common_spr5_obstruction_1.md` as the design template. Instead of searching for an SDP dual after choosing a box, choose simple exact PSD moment vectors `y_i=(y_{i0},...,y_{i5})` whose Hankel and localizing matrices are visibly PSD, impose cancellation of the five common numerator coefficients, normalize `<y,(1+t)^5>`, and solve the remaining affine equations for vertex coefficients compatible with interval endpoints.
- Obstruction signature: four exact PSD moment functionals satisfying
  ```text
  M0(y_i) >= 0,  M1(y_i) >= 0,
  sum_i <y_i,v_i,r> = 0 for r=1,...,5,
  sum_i <y_i,(1+t)^5> = 1,
  sum_i <y_i,q_i> <= 0.
  ```
  This is an all-frequency certificate, not a sampled-row obstruction.
- Exact endpoint-generation strategy: pick low-rank rational PSD moment matrices, or algebraic moment vectors with exact Gram decompositions, then solve the linear coefficient identities for a four-vertex tuple constrained to the accepted Kharitonov pattern. After obtaining a candidate tuple, recover intervals `(l_j,u_j)`, enforce `l_j <= u_j`, and choose an exact interior point of the Hurwitz determinant region.
- No-common certificate format: exact Markov-Lukacs/SOS dual identity with PSD certificates for `M0(y_i)` and `M1(y_i)`, coefficient-cancellation table for every `b1,...,b5`, normalization, and nonpositive constant. This can be replayed without relying on an SDP solver.
- Candidate lemmas:
  - The Markov-Lukacs moment dual is a complete certificate format for fixed normalized common `SPR5` infeasibility.
  - Exact PSD moment vectors with the displayed cancellation equations contradict any strict margin representation.
  - The solved vertex tuple is a valid Kharitonov quadruple from one robustly Hurwitz interval family.
- Required sources or definitions: `F_SPR5` encoding; Markov-Lukacs/SOS half-line positivity format; exact degree-five numerator convention; fixed-numerator Kharitonov bridge.
- Likely blockers: the inverse linear equations may produce non-Hurwitz vertices, or the PSD ansatz may be too restrictive. A candidate dual can accidentally certify only a bounded relaxation unless the degree-five Markov-Lukacs format is complete.
- Counterexample or obstruction risks: floating SDP dual rays, numerical PSD eigenvalues, or failed rationalization are non-terminal. Common WSPR or one-pole failures must not be folded into the SOS certificate.
- Next owner and file target: Computation Auditor to `routes/sos_dual_inverse_design_spr5_obstruction_1.md`.
- Failure mode: `SOS_INVERSE_DESIGN_NO_BOX` if no exact PSD moment ansatz yields interval-compatible Hurwitz vertices and a valid nonpositive constant; `SOS_DUAL_WEAK_ONLY` if it proves only a weak or lower-order boundary statement.
- Proof-review/Verifier gate: proof-review only after exact PSD/Gram data, endpoint box, Hurwitz determinants, dual normalization, cancellation identities, and strictness bridge are recorded. Fresh Verifier should check both the SOS dual and the interval-family reduction.
- Why materially different from prior obstruction branches: `routes/sos_dual_common_spr5_obstruction_1.md` recorded the SOS format but found no box. This route makes the SOS dual variables the endpoint-generation mechanism, rather than replaying old endpoint candidates or rational finite rows.
- Difference from current route: it uses all-frequency conic duality directly and avoids projective closure heuristics, same-frequency rectangles, one-pole subfamilies, WSPR, and common-`P` KYP.
- Verifier checkability: high for rational PSD Gram decompositions; medium for algebraic PSD data with exact minors or certified Gram factors.

### Route 3: Separate-KYP Margin-Dual Inverse Box
- Summary: Generate a robust endpoint box from an exact separate-storage KYP margin dual, not from common-storage failure or numerical SDP infeasibility.
- Key idea: Use the complete fixed-family KYP formulation with one common numerator and four independent storage matrices `P_i`. Prescribe sparse exact PSD dual matrices `U_i,V_i`, then solve the affine cancellation equations backward for denominator coefficients and a strict margin contradiction
  ```text
  sum_i <U_i,G_i(P_i,rho)> + sum_i <V_i,H_i(b,P_i,rho)>
    = gamma0 - gamma1 rho,
  gamma0 <= 0, gamma1 > 0.
  ```
  If the resulting vertices are interval-compatible and Hurwitz, this certifies no strict common numerator.
- Obstruction signature: an exact separate-`P_i` KYP margin-dual certificate that cancels all storage entries and all five common numerator variables while leaving a negative expression for every `rho>0`.
- Exact endpoint-generation strategy: choose PSD dual blocks with a small rational Gram factorization, impose coefficient cancellation for all entries of each independent `P_i` and for `b1,...,b5`, solve the resulting affine/algebraic constraints for the four vertex coefficient rows, and then select an exact interval endpoint box with positive Hurwitz determinants. The box is generated by margin-dual feasibility, not by one-pole or sampled stress.
- No-common certificate format: exact KYP margin-dual data from `routes/kyp_separate_pi_obstruction_dual_1.md`: endpoint box, matrices `A_i,B,C_i(b)`, exact PSD `U_i,V_i`, coefficient-cancellation table, and exact `gamma0 <= 0`, `gamma1 > 0`.
- Candidate lemmas:
  - Strict `SPR5` for fixed Hurwitz vertices is equivalent to separate-`P_i` strict KYP feasibility.
  - The margin-dual certificate rules out strict feasibility, including boundary-only weak feasibility.
  - The four KYP denominators are the accepted Kharitonov vertices of one robust interval box.
- Required sources or definitions: strict positive-real/KYP theorem in the convention already audited; exact companion realization; accepted exact `P^5` normalization; Kharitonov stability and interval bridge.
- Likely blockers: exact PSD duals may be large, and solving cancellation equations backward may be overdetermined. A weak-only SDP dual may not rule out strict feasibility unless the margin variable is handled exactly.
- Counterexample or obstruction risks: common-`P` infeasibility is explicitly rejected. Numerical SDP status, floating dual rays, or weak boundary failure without the margin contradiction are non-terminal.
- Next owner and file target: Computation Auditor to `routes/kyp_margin_dual_inverse_box_spr5_obstruction_1.md`.
- Failure mode: `KYP_MARGIN_DUAL_NO_BOX` if no exact separate-`P_i` margin dual yields a robust interval box; `KYP_COMMON_P_ONLY` if the search collapses to a common-storage certificate.
- Proof-review/Verifier gate: proof-review only after exact PSD certificates, full affine cancellation tables, Hurwitz determinants, and strict margin data are written. Fresh Verifier must check that the certificate uses separate storage matrices and preserves the accepted target.
- Why materially different from prior obstruction branches: previous KYP work supplied a format but no certificate and rejected common-`P` evidence. This route inverts the separate-`P_i` margin-dual equations to generate the box and forbids common-storage shortcuts.
- Difference from current route: it is a target-preserving exact KYP obstruction design, not a universal KYP theorem search or solver-status report.
- Verifier checkability: medium; high only if the dual blocks are small with rational Gram decompositions.

### Route 4: CAD Cell Witness for Endpoint and Numerator Quantifiers
- Summary: Search for an exact robust-Hurwitz endpoint cell whose projection proves that every normalized numerator violates at least one all-frequency SPR inequality.
- Key idea: Use CAD or signed-resultant/Sturm data to eliminate the numerator variables and certify a bad endpoint cell directly:
  ```text
  exists endpoints with Hurwitz determinants >0
  and forall x in R^5, exists i and t>=0 with F_i(t;x) <= 0.
  ```
  The route should produce one exact sample endpoint box from such a cell, plus a replay certificate showing why all normalized numerators fail.
- Obstruction signature: a quantifier-elimination certificate for a concrete robust endpoint box or an endpoint cell, with algebraic frequency witnesses or sign-invariant cells covering all `x=(b1,...,b5)`.
- Exact endpoint-generation strategy: set up endpoint variables and Hurwitz determinant inequalities first, choose a small active-pattern template only to guide CAD projection, then let the CAD cell supply exact endpoint samples. The endpoint box must be an interior robust-Hurwitz sample, not a boundary or degenerate guide.
- No-common certificate format: CAD/QE projection polynomials, sign-invariant cell decomposition in numerator space, exact rational/algebraic sample points, and for each cell an exact vertex/frequency witness with `F_i(t;x) <= 0`. A smaller equivalent resultant/Sturm certificate is acceptable if it covers all numerator cells.
- Candidate lemmas:
  - The normalized common `SPR5` feasibility problem is a semialgebraic statement after adding the half-line positivity or CAD witness formulation.
  - The CAD cell certificate covers all normalized numerator variables and all relevant frequency cases.
  - The endpoint sample belongs to the strict robust-Hurwitz region.
- Required sources or definitions: exact `F_SPR5` row formula; Hurwitz determinant checklist; strict normalization bridge; accepted vertex-to-interval reduction. No WSPR or one-pole convention is involved.
- Likely blockers: full CAD in five numerator variables plus endpoints may be too large. A partial CAD can easily become only a local failure or sampled search unless the coverage certificate is explicit.
- Counterexample or obstruction risks: projective tangency contact, closure-only failure, and boundary weak feasibility are non-terminal unless the CAD certificate proves no strict normalized interior point.
- Next owner and file target: Computation Auditor to `routes/cad_endpoint_cell_spr5_obstruction_1.md`.
- Failure mode: `CAD_CELL_NO_CERT` if the computation produces only projection attempts, local cells, floating tangencies, or tool-absence notes; `BOUNDARY_ONLY_CELL` if the obstruction cell lies outside strict robust Hurwitz or exact `P^5`.
- Proof-review/Verifier gate: proof-review only after a complete CAD/QE or equivalent exact cell certificate, endpoint box, Hurwitz determinant table, and interval bridge are recorded. Verifier should reject any packet that supplies only a tangency locator or sampled no-interior claim.
- Why materially different from prior obstruction branches: `routes/projective_spr_region_tangency_obstruction_1.md` recorded the projective chart and boundary equations but no exact no-interior certificate. This route makes the CAD/QE endpoint cell the primary artifact and demands full quantifier coverage.
- Difference from current route: it does not infer obstruction from phasor spans, near-circuits, or closure contact; it requires a replayable semialgebraic certificate.
- Verifier checkability: medium if the CAD transcript is small and cell witnesses are exact; low if projection data are large or not independently replayable.

### Route 5: Routh-Slack Stress Box With Exact Dual Replay
- Summary: Generate endpoint boxes in Routh-Hurwitz slack coordinates designed to stay far from stability boundary while stressing common `P^5` feasibility, then require exact LSIP/SOS/KYP replay.
- Key idea: Prior degenerate and near-boundary guides either violated robust Hurwitz or produced positive one-pole witnesses. This route deliberately parameterizes vertices by positive Routh determinant ratios and lower-bounds each determinant slack before searching for a no-common certificate. The obstruction signature must come from exact dual replay, not from being near the stability boundary.
- Obstruction signature: a robust-Hurwitz interior box with declared determinant slack margins and one of the accepted exact no-common certificates: algebraic LSIP circuit, SOS moment dual, separate-`P_i` KYP margin dual, or CAD cell.
- Exact endpoint-generation strategy: use variables such as
  ```text
  Delta1, Delta2/Delta1, Delta3/Delta2, Delta4/Delta3, a5
  ```
  or another exact Routh-ratio chart to generate Hurwitz vertices with built-in slack. Then impose interval endpoint compatibility and optimize symbolic stress objectives derived from the exact row coefficients, not sampled one-pole margins. Final endpoints must be rational or algebraic and replayed exactly.
- No-common certificate format: this is an endpoint-generation route, so it must end by selecting one of the complete exact certificate formats above. A stress score, one-pole failure, or boundary margin is not a certificate.
- Candidate lemmas:
  - Routh-ratio coordinates give an exact open chart for strict quintic Hurwitz vertices.
  - The selected vertex tuple corresponds to one interval endpoint box.
  - The exact replay certificate rules out all normalized `P^5` numerators.
- Required sources or definitions: quintic Hurwitz determinant checklist; exact `F_SPR5` row coefficients; accepted Kharitonov pattern. If Routh-ratio invertibility is used, its domain and endpoint bridge must be recorded.
- Likely blockers: a slack-rich search region may be mostly positive; the stress objective may only refute one-pole or WSPR templates unless tied to an exact dual format.
- Counterexample or obstruction risks: one-pole failure, WSPR failure, finite sampled stress, or a broad phasor span remains non-terminal. Boundary or degenerate evidence is deliberately excluded by determinant slack constraints.
- Next owner and file target: Counterexample Hunter to `routes/counterexample_routh_slack_exact_dual_spr5_obstruction_1.md`, then Computation Auditor for the selected replay format.
- Failure mode: `ROUTH_SLACK_NO_OBSTRUCTION_SIGNATURE` if it produces only positive stress boxes or no exact dual-replay-ready signature.
- Proof-review/Verifier gate: only after the selected exact replay route certifies no common `P^5` numerator for the slack-rich endpoint box. ProofReview should audit that the Routh chart did not silently restrict the original interval-family target.
- Why materially different from prior obstruction branches: it rejects boundary/degenerate and one-pole-centered evidence and uses robust-stability slack as a design constraint. It also avoids Candidate 4 and the already replayed rational rows.
- Difference from current route: prior Routh-ratio work was a positive cell-cover attempt; this branch uses Routh slack as obstruction endpoint engineering, with terminal force only from exact dual replay.
- Verifier checkability: medium, depending on which exact replay certificate is ultimately selected.

## Ranked Recommendation
1. Active next owner: Counterexample Hunter to `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`. Route 1 is the best obstruction-first restart because it asks for a small exact no-common certificate and changes endpoint generation materially: algebraic dual-circuit first, endpoint box second.
2. Computation Auditor to `routes/sos_dual_inverse_design_spr5_obstruction_1.md`. Route 2 is the strongest all-frequency alternate because the SOS dual format is complete for fixed boxes and inverse design avoids replaying old candidates.
3. Computation Auditor to `routes/kyp_margin_dual_inverse_box_spr5_obstruction_1.md`. Route 3 is the best LMI alternate, provided it stays in the separate-`P_i` margin-dual system.
4. Computation Auditor to `routes/cad_endpoint_cell_spr5_obstruction_1.md`. Route 4 is the most comprehensive exact route, but likely has the heaviest replay burden.
5. Counterexample Hunter to `routes/counterexample_routh_slack_exact_dual_spr5_obstruction_1.md`. Route 5 is useful if Synthesis wants another endpoint-generation branch that avoids boundary and one-pole diagnostics.

After the selected branch writes an endpoint box and exact certificate-ready data, route to ProofReview before a fresh Verifier. Do not send any Brainstormer packet, candidate-only packet, failed search, or certificate-format-only packet to Verifier as terminal obstruction evidence.

## Search or Audit Needs
- Computation Auditor: exact algebraic LSIP support solving, signed-subresultant/Sturm replay for algebraic frequencies, and cancellation-table checks.
- Computation Auditor: exact Markov-Lukacs/SOS moment-dual replay with PSD Gram or minor certificates.
- Computation Auditor: exact separate-`P_i` KYP margin-dual replay; common-`P` certificates remain rejected.
- Computation Auditor: CAD/QE or equivalent cell certificates only if the transcript covers all normalized numerator variables and strictness cases.
- Counterexample Hunter: endpoint-generation packets must include robust Hurwitz determinant tables and an exact no-common signature compatible with one of the replay formats.
- Source Theorem Scout: needed only if a replay route challenges the already recorded LSIP, SOS, KYP, positivity, or fixed-numerator interval-bridge preconditions.

BRAINSTORM_DONE output=routes/brainstorm_after_synthesis_5_obstruction_first_1.md
