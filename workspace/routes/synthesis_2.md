# Route Synthesis

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/synthesis.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/branch-queue-cookbook.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/references/subagent-dispatch-cookbook.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `routes/synthesis_1.md`
- `routes/source_theorem_packet_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/counterexample_search_1.md`
- `sketch/fifth_order_vertex_bridge_plan_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/regulator_after_bridge_hb_1.md`
- `sketch/hb_slot_to_numerator_bridge_plan_1.md`
- `routes/direct_spr_farkas_search_1.md`

No local `memory.md` was present in `/home/gdk/data/RSPR/workspace`.

## Completed Branch Summary
| Branch/artifact | Completed result | Why non-terminal |
|---|---|---|
| Target contract, `sketch/target_contract.md` | Fixed the accepted target as a universal fifth-order interval-family claim with one fixed real numerator `b(s) in P^5` under source Definition 11.1. | Reading support only. It is not a proof, counterexample, or generator-ready core lemma. |
| First synthesis, `routes/synthesis_1.md` | Ranked an obstruction-first portfolio, with direct four-vertex empty-SPR search first and positive bridge routes queued. | Superseded by later branch outcomes. It contains route state, not terminal evidence. |
| Source theorem package, `routes/source_theorem_packet_1.md` | Found usable reductions and warnings: interval-to-vertex fixed-numerator reduction, low-order boundary, segment theorem scope, and conditional WSPR-to-SPR machinery. | No independent fifth-order interval-family existence theorem was found. The arbitrary-order theorem is two-polynomial/segment-shaped, not four-vertex interval-family-shaped. |
| SPR5/WSPR5 encoding audit, `routes/computation_spr5_encoding_1.md` | Passed the sidecar audit for the exact fixed-denominator SPR5 and WSPR5 frequency encodings, fifth-order Hurwitz checklist, strictness handling, normalization warnings, and certificate formats. | Encoding and certificate formats are support only. No exact endpoint box, feasibility proof, infeasibility proof, or universal certificate was produced. |
| Direct counterexample search, `routes/counterexample_search_1.md` | Returned `NO_CANDIDATE_FOUND`; no robustly stable interval box with certified empty common `P^5` SPR region was found. A lowest-margin positive-looking restart seed was recorded. | Absence of a found counterexample is not a proof. The seed is not a counterexample and a single positive example cannot prove the universal target. |
| Positive four-vertex bridge plan, `sketch/fifth_order_vertex_bridge_plan_1.md` | Produced a conditional DAG and identified the open core node `core:common_P5_four_vertices`. | Not generator-ready. The new fifth-order common-numerator lemma is unsourced and unproved. |
| HB/common-interlacer source audit, `routes/source_theorem_hb_interlacer_1.md` | Supplied Hermite-Biehler denominator geometry and global root-slot separation for robustly stable families. | No source theorem converts denominator slots into one common WSPR or SPR numerator. |
| Regulator decision, `routes/regulator_after_bridge_hb_1.md` | Classified the stall as primarily `plan-dag` with source and route components, and dispatched a narrow HB-slot-to-numerator bridge plan. | Routing decision only. It did not produce a bridge, proof, obstruction, or certificate. |
| HB-slot-to-numerator bridge, `sketch/hb_slot_to_numerator_bridge_plan_1.md` | Chose WSPR-first as the natural HB target and stated a precise slot-template WSPR positivity obligation. | Explicitly blocked. The central `core:slot_template_WSPR_positivity` node is a new common-numerator existence claim with no source or exact certificate. |
| Direct SPR finite-frequency Farkas search, `routes/direct_spr_farkas_search_1.md` | Returned `NO_FARKAS_CERT_FOUND`; exact rational Fourier-Motzkin searches completed on many finite systems and hit row-growth limits on others. | No finite-frequency contradiction certificate was produced. Row-limit cases are unresolved, and sampled finite systems do not decide all-frequency common SPR feasibility. |

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| QE endpoint-cell search, `routes/qe_endpoint_cell_search_1.md` | yes if it uses the accepted `P^5` SPR variables and vertex bridge obligations | medium | medium, mainly normalization and exact vertex-reduction preconditions | no; materially different from finite-frequency Farkas | potentially high if it extracts small exact cells and replayable certificates | Large semialgebraic search may yield only opaque or partial evidence unless certificate format is constrained. |
| Positive seed Sturm/SOS certification, `routes/positive_seed_sturm_1.md` | yes for a single example under the accepted SPR definition | low to medium | low if it reuses the audited `b0=1` chart and Definition 11.1 | partly, because it uses the recorded seed from the failed obstruction search | high for that seed if exact Sturm or Markov-Lukacs/SOS certificates are produced | A single feasible interval family is non-terminal for the universal target. |
| Segment theorem plus four-vertex gluing, `sketch/segment_gluing_bridge_plan_1.md` | yes only if it produces one common numerator for all four vertices | high for the missing gluing theorem | medium if WSPR or pairwise conditions enter | no; distinct positive route from HB | low until a genuine four-way gluing statement is isolated | Pairwise/segment common numerators do not imply one common four-vertex numerator. |
| WSPR-only diagnostics, `routes/wspr_algorithm_failure_1.md` | no as terminal target; yes only as diagnostic sidecar | medium | high if WSPR is mistaken for SPR | no | medium for exact WSPR facts, low for target conclusion | Empty WSPR is not a counterexample and common WSPR is useful only after an audited simultaneous SPR lift. |
| Proof-recovery packet, `recovery/branch_recovery_after_synthesis_2.md` | yes as restart state only | low | low | no, but premature while queued branches remain | high as route bookkeeping, not proof | Recovery is not yet the smallest owner because materially different queued branches remain. |

## Recommended Direction
- Candidate or hybrid: Computation Auditor for exact QE endpoint-cell search, with strict certificate-output constraints.
- Why: The direct obstruction search found no candidate, the HB bridge is blocked at a new common-numerator lemma, and finite-frequency Farkas did not produce a certificate. A QE endpoint-cell search is the next materially different branch that can still generate terminal-capable evidence: either a small exact counterexample/obstruction candidate, an exact feasibility map for controlled cells, or a precise failure packet that prunes a real branch. It is more target-relevant than certifying one positive seed and less theorem-speculative than segment gluing.
- Required Sketcher work: none before this active dispatch. Sketcher becomes appropriate for `sketch/segment_gluing_bridge_plan_1.md` only if computation does not produce a target-relevant exact certificate, or if the QE search exposes a concrete structural gluing lemma.
- Required audits before proof:
  - Preserve Definition 11.1: terminal SPR uses an exact fifth-order real numerator `b(s) in P^5`; WSPR is not terminal.
  - Use the `b0=1` chart only with the recorded strict-SPR scaling justification.
  - Keep the fifth-order Kharitonov vertex pattern and source Lemma 11.4 fixed-numerator vertex-to-interval bridge as explicit terminal preconditions.
  - Require exact all-frequency certificates: Sturm, Markov-Lukacs/SOS, CAD/QE replay data, Positivstellensatz/SOS, or finite-frequency dual certificates where applicable.
  - Mark solver `unknown`, row limits, floating infeasibility, sampled grids, and numerical margins as non-terminal.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | QE endpoint-cell search for exact common `P^5` SPR feasibility/obstruction | ComputationAuditor | `routes/qe_endpoint_cell_search_1.md` | Reduced exact endpoint-cell problem; accepted four-vertex construction; robust Hurwitz constraints; normalized `b0=1` SPR feasibility variables; explicit SPR/WSPR separation; replayable certificate format for feasible cells, infeasible cells, or extracted counterexample candidates | Active. Terminal only if it yields an exact universal certificate on the searched reduction or an explicit robustly stable endpoint box with exact no-common-`P^5` SPR certificate. If it returns only opaque CAD output, solver unknown, numerical evidence, or partial cells, mark non-terminal and pop the queue. |
| 2 | Certify or reject the lowest-margin positive restart seed | ComputationAuditor | `routes/positive_seed_sturm_1.md` | Rationalized endpoints and numerator from `routes/counterexample_search_1.md`; exact Hurwitz checks; exact Sturm or Markov-Lukacs/SOS certificates for all four `F_i(t)>0`, or exact rejection locating positivity failure | Non-terminal unless it unexpectedly generalizes. Use it to validate the exact certificate pipeline and inform later positive routes. Do not send to Verifier as a solution to the universal target. |
| 3 | Segment theorem plus four-vertex gluing | Sketcher | `sketch/segment_gluing_bridge_plan_1.md` | A narrow DAG separating the sourced two-polynomial segment theorem from a new four-way gluing theorem; exact statement of why pairwise/edge numerators produce one common numerator for all four Kharitonov vertices, if they do | Stop if the gluing node is merely pairwise or restates the target. Generator remains blocked unless a non-circular gluing lemma with auditable dependencies is supplied. |
| 4 | WSPR-only algorithm and intersection diagnostics | ComputationAuditor | `routes/wspr_algorithm_failure_1.md` | Exact common WSPR intersection status for relevant vertices or cells; explicit statement that WSPR evidence is non-terminal unless paired with an audited simultaneous WSPR-to-SPR lift | Use only as diagnostic evidence. Empty WSPR does not refute the target; common WSPR does not prove it until lifted to common `P^5` SPR. |
| 5 | Recovery packet after exhausted queued branches | ProofRecovery | `recovery/branch_recovery_after_synthesis_2.md` | Restartable branch portfolio recording the exact blocked target, completed artifact paths, one atomic blocker per stopped branch, reusable evidence, unusable support, and selected next owner | Do not activate while Ranks 1-4 remain unattempted or unblocked. Activate if QE, seed certification, segment gluing, and WSPR diagnostics all fail to produce a generator-ready proof route, exact obstruction route, or precise next specialist owner. |

## Generator And Verifier Gate
- Generator remains blocked. No current artifact gives a generator-ready proof DAG for `core:common_P5_four_vertices`, the HB slot bridge, or a segment-gluing theorem. A Generator dispatch would have to invent the central fifth-order lemma.
- Verifier remains blocked. There is no proof artifact, exact counterexample, exact no-common-SPR certificate, or complete bridge-lemma proof to check.
- Verifier becomes appropriate only after a specialist-owned artifact contains one of:
  - a complete proof candidate preserving the original universal target;
  - an explicit robustly Hurwitz stable endpoint box plus exact no-common-`P^5` SPR certificate;
  - a fully stated and proved bridge lemma with all source and computation preconditions recorded.
- Generator becomes appropriate only after Sketcher or another specialist supplies a non-circular generator-ready DAG whose core obligations are sourced, computed, or otherwise reduced to checkable lemmas.

## Rejected Directions
- Repeat direct finite-frequency Farkas search as the active branch: rejected for now because `routes/direct_spr_farkas_search_1.md` already returned no certificate and unresolved row-limit systems. A stronger exact polyhedral implementation can be folded into the QE branch if the Computation Auditor chooses.
- Dispatch Generator on the positive bridge: rejected because `sketch/fifth_order_vertex_bridge_plan_1.md` and `sketch/hb_slot_to_numerator_bridge_plan_1.md` both identify unsolved core lemmas.
- Dispatch Verifier now: rejected because there is no proof, obstruction, or exact certificate artifact.
- Treat the positive restart seed as proof: rejected because one feasible example does not prove the universal target.
- Treat empty WSPR or WSPR algorithm failure as obstruction: rejected because the accepted target is SPR with `b(s) in P^5`.
- Treat pairwise segment synthesis as interval-family synthesis: rejected because one numerator for each pair or segment does not imply one common numerator for all four Kharitonov vertices.
- Treat numerical margins, sampled-frequency success/failure, floating roots, row-growth limits, or solver status as terminal evidence: rejected unless converted to exact certificates.

## Handoff
- Next owner: ComputationAuditor
- File target: `routes/qe_endpoint_cell_search_1.md`
- Queued alternates remain: YES
- Active dispatch: exact QE endpoint-cell search using the audited SPR5 encoding, the accepted vertex pattern, and the `b0=1` scaling chart. The artifact should explicitly separate SPR from WSPR, specify replayable certificate formats before reporting results, and return a non-terminal status if it produces only partial, numerical, or opaque evidence.
- Proof-recovery target if queued branches are exhausted: `recovery/branch_recovery_after_synthesis_2.md`

SYNTHESIS_DONE output=routes/synthesis_2.md
