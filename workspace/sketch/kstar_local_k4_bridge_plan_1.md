# Kstar Local k4 Bridge Plan

## Scope
- Artifact type: minimal restartable Sketcher route plan.
- Local guidance only: use local `k4=(l1,l2,u3,u4,l5)` as scoped tentative `K_*` route guidance.
- Scope boundary: only the finite universe audited in `routes/computation_lowercase_k4_active_row_ledger_1.md`.
- Status: this is route guidance, not proof text, not verifier output, not a counterexample packet, and not a final assembly packet.

## Accepted Local Guidance
- In the audited finite scope, local `k4` appears as boundary bookkeeping and ordinary four-vertex checking.
- In the same scope, no accepted local-`k4` active row, structural row, first-failure witness, selector first-blocker, or strict interior witness is recorded.
- Therefore local `k4` may be treated as the tentative `K_*` route-guidance vertex for organizing the next local search.
- This does not uniquely identify `K_*`, does not globalize the boundary-only reading, and does not authorize any vertex removal.

## Search Organization
- Prioritize interior active-row and first-blocker search around local `k1`, `k2`, and `k3`, because the current finite ledgers record pressure there.
- Keep local `k4` in the ledger as boundary bookkeeping plus ordinary check data.
- For each new strict-interior shard or row batch, record whether the decisive row is at `k1`, `k2`, `k3`, or unexpectedly at `k4`.
- If an accepted interior local-`k4` row appears, stop using this guidance and route back to Regulator.
- Do not spend the next first-pass search budget trying to prove local `k4` absent outside the declared finite universe; absence outside that scope is not currently audited.

## Four-Vertex Handback
The fixed-`b` SPR/Hurwitz bridge still has four local vertices:

```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

Any future local bridge candidate must hand back to exact fixed-`b` SPR/Hurwitz checks at all four vertices. There is no three-vertex reduction.

## Next Owner
- Next owner: `ComputationAuditor`.
- Preferred target: continue the strict-exterior shard lane already active in `STATUS.md`, using the local-`k4` guidance only as row-priority bookkeeping.
- Concrete target family: the active/queued strict-exterior shard packets under
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_*_batch_1.md`
  and `routes/routh_bnd24_alpha_exterior_strict_sd14_shard_*_batch_1.md`.
- Minimal task: for each processed shard, add a compact vertex-role ledger separating `k1/k2/k3` interior active-row evidence from local `k4` boundary bookkeeping and ordinary four-vertex checks.
- If Computation Auditor cannot add that ledger without disrupting shard processing, next owner is `Regulator` to decide whether to return fully to the strict-exterior lane without `K_*` guidance.

## Obligations And Gates
- Finite-universe gate: every use of local `k4` guidance must cite the finite scope of `routes/computation_lowercase_k4_active_row_ledger_1.md`.
- Vertex-role gate: new computation packets must separate boundary bookkeeping, ordinary four-vertex checks, active rows, structural rows, first-failure witnesses, selector first-blockers, strict interior witnesses, and heuristic stress hits.
- Upgrade gate: to become a local bridge proof candidate, a future ledger must give replayable row formulas, priority order, shard/leaf coverage, exact certificates, and checksums for the declared scope.
- Stress-hit gate: heuristic one-pole local-`k4` hits remain heuristic unless upgraded by an exact replayable certificate.
- Handback gate: any local bridge candidate must explicitly restore all four fixed-`b` SPR/Hurwitz vertex checks before any Generator handoff.
- Regulator gate: if new evidence records accepted local-`k4` interior activity, or if the guidance gives no useful prioritization, return to Regulator.

## Forbidden Language
- Do not state or imply that the original target is proved, disproved, settled, or exhausted.
- Do not state or imply a counterexample, obstruction, no-common-`P^5` certificate, or final assembly.
- Do not state or imply that only three Kharitonov vertices need to be checked.
- Do not identify expert uppercase `K4` with a local vertex outside an explicit endpoint-pattern branch.
- Do not globalize the local-`k4` finite-scope guidance.

SKETCH_COMPLETE
Lemmas: 0 theorem lemmas; 1 local route-guidance bridge plan.
DAG: local-k4 PASS_AUDIT ledger -> ComputationAuditor strict-exterior shard role ledger -> Regulator gate or future local bridge candidate with four-vertex handback.
