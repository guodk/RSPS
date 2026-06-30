# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Failed artifact: post-Synthesis-6 branch state in `routes/synthesis_6.md`, `sketch/bernstein_cell_certificate_bridge_plan_1.md`, `routes/bernstein_cell_spr5_certificate_1.md`, `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`, `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`, `routes/exact_sos_moment_dual_spr5_ansatz_1.md`, `routes/exact_kyp_margin_dual_spr5_certificate_1.md`, `routes/qe_cad_common_spr5_decision_atlas_1.md`, `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`, and `routes/one_parameter_spr5_continuation_certificate_1.md`
- Verification report: NONE
- Review packet: NONE
- Recovery packet: `recovery/branch_recovery_after_synthesis_5.md`
- Route history: `STATUS.md`, `routes/regulator_after_synthesis_5_1.md`, `recovery/branch_recovery_after_synthesis_5.md`, `routes/brainstorm_after_synthesis_5_local_derivation_1.md`, `routes/brainstorm_after_synthesis_5_exact_computation_1.md`, `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`
- Target contract: `sketch/target_contract.md`
- Process references: `/data/guodk/project/InformalProver/prompts/regulator.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/branch-queue-cookbook.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/stop-conditions.md`, `/data/guodk/project/InformalProver/.agents/skills/proof-recovery/SKILL.md`, `/data/guodk/project/InformalProver/.agents/skills/proof-review/SKILL.md`

## Classification
- Primary class: `route-strategy`
- Tags: `final-assembly`, `computation`, `dependency-precondition`, `source-theorem`, `counterexample-risk`, `repeated-blocker`
- One-line blocker: The post-Synthesis-6 queue produced exact local positive vertex certificates and several no-cert/no-candidate conic or obstruction packets, but still has no global cover, no universal common-numerator bridge, and no exact no-common-`P^5` obstruction packet.

Smallest active blocker: a restartable branch portfolio is needed before another direct branch attempt. The current state is not proof-local: there is no specialist-owned global proof DAG for the original universal statement, and no obstruction-ready packet for proof-review or Verifier.

Secondary blockers:
- Positive route: local centered cells and boxes do not cover the full robust-Hurwitz endpoint domain; a finite cover, nonlocal theorem, or exact transition mechanism is missing.
- Source/definition route: the fixed-numerator Kharitonov vertex-to-interval SPR bridge and exact fifth-order vertex pattern remain terminal-use source obligations.
- Obstruction route: LSIP, SOS moment-dual, KYP margin-dual, CAD/QE, and multifrequency active-set searches have no exact endpoint box plus no-common normalized `P^5` certificate.
- Final assembly: even local interval-family conclusions remain conditional on the fixed-numerator Kharitonov bridge; no proof text or proof candidate should be assembled.

Terminal branch-budget exhaustion is NOT established. The Synthesis-6 branches are completed or blocked as non-terminal, but the branch-budget standard requires a recovery state naming stopped evidence, unusable support, queued alternatives, remaining specialist triggers, and the absence of any executable route. That record has not yet been written for the post-Synthesis-6 state.

## Active Dispatch
- Next action: Write a restartable proof-recovery packet for the completed Synthesis-6 queue; do not dispatch Generator or Verifier.
- Active owner: Orchestrator using proof-recovery workflow
- File target: `recovery/branch_recovery_after_synthesis_6.md`
- Context to pass: `problem_5th_interval_family.md`; `sketch/target_contract.md`; `STATUS.md`; `routes/synthesis_6.md`; `sketch/bernstein_cell_certificate_bridge_plan_1.md`; `routes/bernstein_cell_spr5_certificate_1.md`; `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`; `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`; `routes/exact_sos_moment_dual_spr5_ansatz_1.md`; `routes/exact_kyp_margin_dual_spr5_certificate_1.md`; `routes/qe_cad_common_spr5_decision_atlas_1.md`; `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`; `routes/one_parameter_spr5_continuation_certificate_1.md`; prior recovery/regulator/brainstorm packets listed above.
- Acceptance condition: `RECOVERY_DONE output=recovery/branch_recovery_after_synthesis_6.md`, with run state `RESTART_OBLIGATION`, one atomic blocker, reusable local-positive and no-cert evidence, rejected terminal language, active branch queue, selected next owner and file target, queued alternates, and explicit Generator/Verifier blocked gates.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Post-local-positive route rebuild with distinct constraints | Brainstormer trio, then Synthesis | `routes/brainstorm_after_synthesis_6_global_cover_1.md`; `routes/brainstorm_after_synthesis_6_exact_obstruction_1.md`; `routes/brainstorm_after_synthesis_6_bridge_reduction_1.md`; then `routes/synthesis_7.md` | New mechanisms that either convert local positives into a global cover, generate exact obstruction-ready data, or isolate a genuinely narrower bridge; must avoid theorem-name relabeling and no-cert repeats | Recovery must first classify ranks 62-70 and supply a clean restart packet rather than sending an unclassified mixed state to brainstormers |
| 3 | Global positive Bernstein/subdivision or continuation cover | ComputationAuditor after Sketcher/Synthesis selection | `routes/bernstein_subdivision_spr5_positive_cover_1.md` or `routes/global_continuation_spr5_cover_1.md` | Finite exact cover of the full robust-Hurwitz endpoint domain, per-cell numerator selectors fixed per interval family, Hurwitz and all-frequency positivity certificates, degenerate interval handling, and coverage checksum | Current data are local cells only; a direct retry without a selected cover architecture risks producing another local-positive packet |
| 4 | Fixed-numerator Kharitonov interval bridge source audit | SourceTheoremScout or DefinitionAuditor | `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` | Exact Lemma 11.4-style statement, fifth-order vertex signs, Definition 11.1 compatibility, exact `P^5` convention, strictness, and non-circular preconditions | This bridge is necessary for terminal interval use but does not by itself supply a global cover or obstruction |
| 5 | Exact obstruction inverse design | CounterexampleHunter or ComputationAuditor | `routes/counterexample_algebraic_active_set_spr5_1.md`; `routes/sos_dual_inverse_design_spr5_obstruction_1.md`; `routes/kyp_margin_dual_inverse_box_spr5_obstruction_1.md`; or `routes/cad_endpoint_cell_spr5_obstruction_1.md` | Explicit robust-Hurwitz endpoint box plus exact LSIP/SOS/KYP/CAD or equivalent no-common normalized `P^5` certificate; proof-review before Verifier | The latest obstruction packets are no-candidate or no-cert; another direct replay needs materially new exact data or inverse-design constraints |
| 6 | Local bridge extraction only | Sketcher | `sketch/local_margin_neighborhood_bridge_plan_1.md`, `sketch/hb_ratio_separation_bridge_plan_1.md`, or `sketch/reduced_lsip_support_pruning_plan_1.md` | Narrow local lemmas with exact hypotheses and named computation sidecars; no target-equivalent common-numerator theorem | Useful only as supporting structure after recovery selects a global or obstruction-oriented route |

## Do Not Retry
- Do not route any Synthesis-6, Brainstormer, local-positive, no-cert, or no-candidate packet to Generator or Verifier for the original target.
- Do not treat the centered local cells `[0,1/10]`, `[0,2/19]`, `[0,1/4]`, boxes `A` and `B`, stress boxes, or one exact numerator `(s+1)^5` as a universal proof.
- Do not treat failed searches, missing CAD/QE/SDP tools, floating or sampled diagnostics, algebraic-row no-certs, SOS/KYP finite-ansatz no-certs, or no-candidate screens as proof of feasibility or obstruction.
- Do not use WSPR-only evidence, empty WSPR intersections, lower-order numerators, one-pole rule failures, common-`P` KYP failure, common-storage LMI failure, same-frequency rectangle degeneration, projective closure contact, boundary/degenerate guides, or phasor-span heuristics as terminal language.
- Do not use Candidate 4 as an obstruction; prior replay gives it an exact common one-pole witness.
- Do not replay Candidates 1-3 with the same rational rows, old finite support pools, or near-circuit data unless new exact algebraic support, PSD, KYP, CAD, or cell data are supplied.

## Reusable Work
- `sketch/target_contract.md` preserves the accepted universal target: one fixed real exact-order-five numerator `b(s) in P^5` for every denominator in each robustly Hurwitz monic quintic interval family, or one exact target-preserving obstruction.
- `routes/computation_spr5_encoding_1.md` remains the base encoding ledger: exact `F_SPR5`, normalized `b0=1` chart when strict SPR forces `b0>0`, and quintic Hurwitz determinant checklist.
- `sketch/bernstein_cell_certificate_bridge_plan_1.md` gives a usable local certificate DAG: compactified Bernstein positivity, exact `P^5` strictness ledger, four-vertex fixed-numerator local certificate, cell persistence obligations, and global-cover obligations.
- `routes/bernstein_cell_spr5_certificate_1.md` gives an exact local centered cell `0<=r<=1/10` with `b(s)=(s+1)^5`; all four vertices have exact Hurwitz persistence and compactified Bernstein coefficient margins, with minimum Bernstein margin `1/20`.
- `routes/qe_cad_common_spr5_decision_atlas_1.md` and `sketch/one_parameter_spr5_continuation_bridge_plan_1.md` record the centered coefficient/Sturm cell `0<=r<=2/19` for the same fixed numerator; all four vertices are Hurwitz and the displayed `F_i(t;r)` coefficients give strict all-frequency positivity on that interval.
- `routes/one_parameter_spr5_continuation_certificate_1.md` improves the centered-ray local certificate to `0<=r<=1/4`; exact Sturm checks certify Hurwitz determinants and endpoint compactified polynomials, and affine interpolation certifies positivity on `[0,1] x [0,1/4]`.
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` supplies exact local positive boxes:
  - Box `A`: `l=(47/10,49/5,99/10,24/5,19/20)`, `u=(51/10,51/5,101/10,26/5,21/20)`, minimum Hurwitz determinant `47/10`, minimum Bernstein coefficient `33/50`.
  - Box `B`: `l=(9/2,39/4,19/2,19/4,9/10)`, `u=(11/2,41/4,21/2,21/4,11/10)`, minimum Hurwitz determinant `9/2`, minimum Bernstein coefficient `9/20`.
- No-cert obstruction/conic evidence:
  - `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`: `ALGEBRAIC_LSIP_NO_CERT` for declared `Q(sqrt(5))` row pools; local positives only.
  - `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`: `MULTIFREQUENCY_ALGEBRAIC_LSIP_NO_CANDIDATE` for the decoupled quadratic-root circuit and finite deterministic universe.
  - `routes/exact_sos_moment_dual_spr5_ansatz_1.md`: `EXACT_SOS_MOMENT_DUAL_NO_CERT` for the declared atomic Markov-Lukacs moment-dual ansatz.
  - `routes/exact_kyp_margin_dual_spr5_certificate_1.md`: `EXACT_KYP_MARGIN_DUAL_NO_CERT` for declared rank-one atom universes with separate storage.
  - `routes/qe_cad_common_spr5_decision_atlas_1.md`: `QE_CAD_COMMON_SPR5_ATLAS_NO_CERT_RESTARTABLE`, with partial local positives but no projection atlas or endpoint obstruction.

## Generator And Verifier Gates
- Generator remains blocked for the original problem. It may be considered only after a specialist-owned Sketcher/Computation artifact supplies a complete global proof DAG or a local lemma whose scope is explicitly not the original target. No current packet supplies a global proof DAG.
- Verifier remains blocked. It may be considered only after a complete proof candidate for the original target, or after a proof-review-accepted obstruction packet with explicit endpoints, accepted Kharitonov vertices, exact Hurwitz determinant table, exact no-common normalized `P^5` certificate, strictness and normalization ledger, and fixed-numerator interval bridge obligations.
- Proof-review is not active now because no concrete obstruction-ready packet exists. It becomes mandatory before Verifier if a future obstruction branch supplies exact no-common data.

## Route History Update
Append only if the Orchestrator updates route history:

```text
- 2026-06-02: Regulator after Synthesis 6 classified ranks 62-70 as primary `route-strategy` with computation, final-assembly, source-theorem, dependency-precondition, counterexample-risk, and repeated-blocker tags. Reusable exact local positives include centered cells `[0,1/10]`, `[0,2/19]`, `[0,1/4]` with `b=(s+1)^5`, plus boxes `A` and `B`. Obstruction/conic branches returned no-candidate or no-cert packets: algebraic LSIP, multifrequency LSIP, SOS moment dual, KYP margin dual, and CAD/QE atlas. No global cover, generator-ready proof DAG, proof-review obstruction packet, or Verifier-ready artifact exists. Active dispatch recommended: Orchestrator proof-recovery to `recovery/branch_recovery_after_synthesis_6.md`; Generator and Verifier remain blocked; terminal branch-budget exhaustion is not claimed.
```

## Orchestrator Notes
Proof-recovery is needed rather than another direct branch attempt. The next packet should classify the exact local-positive evidence as reusable but nonterminal, record the no-cert packets as route diagnostics rather than mathematical results, reject terminal misuse explicitly, and choose one restart branch with queued alternates.

Queued alternates remain. Do not mark human-needed or branch-budget exhausted: the accepted target reading is stable, and there are remaining specialist triggers once recovery rebuilds the queue.

REGULATOR_DONE classification=route-strategy active_owner=OrchestratorProofRecovery queued=5 target=recovery/branch_recovery_after_synthesis_6.md
