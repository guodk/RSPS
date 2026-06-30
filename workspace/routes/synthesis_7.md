# Route Synthesis

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/synthesis.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_6.md`
- `routes/regulator_after_synthesis_6_1.md`
- `routes/synthesis_6.md`
- `routes/brainstorm_after_synthesis_6_global_cover_1.md`
- `routes/brainstorm_after_synthesis_6_exact_obstruction_1.md`
- `routes/brainstorm_after_synthesis_6_bridge_reduction_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/one_parameter_spr5_continuation_certificate_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/exact_sos_moment_dual_spr5_ansatz_1.md`
- `routes/exact_kyp_margin_dual_spr5_certificate_1.md`
- `routes/qe_cad_common_spr5_decision_atlas_1.md`
- `routes/bernstein_cell_spr5_certificate_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `sketch/bernstein_cell_certificate_bridge_plan_1.md`
- `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`
- `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`

Filled synthesis inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Candidate route files: the three post-Synthesis-6 Brainstormer packets and the computation/source/bridge packets listed above
- Route history: `STATUS.md`, `routes/synthesis_6.md`, `routes/regulator_after_synthesis_6_1.md`, `recovery/branch_recovery_after_synthesis_6.md`
- Output file: `routes/synthesis_7.md`

Checked comparison targets not yet present as completed artifacts:
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md`
- `routes/bernstein_subdivision_spr5_positive_cover_1.md`
- `routes/counterexample_general_algebraic_active_set_spr5_1.md`

Accepted target preserved in this synthesis: for every robustly Hurwitz stable monic quintic interval family
`K={s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 : ai in [ai-,ai+]}`, prove the existence of one fixed real exact-order-five numerator `b(s) in P^5`, depending on the interval family but not on the selected denominator, such that `b(s)/a(s)` is Definition 11.1 SPR for every `a(s) in K`; or produce one exact robustly Hurwitz interval-family obstruction ruling out every common exact `P^5` numerator under the accepted reading.

## Candidate Comparison
| Candidate | Target preserved | Statement-drift risk | Source risk | Computation burden | Novelty | Verifier checkability | Main concern |
|-----------|------------------|----------------------|-------------|--------------------|---------|-----------------------|--------------|
| Fixed-`b` Kharitonov `SPR5` bridge plus exact quintic vertex signs, target `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` | yes; reduction only, not terminal | low-medium | medium until Lemma 11.4 wording, strictness, exact `P^5`, and vertex signs are audited | low | medium; long-recorded obligation made executable | high | It will not produce a common numerator or obstruction by itself. |
| Certificate atlas assembly bridge, target `sketch/certificate_atlas_assembly_bridge_plan_1.md` | yes, if it keeps finite cover and fixed selector obligations explicit | medium | low after fixed-`b` audit | low-medium | medium | high for the bridge, medium for later atlas data | It is structural; it still needs a complete computation sidecar. |
| Routh-ratio Bernstein subdivision/global cover, target `routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md` | yes, if endpoint-compatibility and degenerate intervals are covered | medium | low after fixed-`b` audit | very high | high; strongest positive-cover successor to local certificates | medium-high if finite exact cells are small | Prior `routes/computation_routh_ratio_spr5_cell_cover_1.md` recorded coordinates only, no cover. |
| Boundary-stratified Routh cover plus interior core, target `sketch/routh_boundary_sector_spr5_bridge_plan_1.md` | yes if strict `P^5` and boundary approach stay explicit | medium-high | low after fixed-`b` audit | high | high | medium | Boundary sectors can drift into weak or lower-order limit claims. |
| General algebraic active-set LSIP inverse design, target `routes/counterexample_general_algebraic_active_set_spr5_1.md` | yes after exact endpoint/support data and replay | medium-high | low-medium; LSIP format is available, final bridge still needed | high | high; solves endpoints and row geometry jointly | high after exact data, low at candidate-only stage | Counterexample Hunter can produce candidates only; Computation Auditor replay and proof-review are mandatory. |
| Non-atomic Markov-Lukacs moment-dual inverse design, target `routes/sos_moment_inverse_design_spr5_obstruction_1.md` | yes after exact PSD, cancellation, and endpoint data | medium | medium | high | medium-high; avoids closed atomic pools | high if Gram tables are compact | Existing `routes/exact_sos_moment_dual_spr5_ansatz_1.md` is only a finite atomic no-cert packet. |
| Separate-storage KYP dual inverse design, target `routes/kyp_dual_inverse_design_spr5_obstruction_1.md` | yes if separate storage and strict margin are preserved | medium-high | medium; KYP strictness and normalization must be exact | high | medium | medium-high | Existing `routes/exact_kyp_margin_dual_spr5_certificate_1.md` closed small atom universes only. |
| CAD/Sturm-Habicht inverse endpoint-cell obstruction, target `routes/cad_sturm_habicht_inverse_cell_spr5_obstruction_1.md` | yes after complete numerator-space coverage | high | low-medium | very high | medium | medium if replayable, low if transcript-only | Existing `routes/qe_cad_common_spr5_decision_atlas_1.md` produced local positives and no atlas. |
| Definition 11.1 strict `P^5` and normalization audit, target `routes/definition_audit_spr5_strict_p5_1.md` | yes | low | medium until source wording is recorded | low | medium | high | Needed if the fixed-`b` source audit cannot fully settle exact degree, strictness, or `b0=1` use. |

## Recommended Direction
- Candidate or hybrid: activate the fixed-`b` Kharitonov `SPR5` source audit, bundling the exact quintic Kharitonov vertex-sign ledger if the Source Theorem Scout can do so without ambiguity. Queue the certificate-atlas/global-cover route and the algebraic active-set obstruction route behind it.
- Why: every positive local certificate and every four-vertex obstruction still needs the same terminal-use bridge from the four accepted vertices to the whole interval family. This audit has low computation burden, low statement-drift risk, and high verifier checkability, and it prevents a future successful computation from remaining blocked at final assembly. It is not a proof or refutation of the target.
- Required Sketcher work:
  - After a usable fixed-`b` source packet exists, isolate a certificate-atlas assembly bridge: exact finite endpoint-domain cover, one fixed exact `P^5` selector per interval-family cell, four-vertex Hurwitz and `F_SPR5>0` ledgers, strictness, degenerate intervals, and coverage checksum.
  - If the Routh-ratio cover branch cannot state boundary and endpoint-compatibility precisely, write `sketch/routh_boundary_sector_spr5_bridge_plan_1.md` before further computation.
  - Do not promote local cells, centered rays, or boxes `A/B` into universal proof language.
- Required audits before proof:
  - Source Theorem Scout: exact Lemma 11.4-style fixed-numerator vertex-to-interval `SPR5` statement, exact quintic vertex signs, Definition 11.1 compatibility, strictness, exact `P^5`, and non-circular preconditions.
  - Definition Auditor if needed: exact `P^5` convention, no monicity requirement on `b`, and legal `b0=1` normalization after strict SPR forces `b0>0`.
  - Computation Auditor for any positive route: complete finite cover, exact numerator selectors, exact Hurwitz determinant margins, compactified Bernstein/Sturm/SOS positivity margins, and degenerate interval handling.
  - Computation Auditor plus ProofReview for any obstruction route: explicit endpoints, accepted vertices, exact robust Hurwitz table, exact no-common normalized `P^5` certificate, strictness/normalization ledger, and interval bridge obligations.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Fixed-`b` Kharitonov `SPR5` bridge and exact quintic vertex-sign audit | SourceTheoremScout | `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` | Exact source statement and quantifier order; Definition 11.1 strictness; exact `P^5`; no numerator monicity; four quintic vertex signs; bridge usable in both directions for positive proof and obstruction reduction | Active. Stop if the source only proves a different WSPR/lower-order/weak statement or cannot fix the vertex pattern; then route to DefinitionAuditor or Regulator. A pass-source packet is not terminal and does not unblock Generator by itself. |
| 2 | Certificate atlas assembly bridge after fixed-`b` audit | Sketcher | `sketch/certificate_atlas_assembly_bridge_plan_1.md` | Narrow local-to-global ledger for finite endpoint-domain cover, fixed exact `P^5` selector per cell, four-vertex certificates, strictness, degenerate intervals, and coverage checksum | Activate after rank 1 is usable. Stop if it restates the target, treats local positives as global, or lacks a named computation sidecar. |
| 3 | Routh-ratio Bernstein subdivision/global positive cover | ComputationAuditor | `routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md` | Endpoint-compatible Routh-ratio domain; finite exact cell list; coverage certificate; full `P^5` numerator selector per cell; Hurwitz and compactified Bernstein/Sturm/SOS margins for all four vertices | Stop on partial cover, independent-vertex orthant coverage, uncovered degenerate intervals, sampled margins, one-pole-only templates, or tool-absence reports. A complete cover returns to Sketcher before Generator. |
| 4 | Boundary-stratified Routh cover plus compact interior core | Sketcher | `sketch/routh_boundary_sector_spr5_bridge_plan_1.md` | Exact boundary/infinity sector definitions, strict `P^5` sector templates or certificate obligations, and residual compact-core cover requirements | Activate if rank 3 cannot make boundary coverage precise. Stop on weak boundary limits, lower-order limits, or uncovered Hurwitz-boundary approach. |
| 5 | General algebraic active-set LSIP obstruction inverse design | CounterexampleHunter | `routes/counterexample_general_algebraic_active_set_spr5_1.md` | New algebraic endpoint/support skeleton; exact endpoint compatibility; robust Hurwitz margins; positive multipliers; five cancellation identities; negative constant; no old row pools or Candidate 4 | Activate if the positive-cover lane stalls or if exact obstruction data emerge. Stop on heuristic/rounded/boundary candidates, finite-pool no-cert, one-pole failure, same-frequency rectangle evidence, or missing Hurwitz margins. Hand off successful candidates to ComputationAuditor replay. |
| 6 | Non-atomic Markov-Lukacs moment-dual inverse design | ComputationAuditor | `routes/sos_moment_inverse_design_spr5_obstruction_1.md` | Exact moment vectors, PSD Gram/minor certificates, cancellation table, Markov-Lukacs normalization, endpoint box, Hurwitz table, and nonpositive contradiction constant | Retry only with non-atomic or materially new exact moment data. Stop on floating SDP rays, weak-only data, old atomic support pools, or tool absence. Complete obstruction packets require ProofReview before Verifier. |
| 7 | Separate-storage KYP dual inverse design | ComputationAuditor | `routes/kyp_dual_inverse_design_spr5_obstruction_1.md` | Exact separate-storage KYP dual matrices, PSD certificates, all storage and numerator cancellations, strict margin contradiction, endpoint box, and Hurwitz table | Stop on common-`P`, common-storage, numerical SDP status, weak boundary failure, or finite rank-one no-cert repeats. Complete obstruction packets require ProofReview before Verifier. |
| 8 | Low-parameter CAD/Sturm-Habicht endpoint-cell obstruction | ComputationAuditor | `routes/cad_sturm_habicht_inverse_cell_spr5_obstruction_1.md` | One exact endpoint cell or sample; projection polynomials; sign-invariant numerator cells; per-cell vertex/frequency witnesses or Sturm-Habicht signs; Hurwitz and strictness ledgers | Stop on partial CAD, uncovered numerator cells, closure-only tangency, solver transcript without replay data, or tool absence. Complete obstruction packets require ProofReview before Verifier. |
| 9 | Strict `P^5` definition and normalization audit | DefinitionAuditor | `routes/definition_audit_spr5_strict_p5_1.md` | Exact `P^5` convention, no monicity requirement, strict positivity convention, `b0>0` scaling chart, and rejection of WSPR/lower-order substitutions | Activate only if rank 1 does not settle these definition obligations or if a later KYP/WSPR/proper-position route reopens them. |
| 10 | Regulator after Synthesis 7 queue outcomes | Regulator | `routes/regulator_after_synthesis_7_1.md` | Classification of completed rank outcomes, reusable source or computation data, rejected terminal language, and active dispatch or recovery need | Activate only after the selected branch and enough queued alternates fail or become owner-ambiguous. Do not claim branch-budget exhaustion without the required recovery standard. |

## Generator And Verifier Gates
- Generator remains blocked for the original target. A Synthesis packet, Brainstormer packet, Source Theorem Scout audit, local Bernstein certificate, centered continuation certificate, or no-cert computation packet is not a generator-ready proof DAG.
- Generator may be considered only after a specialist-owned Sketcher/Computation artifact supplies all load-bearing constructions and bridges for a complete global proof, including exact source reductions, exact `P^5`/strictness ledgers, a complete finite cover or nonlocal construction, and final assembly obligations.
- Verifier remains blocked for the original target. There is no complete proof candidate and no proof-review-accepted obstruction packet.
- Verifier may be considered only after a complete specialist-owned proof candidate preserving the exact accepted target, or after ProofReview accepts an exact obstruction packet with explicit endpoints, accepted Kharitonov vertices, robust Hurwitz determinant table, exact no-common normalized `P^5` certificate, strictness/normalization ledger, and fixed-numerator interval bridge obligations. Fresh structural and detailed verification are required.

## Rejected Directions
- Local positives are non-terminal: the centered cells `[0,1/10]`, `[0,2/19]`, `[0,1/4]`, boxes `A/B`, stress boxes, local Bernstein margins, and the fixed numerator `(s+1)^5` do not cover all robustly Hurwitz quintic interval families.
- Failed finite searches are non-terminal: algebraic row-pool no-certs, finite-support LSIP no-certs, SOS/moment finite-ansatz no-certs, KYP rank-one atom no-certs, CAD/QE partial local positives, and no-candidate screens do not prove feasibility, do not prove obstruction absence, and do not refute the target.
- WSPR, lower-order, one-pole, common-`P`, and common-storage evidence is non-terminal for the accepted exact `P^5` target unless a separate exact lift or equivalence bridge is supplied and audited.
- Candidate 4 is rejected as an obstruction because prior exact replay records an exact common one-pole witness.
- Tool absence, interrupted computations, floating SDP/CAD status, sampled frequencies, projective closure contact, boundary-only degeneration, same-frequency rectangle evidence, and phasor-span heuristics are not mathematical evidence for either terminal direction.
- Broad theorem-name routes such as generic gluing, PR interpolation, T-system, Cauer/Routh, proper-position, Herglotz, Bezoutian, or oscillatory completion remain rejected for Generator use unless an independent exact theorem statement, preconditions, and non-circular bridge are recorded.

## Handoff
- Next owner: SourceTheoremScout
- File target: `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Queued alternates remain: YES
- Active dispatch: audit the fixed-numerator Kharitonov vertex-to-interval `SPR5` bridge and exact quintic vertex signs only. Do not dispatch Generator, Verifier, or ProofReview from this synthesis packet.

SYNTHESIS_DONE output=routes/synthesis_7.md
