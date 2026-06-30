# Route Synthesis

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/synthesis.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/subagent-dispatch-cookbook.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/branch-queue-cookbook.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/artifact-ownership.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `recovery/branch_recovery_after_synthesis_2.md`
- `routes/synthesis_2.md`
- `sketch/segment_gluing_bridge_plan_1.md`
- `routes/wspr_algorithm_failure_1.md`
- `routes/qe_endpoint_cell_search_1.md`
- `routes/positive_seed_sturm_1.md`
- `routes/direct_spr_farkas_search_1.md`
- `sketch/hb_slot_to_numerator_bridge_plan_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/source_theorem_packet_1.md`

Filled synthesis inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Candidate files: the route, recovery, sketch, and source-theorem packets listed above
- Route history: `STATUS.md`, `routes/synthesis_2.md`, and `recovery/branch_recovery_after_synthesis_2.md`
- Output file: `routes/synthesis_3.md`

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| HB slot-template WSPR positivity audit, proposed `routes/hb_slot_template_wspr_audit_1.md` from `sketch/hb_slot_to_numerator_bridge_plan_1.md` | yes only as a positive bridge sidecar; terminal target still needs common `P^5` SPR lift | medium | high unless WSPR is kept non-terminal and lifted simultaneously | no; it tests a universal slot-template implication rather than local examples or finite-frequency obstruction searches | high if it returns exact Sturm/SOS/CAD/QE certificates or an exact template counterexample | Even a successful common WSPR template is not terminal without one common strict `P^5` SPR perturbation for the same four vertices. |
| Focused four-way convex/Helly/KKM gluing source search, recovery target `routes/source_theorem_four_way_gluing_1.md` | yes if the theorem yields one common numerator for all four SPR regions | high | medium | partial overlap with the blocked segment-gluing branch, but different owner and narrower source target | medium if exact theorem statements and preconditions are found | Generic Helly or pairwise convex intersection facts do not imply a four-way intersection in the current numerator dimensions. |
| Wider exact obstruction search, recovery target `routes/direct_spr_exact_lp_or_qe_2.md` | yes for a negative route if it produces an explicit robustly stable box and exact no-common-`P^5` SPR certificate | low to medium | medium | partly; it extends the failed finite-frequency Farkas branch, but can be materially different if it uses certificate-producing exact LP/CAD/QE instead of row-limited elimination | high only with replayable exact infeasibility certificates | Prior direct searches found no candidate or certificate; another search must avoid sampled or row-limit evidence. |
| Strict KYP/robust LMI completeness source search, recovery target `routes/source_theorem_kyp_order5_1.md` | yes only if complete for the exact common numerator problem | high | medium | no; it uses a different theorem package | medium if exact completeness and strictness preconditions are recorded | Many robust LMI/S-procedure statements are sufficient or conservative, not complete for the interval-family target. |
| Regulator reclassification, recovery target `routes/regulator_after_recovery_1.md` | yes as routing state only | low | low | no | high for owner selection, not proof | Premature while a precise smallest owner is available. |
| Completed QE endpoint-cell certificate, `routes/qe_endpoint_cell_search_1.md` | yes locally | low | low | completed | high for its declared one-parameter cell | Local feasible cell near `(s+1)^5`; not universal. |
| Completed positive seed certificate, `routes/positive_seed_sturm_1.md` | yes for one endpoint box | low | low | completed | high for that seed | Single positive example; not universal. |
| Completed WSPR local diagnostic, `routes/wspr_algorithm_failure_1.md` | no as terminal SPR target; yes as WSPR evidence | medium | high if confused with SPR | completed | high for its declared local WSPR cell | WSPR and local only; no simultaneous SPR lift. |
| Completed segment gluing sketch, `sketch/segment_gluing_bridge_plan_1.md` | yes only with a new four-way gluing lemma | high | medium | completed and blocked | low until the gluing theorem is sourced or certified | Pairwise segment numerators do not imply one common numerator for all four vertices. |
| Completed direct Farkas search, `routes/direct_spr_farkas_search_1.md` | yes for obstruction attempt | low | low | completed | low to medium because no certificate was found | No exact contradiction certificate; row-limit systems are unresolved. |

## Recommended Direction
- Candidate or hybrid: activate `ComputationAuditor` for the HB slot-template WSPR positivity audit at `routes/hb_slot_template_wspr_audit_1.md`.
- Why: The recovery packet identifies the atomic blocker as the missing universal common-numerator bridge. The HB packets isolate the most precise remaining bridge-shaped obligation: robust stability gives strict global even/odd denominator root slots, and the proposed slot template asks whether one quartic numerator can be chosen so that `C(t)E_i(t)+tL(t)O_i(t)>0` on `[0,infty)` for all four Kharitonov vertices. This is materially different from the failed branches because it is not a local endpoint-cell certificate, not a single positive seed, not a sampled finite-frequency Farkas search, not a generic WSPR intersection diagnostic, and not a pairwise segment-gluing assertion. It directly audits a universal semialgebraic implication attached to an existing denominator-geometry theorem.
- Required Sketcher work: none before this active dispatch. The existing `sketch/hb_slot_to_numerator_bridge_plan_1.md` already states the template and the blocked node. Sketcher or PlanRefiner becomes appropriate only if the audit returns an exact positive WSPR template certificate needing assembly into a WSPR-to-SPR and vertex-to-interval DAG, or if the audit exposes a sharper lemma statement.
- Required audits before proof:
  - Preserve the accepted target: terminal proof needs one fixed exact-order-five real numerator `b(s) in P^5`, not a quartic WSPR numerator.
  - Use HB slot inequalities only with strict margins and the exact monic quintic even/odd convention from `routes/source_theorem_hb_interlacer_1.md`.
  - Require exact all-frequency positivity for each candidate WSPR polynomial, by Sturm, Markov-Lukacs/SOS, sign-table, CAD/QE, or an equivalent replayable certificate.
  - If a common WSPR template is certified, require a simultaneous WSPR-to-SPR lift with one perturbation direction and one positive `epsilon` working for all four vertices.
  - Terminal use still needs the fixed-numerator Kharitonov vertex-to-interval bridge and the exact fifth-order vertex pattern.
  - Solver `unknown`, sampled frequencies, floating plots, local cells, and numerical margins are non-terminal.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | HB slot-template WSPR positivity audit | ComputationAuditor | `routes/hb_slot_template_wspr_audit_1.md` | Exact proof or refutation of the semialgebraic implication from global HB root-slot inequalities to existence of `r1,r2,r3,lambda` with one common quartic WSPR numerator satisfying `F_WSPR5_i(t)>0` for all `t>=0` and all four vertices; acceptable evidence includes exact sign-table, Sturm, Markov-Lukacs/SOS, CAD/QE, or an exact counterexample to the template | Active. If proved, do not send directly to Verifier as terminal; dispatch Sketcher/PlanRefiner for simultaneous WSPR-to-SPR lift and final bridge DAG. If refuted, mark only the template rejected and pop the queue. If only numerical or solver-status evidence appears, mark non-terminal and pop the queue. |
| 2 | Four-way convex/Helly/KKM gluing specialized to SPR numerator regions | SourceTheoremScout | `routes/source_theorem_four_way_gluing_1.md` | Exact theorem statements, sources, preconditions, dimension hypotheses, and non-circular bridge showing one common numerator for all four regions, not merely pairwise or edgewise data | Stop if available results are generic Helly/KKM facts that require the full four-way intersection as a hypothesis, or if they only restate pairwise segment synthesis. |
| 3 | Wider exact obstruction search with certificate-producing tooling | ComputationAuditor | `routes/direct_spr_exact_lp_or_qe_2.md` | Explicit rational endpoint box, accepted Kharitonov vertices, robust Hurwitz certificate, and exact no-common-`P^5` SPR certificate via exact LP dual, CAD/QE, Positivstellensatz/SOS, or another replayable method | Stop if no exact obstruction certificate is produced. Row limits, sampled grids, or floating infeasibility remain non-terminal. |
| 4 | Strict KYP/robust LMI completeness for order five | SourceTheoremScout | `routes/source_theorem_kyp_order5_1.md` | Exact strict positive-real/KYP theorem package complete enough to decide common numerator existence over the four interval vertices, with strictness, normalization, and non-conservatism audited | Stop if the theorem is only sufficient, numerical, assumes a fixed denominator, or does not preserve exact `P^5` common-numerator quantifiers. |
| 5 | Regulator reclassification after these precise branches | Regulator | `routes/regulator_after_recovery_1.md` | Active dispatch plus queued alternates using the recovery packet and all post-Synthesis-2 artifacts | Activate only if the active HB audit and queued source/obstruction/KYP branches fail or become owner-ambiguous without producing a generator-ready route or exact obstruction route. |

## Generator And Verifier Gates
- Generator remains blocked now. No current artifact gives a generator-ready proof DAG for the original universal target, for the HB slot-template bridge, for the simultaneous WSPR-to-SPR lift, or for the four-way segment-gluing theorem.
- Generator may be dispatched only after a specialist-owned plan supplies a non-circular DAG whose core obligations are either sourced or backed by exact computation certificates. A common WSPR certificate alone is not enough unless the DAG also contains the simultaneous lift to one common exact `P^5` SPR numerator.
- Verifier remains blocked now. There is no complete proof artifact, verified counterexample candidate, exact no-common-SPR certificate, or completed bridge lemma proof to check.
- Verifier becomes appropriate only after a specialist-owned artifact contains one of: a complete proof candidate preserving the original universal quantifiers; an explicit robustly Hurwitz stable endpoint box plus exact no-common-`P^5` SPR certificate; or a fully stated bridge lemma with all source, definition, computation, and final assembly preconditions recorded.
- Mechanical exact arithmetic, logs, local Sturm certificates, and lint/compile checks are not mathematical verification for the original target.

## Rejected Directions
- Rerun the Synthesis 2 active branches as active now: rejected because QE endpoint cell, positive seed, segment gluing, WSPR diagnostics, and direct Farkas search already produced non-terminal artifacts.
- Dispatch Generator on the HB or segment route now: rejected because the central bridge nodes are still open.
- Dispatch Verifier now: rejected because there is no proof, obstruction, or exact no-common-SPR certificate artifact.
- Treat the source segment theorem as the interval-family theorem: rejected because it is two-polynomial/segment-shaped and does not supply one numerator for four Kharitonov vertices.
- Treat a common WSPR numerator as terminal: rejected unless an audited simultaneous lift produces one exact `P^5` SPR numerator for the same four vertices.
- Treat local examples or endpoint cells as the universal proof: rejected because the target quantifies over all robustly Hurwitz stable fifth-order interval families.
- Treat numerical margins, sampled-frequency success/failure, solver unknown, row-growth limits, floating roots, or opaque solver output as terminal evidence: rejected unless converted to exact target-preserving certificates.
- Ask Human or Regulator immediately: rejected because the HB slot-template audit is a precise smallest owner/action from the restart portfolio.

## Handoff
- Next owner: ComputationAuditor
- File target: `routes/hb_slot_template_wspr_audit_1.md`
- Queued alternates remain: YES
- Active dispatch: audit the HB slot-template WSPR positivity implication exactly, using `sketch/hb_slot_to_numerator_bridge_plan_1.md` and `routes/source_theorem_hb_interlacer_1.md` as inputs. The packet must return a target-preserving non-terminal status unless it leads to a later specialist-owned simultaneous WSPR-to-SPR and vertex-to-interval bridge.

SYNTHESIS_DONE output=routes/synthesis_3.md
