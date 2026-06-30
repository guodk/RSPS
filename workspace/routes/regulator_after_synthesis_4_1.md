# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Failed artifact: `routes/synthesis_4.md`
- Failed artifact: `routes/positive_basis_spr5_constructor_1.md`
- Failed artifact: `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- Failed artifact: `routes/lsip_farkas_spr5_certificate_search_1.md`
- Failed artifact: `routes/root_slot_sign_circuit_spr5_obstruction_1.md`
- Failed artifact: `routes/sos_dual_common_spr5_obstruction_1.md`
- Failed artifact: `routes/kyp_separate_pi_obstruction_dual_1.md`
- Failed artifact: `routes/sector_center_midpoint_spr5_probe_1.md`
- Verification report: NONE
- Review packet: NONE
- Recovery packet: `recovery/branch_recovery_after_synthesis_2.md`
- Route history: `STATUS.md`, `routes/regulator_after_recovery_1.md`, `recovery/branch_recovery_after_synthesis_2.md`
- Target contract: `sketch/target_contract.md`
- Source theorem packet: `routes/source_theorem_lsip_farkas_spr5_1.md`
- Source theorem packet: `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- Source theorem packet: `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- Process references: `/data/guodk/project/InformalProver/prompts/regulator.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/subagent-dispatch-cookbook.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/branch-queue-cookbook.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/stop-conditions.md`, `/data/guodk/project/InformalProver/memory.md`

## Classification
- Primary class: `route-strategy`
- Tags: `source-theorem`, `final-assembly`, `computation`, `dependency-precondition`, `counterexample-risk`, `repeated-blocker`
- One-line blocker: Synthesis 4's rebuilt queue is exhausted into precise non-terminal diagnostics, source gaps, certificate formats, and failed certificate searches; no branch supplies either a generator-ready universal DAG or an exact target obstruction artifact.

The accepted target is unchanged and must be preserved: for every robustly Hurwitz stable monic quintic interval family, the sought witness is one fixed real exact-order-five numerator `b(s) in P^5` working for every denominator in the family. WSPR-only evidence, local positive examples, failed searches, source gaps, and certificate formats without certificates are not terminal evidence.

### Synthesis 4 Outcome Separation

| Branch | Packet | Failure class | Regulator classification |
|---|---|---|---|
| Positive-basis `SPR5` constructor | `routes/positive_basis_spr5_constructor_1.md` | `plan-dag` with `computation` | Exact one-atom binomial real-pole diagnostics succeeded on all accumulated stress boxes, but no endpoint-defined `rho` rule, finite cell decomposition, or universal finite menu was produced. This is reusable positive evidence, not a proof route ready for Generator. |
| Direct HB two-quadratic `P^5` steering | `routes/direct_hb_two_quadratic_spr5_audit_1.md` | `plan-dag` with `computation` | Exact full-split diagnostics show the broader direct `P^5` architecture is not refuted by the WSPR-template failure, but no universal root/scale steering rule or exact cell certificate was found. |
| LSIP/Farkas source theorem | `routes/source_theorem_lsip_farkas_spr5_1.md` | `context-source` resolved, then `target-obstruction` remains | The fixed-instance strict affine LSIP alternative is usable, including finite-support certificate shape and support bounds, but it does not decide the universal target and supplies no bad interval family. |
| LSIP/Farkas certificate search | `routes/lsip_farkas_spr5_certificate_search_1.md` | `target-obstruction` with `computation` | No exact endpoint box plus finite-support nonnegative dual certificate was found. The result is non-terminal search evidence only. |
| Root-slot sign circuit obstruction | `routes/root_slot_sign_circuit_spr5_obstruction_1.md` | `route-strategy` with `counterexample-risk` and `computation` | The declared sign-only obstruction architecture is refuted: the forced root-evaluation signs are jointly realizable by quadratics. This prunes that architecture but gives neither proof nor obstruction. |
| Markov-Lukacs/SOS all-frequency dual | `routes/sos_dual_common_spr5_obstruction_1.md` | `target-obstruction` with `computation` | An exact all-frequency dual format was recorded, but no robust bad endpoint box and no exact SOS/Positivstellensatz dual identity were produced. |
| Separate-`P_i` KYP dual | `routes/kyp_separate_pi_obstruction_dual_1.md` | `target-obstruction` with `computation` and `dependency-precondition` | An exact target-preserving separate-storage KYP dual format was recorded, but no robust bad endpoint box and no exact KYP dual certificate were produced. Common-`P` evidence remains rejected. |
| Obreschkoff/common-WSPR plus `P^5` lift | `routes/source_theorem_obreschkoff_wspr_lift_1.md` | `context-source` leading to `plan-dag` | The finite-family WSPR-to-exact-`P^5` lift is conditionally supported, but the load-bearing common-WSPR existence theorem from HB/Obreschkoff denominator data has no independent source and would require a local derivation. |
| Bezoutian/oscillatory completion | `routes/source_theorem_bezoutian_oscillatory_spr5_1.md` | `context-source` leading to `plan-dag` | Fixed-denominator Bezoutian/Hermite criteria are usable encodings only. No oscillatory, sign-regular, or matrix-completion theorem was found that forces one common `b in P^5` for all four vertex cones. |
| Sector-center numerator probe | `routes/sector_center_midpoint_spr5_probe_1.md` | `plan-dag` with `computation` | The declared midpoint, width-drift, phasor-radius, and binomial sector-center rules are exactly refuted on robust stress boxes. These rule failures do not refute the target because those same stress boxes have other exact common `P^5` witnesses. |

Generator remains blocked: no current specialist artifact gives a non-circular lemma DAG whose load-bearing construction, source theorem, computation certificate, and interval-family bridge are ready for proof generation. Verifier remains blocked: there is no complete proof candidate and no exact obstruction candidate with robust endpoints, Hurwitz certificate, no-common-`P^5` certificate, and accepted vertex-to-interval bridge.

## Active Dispatch
- Next action: Continue the positive route by changing the search mechanism from finite diagnostics to an exact one-pole/cell certificate audit.
- Active owner: ComputationAuditor
- File target: `routes/positive_basis_spr5_cell_audit_1.md`
- Context to pass: `problem_5th_interval_family.md`; `sketch/target_contract.md`; `STATUS.md`; `routes/synthesis_4.md`; `routes/positive_basis_spr5_constructor_1.md`; `routes/direct_hb_two_quadratic_spr5_audit_1.md`; `routes/sector_center_midpoint_spr5_probe_1.md`; `routes/computation_spr5_encoding_1.md`; `routes/direct_spr_exact_lp_or_qe_2.md`; `routes/qe_endpoint_cell_search_1.md`; `routes/positive_seed_sturm_1.md`
- Acceptance condition: A specialist-owned packet must produce either (i) an endpoint-defined rule for `rho` in `b(s)=(s+rho)^5`, with exact all-frequency positivity certificates for all four Kharitonov vertices over every robustly Hurwitz quintic interval family, or (ii) a finite semialgebraic cell decomposition with exact anchor choices and replayable Sturm, Markov-Lukacs/SOS, or equivalent certificates covering the full robust-Hurwitz domain. If only additional stress-box witnesses, sampled bands, finite anchor scans, or rule failures are produced, the result is non-terminal and the Orchestrator should pop the next queued branch. If a full rule or cell certificate appears, route next to Sketcher for `sketch/positive_basis_spr5_bridge_plan_1.md`; do not send the computation packet directly to Generator or Verifier.

This branch is first because it is the narrowest target-preserving continuation with positive exact evidence: one-atom real-pole numerators work on every accumulated hard box, while the deterministic center rules that failed are narrower than the searched one-pole existence question.

## Queued Alternates

| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Direct full-`P^5` two-quadratic cell audit | ComputationAuditor | `routes/direct_hb_two_quadratic_cell_audit_1.md` | Endpoint-defined or HB-slot-defined rules for roots/scales of `B_e,B_o`, or a finite cell certificate covering the global HB slot domain, with exact all-frequency positivity for all four vertices | Broader than the one-pole branch and no stable universal root/scale pattern has emerged yet. |
| 3 | Exact conic obstruction search using the audited SOS/KYP/LSIP dual formats | ComputationAuditor | `routes/exact_conic_obstruction_after_synthesis_4_1.md` | One explicit rational or algebraic robustly Hurwitz endpoint box plus exact LSIP finite-support, Markov-Lukacs/SOS, or separate-`P_i` KYP dual data canceling all five numerator variables and certifying no common normalized `P^5` numerator | Prior obstruction searches found no certificate; this should use stronger exact certificate production, not another grid or floating search. |
| 4 | Obstruction candidate generation for exact dual replay | CounterexampleHunter | `routes/counterexample_after_synthesis_4_1.md` | Endpoint boxes engineered for one of the exact dual formats, with robust Hurwitz determinants and a stated obstruction signature; certificate replay remains a later ComputationAuditor obligation | Counterexample search without an exact dual engine has repeatedly been non-terminal, so it should follow or pair with the conic certificate route. |
| 5 | Local common-WSPR or Bezoutian completion bridge isolation | Sketcher | `sketch/common_wspr_or_bezoutian_bridge_plan_1.md` | A sharply stated local bridge lemma separating the conditional WSPR-to-`P^5` lift, fixed-denominator Bezoutian criteria, and the missing common-intersection theorem; must mark unsourced/near-target lemmas as obligations rather than proof content | Source Theorem Scout has already found the named source gaps; this is useful only if the Orchestrator wants a precise local-derivation target before any proof attempt. |
| 6 | Restart portfolio after Synthesis 4 if no executable branch is selected | Orchestrator using proof-recovery workflow | `recovery/branch_recovery_after_synthesis_4.md` | Restartable branch portfolio naming each exhausted Synthesis 4 packet, reusable work, unusable support, rejected terminal language, and a selected next owner or documented branch-budget exhaustion | Not first because materially different positive, obstruction-certificate, and bridge-isolation branches remain executable under the branch-queue standard. |

## Do Not Retry
- Do not send any current Synthesis 4 packet to Generator or Verifier.
- Do not treat one-atom successes, local positive cells, stress-box certificates, or finite anchor bands as a universal proof.
- Do not retry the coefficient midpoint, tested width-drift, phasor-radius, binomial sector-center, or other declared center rules as universal construction rules; they have exact stress-box refutations.
- Do not retry the root-slot sign-circuit obstruction based only on forced signs at roots of `E_i` and `O_i`; the sign words are quadratically realizable.
- Do not treat LSIP/Farkas, SOS, or KYP certificate formats as obstructions without exact endpoint boxes and exact dual data.
- Do not use common-`P` KYP infeasibility as target evidence; the accepted fixed-family formulation allows separate `P_i`.
- Do not cite Obreschkoff, common interlacing, Bezoutian/Hermite criteria, oscillatory matrices, sign-regular completion, Helly/KKM, or pairwise segment synthesis as the missing four-way common-numerator theorem without an independent source or a specialist-owned local derivation.
- Do not use common WSPR, empty WSPR, or WSPR algorithm failure as terminal evidence unless a simultaneous lift to one common exact `P^5` SPR numerator is explicitly supplied and certified.
- Do not report failed searches, missing sources, solver unavailability, floating SDP/LP status, row limits, or sampled-frequency evidence as proof or counterexample.

## Reusable Work
- `sketch/target_contract.md` fixes the target as a universal statement with one fixed real exact-order-five numerator `b(s) in P^5`.
- `routes/computation_spr5_encoding_1.md` supplies the exact `F_SPR5` row, normalized `b0=1` chart, `t=omega^2` reduction, Hurwitz determinant checklist, and certificate formats.
- `routes/positive_basis_spr5_constructor_1.md` records exact one-atom binomial witnesses for all accumulated stress boxes and exact failures of the coefficient-midpoint rule.
- `routes/direct_hb_two_quadratic_spr5_audit_1.md` records the full split `F_i=B_eE_i+tB_oO_i`, exact positive diagnostics, and the warning that the refuted WSPR template does not refute full `P^5` steering.
- `routes/source_theorem_lsip_farkas_spr5_1.md` gives a usable fixed-instance strict affine LSIP alternative and finite-support dual certificate shape.
- `routes/sos_dual_common_spr5_obstruction_1.md` and `routes/kyp_separate_pi_obstruction_dual_1.md` give exact all-frequency obstruction certificate formats, conditional on exact endpoint boxes and exact dual data.
- `routes/source_theorem_obreschkoff_wspr_lift_1.md` gives a conditional finite-family WSPR-to-exact-`P^5` lift, but not the common-WSPR existence theorem.
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md` gives fixed-denominator Bezoutian/Hermite criteria only.
- `routes/root_slot_sign_circuit_spr5_obstruction_1.md` and `routes/sector_center_midpoint_spr5_probe_1.md` prune specific failed obstruction and construction architectures.

## Route History Update
Append only if the Orchestrator updates route history:

```text
- 2026-06-02: Regulator after Synthesis 4 classified the exhausted rebuilt queue as primary `route-strategy` with source-theorem, final-assembly, computation, dependency-precondition, counterexample-risk, and repeated-blocker tags. Positive-basis and direct HB branches produced exact diagnostics but no universal rule; LSIP/Farkas supplied a usable fixed-instance theorem but no dual certificate; root-slot sign-circuit obstruction was refuted; SOS and separate-`P_i` KYP supplied exact dual formats but no certificates; Obreschkoff/WSPR and Bezoutian/oscillatory branches remain needs-local-derivation/source-gap; sector-center rules were exactly refuted. Active dispatch recommended: ComputationAuditor to `routes/positive_basis_spr5_cell_audit_1.md`, with queued direct HB cell audit, exact conic obstruction, CounterexampleHunter endpoint generation, bridge isolation, and recovery packet fallback. Generator and Verifier remain blocked.
```

## Orchestrator Notes
Synthesis 4 is exhausted, but the branch-budget exhaustion standard is not met because materially different next mechanisms remain: a narrower exact one-pole/cell positive audit, a broader direct two-quadratic cell audit, exact conic obstruction replay using existing dual formats, and local bridge isolation for the remaining source gaps.

The current state is `RESTART_OBLIGATION`, not verified proof, verified obstruction, human-needed ambiguity, or terminal branch exhaustion. Queued alternates remain.

REGULATOR_DONE classification=route-strategy active_owner=ComputationAuditor queued=5 target=routes/positive_basis_spr5_cell_audit_1.md
