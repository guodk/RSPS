# Route Synthesis

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/synthesis.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_5.md`
- `routes/regulator_after_synthesis_5_1.md`
- `routes/brainstorm_after_synthesis_5_local_derivation_1.md`
- `routes/brainstorm_after_synthesis_5_exact_computation_1.md`
- `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`
- `routes/synthesis_5.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`
- `routes/source_theorem_tsystem_spr5_row_cone_1.md`

Filled synthesis inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Candidate route files: the three post-Synthesis-5 Brainstormer rebuild packets, their redesign precursor, and the reusable/no-cert packets listed above
- Route history: `STATUS.md`, `routes/synthesis_5.md`, `routes/regulator_after_synthesis_5_1.md`, `recovery/branch_recovery_after_synthesis_5.md`
- Output file: `routes/synthesis_6.md`

Accepted target preserved in this synthesis: either prove that every robustly Hurwitz stable monic quintic interval family admits one fixed real exact-order-five numerator `b(s) in P^5` making `b(s)/a(s)` SPR for every denominator in the family, or produce one exact robustly Hurwitz interval-family obstruction ruling out every common exact `P^5` numerator under Definition 11.1.

## Candidate Comparison
| Candidate | Target preserved | Statement-drift risk | Source risk | Computation/replay burden | Novelty vs failed branches | Verifier checkability | Main concern |
|-----------|------------------|----------------------|-------------|---------------------------|----------------------------|-----------------------|--------------|
| Bernstein cell certificate bridge, active Sketcher path `sketch/bernstein_cell_certificate_bridge_plan_1.md` | yes, if exact `P^5`, four-vertex fixed-numerator bridge, and strict margins stay explicit | low-medium: local certificate lemmas are narrower than the target | low: relies on `F_SPR5`, compactification, and elementary Bernstein positivity, not a broad theorem-name audit | medium after Sketcher; high only if a full-domain cover is attempted | high: avoids PR/T-system/Cauer/proper-position/Herglotz source gaps, one-pole-only rules, WSPR, and repeated rational rows | high for finite exact certificates; medium for a large cover | It certifies supplied numerators or cells; a global cover remains a separate Computation Auditor obligation. |
| Algebraic extreme-support or cell exact certificate, `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` | yes, if it supplies exact endpoint data or a complete exact positive/negative atlas | medium: normalization, interval bridge, and strictness must remain explicit | low-medium: LSIP/Farkas and `F_SPR5` packages are already usable | high: algebraic supports, isolating data, or cell certificates are expensive | medium-high: changes from repeated rational row replay to algebraic support or exact cell data | high if complete algebraic rows/margins are supplied | Prior exact computations repeatedly ended as no-cert packets; this branch must not return only a format or failed tooling report. |
| Multifrequency algebraic LSIP obstruction, `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md` | yes only after exact robust-Hurwitz box plus no-common `P^5` certificate replay | high: candidate generation can drift into heuristic, boundary, one-pole, or sampled evidence | low-medium after LSIP package, but high if support equations need new algebraic facts | medium-high for candidate generation, then high for replay | high: dual-circuit first, endpoint box second; not Candidate 4, same-frequency rectangle, or old rational rows | high after exact replay; low at candidate-only stage | Counterexample Hunter can produce only candidates; Computation Auditor replay and proof-review are mandatory before Verifier. |
| Exact SOS/KYP inverse dual alternates | yes when Markov-Lukacs/SOS or separate-`P_i` KYP data are exact and complete | medium: weak/boundary infeasibility and common-`P` evidence must be excluded | medium: fixed-instance formats exist, but strict margin bridges must be included | high: exact PSD Gram/minor and cancellation tables may be large | medium: uses existing formats but asks for actual exact dual data, not solver status | high if rational/algebraic PSD data are readable | Floating SDP rays, weak-only data, or common-storage KYP are non-terminal. |
| CAD/Sturm-Habicht atlas or endpoint-cell obstruction | yes if coverage of all normalized numerator variables or all endpoint-domain cells is exact | low for a complete atlas; high for partial cells | low: semialgebraic encoding is established | very high | medium: previous CAD/projective/ratio packets found charts but no certificates | medium-high if transcript is small and replayable; low if huge or tool-only | Full CAD/coverage may be infeasible; partial covers are proof obligations, not terminal evidence. |
| Local margin, HB ratio-separation, support-pruning, or one-parameter continuation alternates | yes as local lemmas or certificate simplifiers only | medium | low-medium | medium | medium-high as local bridges, but not terminal routes | medium-high for local statements | These should be used as fallback bridge isolation, not as final proof or obstruction claims. |

## Recommended Direction
- Candidate or hybrid: activate the Bernstein cell certificate bridge first, with Sketcher as the next owner at `sketch/bernstein_cell_certificate_bridge_plan_1.md`. Keep Computation Auditor sidecars queued for exact Bernstein data or algebraic LSIP certificates, and keep Counterexample Hunter queued only for multifrequency algebraic obstruction candidate generation.
- Why: this is the smallest target-preserving next owner with the lowest source and definition risk. It turns the already audited `F_SPR5` half-line inequalities into finite exact certificate obligations for supplied numerators or cells, rather than asking another broad theorem audit to supply the missing common-numerator theorem. It is also more immediately checkable than a fresh algebraic LSIP/SOS/KYP/CAD computation, while remaining materially different from one-pole cells, WSPR templates, projective tangency without no-interior data, T-system source gaps, and repeated rational finite-row replays.
- Required Sketcher work:
  - State only local certificate lemmas: compactified Bernstein positivity for one supplied `(k_i,b)`, endpoint-cell persistence for affine Bernstein margins, and the final bridge ledger for exact `P^5`, strictness, and fixed-numerator Kharitonov vertex-to-interval use.
  - Separate local certificate validity from any global cell-cover or universal numerator construction.
  - Name the exact Computation Auditor sidecar target and the required data format; do not write proof text for the original theorem.
- Required audits before proof:
  - Exact compactified `F_SPR5` and normalization bridge from `routes/computation_spr5_encoding_1.md`.
  - Exact Bernstein coefficient formulas and strict positive margins for all four vertices or declared cells.
  - Exact Hurwitz determinant tables for any endpoint cells or bad boxes.
  - A finite cover ledger if the route is used for a universal positive proof.
  - Exact LSIP/SOS/KYP/CAD replay data if the route instead produces an obstruction.
  - Fixed-numerator Kharitonov vertex-to-interval SPR bridge before any terminal interval-family conclusion.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Bernstein cell certificate bridge plan | Sketcher | `sketch/bernstein_cell_certificate_bridge_plan_1.md` | Precise local lemma DAG for compactified Bernstein positivity, endpoint-cell persistence, strict margins, exact `P^5` normalization, and fixed-numerator four-vertex bridge obligations | Active. Stop if the plan asserts a global common-numerator theorem, treats local examples as universal, or lacks a Computation Auditor certificate ledger. If precise, continue to the rank-2 sidecar, not Generator. |
| 2 | Bernstein certificate sidecar or positive cover | ComputationAuditor | `routes/bernstein_cell_spr5_certificate_1.md`; if it aims globally, `routes/bernstein_subdivision_spr5_positive_cover_1.md` | Exact compactified Bernstein coefficients, rational/algebraic positive margins, Hurwitz determinant margins, numerator data or cell selectors, and a finite coverage tree if global | Stop on sampled margins, local-only cells presented as universal, uncovered endpoint cells, or tool-absence reports. If a complete cover appears, route to Sketcher for proof-DAG extraction before Generator. |
| 3 | Algebraic LSIP extreme-support or exact cell certificate | ComputationAuditor | `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` | New algebraic support frequencies with isolating data, nonnegative multipliers, five cancellation identities, nonpositive constant, endpoint box and Hurwitz table; or a complete exact positive/negative cell certificate | Retry only with genuinely new algebraic support/cell data. Stop on old rational rows, floating near-circuits, certificate formats without data, or Candidate 4 obstruction use. Complete obstruction data must go through proof-review before Verifier. |
| 4 | Multifrequency algebraic LSIP obstruction candidate generation | CounterexampleHunter | `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md` | Exact endpoint-generation mechanism from multi-frequency LSIP circuit equations, interval compatibility, robust Hurwitz determinant margins, and replay-ready support signature | Stop if only heuristic candidates, sampled phasor spans, same-frequency rectangle straddles, boundary data, one-pole failures, or invalid Hurwitz boxes appear. Any candidate must hand off to ComputationAuditor at `routes/lsip_algebraic_multifrequency_replay_1.md`. |
| 5 | SOS moment-dual exact replay or inverse design | ComputationAuditor | `routes/exact_sos_moment_dual_spr5_ansatz_1.md` or `routes/sos_dual_inverse_design_spr5_obstruction_1.md` | Exact Markov-Lukacs moment vectors, PSD Gram/minor certificates, coefficient-cancellation table, normalization, endpoint box, and Hurwitz table | Stop on floating SDP rays, weak-only infeasibility, incomplete PSD certificates, or endpoint boxes without robust Hurwitz replay. Complete packets need proof-review before Verifier. |
| 6 | Separate-storage KYP margin-dual route | ComputationAuditor | `routes/exact_kyp_margin_dual_spr5_certificate_1.md` or `routes/kyp_margin_dual_inverse_box_spr5_obstruction_1.md` | Exact separate-`P_i` KYP dual matrices, PSD certificates, all storage and numerator coefficient cancellations, strict margin contradiction, endpoint box, and Hurwitz table | Stop on common-`P`/common-storage evidence, numerical SDP status, weak boundary failure, or missing strict margin. |
| 7 | CAD/Sturm-Habicht decision atlas or endpoint-cell obstruction | ComputationAuditor | `routes/qe_cad_common_spr5_decision_atlas_1.md` or `routes/cad_endpoint_cell_spr5_obstruction_1.md` | Projection polynomials, sign-invariant cells, algebraic samples, cell coverage of all endpoint or numerator variables, and exact per-cell positivity or no-common witnesses | Stop on partial CAD, unverified projection output, uncovered cells, closure-only tangency, or tool absence. A full atlas must be converted into a specialist-owned DAG before Generator. |
| 8 | Secondary local bridge isolation | Sketcher | `sketch/local_margin_neighborhood_bridge_plan_1.md`, `sketch/hb_ratio_separation_bridge_plan_1.md`, `sketch/reduced_lsip_support_pruning_plan_1.md`, or `sketch/one_parameter_spr5_continuation_bridge_plan_1.md` | One narrow local lemma with exact hypotheses and a named computation sidecar; no broad theorem-name or target-equivalent bridge | Activate only if the Bernstein bridge is too conservative or unusable. Stop if the output only verifies supplied examples or restates the target. |
| 9 | Post-Synthesis-6 regulator | Regulator | `routes/regulator_after_synthesis_6_1.md` | Classification of active and alternate branch outcomes, reusable evidence, rejected terminal language, and next owner or recovery need | Activate only after the selected branch and enough alternates fail or become owner-ambiguous. Do not claim terminal exhaustion without named exhausted artifacts and the branch-budget standard. |

## Generator And Verifier Gates
- Generator remains blocked. No current packet contains a specialist-owned generator-ready DAG for the original universal theorem, and no current packet contains an obstruction-ready exact certificate. A Brainstormer packet, Synthesis packet, local certificate idea, or source-gap packet is not enough.
- Generator may be unblocked only after a specialist-owned Sketcher or Computation Auditor artifact records every load-bearing construction, exact certificate, source theorem, strictness margin, interval bridge, and final assembly obligation for the accepted target.
- Verifier remains blocked. There is no complete proof candidate and no exact robustly Hurwitz endpoint obstruction with exact no-common normalized `P^5` certificate.
- Verifier may be unblocked only after a complete specialist-owned proof candidate, or after an obstruction packet with explicit endpoints, Kharitonov vertices, Hurwitz determinant table, exact LSIP/SOS/KYP/CAD or equivalent no-common certificate, and proof-review acceptance. Fresh structural and detailed verification are required.

## Rejected Directions
- Do not send `routes/synthesis_6.md`, any Brainstormer packet, or any current no-cert computation/source packet to Generator or Verifier.
- Do not treat WSPR evidence, empty WSPR intersection, lower-order numerators, one-pole-only failures, common-`P` KYP failure, or common-storage LMI failure as terminal for the exact `P^5` target.
- Do not retry deterministic one-pole endpoint rules, the refuted HB WSPR slot template, fixed slot/scale menus, sector-center rules, generic Helly/KKM/gluing, pairwise segment synthesis, or fixed-denominator theorem names as the four-way common-numerator theorem.
- Do not use PR interpolation, T-system, Cauer/Routh, proper-position, Herglotz, Bezoutian, Hermite, or KYP source labels without an independent exact bridge; the Synthesis-5 queue already classified those as source gaps or needs-local-derivation.
- Do not replay Candidates 1-3 with the same rational rows or near-circuit data, and do not use Candidate 4 as an obstruction; it has an exact common one-pole witness.
- Do not use the same-frequency `E/O` rectangle degeneration, projective closure contact, boundary/degenerate limits, sampled phasor spans, floating solver status, missing tooling, local cells, stress boxes, or failed searches as terminal proof or counterexample language.

## Handoff
- Next owner: Sketcher
- File target: `sketch/bernstein_cell_certificate_bridge_plan_1.md`
- Queued alternates remain: YES
- Active dispatch: state the Bernstein local certificate bridge and its computation ledger only. Generator and Verifier remain blocked unless later specialist-owned artifacts supply a complete DAG or exact obstruction certificate preserving the accepted target.

SYNTHESIS_DONE output=routes/synthesis_6.md
