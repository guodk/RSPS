# Branch Recovery After Synthesis 2

## Proof Status Classification

- Run state: RESTART_OBLIGATION
- Original statement checked: NO
- Latest artifact reviewed: `routes/wspr_algorithm_failure_1.md`
- Accepted definitions/readings used:
  - Target is the universal fifth-order interval-family robust SPR synthesis question in `problem_5th_interval_family.md`.
  - Terminal positive result needs one fixed real exact-order-five numerator `b(s) in P^5` for every robustly Hurwitz stable monic quintic interval family.
  - Terminal negative result needs one explicit robustly Hurwitz stable monic quintic interval family plus an exact no-common-`P^5` SPR certificate.
  - WSPR is non-terminal unless lifted to one common exact `P^5` SPR numerator.
- Open obligations:
  - No generator-ready proof DAG for `core:common_P5_four_vertices`.
  - No exact obstruction candidate or no-common-SPR certificate.
  - No four-way gluing theorem from pairwise segment numerators.
  - No universal WSPR intersection theorem or simultaneous WSPR-to-SPR construction for all fifth-order interval families.
- Smallest owner: Synthesis
- Next route: `routes/synthesis_3.md`
- Verifier packet required before terminal status: YES

## Atomic Blocker

The smallest blocker is the missing universal common-numerator bridge:

```text
For every robustly Hurwitz stable fifth-order Kharitonov quadruple arising
from an interval family, prove or refute existence of one common real
exact-order-five SPR numerator.
```

All completed branches either support reductions/certificates for special
cells or identify non-generator-ready bridge nodes. None proves the universal
bridge, and none supplies a verified obstruction.

## Completed Non-Terminal Branches

| Artifact | Result | Why non-terminal |
|---|---|---|
| `sketch/target_contract.md` | Accepted target reading and obligations. | Reading support only. |
| `routes/source_theorem_packet_1.md` | Low-order interval theorem, segment theorem, Lemma 11.4, WSPR-to-SPR machinery audited; no fifth-order interval theorem found. | No theorem settles the target. |
| `routes/computation_spr5_encoding_1.md` | Exact `F_SPR5`, `F_WSPR5`, Hurwitz checklist, and certificate formats. | Encoding only. |
| `routes/counterexample_search_1.md` | `NO_CANDIDATE_FOUND`. | Failed search is not obstruction. |
| `sketch/fifth_order_vertex_bridge_plan_1.md` | Isolated `core:common_P5_four_vertices`. | Core lemma open. |
| `routes/source_theorem_hb_interlacer_1.md` | HB denominator root slots sourced. | No numerator bridge theorem. |
| `sketch/hb_slot_to_numerator_bridge_plan_1.md` | `HB_BRIDGE_BLOCKED`. | Slot-to-WSPR positivity is a new unsourced core claim. |
| `routes/direct_spr_farkas_search_1.md` | `NO_FARKAS_CERT_FOUND`. | No exact contradiction certificate. |
| `routes/qe_endpoint_cell_search_1.md` | `QE_CERT_FOUND` for a local feasible cell near `(s+1)^5`. | Local positive cell only. |
| `routes/positive_seed_sturm_1.md` | `SEED_CERT_FOUND` for one rational restart seed. | Single positive example only. |
| `sketch/segment_gluing_bridge_plan_1.md` | `SEGMENT_GLUING_BLOCKED`. | Pairwise segment theorem lacks four-way gluing. |
| `routes/wspr_algorithm_failure_1.md` | `WSPR_CERT_FOUND` for a local WSPR cell near `(s+1)^5`. | WSPR and local only; no SPR lift. |

## Reusable Evidence

- The exact SPR5 encoding can be reused for all future computation and proof
  checks: `routes/computation_spr5_encoding_1.md`.
- The exact local SPR cell and positive seed show the certificate pipeline can
  produce replayable all-frequency proofs: `routes/qe_endpoint_cell_search_1.md`
  and `routes/positive_seed_sturm_1.md`.
- The HB packet gives a strong denominator geometry fact: robust stability
  yields global even/odd root-slot separation. This may be useful only with a
  new numerator bridge.
- The segment theorem gives pairwise common numerators for stable segments, but
  only as input to a future four-way gluing branch.

## Rejected Terminal Language

Do not report any of the following as a solution:

- "No counterexample was found, so the conjecture is true."
- "The theorem follows from the arbitrary-order segment theorem."
- "A common WSPR numerator settles the SPR target."
- "The local cell near `(s+1)^5` proves the universal fifth-order case."
- "Pairwise common numerators for Kharitonov vertices imply one common numerator."

## Restart Branch Portfolio

| Rank | Branch | Owner | File target | Needed evidence |
|---|---|---|---|---|
| 1 | Synthesize a third route portfolio from all completed artifacts | Synthesis | `routes/synthesis_3.md` | Decide between deeper computation, new theorem search, or route replacement without repeating failed branches. |
| 2 | Source theorem search for four-way convex/Helly/KKM gluing specialized to SPR regions | Source Theorem Scout | `routes/source_theorem_four_way_gluing_1.md` | Exact theorem statements and preconditions; must imply one common numerator, not pairwise data only. |
| 3 | Computation audit of HB slot-template WSPR positivity | Computation Auditor | `routes/hb_slot_template_wspr_audit_1.md` | Exact proof/refutation of the slot-template quartic positivity implication, or a small exact counterexample to the template. |
| 4 | Wider exact obstruction search with certificate-producing tooling | Computation Auditor | `routes/direct_spr_exact_lp_or_qe_2.md` | Stronger exact LP/CAD/QE implementation for row-limit finite systems or endpoint cells. |
| 5 | Source theorem search for strict KYP/robust LMI completeness in order five | Source Theorem Scout | `routes/source_theorem_kyp_order5_1.md` | Exact strict positive-real/KYP certificate class that is complete enough for the target. |
| 6 | Regulator reclassification if Synthesis 3 cannot select a smallest owner | Regulator | `routes/regulator_after_recovery_1.md` | Active dispatch plus queued alternates, with proof-recovery packet as input. |

## Selected Next Action

Active next owner: Synthesis.

Target: `routes/synthesis_3.md`.

Rationale: the first two route queues have run their active branches to
non-terminal artifacts. A third Synthesis pass should avoid repeating failed
generic searches and choose the most precise next specialist route from the
restart portfolio.

RECOVERY_DONE output=recovery/branch_recovery_after_synthesis_2.md
