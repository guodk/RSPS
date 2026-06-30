# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Failed artifact: `routes/hb_slot_template_wspr_audit_1.md`
- Failed artifact: `routes/source_theorem_four_way_gluing_1.md`
- Failed artifact: `routes/direct_spr_exact_lp_or_qe_2.md`
- Failed artifact: `routes/source_theorem_kyp_order5_1.md`
- Verification report: NONE
- Review packet: NONE
- Recovery packet: `recovery/branch_recovery_after_synthesis_2.md`
- Route history: `STATUS.md`, `routes/synthesis_2.md`, `routes/synthesis_3.md`, `routes/regulator_after_bridge_hb_1.md`
- Target contract: `sketch/target_contract.md`
- Supporting computation packet: `routes/computation_spr5_encoding_1.md`
- Process references: `/data/guodk/project/InformalProver/prompts/regulator.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/branch-queue-cookbook.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/subagent-dispatch-cookbook.md`, `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/stop-conditions.md`, `/data/guodk/project/InformalProver/.agents/skills/proof-recovery/SKILL.md`, `/data/guodk/project/InformalProver/memory.md`

## Classification
- Primary class: `route-strategy`
- Tags: `source-theorem`, `final-assembly`, `computation`, `dependency-precondition`, `counterexample-risk`, `repeated-blocker`
- One-line blocker: Synthesis 3's precise active queue has been exhausted into non-terminal packets: no branch produced a generator-ready DAG for the universal common `P^5` numerator and no branch produced an exact obstruction certificate.

The accepted target is preserved: for every robustly Hurwitz stable monic quintic interval family, the desired witness is one fixed real exact-order-five numerator `b(s) in P^5` working for every denominator in the family. No completed packet changes this target, and none supplies a terminal proof or obstruction.

### Branch Failure Separation

| Branch | Packet | Failure class | Regulator classification |
|---|---|---|---|
| HB slot-template WSPR positivity | `routes/hb_slot_template_wspr_audit_1.md` | `plan-dag` with `computation` tag | Exact template refuted. The specific template `C(t)=(t-r1)(t-r3)`, `L(t)=lambda(r2-t)` is false as a denominator-side implication from the HB slot inequalities. This is non-terminal because it refutes only that template, not the accepted SPR target and not every HB-based bridge. |
| Four-way convex/Helly/KKM gluing source branch | `routes/source_theorem_four_way_gluing_1.md` | `context-source` leading to `plan-dag` | `needs-local-derivation`, not source-supported. Generic convexity, Helly, KKM, and segment theorems do not provide the needed four-way common-numerator theorem. If kept, this route needs a new local bridge lemma with additional SPR-specific structure. |
| Wider exact no-common-SPR obstruction search | `routes/direct_spr_exact_lp_or_qe_2.md` | `target-obstruction` with `computation` tag | `NO_EXACT_OBSTRUCTION_CERT`, non-terminal. No explicit rational endpoint box with robust Hurwitz certificate and exact no-common-`P^5` SPR certificate was produced. Failed or positive searches do not refute the target. |
| Strict KYP/robust LMI branch | `routes/source_theorem_kyp_order5_1.md` | `context-source` leading to `plan-dag` | `needs-bridge-lemma`. The packet records an exact fixed-family separate-`P_i` KYP/LMI feasibility encoding, but no universal feasibility theorem. A common-`P` condition would be sufficient only, and the universal separate-`P_i` feasibility claim is target-equivalent in LMI variables. |

Generator remains blocked because no specialist-owned artifact gives a non-circular proof DAG whose core obligations are already sourced, computed, or reduced to checkable lemmas. Verifier remains blocked because there is no proof artifact, exact counterexample, exact no-common-SPR certificate, or completed bridge-lemma proof to check.

## Active Dispatch
- Next action: Rebuild the route portfolio with a constrained Brainstormer pass rather than retrying any exhausted Synthesis 3 branch directly.
- Active owner: Brainstormer
- File target: `routes/brainstorm_after_recovery_direct_constructive_1.md`
- Context to pass: `problem_5th_interval_family.md`; `sketch/target_contract.md`; `recovery/branch_recovery_after_synthesis_2.md`; `routes/synthesis_3.md`; `routes/hb_slot_template_wspr_audit_1.md`; `routes/source_theorem_four_way_gluing_1.md`; `routes/direct_spr_exact_lp_or_qe_2.md`; `routes/source_theorem_kyp_order5_1.md`; `routes/computation_spr5_encoding_1.md`
- Acceptance condition: A restartable Brainstormer packet proposing materially new positive mechanisms under `direct-elementary`, `construction-first`, and `bypass-current-dag` constraints. It must preserve the exact `P^5` target, avoid the refuted HB slot template, avoid generic pairwise-to-four-way convex gluing, avoid common-`P` KYP completeness unless independently justified, and name the smallest next owner for each proposed route. It is not a proof and must not be sent to Verifier as terminal evidence.

The direct constructive Brainstormer should look for a new object, invariant, or construction that could plausibly produce one common exact-order-five numerator for all four Kharitonov vertices, with explicit bridges back to the interval family. It should not attempt to write proof text.

## Queued Alternates

| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Obstruction-first route redesign | Brainstormer | `routes/brainstorm_after_recovery_obstruction_1.md` | Structurally new obstruction mechanisms and exact certificate shapes for a robustly Hurwitz rational endpoint box with no common `P^5` SPR numerator; must distinguish true obstruction from failed search, WSPR failure, or algorithm failure | The latest exact obstruction search produced no certificate, so another obstruction branch needs new structure before Computation Auditor repeats search. |
| 3 | Known-theorem or minimal-lemma route redesign | Brainstormer | `routes/brainstorm_after_recovery_known_theorem_1.md` | Non-circular theorem candidates or minimal local bridge lemmas that avoid the already failed source shapes: generic Helly/KKM gluing, pairwise segment synthesis alone, fixed-family KYP as universal theorem, and common-`P` completeness | Source Theorem Scout already failed on the named theorem packages; a new source search needs a sharper theorem shape. |
| 4 | Synthesize the rebuilt portfolio | Synthesis | `routes/synthesis_4.md` | Ranked active branch queue using the three post-Regulator Brainstormer packets and all post-Synthesis-3 failure packets, with explicit generator/verifier gates | Synthesis should wait until new route material exists; an immediate Synthesis retry would mostly re-rank exhausted branches. |
| 5 | Recovery packet if the rebuild cannot produce a next owner | Orchestrator using proof-recovery workflow | `recovery/branch_recovery_after_regulator_1.md` | Restartable branch portfolio meeting the exhaustion standard: evidence paths for each stopped branch, reusable work, unusable support, rejected terminal language, and a selected next owner or documented branch-budget exhaustion | Not first because the dispatch rules still permit materially different constrained Brainstormer passes before declaring recovery-only state. |

## Do Not Retry
- Do not retry the exact HB slot-template `C(t)=(t-r1)(t-r3)`, `L(t)=lambda(r2-t)` as a proof route; it has been exactly refuted and is non-terminal.
- Do not cite Helly, KKM, convexity, or the two-polynomial segment theorem as a four-way common-numerator theorem without a new local derivation or independent source.
- Do not use the fixed-family KYP/LMI encoding as a universal feasibility theorem. It is a reusable encoding, not a proof that every robustly Hurwitz quintic interval family admits a common numerator.
- Do not impose common-`P` KYP feasibility as if it were equivalent to the accepted target; it is stronger unless a completeness theorem is supplied.
- Do not rerun broad exact obstruction search without a new structural obstruction mechanism or certificate-producing method.
- Do not treat common WSPR, empty WSPR, local positive cells, positive examples, sampled-frequency evidence, solver `unknown`, floating margins, row limits, or failed searches as terminal proof or obstruction.
- Do not dispatch Generator or Verifier from the current packets.

## Reusable Work
- `sketch/target_contract.md` fixes the target as a universal statement with one fixed real exact-order-five numerator `b(s) in P^5`.
- `routes/computation_spr5_encoding_1.md` gives the exact SPR5/WSPR5 frequency encodings, `b0=1` scaling chart warning, Hurwitz checklist, and exact positivity/infeasibility certificate formats.
- `routes/hb_slot_template_wspr_audit_1.md` prunes one precise HB slot template with an exact rational contradiction; this should prevent another attempt at the same template.
- `routes/source_theorem_four_way_gluing_1.md` records usable side facts: each fixed-vertex SPR numerator region is open convex, pairwise intersections follow from the segment theorem, and generic Helly/KKM/Klee hypotheses are not enough.
- `routes/direct_spr_exact_lp_or_qe_2.md` records that several searched endpoint families admit exact common SPR certificates and that no exact obstruction certificate was found.
- `routes/source_theorem_kyp_order5_1.md` records an exact per-instance KYP/LMI feasibility formulation with one common numerator and separate vertex-dependent certificates `P_i`; it is useful as a certificate format, not as a universal theorem.

## Route History Update
Append only if the Orchestrator updates route history:

```text
- 2026-06-02: Regulator after Synthesis 3 classified the exhausted post-recovery queue as primary `route-strategy` with source-theorem, final-assembly, computation, dependency-precondition, counterexample-risk, and repeated-blocker tags. HB slot-template was exactly refuted and non-terminal; four-way gluing is `needs-local-derivation`; wider obstruction search is `NO_EXACT_OBSTRUCTION_CERT`; KYP/LMI is `needs-bridge-lemma` with fixed-family encoding only. Active dispatch recommended: Brainstormer to `routes/brainstorm_after_recovery_direct_constructive_1.md`, with queued obstruction-first and known-theorem/minimal-lemma Brainstormers, then Synthesis 4. Generator and Verifier remain blocked.
```

## Orchestrator Notes
Synthesis 3's active branch queue is exhausted into non-terminal evidence, but the run is not terminal. The current state is `RESTART_OBLIGATION`, not verified proof, verified obstruction, or human-needed ambiguity.

The next useful move is not another local proof attempt, not another Verifier check, and not a direct retry of the same source/computation packets. Rebuild the branch portfolio with constrained Brainstormer passes, then route their outputs through Synthesis 4. Queued alternates remain.

REGULATOR_DONE classification=route-strategy active_owner=Brainstormer queued=4 target=routes/brainstorm_after_recovery_direct_constructive_1.md
