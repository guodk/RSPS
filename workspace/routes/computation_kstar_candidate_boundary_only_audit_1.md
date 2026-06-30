# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/kstar_anonymous_special_vertex_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/k4_boundary_only_pattern_split_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/recovery/k4_boundary_only_route_update_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/definition_k4_taxonomy_mapping_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_k4_boundary_active_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/counterexample_k4_interior_active_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_k4_boundary_only_audits_1.md`
- Key exact-row sidecars named by the packets above:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_height_frontier_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_transition_collar_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/sector_center_midpoint_spr5_probe_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/positive_basis_spr5_cell_audit_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/counterexample_after_synthesis_4_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/counterexample_after_synthesis_4_replay_1.md`.

No new unbounded route/log search is part of this artifact.

## Finite Evidence Universe
- Vertices audited:
  ```text
  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5)
  ```
- Universe boundary:
  - the named Kstar plan and K4 pattern-split plan;
  - the three prior sidecars and Regulator packet for the K4 boundary-only route;
  - the exact-row packets explicitly named by those sidecars for `S_15`, `S_23`, `k2,Delta4`, selector first-blockers, strict interior witness rows, ordinary four-vertex checks, and Synthesis-4 one-pole stress hits.
- Excluded from this artifact:
  - open-ended full workspace search;
  - fresh enumeration, recomputation, or shard processing;
  - any terminal mathematical conclusion.

## Candidate Ledger
| Candidate | Endpoint pattern | Boundary bookkeeping | Ordinary four-vertex check | Active row | Structural row | First-failure witness | Selector first-blocker | Strict interior witness | Heuristic stress hit | Boundary-only `K_*` status |
|---|---|---|---|---|---|---|---|---|---|---|
| `k1` | `(l1,u2,u3,l4,l5)` | Present in alpha-face coefficient bookkeeping, e.g. `a1(k1)=a1(k4)=0` and `a5(k1)=a5(k4)=0` on closed auxiliary faces. | Present in transition-collar and fixed-numerator four-vertex ledgers. | No accepted active-row certificate isolated for `k1` in this finite universe; active-row attempts include `k1` rows but are failed selector attempts, not accepted active evidence. | Present: coordinate-5 `S_15=2 Delta5(k1)-Delta4(k1)` accepted in directed selected-empty rows. | Present: deterministic center/one-pole rule first failures include `k1` rows. | Present as failed selector replay rows in active interpolation attempts and upper-face selector diagnostics. | Not isolated as a strict raw-selected interior witness in the named K4 pressure packets. | Not the listed Synthesis-4 one-pole stress vertex. | `conflicted` |
| `k2` | `(u1,l2,l3,u4,u5)` | Present: all-high `k2,Delta4=0` is recorded as excluded Hurwitz-boundary bookkeeping. | Present in transition-collar and fixed-numerator four-vertex ledgers. | No accepted active-row certificate isolated for `k2`; active-row and selector attempts include `k2` rows but are failed attempts or blockers. | Present: `S_23=2 Delta3(k2)-Delta2(k2)` and `k2,Delta4` are accepted directed rows in the finite universe. | Present: centered-ray first blocker `S4(k2)<0` and deterministic rule failures include `k2`. | Present: multiple fixed/high-corner/rank-114 selector first-blocker rows are at `k2`. | Present under the high-corner branch: exact local `k2` interior rows in algebraic residual and mixed-collar packets. | Not the listed lowercase `k4` one-pole stress vertex. | `conflicted` |
| `k3` | `(u1,u2,l3,l4,u5)` | Present in ordinary endpoint and certificate ledgers; no special boundary-only role isolated. | Present in transition-collar and fixed-numerator four-vertex ledgers. | No accepted active-row certificate isolated for `k3` in this finite universe. | No accepted structural row analogous to `S_15`, `S_23`, or `k2,Delta4` isolated here. | Present: deterministic center/one-pole rule first failures include `k3`. | Present: rank-114 selector failure at `AX_5` is at vertex `k3`. | The rank-114 `AX_5` row is a raw selected/Hurwitz selector failure; it is not adopted as a `K_*` structural classification. | Not the listed Synthesis-4 one-pole stress vertex. | `conflicted` |
| `k4` | `(l1,l2,u3,u4,l5)` | Present: alpha-face coefficient bookkeeping includes `k4` on closed auxiliary faces such as `a1(k1)=a1(k4)=0`, `a2(k2)=a2(k4)=0`, and `a5(k1)=a5(k4)=0`. | Present in transition-collar and fixed-numerator four-vertex ledgers. | No accepted lowercase-`k4` active-row certificate found in this finite universe. | No accepted lowercase-`k4` structural row found in this finite universe. | No accepted lowercase-`k4` first-failure witness found in this finite universe. | No accepted lowercase-`k4` selector first-blocker found in this finite universe. | No accepted lowercase-`k4` strict interior witness found in this finite universe. | Present only as low-confidence Synthesis-4 heuristic one-pole stress hits; see audit below. | `compatible` within this finite universe, but not uniquely identifying |

## k4 Heuristic One-Pole Hits
- Source rows: `routes/counterexample_after_synthesis_4_1.md`, Candidates 1, 2, and 3.
- Recorded form:
  - Candidate 1: best sampled one-pole value at local `k4`, finite frequency approximately `59.56621435290109`, `rho` approximately `3.801893963205613`.
  - Candidate 2: best sampled one-pole value at local `k4`, finite frequency approximately `13.33521432163324`, `rho` approximately `1.9952623149688797`.
  - Candidate 3: best sampled one-pole value at local `k4`, finite frequency approximately `21.134890398366476`, `rho` approximately `1.9952623149688797`.
- Classification:
  - heuristic stress hit: YES;
  - accepted active row: NO;
  - accepted structural row: NO;
  - accepted first-failure witness under the Kstar route terms: NO;
  - accepted strict interior witness for lowercase `k4`: NO.
- Reason:
  - the rows are sampled one-pole stress locators;
  - the replay packet reports no exact certificate upgrade for Candidates 1-3;
  - the prior K4 interior-active sidecar classifies these hits as not active-row data and not structural-cutpoint data.

## Exhaustiveness Within The Finite Universe
- The audit is exhaustive only over the finite universe declared above.
- It separates endpoint compatibility from recorded behavior:
  - endpoint compatibility alone does not identify `K_*`;
  - a candidate is pressured when the finite universe records structural rows, first-failure rows, selector first-blockers, or strict interior witnesses using that candidate;
  - a candidate remains compatible only in the narrow sense that this finite universe records ordinary four-vertex checking or boundary bookkeeping but no accepted active/structural/interior role.
- Missing cases:
  - no complete expert uppercase endpoint-sign table is available;
  - no global active-row ledger for every route lane is included;
  - no fresh finite enumeration was run.

## Conclusion Mapping
- Computation result:
  ```text
  LOWERCASE_K4_TENTATIVE_ROUTE_GUIDANCE_ONLY
  ```
- Candidate statuses:
  - `k1`: `conflicted` for boundary-only `K_*` in this finite universe.
  - `k2`: `conflicted` for boundary-only `K_*` in this finite universe.
  - `k3`: `conflicted` for boundary-only `K_*` in this finite universe.
  - `k4`: `compatible` in this finite universe, because only boundary bookkeeping, ordinary four-vertex checking, and non-upgraded heuristic stress hits are recorded.
- Identification status:
  - The evidence is insufficient to uniquely identify `K_*`.
  - Local lowercase `k4` is the tentative best fit only as route guidance.
  - This does not license dropping any accepted vertex from the fixed-`b` SPR/Hurwitz obligation; that obligation remains four-vertex.

## Recommendation
NEEDS_MORE_EVIDENCE

Use this packet only to guide the next local ledger or Regulator choice. Any later use of expert uppercase labels still needs endpoint patterns or the expert sign table.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_kstar_candidate_boundary_only_audit_1.md
