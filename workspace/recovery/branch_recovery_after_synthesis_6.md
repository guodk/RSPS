# Route Recovery Packet: RSPR Fifth-Order Interval Family After Synthesis 6

## Proof Status Classification

- Run state: `RESTART_OBLIGATION`
- Original statement checked: NO, path: `problem_5th_interval_family.md`
- Latest artifact reviewed: route/regulator packet, path: `routes/regulator_after_synthesis_6_1.md`
- Accepted definitions/readings used: robustly Hurwitz monic quintic interval family; Definition 11.1 strict positive realness; one fixed real exact-order-five numerator `b(s) in P^5`; normalized `b0=1` chart only by positive scaling after strict `SPR5` forces `b0>0`.
- Open obligations:
  - no finite global cover of the robust-Hurwitz endpoint domain;
  - no nonlocal theorem producing one common exact `P^5` numerator for all robustly Hurwitz quintic interval families;
  - no exact no-common normalized `P^5` obstruction packet;
  - fixed-numerator Kharitonov vertex-to-interval `SPR5` bridge remains a terminal-use source obligation;
  - Generator and Verifier gates remain closed for the original target.
- Smallest owner: Brainstormer portfolio, then Synthesis.
- Next route: post-local-positive route rebuild with three constrained Brainstormers.
- Verifier packet required before terminal status: YES.

## Blocked Target

Original target: for every robustly Hurwitz stable monic quintic interval
family

```text
K={s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 : ai in [ai-,ai+]},
```

produce one fixed real exact-order-five numerator `b(s) in P^5` such that
`b(s)/a(s)` is Definition 11.1 SPR for every `a(s) in K`, or else produce one
exact robustly Hurwitz interval-family obstruction ruling out every common
exact `P^5` numerator under the accepted reading.

## Current Route

The Synthesis-6 queue tried a local Bernstein/cell-certificate route, exact
algebraic LSIP support searches, multifrequency algebraic obstruction
generation, exact SOS/Markov-Lukacs moment duals, exact separate-storage KYP
margin duals, CAD/Sturm-Habicht atlas attempts, and a one-parameter centered
ray continuation sidecar.

The route produced useful exact local positive data, especially for
`b(s)=(s+1)^5`, but did not produce a global cover, a global theorem bridge,
or a no-common-`P^5` obstruction packet.

Latest control packet: `routes/regulator_after_synthesis_6_1.md`.

## Atomic Blocker

The smallest blocker is route-strategy: the current evidence is split between
local positive vertex certificates and bounded no-cert/no-candidate
obstruction diagnostics. There is no specialist-owned global proof DAG and no
obstruction-ready packet, so another direct Generator/Verifier step would
change the state of evidence rather than check a completed mathematical
artifact.

## Already Established

- `sketch/target_contract.md` preserves the accepted target and non-terminal
  warnings.
- `routes/computation_spr5_encoding_1.md` gives the exact `F_SPR5(t)` row
  formula, the normalized `b0=1` chart, and the quintic Hurwitz determinant
  checklist.
- `routes/bernstein_cell_spr5_certificate_1.md` certifies the centered cell
  `0<=r<=1/10` with fixed numerator `b(s)=(s+1)^5`, including exact Hurwitz
  margins and compactified Bernstein lower bound `1/20`.
- `routes/qe_cad_common_spr5_decision_atlas_1.md` certifies the centered
  coefficient/Sturm cell `0<=r<=2/19` with the same fixed numerator.
- `routes/one_parameter_spr5_continuation_certificate_1.md` certifies the
  centered ray on `0<=r<=1/4` with exact Hurwitz Sturm checks and compactified
  all-frequency positivity at `R=1/4`.
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` certifies
  local boxes `A` and `B` with the same fixed numerator:
  - Box `A`: minimum Hurwitz determinant `47/10`, minimum Bernstein coefficient
    `33/50`.
  - Box `B`: minimum Hurwitz determinant `9/2`, minimum Bernstein coefficient
    `9/20`.
- No-cert or no-candidate diagnostics are recorded for declared finite
  algebraic LSIP, multifrequency LSIP, SOS moment-dual, KYP margin-dual, and
  CAD/QE universes.

## Unusable Support

- Local positive cells, including `[0,1/10]`, `[0,2/19]`, `[0,1/4]`, and boxes
  `A/B`, cannot be used as a universal proof without a finite global cover or
  a nonlocal theorem.
- Failed searches, missing CAD/QE/SDP tools, finite ansatz no-certs, and
  no-candidate packets cannot be used as proof of feasibility or obstruction.
- WSPR-only evidence, lower-order numerators, one-pole failure, common-`P` or
  common-storage KYP failure, same-frequency rectangle degeneration, projective
  closure contact, sampled phasor spans, and floating solver statuses remain
  rejected as terminal evidence.
- Candidate 4 cannot be used as an obstruction because prior exact replay gives
  an exact common one-pole witness.
- A local interval-family statement remains conditional until the
  fixed-numerator Kharitonov vertex-to-interval `SPR5` bridge is source-audited.

## Reusable Lesson

The strongest positive evidence currently comes from exact local fixed
numerators and certificate formats, not from broad theorem-name routes or
generic gluing. The next route should either turn the local data into a global
cover architecture, inverse-design an exact obstruction packet, or isolate a
smaller bridge that genuinely reduces the original target without restating it.

The obstruction routes must use materially new exact data; replaying old
rational rows, old finite support pools, Candidate 4, or finite ansatz
diagnostics will not advance the run.

## Non-Terminal Reason

No artifact supplies a verified proof of the original universal statement and
no artifact supplies a proof-review-ready obstruction. The post-Synthesis-6
state is a restart obligation, not a mathematical terminal result.

## Object Bridge

- Original object: every robustly Hurwitz monic quintic interval family under
  the accepted Definition 11.1 `SPR5` target.
- Replacement object: local centered-ray Kharitonov vertices and local endpoint
  boxes certified with `b(s)=(s+1)^5`.
- Relation needed: fixed-numerator vertex-to-interval `SPR5` bridge plus a
  global endpoint-domain cover or nonlocal theorem.
- Proof location or owner: open; likely Source Theorem Scout or Sketcher after
  Synthesis selects a bridge route.
- Preconditions for the relation: exact fifth-order Kharitonov vertex pattern,
  strictness, same fixed numerator, exact `P^5` convention, and robust Hurwitz
  denominators.
- Verifier status: open.

## Branch Portfolio

| Rank | Branch | Owner | Needed evidence | Statement-drift risk | Decision |
|------|--------|-------|-----------------|----------------------|----------|
| 1 | Post-local-positive route rebuild | Brainstormer trio, then Synthesis | Three materially different portfolios: global cover from local positives, exact obstruction inverse design, and bridge/source reduction | medium | try |
| 2 | Global positive Bernstein/subdivision or continuation cover | Computation Auditor after Sketcher/Synthesis selection | Finite exact cover of the robust-Hurwitz endpoint domain, per-cell numerator selectors, Hurwitz and all-frequency certificates, degenerate interval handling, and coverage checksum | medium | defer |
| 3 | Fixed-numerator Kharitonov interval bridge source audit | Source Theorem Scout or Definition Auditor | Exact source statement, fifth-order vertex signs, Definition 11.1 compatibility, strictness, exact `P^5`, and non-circular preconditions | low-medium | defer |
| 4 | Exact obstruction inverse design | Counterexample Hunter or Computation Auditor | Explicit robust-Hurwitz endpoint box plus exact LSIP/SOS/KYP/CAD or equivalent no-common normalized `P^5` certificate | high | defer |
| 5 | Local bridge extraction only | Sketcher | Narrow local lemmas with exact hypotheses and named computation sidecars, avoiding target-equivalent global bridges | medium | defer |

## Active Branch Queue

| Rank | Branch | Owner | File target | Needed evidence | Status |
|------|--------|-------|-------------|-----------------|--------|
| 1 | Global-cover route rebuild from exact local positives | Brainstormer | `routes/brainstorm_after_synthesis_6_global_cover_1.md` | New cover architectures using `[0,1/4]`, boxes `A/B`, Bernstein/Sturm certificates, Routh/Hurwitz coordinates, or subdivision, with explicit coverage and bridge obligations | active |
| 2 | Exact obstruction inverse-design route rebuild | Brainstormer | `routes/brainstorm_after_synthesis_6_exact_obstruction_1.md` | New obstruction mechanisms with replay-ready exact endpoints and no-common `P^5` certificates; no old finite-row, finite-ansatz, or Candidate 4 reuse | active |
| 3 | Bridge/source reduction route rebuild | Brainstormer | `routes/brainstorm_after_synthesis_6_bridge_reduction_1.md` | Narrow bridge candidates, including fixed-numerator Kharitonov source audit, local-to-global reductions, or definition/source recovery that is not target-equivalent | active |
| 4 | Synthesis of post-Synthesis-6 rebuild packets | Synthesis | `routes/synthesis_7.md` | Ranked next owner and branch queue using the three Brainstormer packets and all post-Synthesis-6 artifacts | queued |
| 5 | Global positive cover sidecar | Computation Auditor | `routes/bernstein_subdivision_spr5_positive_cover_1.md` or `routes/global_continuation_spr5_cover_1.md` | Exact finite cover if Synthesis selects a cover architecture | queued |
| 6 | Fixed-numerator Kharitonov bridge source audit | Source Theorem Scout | `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` | Exact bridge source package for terminal interval-family use | queued |
| 7 | Exact obstruction inverse design | Counterexample Hunter or Computation Auditor | `routes/counterexample_algebraic_active_set_spr5_1.md`, `routes/sos_dual_inverse_design_spr5_obstruction_1.md`, `routes/kyp_margin_dual_inverse_box_spr5_obstruction_1.md`, or `routes/cad_endpoint_cell_spr5_obstruction_1.md` | Exact endpoint box plus no-common `P^5` certificate | queued |

## Rejected Terminal Language

- "The universal fifth-order theorem is proved because the centered ray works
  on `[0,1/4]`."
- "The universal theorem is likely true because no exact obstruction was found
  in finite ansatz searches."
- "A WSPR, one-pole, common-`P`, common-storage, sampled, or floating failure
  is a counterexample to the accepted `P^5` target."
- "Candidate 4 is an obstruction."
- "Tool absence or CAD/SDP infeasibility in the local environment is
  mathematical evidence."

## Generator And Verifier Gates

- Generator remains blocked for the original target. It may be considered only
  after a specialist-owned Sketcher/Computation artifact supplies a complete
  global proof DAG or a deliberately local lemma whose scope is explicitly not
  the original target.
- Verifier remains blocked. It may be considered only after a complete proof
  candidate for the original target, or after proof-review accepts an exact
  obstruction packet with explicit endpoints, accepted Kharitonov vertices,
  exact Hurwitz determinant table, exact no-common normalized `P^5`
  certificate, strictness and normalization ledger, and interval bridge
  obligations.
- Proof-review is not active now because no obstruction-ready packet exists.

## Selected Next Action

- Owner: Brainstormer trio, then Synthesis.
- File targets:
  - `routes/brainstorm_after_synthesis_6_global_cover_1.md`
  - `routes/brainstorm_after_synthesis_6_exact_obstruction_1.md`
  - `routes/brainstorm_after_synthesis_6_bridge_reduction_1.md`
  - follow-up Synthesis target: `routes/synthesis_7.md`
- Action: dispatch three constrained Brainstormers in parallel, then send their
  packets to Synthesis for a ranked executable queue.
- Completion check:
  - each Brainstormer writes the assigned route file and companion log;
  - Synthesis writes `routes/synthesis_7.md`;
  - no Generator, Verifier, or proof-review dispatch occurs before Synthesis
    selects a route with a complete DAG or obstruction-ready packet.

RECOVERY_DONE output=recovery/branch_recovery_after_synthesis_6.md
