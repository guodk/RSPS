# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Target contract: `sketch/target_contract.md`
- Failed artifact: `routes/synthesis_5.md`
- Failed artifact: `routes/brainstorm_after_synthesis_5_redesign_1.md`
- Failed artifact: `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- Failed artifact: `routes/one_pole_algebraic_cell_theorem_1.md`
- Failed artifact: `routes/projective_spr_region_tangency_obstruction_1.md`
- Failed artifact: `routes/source_theorem_tsystem_spr5_row_cone_1.md`
- Failed artifact: `routes/source_theorem_cauer_routh_spr5_completion_1.md`
- Failed artifact: `routes/source_theorem_proper_position_spr5_1.md`
- Failed artifact: `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`
- Failed artifact: `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- Failed artifact: `routes/source_theorem_herglotz_moment_spr5_completion_1.md`
- Verification report: NONE
- Review packet: NONE
- Recovery packet: `recovery/branch_recovery_after_synthesis_4.md`
- Route history: `STATUS.md`, `routes/regulator_after_synthesis_4_1.md`, `recovery/branch_recovery_after_synthesis_4.md`
- Bridge packet: `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- Reusable source packet: `routes/source_theorem_lsip_farkas_spr5_1.md`
- Reusable computation packet: `routes/computation_spr5_encoding_1.md`
- Process references: `/data/guodk/project/InformalProver/prompts/regulator.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/branch-queue-cookbook.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/stop-conditions.md`, `/data/guodk/project/InformalProver/.agents/skills/proof-recovery/SKILL.md`, `/data/guodk/project/InformalProver/.agents/skills/proof-recovery/reference-route-recovery.md`

## Classification
- Primary class: `route-strategy`
- Secondary classes: `context-source`, `plan-dag`, `target-obstruction`, `computation`, `dependency-precondition`
- Tags: `source-theorem`, `final-assembly`, `computation`, `dependency-precondition`, `counterexample-risk`, `repeated-blocker`
- One-line blocker: The completed Synthesis-5 and redesign branches produced source gaps, exact encodings, local diagnostics, and no-cert computation packets, but no generator-ready proof DAG and no obstruction-ready packet preserving the accepted exact `P^5` target.

The accepted target remains the universal fifth-order interval-family statement with one fixed real exact-order-five numerator `b(s) in P^5`. Generator and Verifier remain blocked: there is no specialist-owned proof candidate, no exact endpoint counterexample with a no-common-`P^5` certificate, and no proof-review packet supporting obstruction verification.

## Completed Queue Classification
| Rank | Branch | Packet | Primary outcome | Regulator classification |
|------|--------|--------|-----------------|--------------------------|
| 45 | Positive-real interpolation at HB critical frequencies | `routes/source_theorem_pr_interpolation_hb_slots_1.md` | `needs-bridge-lemma` | Source gap. Standard PR/Pick/Caratheodory-Fejer sources cover one free function or boundary interpolation, not four fixed denominators coupled by one exact `P^5` numerator or finite HB data implying all-frequency positivity. |
| 46 | Algebraic one-pole cell theorem | `routes/one_pole_algebraic_cell_theorem_1.md` | `ONE_POLE_GLOBAL_NO_CERT` | Computation no-cert. The exact one-pole semialgebraic implication and local positive cells are useful, but no full-domain cell cover, CAD/QE/SOS/Sturm certificate, or all-`rho` failure box was produced. |
| 47 | Projective/tangency obstruction route | `routes/projective_spr_region_tangency_obstruction_1.md` | `PROJECTIVE_TANGENCY_NO_CERT` | Obstruction no-cert. The normalized projective chart and tangency equations are recorded, but no exact endpoint box plus no-interior certificate exists. Candidates 1-3 remain heuristic/no-cert; Candidate 4 is positive. |
| 48 | Exact conic replay with stronger tooling | `STATUS.md`, rank 48 | retry condition unmet | Explicitly not activated. No materially new exact LP/CAD/SDP/SOS tooling or algebraic support data were available after the tooling/data audits, so repeating prior rational supports would be non-terminal. |
| 49 | Route redesign from accumulated evidence | `routes/brainstorm_after_synthesis_5_redesign_1.md` | six new route proposals | Route-strategy diagnostic. It generated materially different mechanisms, but it is not proof evidence and required specialist follow-up. |
| 50 | T-system moment cone for full `SPR5` rows | `routes/source_theorem_tsystem_spr5_row_cone_1.md` | `needs-bridge-lemma` | Source gap with reusable row geometry. Single-vertex branches are Chebyshev curves, but no mixed four-branch row-union Chebyshev/oriented-matroid theorem was sourced; duplicate infinity rows and degenerate intervals remain bridge obligations. |
| 51 | Cauer-Routh interval ladder completion | `routes/source_theorem_cauer_routh_spr5_completion_1.md` | `needs-local-derivation` | Source gap. Fixed-function Routh/Cauer/Brune criteria are usable encodings or realization tests, not a theorem that robust Hurwitz quadruples have a nonempty common ladder/numerator region. |
| 52 | Proper-position stable-pair lift | `routes/source_theorem_proper_position_spr5_1.md` | `needs-local-derivation` | Source and convention gap. Proper-position/stable-pair machinery encodes a fixed pair after half-plane and strict-boundary bridges, but no source gives a common four-vertex extension polynomial. |
| 53 | Degenerate-limit obstruction with stability-interior perturbation | `routes/counterexample_degenerate_limit_spr5_obstruction_1.md` | `DEGENERATE_LIMIT_NO_INTERIOR_CERT` | Non-terminal obstruction diagnostic. The same-frequency rectangle cancellation occurs outside robust Hurwitz stability; the robust centered perturbation has a common one-pole witness. |
| 54 | Routh-ratio full-`P^5` cell cover | `routes/computation_routh_ratio_spr5_cell_cover_1.md` | `ROUTH_RATIO_FULL_P5_CELL_COVER_NO_CERT` | Reusable exact coordinate encoding, no certificate. The Routh-ratio chart and endpoint-compatibility equations are recorded, but no finite cell cover, numerator templates, or parametric half-line certificates were produced. |
| 55 | Herglotz-moment positive-real completion | `routes/source_theorem_herglotz_moment_spr5_completion_1.md` | `needs-local-derivation` | Source gap. Herglotz/Nevanlinna/moment theorems represent one function or one sequence; no simultaneous four-denominator moment-completion theorem with one common numerator projection was found. |

## Source Gaps
- PR interpolation sources do not fix four denominators or force one common numerator.
- T-system and moment-space theorems apply branchwise, not to the full four-vertex row union.
- Cauer, Routh, Brune, Bezoutian, Hermite, KYP, and Herglotz tools are fixed-instance encodings or realization tests unless paired with an independent common-numerator theorem.
- Proper-position sources need half-plane and strict-boundary convention bridges even for fixed pairs; the all-four common-extension theorem remains near-target.
- Common WSPR or Bezoutian completion from `sketch/common_wspr_or_bezoutian_bridge_plan_1.md` remains an unsourced near-target obligation. The conditional finite-family WSPR-to-`P^5` lift is usable only after a common strict WSPR seed exists.

## Computation No-Cert Results
- One-pole evidence: exact local centered cell, exact stress-box witnesses, and exact failures of several deterministic endpoint `rho` rules; no global rule or cell cover.
- Projective/tangency evidence: normalized `b0=1` chart and boundary equations; no CAD/resultant/Sturm, LSIP, SOS, or KYP no-interior certificate.
- Routh-ratio evidence: exact invertible ratio coordinates and endpoint-sharing equations; no cells, templates, or positivity certificates.
- Degenerate-limit evidence: one exact invalid guide cancellation and a robust perturbation with a positive one-pole witness; no interior obstruction.
- Exact conic replay: stronger retry condition is unmet without new exact tooling or algebraic support data.

## Reusable Work
- `sketch/target_contract.md` fixes the exact target reading, including exact-order `P^5`, fixed numerator, and non-terminal WSPR warnings.
- `routes/computation_spr5_encoding_1.md` supplies the exact `F_SPR5` and `F_WSPR5` encodings, `b0>0` scaling chart, quintic Hurwitz determinant checklist, and exact positivity/infeasibility certificate formats.
- `routes/source_theorem_lsip_farkas_spr5_1.md` supplies a usable fixed-instance compact strict affine LSIP/Farkas alternative with finite support bound `<=6` and `<=7` fallback.
- HB denominator geometry and necessary critical-frequency sign data are reusable as denominator diagnostics only.
- One-pole local cells, stress-box witnesses, Candidate 4's exact positive witness, and the Routh-ratio chart are positive diagnostics and coordinate aids.
- The same-frequency `E/O` rectangle mechanism is pruned as a terminal obstruction shape because it is incompatible with robust Hurwitz stability in the form found.
- The repeated source packets are useful as negative source audits: they identify which classical theorem names cannot be cited as the missing common-numerator theorem.

## Rejected Terminal Interpretations
- Do not treat any current packet as a verified proof or verified obstruction.
- Do not send the current state to Generator or Verifier.
- Do not treat branch failure, source unavailability, unavailable tooling, floating solver status, sampled margins, phasor spans, or missing bridge lemmas as terminal mathematics.
- Do not treat common WSPR, empty WSPR, WSPR algorithm failure, or lower-order numerator evidence as terminal for the accepted `SPR5` target.
- Do not treat one-pole rule failures, Cauer-ladder subclass failure, common-storage KYP failure, or proper-position subclass failure as a no-common-`P^5` obstruction.
- Do not use fixed-denominator tests, one-function Herglotz/Pick interpolation, Brune realization, or Bezoutian/Hermite/KYP criteria as existence theorems for one common numerator.
- Do not use pairwise segment synthesis, generic Helly/KKM/gluing, common interlacing, Obreschkoff denominator data, or oscillatory/sign-regular labels without a sourced or specialist-derived four-way common-numerator bridge.
- Do not use the boundary same-frequency rectangle guide, degenerate low-order data, projective closure contact, or Candidate 4 as a target-preserving obstruction.

## Branch-Budget And Recovery Decision
- Terminal branch-budget exhaustion: NOT established.
- Reason: Synthesis 5 and its redesign branches are completed or explicitly blocked as non-terminal, but the latest state still lacks a post-Synthesis-5 recovery packet naming the stopped evidence for every branch, recording rejected terminal language, and selecting a restartable active branch queue. Specialist triggers remain: proof recovery, route redesign by multiple Brainstormers with distinct constraints followed by Synthesis, local bridge isolation by Sketcher, and exact certificate work only if new exact tooling or algebraic support data are declared.
- Recovery packet needed: YES.
- Owner who should write it: Orchestrator using the proof-recovery workflow.
- Required file: `recovery/branch_recovery_after_synthesis_5.md`.
- Required contents: exact blocked target; current route summary for ranks 45-55 plus rank-48 blocked status; one atomic blocker; already established/reusable evidence; unusable support; rejected terminal interpretations; non-terminal reason; branch portfolio with at least three materially different next branches; active branch queue; exactly one selected next owner and file target; explicit Generator/Verifier blocked gates; and a statement that terminal exhaustion is not claimed unless the branch-queue exhaustion standard is later met with evidence files named.

## Active Dispatch
- Next action: Write a restartable recovery packet after the completed Synthesis-5 queue and redesign queue.
- Active owner: Orchestrator using proof-recovery workflow.
- File target: `recovery/branch_recovery_after_synthesis_5.md`.
- Context to pass: `problem_5th_interval_family.md`; `sketch/target_contract.md`; `STATUS.md`; `routes/synthesis_5.md`; `routes/brainstorm_after_synthesis_5_redesign_1.md`; all rank-45 through rank-55 packets listed above; `recovery/branch_recovery_after_synthesis_4.md`; `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`; `routes/regulator_after_synthesis_4_1.md`; `routes/source_theorem_lsip_farkas_spr5_1.md`; `routes/computation_spr5_encoding_1.md`.
- Acceptance condition: `RECOVERY_DONE output=recovery/branch_recovery_after_synthesis_5.md`, with run state `RESTART_OBLIGATION`, an active branch queue, a selected next owner and file target, queued alternates preserved, and no Generator/Verifier handoff unless a complete proof candidate or obstruction-ready packet is newly supplied.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Multi-Brainstormer route rebuild with distinct constraints, followed by Synthesis | Orchestrator dispatching Brainstormer x3, then Synthesis | `routes/brainstorm_after_synthesis_5_local_derivation_1.md`; `routes/brainstorm_after_synthesis_5_exact_computation_1.md`; `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`; then `routes/synthesis_6.md` | Materially new mechanisms under distinct constraints: local-derivation/minimal-lemma, max-verifiability/exact-certificate, and obstruction-first/bypass-current-dag. Must preserve exact `P^5`, avoid exhausted theorem names and one-pole/rational-row repeats, and name next owners. | The current branch statuses first need a recovery packet so the next brainstormers receive a restartable portfolio rather than an unclassified dump of source gaps. |
| 3 | Narrow local bridge isolation from the source-gap packets | Sketcher | `sketch/post_synthesis_5_core_bridge_plan_1.md` | One sharply stated local lemma or a ranked rejection among PR interpolation, T-system row union, Cauer/Routh ladder, proper-position extension, and Herglotz-moment completion. Near-target lemmas must be marked as obligations, not proof support. | It risks selecting another near-target bridge without first comparing branch-budget and restart shape. |
| 4 | Exact algebraic certificate route using new support data or tooling | ComputationAuditor | `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` | New exact CAD/QE, Sturm-over-CAD, SOS/Positivstellensatz, algebraic LSIP support, or replayable cell-cover data. Reusing prior rational supports, sampled tangencies, or tool-absence reports is rejected. | Current audits found no new exact tooling or algebraic support data; recovery must decide whether this branch is executable. |
| 5 | Multi-frequency obstruction candidate generation | CounterexampleHunter | `routes/counterexample_multifrequency_spr5_obstruction_1.md` | Explicit rational or algebraic robust-Hurwitz endpoint box plus a stated multi-frequency obstruction signature compatible with LSIP/SOS/KYP/CAD replay; not the same-frequency rectangle straddle and not Candidate 4. | Prior obstruction branches have no certificate-ready object; this should be queued only with a planned exact replay owner. |
| 6 | Definition/convention audit for proper-position route if selected | DefinitionAuditor | `routes/definition_audit_strict_stable_pair_spr5_1.md` | Accepted right-half-plane strict stable-extension convention, real-coefficient bridge, boundary at `t=0` and infinity, and relation to Definition 11.1. | Only needed if the proper-position branch is revived; it does not solve the common-extension problem by itself. |

## Do Not Retry
- Do not retry the same rational finite-support LSIP rows or Candidates 1-3 without new algebraic support data.
- Do not retry Candidate 4 as an obstruction; it has an exact common one-pole witness.
- Do not retry the same-frequency `E/O` rectangle degeneration as terminal obstruction; the found mechanism violates robust Hurwitz stability.
- Do not retry deterministic one-pole endpoint rules already refuted: `rho1=m1/5`, `rho2=m2/(2m1)`, `rho3=m3/m2`, `rho4=2m4/m3`, `rho5=5m5/m4`, their median, or their midrange.
- Do not retry refuted HB WSPR slot templates, fixed finite slot/scale menus, sector-center midpoint rules, common-`P` KYP, pairwise/gluing shortcuts, or fixed-denominator theorem names as if they were the four-way common-numerator theorem.

## Route History Update
Append only if the Orchestrator updates route history:

```text
- 2026-06-02: Regulator after Synthesis 5 classified the completed Synthesis-5 and redesign queue as primary `route-strategy` with secondary `context-source`, `plan-dag`, `target-obstruction`, `computation`, and `dependency-precondition` classes. PR interpolation, T-system, Cauer/Routh, proper-position, and Herglotz/moment packets returned source gaps or needs-local-derivation; one-pole, projective/tangency, Routh-ratio, and degenerate-limit branches returned exact encodings or diagnostics but no certificate; exact conic replay was not activated because stronger tooling/data were absent. No proof DAG or obstruction-ready packet exists. Active dispatch recommended: Orchestrator using proof-recovery workflow to `recovery/branch_recovery_after_synthesis_5.md`; Generator and Verifier remain blocked; terminal branch-budget exhaustion is not claimed.
```

## Orchestrator Notes
This state is `RESTART_OBLIGATION`, not verified proof, verified obstruction, human-needed ambiguity, or terminal branch-budget exhaustion. The next action should preserve the exact target and turn the completed Synthesis-5 queue into a restartable branch portfolio. If the recovery packet concludes that route choice is still unclear or repeated strategic failure remains the smallest blocker, the required owner shape is multiple Brainstormers with distinct constraints followed by Synthesis, not another single generic retry.

REGULATOR_DONE classification=route-strategy active_owner=OrchestratorProofRecovery queued=5 target=recovery/branch_recovery_after_synthesis_5.md
REGULATOR_DONE output=routes/regulator_after_synthesis_5_1.md
