# Route Recovery Packet: fifth-order interval-family RSPR synthesis after Synthesis 5

## Proof Status Classification

- Run state: `RESTART_OBLIGATION`
- Original statement checked: NO, path: `problem_5th_interval_family.md`
- Latest artifact reviewed: `routes/regulator_after_synthesis_5_1.md`
- Accepted definitions/readings used: Definition 11.1 exact `P^5` SPR target; Definition 11.2 WSPR is non-terminal; accepted four Kharitonov vertex pattern; fixed-numerator vertex-to-interval bridge is conditional on one common vertex numerator.
- Open obligations: produce one universal common exact-order-five numerator construction, or produce one exact robustly Hurwitz endpoint obstruction with a replayable no-common-`P^5` certificate.
- Smallest owner: Brainstormer trio with distinct constraints, followed by Synthesis, because the completed Synthesis-5 queue is a route-strategy failure rather than a proof-local gap.
- Next route: `routes/brainstorm_after_synthesis_5_local_derivation_1.md`, `routes/brainstorm_after_synthesis_5_exact_computation_1.md`, `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`, then `routes/synthesis_6.md`.
- Verifier packet required before terminal status: YES

## Blocked Target

For every robustly Hurwitz stable monic quintic interval family

```text
K={s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 : ai in [ai-,ai+]},
```

there is one fixed real exact-order-five numerator `b(s) in P^5` such that
`b(s)/a(s)` is SPR for every `a(s) in K`.

## Current Route

Synthesis 5 first tested positive-real interpolation at Hermite-Biehler
critical frequencies, a global one-pole algebraic cell theorem,
projective/tangency obstruction, and exact conic replay with stronger tooling.
The conic replay retry condition was not met, so Synthesis 5 moved to route
redesign. The redesign queue then tested:

- T-system and moment-cone row-curve structure:
  `routes/source_theorem_tsystem_spr5_row_cone_1.md`;
- Cauer/Routh/Brune ladder completion:
  `routes/source_theorem_cauer_routh_spr5_completion_1.md`;
- proper-position/stable-pair lift:
  `routes/source_theorem_proper_position_spr5_1.md`;
- degenerate-limit obstruction with interior perturbation:
  `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`;
- Routh-ratio full-`P^5` cell cover:
  `routes/computation_routh_ratio_spr5_cell_cover_1.md`;
- Herglotz/moment completion:
  `routes/source_theorem_herglotz_moment_spr5_completion_1.md`.

The Regulator packet `routes/regulator_after_synthesis_5_1.md` classified the
completed state as primary `route-strategy`, with secondary `context-source`,
`plan-dag`, `target-obstruction`, `computation`, and
`dependency-precondition` blockers. No route produced a generator-ready proof
DAG or an obstruction-ready packet preserving the accepted exact `P^5` target.

## Atomic Blocker

The atomic blocker is the absence of a restartable branch whose load-bearing
object is both new and exact: every current branch either reduces to a
near-target common-numerator theorem, records a fixed-instance encoding, or
records local/computational diagnostics without a full-domain certificate.

## Already Established

- `sketch/target_contract.md` fixes the exact target reading and rejects
  WSPR-only terminal evidence.
- `routes/computation_spr5_encoding_1.md` gives the exact `F_SPR5` and
  `F_WSPR5` encodings, the `b0>0` scaling chart, the quintic Hurwitz
  determinant checklist, and certificate formats.
- `routes/source_theorem_lsip_farkas_spr5_1.md` gives a usable fixed-instance
  compact strict affine LSIP/Farkas alternative with finite support bound
  `<=6` and `<=7` fallback.
- Hermite-Biehler denominator geometry, critical-frequency sign data,
  Routh-ratio coordinates, fixed-pair proper-position encodings, and
  Herglotz/Cauer/Bezoutian/KYP fixed-function criteria are reusable only as
  encodings or diagnostics.
- Exact positive local evidence exists: centered one-pole cells, stress-box
  witnesses, and Candidate 4's exact witness `rho=2393/5000`.
- Exact obstruction formats exist for LSIP/Farkas, Markov-Lukacs/SOS, and
  separate-`P_i` KYP, but no exact bad endpoint box plus dual data has been
  found.

## Unusable Support

- PR/Pick/Caratheodory-Fejer interpolation sources construct one free
  interpolant or one boundary-function extension, not one common numerator for
  four fixed denominators.
- T-system and moment-space theorems apply branchwise, not to the full
  four-vertex compactified row union.
- Cauer, Routh, Brune, Herglotz, Bezoutian, Hermite, KYP, and
  proper-position tools are fixed-instance encodings unless paired with an
  independent common-numerator theorem.
- Generic Helly/KKM/Klee/gluing, pairwise segment synthesis, common
  denominator interlacing, and Obreschkoff labels do not supply the four-way
  common `P^5` numerator.
- The same-frequency `E/O` rectangle cancellation is not a terminal
  obstruction: the exact guide violates robust Hurwitz stability and the
  robust perturbation has a common one-pole witness.
- Failed searches, local cells, sampled/floating evidence, unavailable tools,
  and exact certificate formats without certificate data are not terminal
  mathematics.

## Reusable Lesson

Classical positive-real theorem names repeatedly give fixed-function or
one-function criteria, not the missing four-denominator common-numerator
bridge. Future branches must either introduce a genuinely new local lemma
whose statement is narrow enough to derive, or produce an exact certificate
object that can be replayed. Repeating theorem-name audits, deterministic
one-pole endpoint rules, rational finite-row LSIP rows, common-`P` KYP,
or boundary degeneration is not useful without new invariant data.

## Non-Terminal Reason

This is not a proof and not an obstruction. No specialist-owned artifact proves
the universal statement. No endpoint box with robust Hurwitz certificates and a
replayable no-common normalized `P^5` certificate exists. The repeated source
gaps are route obligations, not mathematical disproofs.

## Branch Portfolio

| Rank | Branch | Owner | Needed evidence | Statement-drift risk | Decision |
|------|--------|-------|-----------------|----------------------|----------|
| 1 | Local-derivation/minimal-lemma rebuild | Brainstormer | New local lemmas that are narrower than the original target and avoid broad theorem-name shortcuts; explicit next owners and bridge ledgers | medium | try |
| 2 | Max-verifiability exact-certificate rebuild | Brainstormer | Branches designed around replayable exact certificates: algebraic LSIP supports, SOS/Positivstellensatz identities, CAD/Sturm cells, or finite symbolic covers | medium | try |
| 3 | Obstruction-first rebuild | Brainstormer | New robust-Hurwitz endpoint-family obstruction mechanisms with planned exact replay; not one-pole, WSPR, same-frequency rectangle, Candidate 4, or prior rational rows | high | try |
| 4 | Synthesize the three rebuild packets | Synthesis | Ranked branch queue selecting the smallest owner and preserving Generator/Verifier gates | low | queued after ranks 1-3 |
| 5 | Narrow local bridge isolation from source gaps | Sketcher | One sharply stated bridge or ranked rejection among PR interpolation, T-system row union, Cauer/Routh, proper-position, and Herglotz/moment routes | high | defer |
| 6 | Exact algebraic certificate sidecar | Computation Auditor | New exact tooling or algebraic support data, not previously replayed rational rows or tool-absence reports | medium-high | defer |
| 7 | Multi-frequency obstruction candidate generation | Counterexample Hunter | Explicit robust-Hurwitz endpoint box and multi-frequency obstruction signature compatible with exact LSIP/SOS/KYP/CAD replay | high | defer |
| 8 | Regulator after rebuild | Regulator | Classification only if the Brainstormer/Synthesis rebuild remains mixed or owner-ambiguous | low | defer |

## Active Branch Queue

| Rank | Branch | Owner | File target | Needed evidence | Status |
|------|--------|-------|-------------|-----------------|--------|
| 1 | Local-derivation/minimal-lemma rebuild | Brainstormer | `routes/brainstorm_after_synthesis_5_local_derivation_1.md` | Materially new local derivation or minimal bridge-lemma routes that avoid target-equivalent theorem statements and name exact next owners | active |
| 2 | Max-verifiability exact-certificate rebuild | Brainstormer | `routes/brainstorm_after_synthesis_5_exact_computation_1.md` | New exact certificate-oriented routes with replayable data requirements and no repeated rational-row or sampled evidence | active sidecar |
| 3 | Obstruction-first rebuild | Brainstormer | `routes/brainstorm_after_synthesis_5_obstruction_first_1.md` | New obstruction mechanisms preserving exact `P^5` and robust Hurwitz hypotheses, with planned exact replay owner | active sidecar |
| 4 | Synthesis of rebuild packets | Synthesis | `routes/synthesis_6.md` | Ranked executable branch queue from the three Brainstormer packets and all prior non-terminal evidence | queued |
| 5 | Post-rebuild regulator if needed | Regulator | `routes/regulator_after_synthesis_6_1.md` | Failure classification if Synthesis 6 queue becomes mixed, source-blocked, or owner-ambiguous | queued |

## Selected Next Action

- Owner: Brainstormer trio, dispatched by Orchestrator under three distinct constraints.
- File targets:
  - `routes/brainstorm_after_synthesis_5_local_derivation_1.md`
  - `routes/brainstorm_after_synthesis_5_exact_computation_1.md`
  - `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`
- Action: produce three materially different restart portfolios, then route them to Synthesis 6.
- Completion check: each Brainstormer writes its assigned route packet and companion log; then Synthesis writes `SYNTHESIS_DONE output=routes/synthesis_6.md`. Generator and Verifier remain blocked unless Synthesis 6 identifies a generator-ready DAG or obstruction-ready packet.

RECOVERY_DONE output=recovery/branch_recovery_after_synthesis_5.md
