# Regulator Decision

## Classification
- Primary failure class: `plan-dag`
- Tags: `finite-case`, `computation`, `final-assembly`
- Status: non-terminal. No proof or counterexample is accepted; Generator and Verifier remain blocked.

## Reusable Certified Local Subleaves
- Boundary-sector manifest: 46 top-level leaves, still uncertified as full leaves.
- Existing local positives embed into selected leaf `INF_(1,1)`.
- Certified: centered ray `0<=r<=1/4` with fixed `b=(s+1)^5`.
- Certified: independent centered box `0<=r<=1/4`, `0<=h_j<=3/200` with fixed `b=(s+1)^5`.
- Prior `H=1/100` and single-slot subleaves are contained in the certified larger box.
- Fixed-`b` Kharitonov `SPR5` bridge remains reusable.

## Selected-Leaf Blocker
At `H=1/50`, the same selected-leaf `INF_(1,1)` format fails first because the exact witness has `S4(k2)=2Delta4-Delta3<0`. Hurwitz and all-frequency `SPR5` margins were still positive before this selected-leaf blocker. This is a manifest-placement crossing, not a counterexample and not a failure of the original target.

## Active Dispatch
- Active owner: `ComputationAuditor`
- Next action: certify the adjacent/new manifest leaf beyond the `S4(k2)=0` boundary, likely after splitting/reassigning the cell under the priority rule.
- File target: `routes/routh_s4k2_adjacent_leaf_certificate_1.md`
- Acceptance condition: exact manifest placement, certified subcell beyond the crossing, fixed exact `P^5` selector, four-vertex Hurwitz certificates, all-frequency `F_SPR5(t)>0`, and strict `t=0`/infinity ledgers.

## Queued Alternates
1. `Sketcher`: repair/refine the manifest or selection rule if adjacent-leaf certification is blocked. Target: `sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`.
2. `ComputationAuditor`: broader boundary-sector leaf certification batch. Target: `routes/routh_boundary_sector_leaf_certification_batch_1.md`.
3. `Brainstormer` then `Synthesis`: route redesign only if the local-cover lane stalls after exact adjacent-leaf evidence. Targets: `routes/brainstorm_after_routh_local_cover_stall_1.md`, then `routes/synthesis_8.md`.
4. `CounterexampleHunter`: only after exact negative evidence, not from selected-leaf failure. Target: `routes/counterexample_after_routh_boundary_failure_1.md`.

## Rejected Terminal Language
Do not claim proof, counterexample, obstruction, branch-budget exhaustion, or Verifier readiness. Do not treat the `H=1/50` selected-leaf failure as mathematical failure of `SPR5`. Do not retry the same `INF_(1,1)` certificate format past the `S4(k2)=0` crossing without splitting or reassignment.

REGULATOR_DONE output=routes/regulator_after_routh_local_cover_1.md
