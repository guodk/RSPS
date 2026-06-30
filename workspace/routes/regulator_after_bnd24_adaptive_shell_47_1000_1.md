# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Failed artifact: `routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md` as the latest non-terminal computation packet; no failed proof artifact was supplied.
- Verification report: NONE. Available packets are Computation Auditor pass-audits and route-repair packets, not fresh Verifier reports.
- Review packet: NONE
- Recovery packet: NONE
- Route history: `logs/orchestrator_2026-06-03.md`; no `route_history.md` was found.
- Additional context read: project `memory.md`; `sketch/target_contract.md`; `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`; `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`; `routes/regulator_after_routh_s4k2_residual_batch_1.md`; ranks 95-102 route artifacts; `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`.

## Classification
- Primary class: plan-dag
- Tags: finite-case, computation, final-assembly
- One-line blocker: The local all-large `BND_(2,4)` chart at `r=1/4` is certified through `h_j<=47/1000`, but there is still no full top-level `BND_(2,4)` leaf, no 46-leaf boundary-sector atlas, and no global assembly-ready proof DAG.

## Rank 95-102 Classification And Reusable Evidence
| Rank | Artifact | Classification | Reusable evidence |
|------|----------|----------------|-------------------|
| 95 | `routes/routh_boundary_sector_leaf_certification_batch_2.md` | PASS_AUDIT, local and non-terminal | Fixed `(s+1)^5` certifies the all-large `BND_(2,4)` shell `23/1000<=h_j<=3/80`; exact selected-leaf, Hurwitz, and all-frequency ledgers. |
| 96 | `routes/routh_bnd24_residual_outside_height_window_certificate_1.md` | PASS_AUDIT, local and non-terminal | Fixed `(s+1)^5` certifies `3/80<=h_j<=9/200`; diagnostics beyond that are certificate-format blockers only. |
| 97 | `routes/routh_bnd24_next_shell_after_9_200_certificate_1.md` | PASS_AUDIT, local and non-terminal | Fixed `(s+1)^5` certifies `9/200<=h_j<=23/500` after finer frequency splitting. |
| 98 | `routes/routh_bnd24_next_shell_after_23_500_certificate_1.md` | ROUTE_REPAIR_NEEDED, non-terminal | The attempted `23/500<=h_j<=47/1000` shell has exact `BND_(2,4)` placement and Hurwitz positivity, but fixed-selector Bernstein blockers remain in two `k2` frequency slabs. |
| 99 | `routes/routh_bnd24_47_1000_frequency_refinement_1.md` | ROUTE_REPAIR_NEEDED, non-terminal | The two blocked fixed-selector slabs were not repaired; the packet preserves the corner/univariate replay route. |
| 100 | `routes/routh_bnd24_47_1000_corner_frequency_replay_1.md` | Mixed: PASS_AUDIT for smaller subshell, fixed-selector failure for full shell | Fixed `(s+1)^5` certifies `23/500<=h_j<=931/20000`; exact fixed-selector failure occurs at the high corner `h_j=47/1000`, `k2`, `t=31/33`. This is not a target obstruction. |
| 101 | `routes/routh_bnd24_adaptive_p5_after_fixed_selector_failure_1.md` | PASS_AUDIT for high corner only | Adaptive selector `s^5+255s^4+1000s^3+1000s^2+326s+8` works at the high-corner four-vertex family. |
| 102 | `routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md` | PASS_AUDIT, local and non-terminal | The same adaptive selector certifies `931/20000<=h_j<=47/1000`; combined local all-large `BND_(2,4)` coverage is now `23/1000<=h_j<=47/1000`. |

Reusable source evidence: `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` remains usable only for a supplied fixed exact `P^5` numerator after all four accepted Kharitonov vertices are certified. It does not prove existence of a numerator and does not supply global coverage.

## Rejected Terminal Language
- Do not call ranks 95-102 a proof of the original fifth-order interval-family target.
- Do not call the fixed-selector failure at `47/1000` a counterexample, no-selector result, or target obstruction.
- Do not call the adaptive selector a global rule, a full `BND_(2,4)` leaf certificate, or a 46-leaf atlas.
- Do not route to Generator or Verifier for the original target from the current local packets.
- Do not treat local `r=1/4` all-large chart coverage as coverage of all `BND_(2,4)` regions or any other top-level manifest leaf.
- Do not treat Computation Auditor pass-audits as fresh Verifier acceptance.

## Active Dispatch
- Next action: Continue the productive local computation lane with the next focused all-large `BND_(2,4)` residual shell beyond `47/1000`.
- Active owner: ComputationAuditor
- File target: `routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`
- Context to pass: `problem_5th_interval_family.md`; `STATUS.md`; `sketch/target_contract.md`; `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`; `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`; `routes/regulator_after_routh_s4k2_residual_batch_1.md`; ranks 95-102 route artifacts; `routes/computation_spr5_encoding_1.md`; `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`.
- Scope: Work in the same local all-large `BND_(2,4)` chart with `r=1/4` and lower face `h_j=47/1000`, assigning the shared lower boundary first to rank 102 by overlap priority. First try to certify a rational shell `47/1000<=h_j<=H`, with `H=19/400` as the first concrete endpoint candidate because it was already named in earlier diagnostics; if that endpoint blocks, shrink to a rational endpoint strictly above `47/1000` and record the exact blocker.
- Selector rules: First replay the adaptive selector from rank 102. Fixed `(s+1)^5` must not be assumed beyond its certified endpoint `931/20000`. A new exact `P^5` selector is allowed only with full formula, normalization, strict endpoint ledgers, and all-frequency certificates.
- Acceptance condition: A restartable Computation Auditor packet that either certifies a declared shell beyond `47/1000` with exact selected-leaf placement, four-vertex Hurwitz certificates, strict all-frequency `F_SPR5(t)>0` including `t=0` and infinity, selector ledger, overlap priority, and coverage update; or returns an exact non-terminal route-repair blocker with the next owner clearly identified.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Repair or canonicalize the post-`47/1000` residual plan | Sketcher | `sketch/routh_bnd24_after_47_1000_residual_plan_1.md` | Exact residual-cell definition, endpoint sequence, overlap rules, and handoff conditions for fixed/adaptive selectors | Not first because the immediate all-large shell lower face and certification format are already concrete enough for one Computation Auditor packet. |
| 3 | Non-all-large residual `BND_(2,4)` coverage plan | Sketcher | `sketch/routh_bnd24_non_all_large_residual_plan_1.md` | Definition of `BND_(2,4)` regions outside the current `r=1/4` all-large chart, coverage checksum, and next Computation Auditor target | The current local all-large lane is still producing certificates; switch when it blocks or reaches a natural boundary. |
| 4 | Boundary-sector route redesign after adaptive-shell stall | Brainstormer, then Synthesis | `routes/brainstorm_after_bnd24_adaptive_shell_stall_1.md`; then `routes/synthesis_8.md` | New mechanisms or ranked branches after repeated exact blockers show the current fixed/adaptive shell lane is no longer productive | One adaptive-shell extension has just succeeded, so route-strategy redesign is premature. |
| 5 | Exact obstruction search from negative evidence | CounterexampleHunter | `routes/counterexample_after_bnd24_negative_evidence_1.md` | Explicit robust-Hurwitz endpoint family or cell plus replay-ready no-common-`P^5` certificate signature | No current artifact contains target-level negative evidence; fixed-selector failure is not a no-selector result. |

## Do Not Retry
- Do not retry `(s+1)^5` as the only selector on `931/20000<h_j<=47/1000`; rank 100 records an exact fixed-selector failure at the high corner.
- Do not ask Generator to assemble a proof from local shell packets.
- Do not ask Verifier to verify the original theorem or obstruction from ranks 95-102.
- Do not collapse the remaining work into "coverage through `47/1000` proves `BND_(2,4)`"; full top-level and 46-leaf checksums remain open.
- Do not use WSPR, lower-order, monic-only, sampled, or numerical evidence as terminal.

## Reusable Work
- Accepted target contract: universal fifth-order interval-family question with one fixed real exact `P^5` numerator per interval family.
- Exact source bridge: supplied fixed `b` working on the four accepted Kharitonov vertices works for the full interval family.
- Exact computation encoding: Hurwitz determinants and `F_SPR5(t)` all-frequency polynomial are available from `routes/computation_spr5_encoding_1.md`.
- Local all-large `BND_(2,4)` coverage now includes `23/1000<=h_j<=47/1000` at `r=1/4`, using fixed `(s+1)^5` through `931/20000` and the adaptive selector on `931/20000<=h_j<=47/1000`.
- Remaining open obligations: full `BND_(2,4)` top-level coverage, residual regions outside the all-large local chart, all other top-level boundary-sector leaves, global 46-leaf coverage, final assembly, and any terminal proof or obstruction.

## Route History Update
- 2026-06-04: Regulator classified ranks 95-102 as primary `plan-dag` with `finite-case`, `computation`, and `final-assembly` tags. Reusable evidence now gives local all-large `BND_(2,4)` coverage through `h_j<=47/1000` in the `r=1/4` chart, with fixed `(s+1)^5` through `931/20000` and an adaptive exact `P^5` selector on the residual shell. This is local and non-terminal: no full top-level `BND_(2,4)` leaf, no 46-leaf cover, no proof, no counterexample, no obstruction, and no Verifier readiness. Active dispatch: Computation Auditor to `routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`.

## Generator/Verifier Gates
Generator remains blocked for the original target until a specialist-owned global cover or terminal obstruction artifact exists. A usable positive handoff needs complete coverage, exact selectors, four-vertex Hurwitz and all-frequency certificates, overlap/selection rules, and the fixed-`b` Kharitonov bridge ledger.

Verifier remains blocked for the original target. Fresh verification should begin only after a complete structural artifact exists: first structural verification of target preservation, domain coverage, overlap selection, exact `P^5` dependence, and final bridge; then detailed verification of every Hurwitz certificate, all-frequency certificate, strictness ledger, and source citation.

## Orchestrator Notes
The smallest next owner is Computation Auditor because the residual shell lower face, chart, selector seed, certificate format, and acceptance conditions are concrete. Queued alternates remain available if the next shell cannot be specified, if coverage bookkeeping needs a new plan, or if repeated adaptive-shell attempts stop producing restartable local certificates.

REGULATOR_DONE classification=plan-dag active_owner=ComputationAuditor queued=4 target=routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md

REGULATOR_DONE output=routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md
