# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Failed artifact: completed local residual batch in `routes/routh_boundary_sector_leaf_certification_batch_1.md`, `sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`, `routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`, and `routes/routh_s4k2_transition_collar_certificate_1.md`
- Verification report: NONE. The available packets are Computation Auditor pass-audits and Sketcher plans, not fresh Verifier reports.
- Review packet: NONE
- Recovery packet: NONE
- Route history: `logs/orchestrator_2026-06-03.md`; no separate `route_history.md` was found.
- Additional context read: `sketch/target_contract.md`, `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`, `routes/regulator_after_routh_local_cover_1.md`, `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`, `routes/routh_manifest_local_positive_embedding_1.md`, `routes/routh_centered_ray_height_frontier_1.md`, `routes/routh_s4k2_adjacent_leaf_certificate_1.md`, `routes/routh_centered_ray_full_range_thickening_1.md`, `routes/computation_spr5_encoding_1.md`, `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`, and project `memory.md`.

## Classification
- Primary class: plan-dag
- Tags: finite-case, computation, final-assembly
- One-line blocker: The `BND_(2,4)` local height window is closed, but there is still no full top-level `BND_(2,4)` certificate, no certified 46-leaf boundary-sector atlas, and no global assembly-ready proof DAG.

## Active Dispatch
- Next action: Run a broader boundary-sector leaf certification batch, selecting residual top-level leaves or large residual regions outside the already closed `INF_(1,1)` and local `BND_(2,4)` height windows.
- Active owner: ComputationAuditor
- File target: `routes/routh_boundary_sector_leaf_certification_batch_2.md`
- Context to pass: `problem_5th_interval_family.md`; `STATUS.md`; `sketch/target_contract.md`; `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`; `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`; `routes/routh_manifest_local_positive_embedding_1.md`; `routes/routh_centered_ray_full_range_thickening_1.md`; `routes/routh_centered_ray_height_frontier_1.md`; `routes/regulator_after_routh_local_cover_1.md`; `routes/routh_s4k2_adjacent_leaf_certificate_1.md`; `routes/routh_boundary_sector_leaf_certification_batch_1.md`; `sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`; `routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`; `routes/routh_s4k2_transition_collar_certificate_1.md`; `routes/computation_spr5_encoding_1.md`; `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`.
- Acceptance condition: A restartable Computation Auditor packet that names the residual manifest region(s), gives exact selected-leaf or empty-cell certificates, supplies one exact `P^5` selector per certified cell, proves four accepted Kharitonov vertices Hurwitz, proves all-frequency `F_SPR5(t)>0` including `t=0` and infinity ledgers, records overlap priority, and updates the 46-leaf coverage checksum. A partial batch may be accepted only as non-terminal progress with a precise remaining-gap ledger.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Full-manifest assembly or residual-priority plan | Sketcher | `sketch/routh_boundary_sector_full_manifest_assembly_plan_1.md` | A canonical residual ordering for all 46 leaves, assembly checksum format, and handoff rules for certified, empty, subdivided, and pending leaves | The existing manifest and local residual plan are enough for one broader computation batch; a new plan is only needed if the broader batch cannot choose a well-defined residual target. |
| 3 | Focused residual `BND_(2,4)` outside the local height window | ComputationAuditor | `routes/routh_bnd24_residual_outside_height_window_certificate_1.md` | Exact cells outside the `r=1/4`, `0<=h_j<=23/1000` local window, with selected-leaf placement, selectors, Hurwitz certificates, all-frequency certificates, and a residual checksum | This is narrower than the active batch; use it if the broader boundary-sector batch is too coarse or returns a concrete `BND_(2,4)` residual blocker. |
| 4 | Boundary-sector route redesign after a local-cover stall | Brainstormer, then Synthesis | `routes/brainstorm_after_routh_boundary_sector_stall_1.md`; then `routes/synthesis_8.md` | New route mechanisms or a ranked queue after a Computation Auditor packet shows that the current manifest-certification lane is no longer producing executable residual certificates | The local-cover lane is still productive and just closed a nontrivial height window, so strategy redesign is premature. |
| 5 | Exact negative-evidence obstruction route | CounterexampleHunter | `routes/counterexample_after_routh_boundary_negative_evidence_1.md` | An exact robust-Hurwitz endpoint family or residual cell with a replay-ready no-common-`P^5` obstruction signature, not merely empty selected cells, failed Bernstein control coefficients, or fixed-selector format failure | No current packet contains exact negative evidence against the target; Counterexample Hunter should not be activated from this local positive batch. |

## Do Not Retry
- Do not route this local batch to Generator or Verifier for the original target.
- Do not call the completed local height-window closure a proof, counterexample, obstruction, Verifier-ready artifact, or branch-budget exhaustion.
- Do not treat the eighteen empty selected transition contributions as target obstruction evidence; they are empty contributions to selected `BND_(2,4)` under the local transition-cell rules.
- Do not treat a negative Bernstein control coefficient or a fixed-selector certificate-format blocker as failure of `SPR5` or failure of the universal target.
- Do not claim that the fixed selector `b(s)=(s+1)^5` works beyond the certified local cells.

## Reusable Work
- The target remains the accepted universal fifth-order interval-family question with exact `P^5` numerator convention and fixed numerator independent of the selected denominator.
- The fixed-`b` Kharitonov `SPR5` bridge in `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` is usable for a supplied numerator after all four accepted vertices are certified.
- `INF_(1,1)` has centered and thickened local certificates with fixed `b=(s+1)^5` through `0<=r<=1/4`, with independent height at least `0<=h_j<=3/200`.
- The adjacent `BND_(2,4)` diagonal certificate covers `r=1/4`, `h1=...=h5=h`, `1/50<=h<=11/500`, with fixed `b=(s+1)^5`.
- The five-parameter `BND_(2,4)` core certificate covers `r=1/4`, `L<=h_j<=C` for all `j`, where `L=1/50` and `C=9/400`, with fixed `b=(s+1)^5`.
- The five upper-shell cells `U_1,...,U_5` certify the rest of `[L,H]^5`, with `H=23/1000`; together with the core, this closes the local all-large height box `[L,H]^5`.
- The transition collar has seven certified selected `BND_(2,4)` transition intersections, namely `T11,T12,T13,T14,T15,T21,T31`, and eighteen empty selected contributions.
- The local height-window checksum is closed: one certified `INF_(1,1)` box `[0,H0]^5` with `H0=3/200`, one certified `BND_(2,4)` core `[L,C]^5`, five certified upper-shell cells, and twenty-five classified transition cells give no uncovered local-window remainder.
- What this does not prove: no full top-level `BND_(2,4)` leaf certificate, no full `INF_(1,1)` leaf certificate, no complete 46-leaf boundary-sector cover, no global endpoint-domain atlas, no universal proof, and no no-common-`P^5` counterexample or obstruction.

## Route History Update
- 2026-06-04: Regulator classified the completed local `BND_(2,4)` residual batch as primary `plan-dag` with `finite-case`, `computation`, and `final-assembly` tags. Reusable work now closes the local height window formed by the `INF_(1,1)` thickened box, the `BND_(2,4)` core, five upper-shell cells, and the transition collar classification. This is local and non-terminal: no full top-level leaf, no 46-leaf cover, no proof, no counterexample, no obstruction, no Verifier readiness, and no branch exhaustion. Active dispatch recommended: Computation Auditor to `routes/routh_boundary_sector_leaf_certification_batch_2.md` for a broader boundary-sector leaf certification batch.

## Orchestrator Notes
The next step should be a broader boundary-sector leaf certification batch by Computation Auditor. It should not be a Generator, Verifier, proof-review, Synthesis, Brainstormer, or Counterexample Hunter dispatch from the current evidence.

Sketcher full-manifest assembly is queued only if the next computation sidecar cannot choose a well-defined residual manifest target or reports that the coverage bookkeeping needs a new plan. Another narrow Computation Auditor leaf batch is queued if the broader batch is too coarse and exposes a concrete residual `BND_(2,4)` or neighboring-leaf blocker. Synthesis/Brainstormer should wait until the boundary-sector certification lane stalls after a real failed or inconclusive batch. Counterexample Hunter is appropriate only under exact negative evidence: an explicit robust-Hurwitz endpoint family or cell with a replay-ready no-common-`P^5` obstruction signature.

Queued alternates remain: yes.

REGULATOR_DONE classification=plan-dag active_owner=ComputationAuditor queued=4 target=routes/routh_boundary_sector_leaf_certification_batch_2.md
REGULATOR_DONE output=routes/regulator_after_routh_s4k2_residual_batch_1.md
