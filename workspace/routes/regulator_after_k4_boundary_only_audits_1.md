# Regulator Decision

## Inputs Read
- Problem: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Status: `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Failed artifact: NONE. The current packet classifies a sidecar-audit recovery state, not a failed proof artifact.
- Verification report: NONE. No fresh Verifier packet was supplied or used.
- Review packet: NONE.
- Recovery packet: `/home/gdk/guodk/RSPR/workspace/recovery/k4_boundary_only_route_update_1.md`
- Route history: NONE supplied; no `route_history.md` file was found in the workspace root or `routes/`.
- Target contract: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- Sidecar audit: `/home/gdk/guodk/RSPR/workspace/routes/definition_k4_taxonomy_mapping_1.md`
- Sidecar audit: `/home/gdk/guodk/RSPR/workspace/routes/computation_k4_boundary_active_audit_1.md`
- Sidecar audit: `/home/gdk/guodk/RSPR/workspace/routes/counterexample_k4_interior_active_probe_1.md`
- Process references read: `/home/gdk/guodk/project/InformalProver/.codex/agents/regulator.toml`, `/home/gdk/guodk/project/InformalProver/prompts/regulator.md`, `/home/gdk/guodk/project/InformalProver/.agents/skills/proof-review/SKILL.md`, `/home/gdk/guodk/project/InformalProver/.agents/skills/target-reading/SKILL.md`, and `/home/gdk/guodk/project/InformalProver/memory.md`.

## Classification
- Primary class: `context-source`
- Tags: `definition-notation`, `computation`, `counterexample-risk`, `statement-drift`, `final-assembly`
- One-line blocker: Expert uppercase `K4` is not yet an accepted local vertex label; the sidecars support only endpoint-pattern-keyed local route guidance, and the conditional `K4_ANCHOR` reading would map the special vertex to local `k2`, where existing interior-witness evidence pressures the boundary-only observation.

Human clarification is not required to keep exploring the route if the next packet uses `PATTERN_ONLY`: local lowercase `k1,k2,k3,k4` remain authoritative, every expert uppercase mention is replaced by its endpoint pattern before use, and both candidate readings are kept separate. Human clarification is required before any later packet cites an expert uppercase `K4` statement as a single mathematical fact, chooses a complete expert permutation for `K1,...,K4`, or uses the expert observation as proof support rather than route guidance.

## Active Dispatch
- Next action: Continue with a `PATTERN_ONLY` two-branch route plan. The plan must treat the expert `K4` observation as scoped routing information only, not as a theorem, counterexample, or verifier-ready bridge.
- Active owner: `Sketcher`
- File target: `/home/gdk/guodk/RSPR/workspace/sketch/k4_boundary_only_pattern_split_plan_1.md`
- Context to pass: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`; `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`; `/home/gdk/guodk/RSPR/workspace/STATUS.md`; `/home/gdk/guodk/RSPR/workspace/recovery/k4_boundary_only_route_update_1.md`; `/home/gdk/guodk/RSPR/workspace/routes/definition_k4_taxonomy_mapping_1.md`; `/home/gdk/guodk/RSPR/workspace/routes/computation_k4_boundary_active_audit_1.md`; `/home/gdk/guodk/RSPR/workspace/routes/counterexample_k4_interior_active_probe_1.md`; `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`; `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_spr5_bridge_plan_1.md`; `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`.
- Acceptance condition: The Sketcher packet is acceptable only if it keeps the two readings disjoint:
  - `STD/SOURCE` branch: standard/source `K4` means local `k4=(l1,l2,u3,u4,l5)`. The local observation may guide search because audited packets did not find accepted local-`k4` active-row or first-failure evidence, but any bridge must remain local, scoped, and computation-backed.
  - `K4_ANCHOR` branch: if expert `K4` means the high-corner `Delta4` endpoint pattern `(u1,l2,l3,u4,u5)`, then it is local `k2`; in this branch the boundary-only claim is not usable without resolving the contrary local `k2` interior-witness packets.
  - Both branches must preserve final four-vertex SPR/Hurwitz obligations and must not drop local `k4` from final checks. The packet must define any proposed "structural cutpoint", "first-failure witness", "active row", and "boundary active" terms as obligations, state the computation evidence needed for each, and name the next owner for each unresolved obligation. If it asserts a theorem-level three-vertex reduction, unqualified expert-label mapping, target obstruction, no-common-`P^5` evidence, or final proof/counterexample language, it is not acceptable.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Clarify the complete expert uppercase vertex convention | Human | `inbox/k4_expert_vertex_sign_table_request_1.md` or direct human response | Endpoint-sign table for expert `K1,K2,K3,K4`, especially whether expert `K4` is local `k4` or the high-corner local `k2` pattern | Not first because `PATTERN_ONLY` can continue route exploration without selecting one expert convention. |
| 3 | Exact local active-row and first-witness ledger for the lowercase `k4` branch | ComputationAuditor | `/home/gdk/guodk/RSPR/workspace/routes/computation_lowercase_k4_active_row_ledger_1.md` | Replayable ledger separating active-row, first-failure witness, selector failure, Hurwitz boundary, and ordinary four-vertex checking for local `k4` in the named local atlas lanes | Needs the Sketcher plan first to define the exact scope and terms to audit. |
| 4 | Conditional `K4_ANCHOR` pressure audit | ComputationAuditor | `/home/gdk/guodk/RSPR/workspace/routes/computation_k4_anchor_local_k2_pressure_1.md` | Exact summary of the local `k2` interior-witness packets and whether they contradict the boundary-only observation under the high-corner `K4` reading | Not first because this branch is conditional on the expert convention or an explicit decision to explore the high-corner reading. |
| 5 | Ignore the K4 heuristic and resume the current strict-exterior subdivision lane | ComputationAuditor | current STATUS active next lane for rank-381/rank-383/rank-384 restartable subchildren | Directed selected/Hurwitz row processing for the pending strict-alpha exterior subdivision children, with exact selected-leaf, Hurwitz, all-frequency, endpoint/infinity, and checksum ledgers | Broader than the present K4 routing question; remains available if the K4 split produces no useful local bridge. |

## Do Not Use Terminal Language
- Do not say the K4 audits prove, disprove, settle, refute, or verify the original fifth-order interval-family target.
- Do not say a counterexample, obstruction, no-common-`P^5` certificate, branch exhaustion, or final assembly has been found.
- Do not say the special vertex is globally boundary-only, globally inactive, or removable from the Kharitonov check.
- Do not say human clarification is the current terminal blocker; it is only a queued requirement for unqualified expert-label use.

## Do Not Retry
- Do not ask Generator or Verifier to use the expert `K4` observation directly.
- Do not write "only three Kharitonov vertices need to be checked" as a target-level or final-assembly statement.
- Do not identify expert `K4` with local `k4` or local `k2` without stating the endpoint pattern and reading branch.
- Do not claim that local `k4` is globally boundary-only or globally inactive from the current scoped audits.
- Do not treat local `k2,Delta4=0` at the all-high alpha point as target obstruction evidence, no-common-`P^5` evidence, or coverage beyond the accepted boundary ledger.
- Do not treat fixed-selector failures, first-failure rows, heuristic one-pole stress rows, empty WSPR evidence, or active-row search failures as proof of the original theorem or as counterexamples to it.
- Do not use closed auxiliary alpha-face failures as raw strict-exterior failures without the accepted open-face or overlap-priority ledger.
- Do not say that human clarification blocks all mathematical progress; it blocks only unqualified use of expert uppercase labels or a complete expert permutation.

## Reusable Work
- `sketch/target_contract.md` fixes the target as a universal fifth-order interval-family SPR synthesis question with one fixed real exact-order-five numerator `b(s) in P^5` for each admissible interval family.
- `definition_k4_taxonomy_mapping_1.md` fixes the authoritative local lowercase vertices and supplies three usable mapping modes: `STD/SOURCE`, conditional `K4_ANCHOR`, and default `PATTERN_ONLY`.
- `computation_k4_boundary_active_audit_1.md` gives scoped local route guidance: audited packets show `k1/k2/k3` appearing as structural rows or first-failure witnesses, while local `k4` was not found as an accepted raw active-row or first-failure witness in that scope.
- `counterexample_k4_interior_active_probe_1.md` gives negative text-indexed evidence against accepted lowercase `k4` interior active witnesses, but also records conditional contrary pressure if expert `K4` means local `k2`.
- The current all-large and alpha-exterior ledgers preserve a final four-vertex obligation; any local interior-search simplification must hand back to the fixed-`b` four-vertex SPR/Hurwitz checks before final assembly.

## Route History Update
Append only if the Orchestrator updates route history:

```text
- 2026-06-05: Regulator classified the post-K4-boundary-only sidecars as primary `context-source` with definition-notation, computation, counterexample-risk, statement-drift, and final-assembly tags. The expert uppercase `K4` observation is not accepted as a single mathematical fact. Human clarification is required before citing the expert uppercase convention or a complete `K1,...,K4` permutation, but not required for route exploration under `PATTERN_ONLY`. Active dispatch: Sketcher to `sketch/k4_boundary_only_pattern_split_plan_1.md`, splitting the standard/source local-`k4` branch from the conditional high-corner local-`k2` branch and preserving final four-vertex obligations. Queued alternates: human sign-table clarification, lowercase-`k4` active-row ledger, conditional local-`k2` pressure audit, and fallback to the current strict-exterior subdivision lane.
```

## Orchestrator Notes
The correct routing state is restartable and non-terminal. The expert special-`K4` observation may enter only as a pattern-tagged heuristic or local bridge obligation. It cannot shorten the Kharitonov reduction, cannot remove a final vertex check, and cannot certify either proof or obstruction.

Use `PATTERN_ONLY` now: every future packet should replace uppercase labels by endpoint patterns before drawing local conclusions. If a future proof route needs the expert label itself, pop the human-clarification alternate and request the sign table.

Queued alternates remain.

REGULATOR_DONE classification=context-source active_owner=Sketcher queued=4 target=/home/gdk/guodk/RSPR/workspace/sketch/k4_boundary_only_pattern_split_plan_1.md
