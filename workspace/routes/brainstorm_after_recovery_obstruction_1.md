# Brainstorm Routes

## Constraint
`obstruction-first`

Filled problem-specific inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Current decomposition: no canonical decomposition supplied; use `sketch/target_contract.md` and route history as the active target-state inputs.
- Route history: `STATUS.md`, `routes/regulator_after_recovery_1.md`, `recovery/branch_recovery_after_synthesis_2.md`, `routes/synthesis_3.md`, and the completed route packets listed below.
- Diversity constraint: `obstruction-first`
- Output file: `routes/brainstorm_after_recovery_obstruction_1.md`

Additional assignment constraints preserved:
- A terminal obstruction must be an explicit robustly Hurwitz stable monic quintic interval family with no common real exact-order-five numerator `b(s) in P^5` making all four accepted Kharitonov vertex ratios SPR.
- The obstruction must not be replaced by failed search, empty WSPR, pairwise or segment failure, finite-grid solver infeasibility without an exact dual certificate, solver `unknown`, or algorithm failure.
- The routes below avoid simply rerunning the previous broad exact obstruction search unless they specify a new structural certificate shape.
- This packet proposes routes and next owners only. It is not proof text, not a canonical lemma DAG, and not a verification packet.

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/regulator_after_recovery_1.md`
- `recovery/branch_recovery_after_synthesis_2.md`
- `routes/synthesis_3.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/direct_spr_farkas_search_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/counterexample_search_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/brainstorm_after_recovery_direct_constructive_1.md`
- Supporting context also read: `routes/brainstorm_obstruction_1.md`.

## Obstruction Standard
- True obstruction: exact endpoints, accepted four Kharitonov vertices, exact robust Hurwitz certificate, and an exact certificate that no normalized `b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5` satisfies `F_SPR5_i(t)>0` for all `t>=0` and all four vertices. The `b0=1` chart must be justified by the audited fact that strict SPR forces `b0>0` and positive scaling preserves SPR.
- Exact finite-frequency obstruction: acceptable only with a rational or algebraic Farkas/Motzkin dual ray for finitely many necessary frequency inequalities. A grid LP status or sampled infeasibility report is not enough.
- WSPR evidence: non-terminal unless a separate accepted theorem converts it into no common exact `P^5` SPR numerator. Empty WSPR is not a counterexample to the target.
- Pairwise or segment evidence: non-terminal because the source segment theorem gives only two-denominator common numerators. The target needs one numerator for all four vertices.
- KYP evidence: a common-`P` infeasibility certificate is not enough. A target obstruction must use the exact separate-`P_i` KYP formulation, or another complete exact SPR formulation.

## Candidate Routes

### Route 1: Full `P^5` HB Root-Slot Sign Circuit
- Summary: Design a vertex quadruple whose denominator even/odd roots force an impossible sign pattern for the two quadratic pieces of any exact quintic numerator.
- Core obstruction idea: For a denominator vertex write
  ```text
  E_i(t)=a_{i1}t^2-a_{i3}t+a_{i5},  O_i(t)=t^2-a_{i2}t+a_{i4}.
  ```
  For an exact quintic numerator write
  ```text
  B_e(t)=b1 t^2-b3 t+b5,  B_o(t)=b0 t^2-b2 t+b4.
  ```
  The audited SPR numerator is
  ```text
  F_i(t)=B_e(t)E_i(t)+t B_o(t)O_i(t).
  ```
  At roots of `E_i`, positivity forces signs of `B_o`; at roots of `O_i`, positivity forces signs of `B_e`. Choose exact rational HB root slots for the four vertices so these necessary sign requirements force either `B_e` or `B_o` to alternate sign at too many ordered positive points for a quadratic.
- Exact certificate format: rational interval endpoints; exact rational or quadratic-algebraic roots of every `E_i` and `O_i`; exact sign table for `E_i` and `O_i` at the selected root frequencies; a one-page quadratic sign impossibility certificate by Sturm signs or ordered sign changes; exact Routh-Hurwitz or HB stability checks for all four vertices; the accepted fixed-numerator vertex-to-interval bridge recorded as a separate source obligation.
- Why it avoids failed branches: It is direct `P^5` SPR, not WSPR. It does not retry the refuted template `C(t)=(t-r1)(t-r3)`, `L(t)=lambda(r2-t)`. It uses root frequencies forced by denominator geometry rather than a broad sampled-frequency search.
- Candidate lemmas:
  - Root-evaluation necessity lemma for `F_i(t)>0` at roots of `E_i` and `O_i`.
  - Quadratic sign-circuit contradiction lemma for one of `B_e`, `B_o`.
  - Kharitonov-realization lemma converting the chosen root-slot vertices into one interval endpoint box.
- Required sources or definitions: Definition 11.1; exact `F_SPR5` split from `routes/computation_spr5_encoding_1.md`; Hermite-Biehler reading for quintic stability if used; accepted Kharitonov vertex pattern and fixed-numerator vertex reduction.
- Likely blockers: The forced sign circuit may be incompatible with the four vertices coming from one coefficient interval box. Robust Hurwitz stability may prevent the most aggressive slot placement. A sign contradiction at roots must account for roots shared or nearly shared by `E_i` and `O_i`.
- Counterexample or obstruction risks: A contradiction for a restricted numerator parameterization is not enough; the sign circuit must apply to every exact quintic numerator. WSPR-slot failure must not be substituted for the direct `B_e,B_o` conditions.
- Difference from current route: Previous HB work refuted one sufficient WSPR construction. This route searches for necessary full-`P^5` sign conditions that could rule out all numerators.
- Smallest next owner/file target: Computation Auditor to `routes/root_slot_sign_circuit_spr5_obstruction_1.md`, with Counterexample Hunter only if the auditor first needs heuristic root-slot candidate generation.
- Verifier checkability: high if the final sign table and quadratic contradiction are exact.

### Route 2: Extreme Phasor-Sector Box With Exact Finite-Frequency Circuit
- Summary: Build interval boxes whose vertex phasors impose a finite exact halfspace circuit on normalized numerator coefficients.
- Core obstruction idea: In the normalized chart `b0=1`, each vertex-frequency condition is an affine halfspace
  ```text
  q_i(t)+v_i(t).(b1,b2,b3,b4,b5)>0.
  ```
  Instead of scanning random boxes, design endpoint boxes by maximizing phasor sector width at a small set of exact frequencies. The target certificate is a positive affine circuit among these halfspaces: nonnegative exact multipliers cancel the five numerator variables and leave a nonpositive constant.
- Exact certificate format: rational interval endpoints; exact Hurwitz determinants for the four vertices; exact frequencies `t_m in Q_{\ge 0}` chosen by the sector construction; nonnegative rational multipliers `lambda_{i,m}` satisfying
  ```text
  sum lambda_{i,m} v_{i,m,r}=0  for r=1,...,5,
  sum lambda_{i,m} q_{i,m} <= 0.
  ```
  This is a true obstruction because all-frequency SPR would imply these finitely many strict inequalities. It is not merely finite-grid infeasibility.
- Why it avoids failed branches: `routes/direct_spr_farkas_search_1.md` and `routes/direct_spr_exact_lp_or_qe_2.md` were broad searches. This route changes the candidate-generation mechanism: frequencies and endpoint widths are selected to create a low-support oriented circuit from extreme phasor sectors.
- Candidate lemmas:
  - Sector-width-to-halfspace-normal lemma identifying frequencies likely to expose incompatible numerator normals.
  - Exact finite-frequency Farkas certificate lemma in the normalized `b0=1` chart.
  - Rationalization lemma replacing a floating sector design by exact rational endpoints and frequencies without losing the dual circuit.
- Required sources or definitions: Definition 11.1; `F_SPR5` affine row encoding; fifth-order Hurwitz determinant checklist; scaling bridge for `b0=1`; Kharitonov reduction.
- Likely blockers: Prior exact searches found many positive stress boxes, so the sector-width mechanism may still fail. A phasor sector wider than a right angle at individual frequencies need not force a global contradiction in the coefficient variables.
- Counterexample or obstruction risks: Solver-reported grid infeasibility, row limits, or floating sector plots are non-terminal. The route is terminal-capable only after the exact dual multipliers are written and independently replayable.
- Difference from current route: It keeps the finite-frequency obstruction format but replaces unguided endpoint scanning with a geometry-driven circuit design.
- Smallest next owner/file target: Computation Auditor to `routes/phasor_sector_farkas_obstruction_1.md`.
- Verifier checkability: high for a small rational dual circuit; medium if the circuit requires algebraic frequencies.

### Route 3: Separate-`P_i` KYP Infeasibility Dual
- Summary: Use the exact fixed-family KYP formulation as an obstruction certificate for one candidate box, allowing separate storage matrices for the four vertices.
- Core obstruction idea: `routes/source_theorem_kyp_order5_1.md` records that for fixed Hurwitz vertices, common SPR is equivalent to strict KYP feasibility with one common numerator and four separate matrices `P_i`. A counterexample can be certified by exact infeasibility of this separate-`P_i` LMI system for one robustly stable endpoint box.
- Exact certificate format: rational endpoint box; exact companion matrices `A_i`, shared `B`, and affine `C_i(b)`; normalization `b0=1`; exact semidefinite Farkas certificate for a weak relaxation strong enough to imply no strict solution, using PSD multipliers whose linear combination cancels all entries of `P_i` and all numerator variables and leaves an impossible constant inequality. If strictness is handled with a margin variable, the certificate must quantify over every positive margin or produce a contradiction already for the non-strict relaxation.
- Why it avoids failed branches: The previous KYP packet did not find a universal robust LMI theorem and warned that common-`P` is only sufficient. This route uses KYP only as a per-instance complete encoding with separate `P_i`, then asks for an exact separation certificate.
- Candidate lemmas:
  - Fixed-quadruple separate-`P_i` KYP equivalence lemma, sourced from the KYP packet.
  - Strict-to-weak infeasibility bridge identifying which relaxation is sufficient for obstruction.
  - Exact SDP dual replay lemma over rational or algebraic coefficients.
- Required sources or definitions: Definition 11.1; strict positive-real/KYP theorem with local convention match; companion realization from `routes/source_theorem_kyp_order5_1.md`; Kharitonov vertex reduction.
- Likely blockers: Exact SDP dual certificates can be large, and rational dual rays may not exist even when algebraic rays do. Weak feasibility with no strict feasibility would require a sharper strictness certificate than a simple weak dual.
- Counterexample or obstruction risks: Common-`P` infeasibility is not target evidence. Numerical SDP infeasibility is not target evidence. A certificate must use the separate-`P_i` system or a complete equivalent.
- Difference from current route: This is not a source-theorem search for universal feasibility. It is a certificate-producing negative route for a specific interval family.
- Smallest next owner/file target: Computation Auditor to `routes/kyp_separate_pi_obstruction_dual_1.md`; Source Theorem Scout only if the strict KYP convention bridge is disputed.
- Verifier checkability: medium to high, depending on the size and exactness of the SDP dual.

### Route 4: Markov-Lukacs/SOS All-Frequency Infeasibility Dual
- Summary: Certify empty common SPR by dualizing a complete all-frequency positive-polynomial representation.
- Core obstruction idea: For each vertex, strict positivity of the quintic `F_i(t)` on `[0,infty)` can be represented by an exact Markov-Lukacs/SOS margin
  ```text
  F_i(t)-epsilon_i(1+t)^5 = sigma_{i,0}(t)+t sigma_{i,1}(t),  epsilon_i>0,
  ```
  with degree bounds from `routes/computation_spr5_encoding_1.md`. A common SPR numerator exists only if the shared coefficients `b1,...,b5` and four SOS certificates exist simultaneously. A no-common-SPR obstruction can be an exact dual certificate for infeasibility of this all-frequency conic system.
- Exact certificate format: rational endpoint box; exact Hurwitz certificates; declared degree bounds for `sigma_{i,0}` and `sigma_{i,1}`; primal coefficient identities for all four vertices; an exact conic dual or Positivstellensatz identity over rational/algebraic coefficients proving that no `b`, positive margins, and PSD Gram matrices can satisfy those identities. The certificate must include the `b0=1` scaling bridge.
- Why it avoids failed branches: It is not a finite-grid LP and not a broad QE search without a certificate. The all-frequency requirement is built into the cone representation. It does not use WSPR, pairwise segment gluing, or common-`P` KYP.
- Candidate lemmas:
  - Strict positivity on `[0,infty)` to Markov-Lukacs margin lemma for degree five.
  - Shared-numerator SOS feasibility encoding lemma.
  - Exact conic-dual infeasibility replay lemma.
- Required sources or definitions: `F_SPR5` encoding; positivity-certificate formats from `routes/computation_spr5_encoding_1.md`; Definition 11.1; Kharitonov vertex reduction.
- Likely blockers: Exact rationalization of SDP/SOS duals may be difficult. If the dual proves only failure of a bounded-degree or numerically rounded relaxation, the result is non-terminal.
- Counterexample or obstruction risks: A floating SDP dual, solver `infeasible`, or failed rationalization is only search evidence. The Markov-Lukacs representation must be complete for the strict polynomial positivity class being used.
- Difference from current route: Previous obstruction searches either used finite sampled rows or did not have exact CAD/SOS tooling. This route makes the all-frequency dual certificate the central object.
- Smallest next owner/file target: Computation Auditor to `routes/sos_dual_common_spr5_obstruction_1.md`.
- Verifier checkability: high if the final certificate is a compact exact polynomial identity; medium if it is a large exact Gram-dual transcript.

### Route 5: Projective Tangency Geometry of the Four SPR Regions
- Summary: Seek a box where the four open convex SPR regions meet only in projective closure, forcing every candidate numerator onto a weak or lower-order boundary.
- Core obstruction idea: In the normalized chart, each vertex region is an open convex subset of `R^5`; in the unnormalized coefficient cone, the regions are open cones in numerator space. A genuine obstruction may occur when pairwise and perhaps triple intersections exist, but the four-way intersection collapses to boundary data:
  ```text
  b0=0, or F_i(t0)=0, or F_i(t0)=F_i'(t0)=0
  ```
  for exact boundary frequencies. The certificate would prove that every common weak/projective solution lies in the forbidden boundary and that no strict exact-order-five interior point exists.
- Exact certificate format: rational interval endpoints; exact robust Hurwitz certificate; projective normalization of numerator coefficients covering all `b in P^5` up to positive scale; exact algebraic boundary equations for active tangencies; CAD/QE or signed-resultant certificate showing the closure intersection is contained in the boundary union and has no `b0>0` strict point; optional exact witnesses showing pairwise intersections remain nonempty so the obstruction is genuinely four-way.
- Why it avoids failed branches: It is not generic Helly/KKM gluing and does not infer anything from pairwise data alone. It also does not rerun direct feasibility search; it targets the boundary geometry of the SPR regions and strictness failure explicitly.
- Candidate lemmas:
  - Projective compactification lemma for positive scaling of exact-order-five numerators.
  - Closure-boundary localization lemma for the four SPR regions.
  - Tangency-elimination certificate lemma using resultants, Sturm signs, or CAD cells.
- Required sources or definitions: Definition 11.1 exact degree convention; `b0>0` scaling bridge; strict versus weak positivity on `[0,infty)`; fixed-numerator vertex reduction.
- Likely blockers: Projective elimination may be as hard as the original target. Closure intersection can be nonempty while strict intersection still exists nearby unless the boundary localization certificate is complete.
- Counterexample or obstruction risks: A boundary-limit heuristic is not a counterexample. The certificate must rule out all strict interior numerators, not merely exhibit a weak boundary candidate or an algorithmic tangency.
- Difference from current route: The earlier boundary-limit idea was only a search heuristic. This route specifies a closure/tangency certificate that directly distinguishes weak feasibility from strict SPR.
- Smallest next owner/file target: Computation Auditor to `routes/projective_spr_region_tangency_obstruction_1.md`, with Definition Auditor only if the exact-order or boundary convention is challenged.
- Verifier checkability: medium if reduced to small resultant/Sturm tables; low if it requires a large CAD transcript.

## Ranked Recommendation
1. Route 1, Full `P^5` HB Root-Slot Sign Circuit: best first obstruction rebuild because it gives a small exact certificate shape and uses denominator geometry beyond the refuted WSPR template.
2. Route 4, Markov-Lukacs/SOS All-Frequency Infeasibility Dual: strongest all-frequency certificate route and cleanest way to avoid finite-grid ambiguity.
3. Route 3, Separate-`P_i` KYP Infeasibility Dual: valuable because the KYP packet already supplies a complete fixed-family encoding; the route must stay separate-`P_i`.
4. Route 2, Extreme Phasor-Sector Box With Exact Finite-Frequency Circuit: useful if the sector construction produces a low-support exact dual, but it risks looking like prior direct Farkas search unless the phasor design is explicit.
5. Route 5, Projective Tangency Geometry of the Four SPR Regions: conceptually important for strictness and region geometry, but likely the most elimination-heavy.

## Search or Audit Needs
- Computation Auditor should reuse `routes/computation_spr5_encoding_1.md` for `F_SPR5`, Hurwitz determinants, Sturm/SOS formats, and the `b0=1` scaling bridge.
- Source Theorem Scout is needed only if KYP strictness, Hermite-Biehler slot semantics, or Lemma 11.4 preconditions become load-bearing and are not already accepted in the current packets.
- Definition Auditor is needed only if a route touches the exact-order boundary `b0=0` or tries to change `P^5` to degree-at-most-five.
- Counterexample Hunter may help generate endpoint boxes, but every route above should hand off to Computation Auditor for exact certificates before any Verifier packet.
- NONE of the following should be sent as terminal evidence: failed search, WSPR-only result, common-`P` KYP failure, pairwise or segment failure, finite-grid infeasibility without exact multipliers, solver `unknown`, or algorithm failure.

BRAINSTORM_DONE output=routes/brainstorm_after_recovery_obstruction_1.md
