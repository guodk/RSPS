# Route Synthesis

## Inputs Read
- Synthesis prompt: `/home/gdk/guodk/InformalCodex/InformalProver/prompts/synthesis.md`
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Current status: `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Regulator decision: `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_r2_q2_side1_repeated_tail_1.md`
- Adaptive split audit: `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`
- q2-side1 depth40 audit: `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`
- q2-side1 iter2 depth42 audit: `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`
- Iter2 bundle README: `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/README.md`
- Iter2 runner: `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`
- Workspace memory index: `/home/gdk/guodk/RSPR/workspace/memory/index.md`
- Workspace memory route summaries: `/home/gdk/guodk/RSPR/workspace/memory/branch_states.jsonl`, `/home/gdk/guodk/RSPR/workspace/memory/failed_paths.jsonl`

No separate `route_history.md` was supplied. The route history used here is the current `STATUS.md`, the regulator decision, and the workspace memory index entries. This packet is non-terminal: it is not a proof, not a counterexample, not a no-common-`P^5` obstruction, not full R2 closure, and not branch exhaustion.

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| Diagnostic/certificate Computation Auditor format | YES: keeps the accepted fifth-order target and treats the R2 q2-side1 tail as local finite evidence only | LOW: uses already audited local packets and runner interfaces | LOW: no new SPR convention or target reading is introduced | NO: changes the evidence format from another high-side bisection to a diagnostic ledger over the repeated pattern | HIGH for finite-universe bookkeeping after fresh Computation Auditor review; NOT proof-checkable as a terminal claim | Needs a concrete diagnostic report or audit packet that measures certificate gaps, ancestry, and stopping data rather than only child counts |
| Structural tail/recurrence Sketcher plan | YES if it records the local R2 tail as a bridge obligation inside the existing route, not as a standalone theorem | MEDIUM: may need a local recurrence or invariant not yet stated as a theorem | LOW to MEDIUM: coordinate and selector conventions must be fixed from the computation ledgers | NO: changes from computation continuation to a plan/DAG bridge | MEDIUM: checkable only after it states finite ledgers and obligations exactly | Premature before the repeated pattern has a per-parent diagnostic ledger; otherwise the Sketcher may have to guess the invariant |
| Constrained Brainstormer redesign | YES if constraints forbid terminal misuse and require exact owner/file handoffs | VARIABLE: depends on proposed mechanisms | VARIABLE: may introduce new notation, coordinates, or conventions needing audit | NO if constraints require bypassing the current q2-side1 bisection chain | MEDIUM: useful for route diversity, but not immediately audit evidence | Adds route-search overhead unless the diagnostic or Sketcher branch fails to name a workable mechanism |
| Non-default finite computation with changed split policy or stopping rule | YES: local finite computation can preserve target scope when declared exactly | LOW | LOW | PARTIAL: still computation, but materially different only if it changes split policy, invariant, or stop rule | HIGH for its declared universe after Computation Auditor review | Risk of becoming another finite subdivision loop unless one packet has a predeclared abandon/continue criterion |
| Source Theorem Scout for tail recurrence or Bernstein monotonicity | CONDITIONAL: preserves target only if a precise theorem-shaped need is identified first | HIGH until an exact theorem statement, source route, preconditions, and non-circularity are recorded | LOW to MEDIUM depending on theorem vocabulary | NO, but currently under-specified | MEDIUM after source package; currently not dispatch-ready | No named theorem is yet load-bearing; activating Scout now would search before a precise theorem-shaped need exists |
| Default q2-side1 side-1 bisection continuation | YES locally, but only as finite bookkeeping | LOW | LOW | YES: it is exactly the repeated route pattern across depths 38, 40, and 42 | HIGH for local counts after audit, LOW as route progress | Repeats the blocker and should not be the default next step |

## Evidence Ledger
All three audited packets are `PASS_AUDIT` only for their declared local finite universes. Each checks `4096 * 5 * 2 = 40960` split children. The repeated pattern is a route-strategy diagnostic, not a terminal mathematical result.

| Packet | Audit path | Depth | Declared input universe | Aggregate counts | Direction and side pattern |
|---|---|---:|---|---|---|
| Adaptive split | `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md` | 38 | 4096 `frequency_residual` leaves from the levels14 q1 frequency-tail run | `selector_positive=16387`; `frequency_residual=24573`; `selected_leaf_frequency_positive=0`; `selected_leaf_constrained_positive=0`; `hurwitz_empty=0`; `hurwitz_mixed=0`; `closed_or_empty_children=16387`; `residual_children=24573` | `q1` closes 3 children and leaves 8189 residual. Each of `q2,q3,q5,h4` closes all 4096 side-0 children and leaves all 4096 side-1 children residual. |
| q2-side1 split | `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md` | 40 | 4096 rows with `direction=q2; side=1` from the adaptive split report | `selector_positive=16387`; `frequency_residual=24573`; `selected_leaf_frequency_positive=0`; `selected_leaf_constrained_positive=0`; `hurwitz_empty=0`; `hurwitz_mixed=0`; `closed_or_empty_children=16387`; `residual_children=24573` | `q1` closes 3 side-0 children and leaves 8189 residual total. Each of `q2,q3,q5,h4` closes all 4096 side-0 children and leaves all 4096 side-1 children residual. |
| q2-side1 iter2 split | `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md` | 42 | 4096 rows with `direction=q2; side=1` from the depth40 q2-side1 split report | `selector_positive=16387`; `frequency_residual=24573`; `selected_leaf_frequency_positive=0`; `selected_leaf_constrained_positive=0`; `hurwitz_empty=0`; `hurwitz_mixed=0`; `closed_or_empty_children=16387`; `residual_children=24573` | `q1` closes 3 side-0 children and leaves 8189 residual total. Each of `q2,q3,q5,h4` closes all 4096 side-0 children and leaves all 4096 side-1 children residual. |

Selector-count evolution is reusable diagnostic evidence only:

| Packet | `b_001` | `b_7299` | `r2_boundary_new` | `r2_mixed_d_1_50000` |
|---|---:|---:|---:|---:|
| Adaptive split depth38 | 9200 | 4119 | 3065 | 3 |
| q2-side1 depth40 | 8562 | 2390 | 5432 | 3 |
| q2-side1 iter2 depth42 | 6833 | 2390 | 7161 | 3 |

## Recommended Direction
- Candidate or hybrid: Activate the diagnostic/certificate Computation Auditor branch first, then use its ledger to decide between the structural Sketcher recurrence plan and a constrained route redesign.
- Why: the blocker is not lack of another generation of side-1 children; it is that three audited generations have the same split signature. The next useful evidence should explain what is stable in the residual tail: ancestry, coordinate nesting, selector failure margins, frequency slab data, sibling side-0 certificates, and whether any certificate-format repair is visible. This is materially different from another default q2-side1 side-1 bisection because it does not select the 4096 latest `direction=q2; side=1` residual rows and split them again as the main evidence. It instead diagnoses the repeated pattern across the depth38, depth40, and depth42 packets and records a stopping rule for the finite lane.
- Required Sketcher work: if the diagnostic packet identifies a stable invariant, certificate-format gap, or recurrence candidate, Sketcher should write `/home/gdk/guodk/RSPR/workspace/sketch/r2_frequency_tail_recursion_bridge_plan_1.md`. The plan should specify how the local tail bridge would be used, list the finite ledgers below as obligations, and avoid proof text.
- Required audits before proof: any diagnostic report needs fresh Computation Auditor review; any Sketcher bridge plan needs its normal plan verification before proof use; any named theorem introduced later needs Source Theorem Scout; no Verifier should be asked for a terminal proof or obstruction from these computation packets alone.

Concrete active computation/diagnostic packet:
- Owner: `ComputationAuditor`
- Audit target file: `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`
- Diagnostic data target to request or audit if produced: `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_highside_residual_diagnostic_certificate_1.md`
- Declared finite universe: the 4096 latest q2-side1 iter2 `frequency_residual` parents, together with their matched depth38 and depth40 ancestors when available from the audited reports.
- Required measurements:
  - exact input filters, source paths, source line spans, and upstream tags for the 4096 latest parents;
  - parent ancestry across depth38, depth40, and depth42, including labels sufficient to match each residual chain;
  - for each of `q2,q3,q5,h4`, side-0 certificate selector and worst `CheckResult` data, and side-1 residual blocker data, on the same parent row;
  - for `q1`, the three side-0 closures and the 8189 residual children, including whether the three closures are stable exceptions or label-specific accidents;
  - per-selector failure data on the latest residual parents: first failed vertex, frequency slab, depth, lower Bernstein value, index, and `stats` from `frequency_positive`, not just aggregate counts;
  - depth-only replay data on the 4096 latest parents at a declared deeper max depth, if run, with no extra bisection chain;
  - any constrained or lambda-style repair attempt must be reported as diagnostic only, with feasibility counts, exact formulas used, and residual blockers;
  - selector-count and blocker-type evolution from the three existing audits, including the shift from `b_001` to `r2_boundary_new`;
  - a predeclared decision map: route to Sketcher if an invariant/recurrence ledger is present; route to constrained Brainstormer if no invariant or certificate-format repair appears; allow one non-default computation packet only if it changes split policy or stopping rule.
- Acceptance condition: `PASS_AUDIT` or `NEEDS_MORE_EVIDENCE` is acceptable only if the packet leaves a replayable diagnostic ledger and a non-terminal conclusion map. It is not acceptable if it merely prepares another q2-side1 side-1 bisection, omits the finite universe, omits per-parent provenance, or presents the repeated residual pattern as closure, obstruction, proof, or exhaustion.

Finite ledgers needed for the queued Sketcher bridge plan:
- 4096-row ancestry ledger connecting the latest q2-side1 iter2 residual parents to the depth40 and depth38 audited packets.
- Side-sibling ledger for `q2,q3,q5,h4`: closed side-0 certificate identity, residual side-1 blocker identity, and coordinate interval endpoints.
- q1 exception ledger: the exact three side-0 closures and the 8189 q1 residual children.
- Selector evolution ledger: `b_001`, `b_7299`, `r2_boundary_new`, `r2_mixed_d_1_50000`, and any `b_0001` or constrained/lambda diagnostic data if measured.
- Frequency-failure ledger: worst Bernstein lower values, slab endpoints, depths, vertices, and stats for residual parents.
- Declared stopping ledger: what repeated finite-computation pattern triggers Sketcher/Brainstormer instead of another same-style bisection.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Context paths | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|---------------|-----------------|----------------------|
| 1 | Active: high-side residual diagnostic/certificate format | ComputationAuditor | `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md` | Problem, `STATUS.md`, regulator decision, the three audit paths, iter2 README, iter2 runner | Replayable diagnostic ledger for the 4096 latest q2-side1 iter2 residual parents plus cross-generation ancestry, side-sibling certificate data, selector failure metrics, optional depth-only replay, and a non-terminal decision map | Accept if the packet records the finite universe, exact filters, per-parent provenance, measured blocker/certificate data, and a clear next owner. Retry/repair if it only repeats q2-side1 side-1 bisection or lacks per-parent evidence. |
| 2 | Structural R2 frequency-tail recurrence or escape bridge plan | Sketcher | `/home/gdk/guodk/RSPR/workspace/sketch/r2_frequency_tail_recursion_bridge_plan_1.md` | Same three audits plus Rank 1 diagnostic packet when available | Concrete bridge-plan target with exact finite ledgers: ancestry, side-sibling closures, q1 exceptions, selector evolution, frequency-failure metrics, and stopping ledger | Accept if it produces a plan/DAG obligation list without proof text and explains how the finite ledgers would support a later proof route. Block if Rank 1 gives no invariant/certificate-gap data and the plan would be speculative. |
| 3 | Constrained route redesign | Brainstormer | `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_r2_tail_structural_escape_1.md` | Regulator decision, three audits, Rank 1 packet if present, Sketcher packet if blocked | At least three materially different mechanisms under `bypass-current-dag`, `construction-first`, and `max-verifiability`; each must name next owner, file target, needed evidence, and non-terminal limits | Accept if it produces route mechanisms that do not rely on another same-style high-side bisection. Retry with sharper constraints if it returns only generic subdivision or terminal interpretations. |
| 4 | Non-default finite computation with changed split policy and stopping rule | ComputationAuditor | `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_q2_side1_nondefault_probe_1.md` | Three audits, iter2 runner, Rank 1 diagnostic packet | One declared finite packet that changes the policy: for example depth-only replay first, cross-direction high-side comparison, cyclic `q3/q5/h4` high-side test, stratified sample before full run, or another explicit non-q2-chain rule; must include an abandon/continue criterion | Accept only if it is materially different from q2-side1 side-1 bisection and has a predeclared stopping rule. If it repeats the same all-high residual pattern without new diagnostics, return to Sketcher or Brainstormer rather than preparing another bisection. |
| 5 | Source theorem package for a named recurrence, monotonicity, or Bernstein-tail theorem | SourceTheoremScout | `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_r2_tail_recurrence_or_bernstein_monotonicity_1.md` | Sketcher or Brainstormer packet naming the precise theorem-shaped need; three audits only as motivation | Exact theorem statement, source or derivation route, preconditions, non-circularity audit, and bridge obligations | Block until a precise theorem-shaped need is identified. Accept only if a theorem can carry a named bridge obligation; otherwise return to Sketcher/Brainstormer. |

## Rejected Directions
- Another default q2-side1 side-1 high-side bisection bundle: rejected as active because the audited depth38, depth40, and depth42 packets already repeat the same signature. It may re-enter only as Rank 4 after a changed policy or stopping rule is recorded.
- Treating the repeated pattern as tail closure, full R2 closure, proof, counterexample, no-common-`P^5` obstruction, or branch exhaustion: rejected. The audits support local finite bookkeeping only.
- Sending the three computation audits directly to Generator or Verifier as terminal evidence: rejected. There is no generator-ready proof artifact and no obstruction-ready packet.
- Expanding from the 4096 q2-side1 tail to all 24573 residual rows without a new declared finite universe and audit plan: rejected as uncontrolled scope expansion.
- Activating Source Theorem Scout immediately: rejected for now because no exact theorem-shaped statement has been identified. The Scout branch remains queued and conditional.

## Handoff
- Next owner: ComputationAuditor
- File target: `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`
- Queued alternates remain: YES
- Active branch status: active
- Non-terminal guard: the next packet must keep these audits as local finite computation evidence and must not assert proof, counterexample, no-common-`P^5` obstruction, full R2 closure, or branch exhaustion.

SYNTHESIS_DONE output=/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_q2_side1_repeated_tail_1.md active_owner=ComputationAuditor active_file=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md
