# Route Synthesis

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/synthesis.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/branch-queue-cookbook.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_4.md`
- `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- `routes/regulator_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/direct_hb_two_quadratic_cell_audit_1.md`
- `routes/exact_conic_obstruction_after_synthesis_4_1.md`
- `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/computation_spr5_encoding_1.md`
- Route-history sidecars read for repeat pruning: `routes/synthesis_4.md`, `routes/counterexample_after_synthesis_4_1.md`, `routes/lsip_farkas_spr5_certificate_search_1.md`, `routes/sos_dual_common_spr5_obstruction_1.md`, `routes/kyp_separate_pi_obstruction_dual_1.md`

Filled synthesis inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Candidate route files: `recovery/branch_recovery_after_synthesis_4.md`, `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`, `routes/regulator_after_synthesis_4_1.md`, `routes/counterexample_after_synthesis_4_replay_1.md`, `routes/positive_basis_spr5_cell_audit_1.md`, `routes/direct_hb_two_quadratic_cell_audit_1.md`, `routes/exact_conic_obstruction_after_synthesis_4_1.md`, `routes/source_theorem_obreschkoff_wspr_lift_1.md`, `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`, `routes/source_theorem_lsip_farkas_spr5_1.md`, `routes/computation_spr5_encoding_1.md`
- Route history: `STATUS.md`, `routes/synthesis_4.md`, `routes/regulator_after_synthesis_4_1.md`, `recovery/branch_recovery_after_synthesis_4.md`
- Output file: `routes/synthesis_5.md`

Accepted target preserved in this synthesis: for every robustly Hurwitz stable monic quintic interval family, prove existence of one fixed real exact-order-five numerator `b(s) in P^5` such that `b(s)/a(s)` is SPR for every denominator in the interval family, or produce one exact robustly Hurwitz interval-family obstruction showing no such common `P^5` numerator exists.

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| Positive-real interpolation at HB critical frequencies | yes, if it produces one common exact `P^5` numerator and an all-frequency positivity bridge | medium-high: no theorem package has been audited yet | medium: interpolation conventions, strict positivity, normalization, and exact `P^5` degree must match Definition 11.1 | low: materially different from one-pole cells, WSPR template, and conic replay | medium if a precise theorem and precondition ledger are found; low if only heuristic interpolation data appear | It may reduce to a target-equivalent common-numerator theorem unless the source theorem is independent and exact. |
| Algebraic one-pole cell theorem | yes, direct numerator `b(s)=(s+rho)^5` in `P^5` | low: mostly computation/certificate risk | low if `rho>0` and exact degree are recorded | medium-high: one-pole witnesses and local cells were already audited | high with CAD/QE, Sturm-over-CAD, or exact SOS certificates | Strong local evidence exists, but no global endpoint rule or full robust-Hurwitz cell cover was produced. |
| Projective/tangency obstruction route | yes, if it gives one robust endpoint box and rules out all normalized `P^5` numerators | medium: relies on exact algebraic geometry/certificate setup | medium-high: closure, strictness, and `b0=1` normalization need bridges | low-medium: changes from finite-row replay to boundary/tangency geometry | medium with exact CAD/resultant/Sturm data; low with floating near-circuits | Closure or tangency evidence can miss strict feasibility unless the no-interior bridge is exact. |
| Exact conic replay with stronger tooling | yes, through audited LSIP/Farkas, Markov-Lukacs/SOS, or separate-`P_i` KYP dual formats | low-medium: source/certificate formats are already recorded | low-medium: strict margins and normalization still need explicit data | high unless new exact tooling or new algebraic support data appear | high if exact dual rows, PSD data, and cancellation tables are supplied | Prior replays found no certificate; repeating the same rational rows or floating solver statuses is non-terminal. |
| Route redesign from accumulated evidence | possible, depending on produced mechanisms | medium | medium | low only if constraints exclude exhausted patterns | not directly checkable until a new concrete branch is named | Brainstorming is useful only if it yields materially new owners or theorem/certificate shapes. |
| Common-WSPR or Bezoutian completion bridge | conditionally, but only after a common WSPR seed and `P^5` lift or a true four-cone theorem | high | high for WSPR; medium for fixed-denominator encodings | high: bridge isolation already found no generator-ready DAG | low now | Current packets classify the load-bearing common-intersection lemmas as unsourced near-target obligations. |

## Recommended Direction
- Candidate or hybrid: positive-real interpolation at HB critical frequencies, owned first by SourceTheoremScout at `routes/source_theorem_pr_interpolation_hb_slots_1.md`.
- Why: this is the most materially new executable branch in the recovery portfolio. It can fail early at the source/precondition audit stage, does not require unavailable exact CAD/SDP tooling before the first step, and avoids repeating the refuted WSPR template, deterministic one-pole rules, generic gluing, common-`P` KYP, and the same finite LSIP rows. It is not a proof route yet; it is only a source-theorem and bridge-risk audit.
- Required Sketcher work: none before the source audit. If the Source Theorem Scout records an independent target-preserving interpolation theorem with exact preconditions, Sketcher should next isolate a DAG at `sketch/pr_interpolation_hb_slots_bridge_plan_1.md`. If the theorem returns only fixed-denominator encodings, WSPR-only data, low-order statements, or target-equivalent assertions, no Sketcher handoff is warranted.
- Required audits before proof:
  - Definition 11.1 exact `P^5` convention and no hidden monic-numerator restriction.
  - Exact `F_SPR5(t)` all-frequency encoding and `b0>0` scaling bridge from `routes/computation_spr5_encoding_1.md`.
  - Exact HB denominator critical-frequency data and its dependence on robust Hurwitz stability.
  - Exact interpolation theorem statement, source or derivation route, strictness/precondition ledger, and non-circularity audit.
  - Exact bridge from finite or critical-frequency interpolation constraints to `F_i(t)>0` for every `t>=0` and every vertex.
  - Fixed-numerator Kharitonov vertex-to-interval SPR bridge before any terminal interval-family conclusion.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Positive-real interpolation at HB critical frequencies | SourceTheoremScout | `routes/source_theorem_pr_interpolation_hb_slots_1.md` | Exact theorem package for positive-real, Nevanlinna-Pick, Caratheodory-Fejer, Hermite, or related interpolation with fixed quintic denominator data; critical-frequency preconditions from HB slots; exact `P^5` convention; strict all-frequency bridge; non-circularity audit | Active. Stop if the theorem is only fixed-denominator membership, WSPR-only, low-order, numerical interpolation, pairwise interpolation, or target-equivalent without independent source. If usable, route to Sketcher for `sketch/pr_interpolation_hb_slots_bridge_plan_1.md`, not directly to Generator. |
| 2 | Algebraic one-pole cell theorem | ComputationAuditor | `routes/one_pole_algebraic_cell_theorem_1.md` | A declared full-domain semialgebraic implication for existence of `rho>0` in `b(s)=(s+rho)^5`, or a finite cell cover of the robust-Hurwitz endpoint domain, with exact CAD/QE, Sturm-over-CAD, Markov-Lukacs/SOS, or Positivstellensatz certificates | Retry only with actual exact global cell/certificate tooling or a sharply new finite cell family. Stop on local cells near `(s+1)^5`, stress-box anchors, denominator-200 bands, simple endpoint-derived rules, or tool-absence reports. If a cover appears, hand to Sketcher, not Generator. |
| 3 | Projective/tangency obstruction route | ComputationAuditor | `routes/projective_spr_region_tangency_obstruction_1.md` | One explicit rational or algebraic robust endpoint box; normalized common-`P^5` feasibility region in a projective or compactified chart; exact boundary/tangency equations; CAD/resultant/Sturm certificate proving no strict feasible numerator; strictness and `b0=1` bridges | Stop if evidence is only phasor span, heuristic near-circuit, sampled boundary, closure contact without a no-interior certificate, or one-pole failure. If exact no-common data appear, route through proof-review and then fresh Verifier. |
| 4 | Exact conic replay with stronger tooling | ComputationAuditor | `routes/exact_conic_replay_stronger_tooling_1.md` | Exact LSIP finite-support, Markov-Lukacs/SOS moment-dual, or separate-`P_i` KYP dual data for Candidates 1-3 or a new endpoint box; exact PSD/cancellation tables; exact robust Hurwitz determinants; no floating-only solver status | Retry only if new exact polyhedral/CAD/SDP/SOS tooling, algebraic-frequency support generation, or hand-checkable dual data are available. Stop on the already replayed rational supports, Candidate 4 obstruction use, or certificate formats without actual dual data. |
| 5 | Route redesign from accumulated evidence | Brainstormer | `routes/brainstorm_after_synthesis_5_redesign_1.md` | New mechanisms explicitly avoiding exhausted one-pole endpoint rules, refuted HB WSPR template, generic Helly/KKM/gluing, common-`P` KYP, fixed-denominator-only Bezoutian use, and repeated finite-support searches | Activate after ranks 1-4 fail or become blocked. Stop if the output renames old branches without changing construction, theorem package, obstruction mechanism, invariant, or certificate format. If materially new branches appear, route to Synthesis. |
| 6 | Regulator after Synthesis 5 queue | Regulator | `routes/regulator_after_synthesis_5_1.md` | Classification of ranks 1-5, reusable work, unusable support, rejected terminal language, and either next owner or documented branch-budget status | Activate only after materially different queued branches fail or become owner-ambiguous. If no branch-budget exhaustion standard is met, Regulator should select the smallest remaining owner rather than stop. |

## Generator And Verifier Gates
- Generator remains blocked. No current artifact supplies a non-circular generator-ready DAG for the original universal statement. A Source Theorem Scout result for PR interpolation is not itself a proof DAG; it can only unlock Sketcher or Computation Auditor side work if it records an independent theorem, exact preconditions, and all bridge obligations.
- Generator may be unblocked only after a specialist-owned DAG or construction packet records every load-bearing construction, source theorem, exact certificate, strictness margin, WSPR-to-`P^5` lift if used, and fixed-numerator vertex-to-interval bridge.
- Verifier remains blocked. There is no complete proof artifact and no exact obstruction artifact with explicit endpoints, robust Hurwitz certificate, exact no-common normalized `P^5` certificate, and accepted interval-to-vertex bridge.
- Verifier may be unblocked only for a specialist-owned proof candidate preserving the original quantifiers, or for an obstruction-ready packet that has exact endpoint data plus LSIP/SOS/KYP/CAD or equivalent no-common-`P^5` certificate. Fresh structural and detailed verification are required.

## Rejected Directions
- Do not send any current post-Synthesis-4 packet to Generator or Verifier.
- Do not treat common WSPR, empty WSPR, WSPR local cells, or WSPR algorithm failure as terminal without a simultaneous exact lift to one common `P^5` SPR numerator.
- Do not retry the refuted HB WSPR slot template `C(t)=(t-r1)(t-r3)`, `L(t)=lambda(r2-t)` as a proof route.
- Do not cite Obreschkoff/common interlacing, Bezoutian/Hermite criteria, oscillatory matrices, sign-regular completion, Helly/KKM/Klee, or pairwise segment synthesis as the four-way common-numerator theorem without an independent exact source or a specialist-owned local derivation.
- Do not use fixed-denominator Bezoutian/Hermite or KYP criteria as existence theorems; they are per-instance encodings unless paired with a common-numerator bridge or exact obstruction data.
- Do not use common-`P` KYP infeasibility as target evidence; the accepted fixed-family formulation allows separate `P_i`.
- Do not retry deterministic one-pole rules already exactly refuted: `rho1=m1/5`, `rho2=m2/(2m1)`, `rho3=m3/m2`, `rho4=2m4/m3`, `rho5=5m5/m4`, their median, or their midrange.
- Do not treat the certified centered one-pole cell, accumulated stress-box one-pole witnesses, denominator-200 anchor bands, or other local positive examples as universal proof.
- Do not retry the tested coefficient midpoint, width-drift, phasor-radius, sector-center, endpoint midpoint, gap-mid, endpoint min-max, full adjacent gap-mid, or finite slot/scale menus as universal construction rules without a materially new exact rule statement.
- Do not retry the root-slot sign-circuit obstruction based only on forced signs at roots of `E_i` and `O_i`; that sign architecture was refuted as quadratically realizable.
- Do not report LSIP/Farkas, SOS, or KYP certificate formats as obstructions without one explicit robust endpoint box and exact dual data.
- Do not replay Candidates 1-3 using only the same rational support rows or heuristic near-circuits from `routes/counterexample_after_synthesis_4_replay_1.md`; stronger tooling or new algebraic support data are required.
- Do not use Candidate 4 as an obstruction candidate; it has an exact common one-pole positive witness with `rho=2393/5000`.
- Do not treat failed searches, solver absence, floating SDP/LP statuses, sampled margins, row limits, or heuristic phasor spans as proof or counterexample evidence.

## Handoff
- Next owner: SourceTheoremScout
- File target: `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- Queued alternates remain: YES
- Active dispatch: audit positive-real interpolation at HB critical frequencies as a source-theorem package. The branch must return an exact theorem/precondition/non-circularity audit or a blocked source-gap packet. It must not write proof text, and it must not be sent directly to Generator or Verifier.

SYNTHESIS_DONE output=routes/synthesis_5.md
