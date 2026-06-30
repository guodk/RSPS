# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Failed artifact: ranks 334--337 refined strict-alpha exterior packets:
  `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`,
  `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`,
  `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`,
  and `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`.
- Verification report: NONE. The available packets are Computation Auditor
  artifacts, not fresh Verifier reports.
- Review packet: NONE
- Recovery packet: NONE
- Route history: NONE supplied; no `route_history.md` was found in this
  workspace.
- Additional context read: `/home/gdk/guodk/project/InformalProver/prompts/regulator.md`;
  `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`;
  `sketch/target_contract.md`;
  `routes/regulator_after_algebraic_mixed_collar_summary_1.md`;
  `sketch/routh_bnd24_alpha_exterior_plan_1.md`;
  `routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md`;
  `routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md`;
  `routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md`;
  `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`;
  and target-file existence checks for active ranks 339--342.

## Classification
- Primary class: route-strategy
- Tags: finite-case, computation, repeated-blocker, final-assembly
- One-line blocker: The alpha-boundary layers are locally handled, but all
  780 refined strict-alpha exterior children remain pending under the current
  whole-closed-box emptiness tests and fixed `(s+1)^5`/rank-114 selector
  certificate formats.

## Active Dispatch
- Next action: Continue with the exact semialgebraic/open-face Computation
  Auditor lane already listed as active rank 339, focusing on representative
  pending children from the 780-cell strict-alpha exterior ledger. The packet
  should test CAD/QE, stronger Bernstein subdivision, selected/Hurwitz
  semialgebraic-set emptiness, and open-upper-face handling rather than repeat
  the same full closed-box replay.
- Active owner: ComputationAuditor
- File target: `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- Context to pass: `STATUS.md`; `problem_5th_interval_family.md`;
  `sketch/target_contract.md`; `sketch/routh_bnd24_alpha_exterior_plan_1.md`;
  `routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md`;
  `routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md`;
  `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`;
  the four rank 334--337 refined strict-mask packets; `routes/computation_spr5_encoding_1.md`;
  `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`;
  `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`.
- Acceptance condition: Orchestrator may continue from the Computation Auditor
  packet only if it gives either exact replayable certificates or a
  restartable method/blocker for named representative children, with accepted
  selected-leaf, Hurwitz, frequency, endpoint, infinity, open-face, overlap,
  and checksum ledgers. A negative result for the two fixed selectors remains
  non-terminal unless upgraded by an exact no-common-`P^5` certificate, which
  is not the current lane.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Adaptive-selector route design for the 780 pending children | Sketcher | `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md` | Computation-ready selector fields, cell families, exact coefficient fields, normalization/scaling convention, and required ledgers for selected/Hurwitz/frequency/endpoint/infinity checks | It changes certificate policy; first try the smaller exact semialgebraic/open-face repair of the existing cells. The rank-340 target is active but no artifact exists yet. |
| 3 | Synthesis after strict-exterior sidecars | Synthesis | `routes/synthesis_after_alpha_exterior_strict_sidecars_1.md` | Read rank 339 and 340 artifacts if present, plus Brainstormer sidecars `routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md` and `routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md`; produce a ranked branch queue | Ranks 341--342 are active sidecars only and their artifacts are currently absent, so Synthesis would be premature. |
| 4 | Off-chart top-level `BND_(2,4)` residual | Sketcher | `sketch/routh_bnd24_off_chart_residual_plan_1.md` | A computation-ready complement plan for the part of top-level `BND_(2,4)` not owned by the five-height local chart, with overlap and checksum rules | The local selected `BND_(2,4)` alpha-exterior strict layer is the smaller unresolved blocker. |
| 5 | Other atlas leaves outside the selected `BND_(2,4)` lane | ComputationAuditor | `routes/routh_boundary_sector_leaf_certification_batch_3.md` | Declared leaf targets, exact selected-leaf or empty-cell certificates, selector ledgers where needed, and manifest checksum deltas | Broader than the current selected `BND_(2,4)` local blocker and does not close the 780 pending strict children. |
| 6 | Atlas assembly | Sketcher | `sketch/routh_boundary_sector_atlas_assembly_after_local_covers_1.md` | Accepted local/top-level leaf ledgers, overlap priority, uncovered-remainder accounting, and final handoff gates | Assembly is premature while strict alpha-exterior, off-chart `BND_(2,4)`, and other atlas leaf obligations remain open. |

## Do Not Retry
- Do not run another pass over the same 780 refined children using only the
  same whole-closed-box selected/Hurwitz Bernstein emptiness tests and the
  same full-box fixed `(s+1)^5` plus rank-114 selector checks.
- Do not interpret failure of `(s+1)^5` or the rank-114 selector as
  no-common-`P^5` evidence.
- Do not count zeros or negative coefficients on auxiliary closed upper faces
  `h_m=U_m` as raw strict-exterior failures without an open-face or `OUT_m`
  boundary split ledger.
- Do not use the locally closed alpha-boundary layers as closure of the strict
  alpha-exterior layer.
- Do not move to final assembly, global `BND_(2,4)`, global 46-leaf atlas
  coverage, theorem, counterexample, obstruction, or branch-exhaustion
  language from this state.

## Reusable Work
- `sketch/target_contract.md` fixes the original target as a universal
  fifth-order interval-family SPR question with one fixed exact `P^5`
  numerator per interval family.
- `sketch/routh_bnd24_alpha_exterior_plan_1.md` supplies the local
  alpha-exterior cell definitions, overlap priority, strict-mask refinement
  scheme, and checksum fields.
- Rank 331 locally checksum-closes the 20 mixed alpha faces `AF_Npq` by
  harvesting strict fixed-selector ledgers from ranks 307--326.
- Rank 332 records `AF_ALL_HIGH_POINT` as an excluded Hurwitz boundary and
  certifies the 30 proper all-large alpha faces using the rank-114 algebraic
  selector.
- Rank 333 empties `AX_12345` by the local Hurwitz determinant test and
  enumerates the 780 refined strict-exterior children.
- Ranks 334--337 enumerate all 780 refined children and leave all 780 pending:
  15 size-4, 90 size-3, 270 size-2, and 405 size-1 children, with exact
  failure data for the current whole-box and fixed/rank-114 selector formats.

## Route History Update
2026-06-05: Regulator rank 338 classified ranks 331--337 as `route-strategy`
with `finite-case`, `computation`, `repeated-blocker`, and `final-assembly`
tags. The mixed alpha faces, proper all-large alpha faces, and all-high
boundary bookkeeping are locally handled, and `AX_12345` is locally
Hurwitz-empty. All 780 refined strict-alpha exterior children remain pending
under the current whole-closed-box emptiness tests and fixed `(s+1)^5`/rank-114
selector certificates. The next active owner order is: Computation Auditor
exact semialgebraic/open-face pilot first; adaptive-selector Sketcher plan
second; Synthesis after the Brainstormer/adaptive/semialgebraic sidecars exist
or the first two lanes return blockers; then off-chart `BND_(2,4)`; then other
atlas leaves; then assembly. Ranks 339--342 are active sidecar targets only
and their artifacts were not present at this decision point.

## Orchestrator Notes
At this decision point the target files for active ranks 339--342 were absent:
`routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`,
`sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`,
`routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md`, and
`routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md`. Treat those
as active work slots, not evidence. If rank 339 produces a scalable exact
semialgebraic/open-face method, keep the next owner in Computation Auditor for
a full 780-child batch. If rank 339 blocks and rank 340 supplies a
computation-ready adaptive selector policy, route the adaptive-selector
computation lane. If the sidecar portfolio is mixed or inconclusive, route to
Synthesis before leaving the local selected `BND_(2,4)` strict layer.
Off-chart `BND_(2,4)`, other atlas leaves, and assembly remain queued
alternates.

REGULATOR_DONE classification=route-strategy active_owner=ComputationAuditor queued=5 target=routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md
REGULATOR_DONE output=routes/regulator_after_alpha_exterior_refined_blockers_1.md
