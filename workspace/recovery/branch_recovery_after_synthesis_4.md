# Route Recovery Packet: fifth-order interval-family RSPR synthesis

## Proof Status Classification

- Run state: `RESTART_OBLIGATION`
- Original statement checked: NO, path: `problem_5th_interval_family.md`
- Latest artifact reviewed: `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- Accepted definitions/readings used: Definition 11.1 exact `P^5` SPR target; Definition 11.2 WSPR is non-terminal; accepted four Kharitonov vertex pattern; fixed-numerator vertex-to-interval bridge remains conditional until a common vertex numerator is produced.
- Open obligations: one global common exact-order-five numerator construction, or one exact robust endpoint obstruction with a no-common-`P^5` certificate.
- Smallest owner: Synthesis, to rank the post-Synthesis-4 restart portfolio.
- Next route: `routes/synthesis_5.md`
- Verifier packet required before terminal status: YES

## Blocked Target

For every robustly Hurwitz stable monic quintic interval family

```text
K={s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 : ai in [ai-,ai+]},
```

there is one fixed real exact-order-five numerator `b(s) in P^5` such that
`b(s)/a(s)` is SPR for every `a(s) in K`.

## Current Route

The post-Synthesis-4 route portfolio tested direct positive constructions,
obstruction certificates, source theorem packages, and bridge isolation:

- one-pole and positive-basis constructors: `routes/positive_basis_spr5_constructor_1.md`, `routes/positive_basis_spr5_cell_audit_1.md`;
- full `P^5` two-quadratic steering/cell routes: `routes/direct_hb_two_quadratic_spr5_audit_1.md`, `routes/direct_hb_two_quadratic_cell_audit_1.md`;
- exact obstruction formats and searches: `routes/source_theorem_lsip_farkas_spr5_1.md`, `routes/lsip_farkas_spr5_certificate_search_1.md`, `routes/sos_dual_common_spr5_obstruction_1.md`, `routes/kyp_separate_pi_obstruction_dual_1.md`, `routes/exact_conic_obstruction_after_synthesis_4_1.md`;
- obstruction candidate generation and replay: `routes/counterexample_after_synthesis_4_1.md`, `routes/counterexample_after_synthesis_4_replay_1.md`;
- source/bridge routes: `routes/source_theorem_obreschkoff_wspr_lift_1.md`, `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`, `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`.

No route produced a generator-ready proof DAG or an exact target-preserving
obstruction artifact.

## Atomic Blocker

The smallest blocker is the absence of a global, target-preserving bridge of
one of the following two forms:

1. a universal construction or finite exact cell certificate producing one
   common `b in P^5` for all four Kharitonov vertices of every robustly
   Hurwitz quintic interval family;
2. an explicit robustly Hurwitz endpoint box plus exact no-common normalized
   `P^5` certificate in LSIP/Farkas, Markov-Lukacs/SOS, complete separate-`P_i`
   KYP, CAD/QE, or equivalent replayable form.

## Already Established

- The English source PDF was converted to Markdown; the Chinese image-only PDF
  was converted to a Markdown page-image index.
- The target contract fixes exact `P^5` SPR and rejects WSPR-only terminal
  evidence.
- `routes/computation_spr5_encoding_1.md` gives exact `F_SPR5`, `F_WSPR5`,
  the `b0=1` scaling chart, and the quintic Hurwitz determinant checklist.
- The source chapter and prior source packets support low-order interval
  results, the arbitrary-order two-polynomial segment theorem, fixed-numerator
  vertex reduction, fixed-denominator SPR encodings, and fixed-instance KYP.
- Exact local positive evidence exists:
  - the centered cell near `(s+1)^5`, now certified at least on
    `0 <= r <= 2/19` for `b(s)=(s+1)^5`;
  - several rational stress boxes have exact common one-pole or searched
    `P^5` numerators.
- Exact obstruction certificate formats are recorded for LSIP/Farkas,
  Markov-Lukacs/SOS moment duals, and complete separate-`P_i` KYP duals.
- Candidate 4 from the latest counterexample search is certified positive with
  `rho=2393/5000`.

## Unusable Support

- The HB WSPR slot template
  `C(t)=(t-r1)(t-r3)`, `L(t)=lambda(r2-t)` is exactly refuted as a template.
- Generic Helly/KKM/Klee convexity, pairwise segment synthesis, or pairwise
  vertex intersections do not imply one four-way common numerator.
- Common-`P` KYP evidence is only sufficient and is not equivalent to the
  accepted target.
- Fixed-denominator Bezoutian/Hermite/KYP criteria are encodings only unless a
  common-numerator bridge is added.
- Common WSPR is not terminal without one simultaneous exact `P^5` lift.
- Failed searches, local cells, finite scans, floating near-circuits, solver
  unavailability, and exact dual formats without dual data are not mathematical
  proof or obstruction.

## Reusable Lesson

The positive direction has strong local evidence, especially one-pole
numerators `(s+rho)^5`, but simple endpoint-derived `rho` rules and naive
sector-center rules fail exactly on robust stress boxes. The negative direction
has precise certificate formats, but no exact endpoint box plus no-common
`P^5` certificate has been found. Future work should either introduce sharper
exact cell/certificate tooling, or switch to a genuinely different theorem or
interpolation mechanism instead of repeating the same finite scans.

## Non-Terminal Reason

No artifact gives a verified proof of the original universal statement. No
artifact gives a verified counterexample or obstruction: Candidates 1-3 from
`routes/counterexample_after_synthesis_4_1.md` have no exact no-common
certificate, and Candidate 4 is exactly positive. The missing common-WSPR and
Bezoutian completion bridges are near-target obligations, not accepted source
theorems.

## Branch Portfolio

| Rank | Branch | Owner | Needed evidence | Statement-drift risk | Decision |
|------|--------|-------|-----------------|----------------------|----------|
| 1 | Positive-real interpolation at HB critical frequencies | Source Theorem Scout | Exact theorem package for positive-real/Nevanlinna-Pick/Caratheodory-Fejer/Hermite interpolation with fixed quintic denominator data; strict `P^5` convention and all-frequency bridge | medium | try |
| 2 | Algebraic one-pole cell theorem | Computation Auditor | A sharply declared semialgebraic implication for existence of `rho>0` in `(s+rho)^5`, with exact CAD/QE/Sturm-over-CAD/SOS certificate or exact refutation on a full parameter subdomain | medium | defer |
| 3 | Projective/tangency obstruction route | Computation Auditor | Explicit robust endpoint box or algebraic family, closure-boundary/tangency equations, and exact CAD/resultant/Sturm certificate ruling out all strict normalized `P^5` numerators | high | defer |
| 4 | Exact conic replay with stronger tooling | Computation Auditor | Exact LP/CAD/SDP/SOS tooling or hand-checkable algebraic dual data for LSIP/SOS/KYP formats; no floating solver status | medium-high | defer |
| 5 | Route redesign from accumulated evidence | Brainstormer then Synthesis | New mechanisms that avoid exhausted one-pole endpoint rules, refuted HB WSPR template, generic gluing, common-`P`, and failed finite-support searches | medium | defer |
| 6 | Final recovery/regulator stop audit | Regulator | Classification of whether materially different branches remain, or whether a documented branch-budget exhaustion packet is warranted | low | defer |

## Active Branch Queue

| Rank | Branch | Owner | File target | Needed evidence | Status |
|------|--------|-------|-------------|-----------------|--------|
| 1 | Synthesize post-Synthesis-4 recovery portfolio | Synthesis | `routes/synthesis_5.md` | Ranked branch queue comparing PR interpolation, one-pole algebraic cell theorem, projective obstruction, exact conic replay with stronger tooling, and route redesign; explicit Generator/Verifier gates | active |
| 2 | Positive-real interpolation source audit | Source Theorem Scout | `routes/source_theorem_pr_interpolation_hb_slots_1.md` | Exact interpolation theorem and precondition audit, not a restatement of the target | queued |
| 3 | Algebraic one-pole cell theorem audit | Computation Auditor | `routes/one_pole_algebraic_cell_theorem_1.md` | Exact full-domain or declared-subdomain semialgebraic certificate for existence/rule of `rho` | queued |
| 4 | Projective/tangency obstruction | Computation Auditor | `routes/projective_spr_region_tangency_obstruction_1.md` | Exact closure/tangency certificate or refutation of the declared obstruction mechanism | queued |
| 5 | Strong-tool exact conic replay | Computation Auditor | `routes/exact_conic_replay_stronger_tooling_1.md` | Exact dual data or documented tooling block for LSIP/SOS/KYP formats | queued |
| 6 | Regulator after recovery if all selected branches fail | Regulator | `routes/regulator_after_synthesis_5_1.md` | Failure classification and next owner or branch-budget exhaustion audit | queued |

## Selected Next Action

- Owner: Synthesis
- File target: `routes/synthesis_5.md`
- Action: rank the recovery portfolio and choose one active specialist branch.
- Completion check: `SYNTHESIS_DONE output=routes/synthesis_5.md`, with
  Generator and Verifier kept blocked unless the synthesis identifies a
  generator-ready DAG or exact obstruction artifact.

RECOVERY_DONE output=recovery/branch_recovery_after_synthesis_4.md
