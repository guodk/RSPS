# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Target contract: `sketch/target_contract.md`
- Failed artifact: `routes/counterexample_search_1.md`
- Failed artifact: `sketch/fifth_order_vertex_bridge_plan_1.md`
- Failed artifact: `routes/source_theorem_hb_interlacer_1.md`
- Verification report: NONE
- Review packet: NONE
- Recovery packet: NONE
- Route history: `routes/synthesis_1.md`
- Supporting computation/source packets: `routes/computation_spr5_encoding_1.md`, `routes/source_theorem_packet_1.md`

## Classification
- Primary class: `plan-dag`
- Mixed blocker: YES, `plan-dag` with `context-source` and `route-strategy` components.
- Tags: `source-theorem`, `final-assembly`, `computation`, `dependency-precondition`, `counterexample-risk`
- One-line blocker: Branch 4 supplies Hermite-Biehler/common-interlacer denominator geometry, but no artifact states a usable bridge from the global root-slot data to one common WSPR or SPR numerator; Branch 3 therefore still has the open node `core:common_P5_four_vertices`, and Branch 1 has no obstruction candidate.

Reason for the primary class: the source search has already answered the immediate context-source question for the HB route by finding denominator geometry but no numerator bridge theorem. The next missing item is not another citation by default; it is a precise bridge lemma/DAG that says what would have to be proved or computed before a Generator can receive a proof task.

## Active Dispatch
- Next action: Write a narrow HB-slot-to-numerator bridge DAG. The artifact should decide whether the route targets common WSPR first or direct common `P^5` SPR, state the exact bridge obligation from the global HB root slots to the relevant positivity inequalities, and list any computation/source sidecars needed before generation.
- Active owner: Sketcher
- File target: `sketch/hb_slot_to_numerator_bridge_plan_1.md`
- Context to pass: `problem_5th_interval_family.md`; `sketch/target_contract.md`; `routes/synthesis_1.md`; `routes/computation_spr5_encoding_1.md`; `sketch/fifth_order_vertex_bridge_plan_1.md`; `routes/source_theorem_hb_interlacer_1.md`; `routes/source_theorem_packet_1.md`; `routes/counterexample_search_1.md`
- Acceptance condition: A restartable bridge-plan artifact that either:
  - states a generator-ready lemma reducing the HB global slot inequalities to one common numerator with exact dependencies and sidecar obligations, or
  - explicitly declares that no such bridge DAG is currently available and hands back the next smallest owner, preferably Computation Auditor for a concrete algebraic test or Synthesis for route replacement.

## Smallest Next Obligation
The smallest next obligation is:

```text
HB-slot-to-numerator bridge:
Given the global Hermite-Biehler root-slot separation for the four quintic
Kharitonov vertices, construct or reduce to constructing one common numerator
whose exact SPR5 inequalities F_SPR5_i(t)>0 hold for all t>=0 and all four
vertices; if the bridge first constructs common WSPR, include the simultaneous
WSPR-to-SPR lift to one common P^5 SPR numerator.
```

This is not yet a proof obligation for Generator. It is a plan-DAG obligation for Sketcher, with Computation Auditor only after a concrete algebraic construction or inequality family is specified.

## Generator/Verifier Gate
- Generator should not be called now. The only positive universal proof node, `core:common_P5_four_vertices`, is still open, and the HB packet does not supply the missing numerator bridge. A Generator dispatch now would require invention of the core theorem rather than execution of a generator-ready DAG.
- Verifier should not be called now. There is no proof artifact, exact obstruction candidate, exact no-common-SPR certificate, or bridge lemma proof to verify. The computation packet is a sidecar audit of the encoding, and the counterexample search is explicitly non-terminal.
- Fresh Verifier becomes appropriate only after a specialist-owned artifact contains either a complete proof candidate, a precise obstruction with exact certificates, or a fully stated bridge lemma proof.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | Exact direct-SPR finite-frequency obstruction portfolio | Computation Auditor | `routes/direct_spr_farkas_search_1.md` | Rational or algebraic endpoint box, accepted four vertices, exact Hurwitz checks, normalized `b0=1` justification, and a finite-frequency Motzkin/Farkas contradiction or other exact no-common-`P^5` SPR certificate | Branch 1 found no candidate, but this remains the shortest terminal-capable obstruction path if a concrete exact certificate can be found. |
| 3 | Certify or reject the lowest-margin positive restart seed | Computation Auditor | `routes/positive_seed_sturm_1.md` | Rationalized numerator and exact Sturm or Markov-Lukacs/SOS certificates for the four displayed `F_i(t)>0`, or an exact rejection explaining where positivity fails | An example cannot prove the universal target, but it can exercise the certificate pipeline and inform the bridge route. |
| 4 | Segment theorem plus four-vertex gluing | Sketcher | `sketch/segment_gluing_bridge_plan_1.md` | A genuine four-way gluing theorem from pairwise/segment numerators to one common numerator for all four Kharitonov vertices | Pairwise segment synthesis is known to be insufficient without a new gluing theorem, so it should wait behind the narrower HB bridge attempt. |
| 5 | Quantifier-elimination endpoint-cell search | Computation Auditor | `routes/qe_endpoint_cell_search_1.md` | Reduced exact endpoint-cell feasibility map, robust Hurwitz constraints, SPR/WSPR separation, and replayable certificate format | Larger search space and primarily evidence-gathering unless it extracts a small exact counterexample or universal certificate. |
| 6 | WSPR-only algorithm failure diagnostics | Computation Auditor | `routes/wspr_algorithm_failure_1.md` | Exact common WSPR intersection result, explicitly marked non-terminal unless an audited theorem upgrades it to SPR | WSPR evidence alone neither proves nor refutes the accepted SPR target. |
| 7 | Route replacement after HB bridge failure and no exact obstruction progress | Synthesis | `routes/synthesis_2.md` | Ranked branch queue using the current no-candidate obstruction result, open positive core, and failed HB numerator theorem search | Not first because there is still one narrow HB bridge-DAG obligation that can be tested without global route replacement. |

## Do Not Retry
- Do not send `core:common_P5_four_vertices` directly to Generator.
- Do not repeat a generic HB/common-interlacer Source Theorem Scout search unless Sketcher names a precise new theorem or external locator; the current source packet already found denominator geometry but no numerator bridge theorem.
- Do not treat empty WSPR intersection, WSPR algorithm failure, monic-only infeasibility, sampled-frequency infeasibility, floating minima, or solver status as terminal obstruction evidence.
- Do not use the arbitrary-order two-polynomial segment theorem as a four-vertex interval-family proof without a new four-way gluing theorem.

## Reusable Work
- `sketch/target_contract.md` fixes the accepted target as a universal fifth-order interval-family statement with one fixed real `b(s) in P^5`.
- `routes/computation_spr5_encoding_1.md` gives a passed sidecar audit for the exact `F_SPR5(t)` and `F_WSPR5(t)` encodings, strictness warnings, Hurwitz checklist, and exact certificate formats.
- `routes/source_theorem_packet_1.md` supports the low-order boundary, interval-to-vertex reduction, segment theorem scope, and WSPR-to-SPR conditional machinery, but not the fifth-order target theorem.
- `routes/source_theorem_hb_interlacer_1.md` supports the HB denominator decomposition and global root-slot separation for robustly stable families, while explicitly leaving the numerator bridge open.
- `routes/counterexample_search_1.md` supplies the valid `b0=1` scaling chart and a restart seed, but no counterexample or exact infeasibility certificate.

## Route History Update
Append only if the Orchestrator updates route history:

```text
- 2026-06-02: Regulator after Branches 1/3/4 classified the stall as primary `plan-dag` with context-source and route-strategy components. Active dispatch recommended: Sketcher to `sketch/hb_slot_to_numerator_bridge_plan_1.md` for the HB-slot-to-numerator bridge DAG. Generator and Verifier are blocked until a specialist-owned bridge/proof/obstruction artifact exists. Queued alternates remain: exact direct-SPR obstruction computation, positive seed certification, segment four-way gluing, QE endpoint-cell search, WSPR-only diagnostics, then Synthesis.
```

## Orchestrator Notes
Queued alternates remain. The active HB bridge task should keep two warnings explicit:

- WSPR warning: common WSPR is not the accepted target; it is useful only with an audited simultaneous lift to one common exact `P^5` SPR numerator, and empty WSPR is not a counterexample.
- Pairwise segment warning: pairwise or segment common numerators do not imply one common numerator for all four Kharitonov vertices; any segment route needs a genuine four-way gluing theorem.

If the Sketcher cannot state a non-circular bridge DAG, the next concrete action should be Computation Auditor on `routes/direct_spr_farkas_search_1.md`, not Generator.

REGULATOR_DONE output=routes/regulator_after_bridge_hb_1.md
