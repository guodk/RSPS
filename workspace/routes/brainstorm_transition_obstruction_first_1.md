# Brainstorm Routes

## Constraint
obstruction-first

Additional local constraint applied: treat the SD14 shard001 transition-band
failure as evidence of either a false certificate family or a possible
target-level obstruction, but do not call it a counterexample. Proposed routes
preserve the accepted exact `P^5` numerator convention, robust Hurwitz
hypothesis, and one fixed `b(s)` independent of the denominator. They avoid
repeating small Farkas-support searches and fixed or affine selector LP reruns.

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/brainstormer.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/memory/index.md`
- `/home/gdk/guodk/RSPR/workspace/memory/failed_paths.jsonl`
- `/home/gdk/guodk/RSPR/workspace/memory/branch_states.jsonl`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_active_replay_l8_d10.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_serial15999976.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

## Candidate Routes

### Route 1: Transition-Tangency Inverse-Designed Endpoint Box
- Summary: Use the recurrent transition-band faces as design equations for an
  explicit interval family, then certify target-level no-common-`P^5` directly
  on its four Kharitonov vertices.
- Key idea: Instead of trying to repair the SD14 selector, solve exact
  tangency equations in the true `SPR5` variables
  `b0,...,b5` and frequency variable `t` for several vertex/frequency contacts
  suggested by the transition band, especially the left-edge
  `k1 (1,1,0,1,1,0,6)` replay face and the dominant `k4` terminal faces. The
  output sought is an algebraic or rational endpoint box whose four vertices
  are robustly Hurwitz and whose common fixed-`b` feasible set is empty under
  the exact `F_SPR5(t)>0` half-line conditions.
- Candidate lemmas:
  - A no-common certificate for the four accepted quintic Kharitonov vertices
    rules out a fixed numerator for the whole interval family, using the
    already usable fixed-`b` Kharitonov bridge.
  - After normalizing by a positive scale, `b0=1` is a legitimate chart for
    exact `P^5` obstruction searches; all boundary charts with `b0=0` or
    coefficient escape must be separately excluded.
  - CAD/Sturm-Habicht or exact resultant data can certify emptiness of the
    semialgebraic set defined by four vertex `F_SPR5(t)>0` half-line
    conditions.
- Required sources or definitions:
  - Definition 11.1 exact `P^5` convention and strict positivity.
  - `routes/computation_spr5_encoding_1.md` for the exact `F_SPR5` formula.
  - `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` for the
    vertex-to-interval obstruction reduction.
  - Computation Auditor ownership for exact Hurwitz determinant margins on all
    four Kharitonov vertices.
- Likely blockers:
  - The tangency equations may produce only boundary or lower-order numerator
    behavior, not an interior robust-Hurwitz interval box.
  - Strict infeasibility is harder than boundary collision; the certificate
    must exclude all fixed quintic numerators, not just one normalized chart.
  - Resultants may be large unless the endpoint template is low-dimensional.
- Counterexample or obstruction risks:
  - High target-level payoff if successful, but any candidate box remains
    non-terminal until exact robust Hurwitz and no-common-`P^5` certificates
    are replayed.
  - A failure here should be classified as failed inverse design, not evidence
    that the target is true.
- Difference from current route:
  - Uses the transition band as an inverse-design guide for an actual endpoint
    box and exact fixed-`b` obstruction. It does not rerun fixed/affine
    selector LP and does not search for an eleven-row Farkas support.
- Verifier checkability: medium

### Route 2: Continuous Active-Row Cone Obstruction
- Summary: Replace finite active-cut enumeration by an exact row-curve
  separation certificate over a frequency interval or algebraic subinterval.
- Key idea: Treat the active inequalities as algebraic row curves in the fixed
  numerator coefficients, after compactifying `t in [0,infty]`. The transition
  band suggests that a moving family of rows, not a small support, may be
  responsible. Seek a certificate consisting of exact nonnegative polynomial
  weights or moment data over a short frequency interval whose weighted row
  combination cancels all `b` variables and leaves an impossible strict margin.
- Candidate lemmas:
  - A continuous row-cone separation certificate for the exact `SPR5` rows of
    the four vertices implies no common fixed `P^5` numerator.
  - Nonnegative polynomial multipliers on a compact frequency interval can be
    audited by Markov-Lukacs or Sturm certificates, avoiding finite sampled
    support.
  - If the row family forms an extended Chebyshev or oriented-matroid system on
    the transition interval, principal representation data can reduce the
    obstruction to replayable algebraic endpoints and multiplier identities.
- Required sources or definitions:
  - Exact `F_SPR5` rows for all four Kharitonov vertices.
  - Source or local bridge for T-system/moment-cone row curves, if used.
  - Computation Auditor packet for exact polynomial multipliers and all
    coefficient cancellations.
- Likely blockers:
  - The actual row family may not satisfy the needed T-system hypotheses.
  - Continuous multipliers could become too high degree for practical exact
    replay.
  - This route must not collapse back into a small finite Farkas support.
- Counterexample or obstruction risks:
  - This can produce a genuine obstruction if tied to one exact robust-Hurwitz
    interval box.
  - If it only separates the diagnostic selector row set, it is merely an
    obstruction to that certificate family and must be labeled non-terminal.
- Difference from current route:
  - Searches for a full row-curve or polynomial-multiplier certificate, not a
    small subset of active cuts and not a fixed/affine selector.
- Verifier checkability: medium

### Route 3: Projective Numerator Boundary and Escape Audit
- Summary: Determine whether the transition failure is caused by target-level
  infeasibility or by an allowed numerator escaping the current certificate
  coordinates.
- Key idea: Work in compact projective numerator space for
  `(b0,...,b5)`, with explicit charts for `b0>0`, `b0=0`, and coefficient
  ratios tending to infinity. For a transition-guided candidate endpoint box,
  prove either that every projective chart has a vertex/frequency obstruction,
  or else extract an escape direction that explains why the current certificate
  family is false but the target may still be positive.
- Candidate lemmas:
  - Positive scaling of a fixed exact `P^5` numerator preserves all strict
    `SPR5` inequalities, so projective compactification is lossless when
    charts are audited.
  - The chart `b0=0` is lower-order/WSPR-like and is not terminal positive
    evidence for the accepted target; for obstruction it must be handled as a
    boundary chart that cannot contain a strict exact-`P^5` solution.
  - Every unbounded coefficient direction has a leading row polynomial whose
    sign can be checked on the compactified frequency domain.
- Required sources or definitions:
  - Definition 11.1 exact-order `P^5` and no monicity condition.
  - Existing warnings that WSPR or lower-order evidence is not terminal.
  - Computation Auditor for chart coverage and strict sign certificates.
- Likely blockers:
  - Projective chart proliferation can be large.
  - Boundary infeasibility does not by itself prove interior infeasibility
    unless the full compact feasible set is covered.
  - If an escape chart contains feasible directions, this route becomes a
    positive-strategy repair rather than an obstruction.
- Counterexample or obstruction risks:
  - Good at separating false certificate-family failure from actual no-common
    fixed-`b` failure.
  - A terminal counterexample still requires one explicit interval family plus
    exact no-common certificates in every chart.
- Difference from current route:
  - Audits the real fixed-numerator feasible set and its compactification. It
    does not assume the selector parameterization is complete.
- Verifier checkability: high if the chart ledger is finite and exact

### Route 4: K4-Dominant Face-Circuit Inverse Design
- Summary: Build an endpoint box around the dominant `k4` transition faces and
  force incompatibility with the replayed `k1` left-edge face by construction.
- Key idea: The whole-band affine active set is dominated by `k4` cuts, while
  recursive replay of affine candidates fails uniformly at a `k1` face near the
  left edge. Use this as a two-sided face-circuit design problem: choose
  Kharitonov vertex coefficients so that the `k4` rows impose one projective
  cone sector on `b`, and the `k1` row family on the transition subinterval
  excludes that sector. The planned certificate should be a CAD/resultant or
  Markov-Lukacs identity, not an eleven-inequality Farkas subset.
- Candidate lemmas:
  - The accepted quintic Kharitonov sign convention converts a chosen set of
    endpoint variables into four exact vertex denominators.
  - Robust Hurwitz can be certified by exact Hurwitz determinant margins for
    those vertices.
  - A finite semialgebraic face-circuit certificate in the fixed `b` variables
    suffices to prove no common exact `P^5` numerator for the four vertices.
- Required sources or definitions:
  - Quintic Kharitonov vertex signs from the fixed-`b` source theorem package.
  - Exact Hurwitz determinant checklist.
  - Exact `SPR5` row formula and compactified half-line positivity criterion.
- Likely blockers:
  - The `k4` dominance may be an artifact of the affine-selector terminal set,
    not a property of the true fixed-`b` feasible region.
  - Need enough endpoint degrees of freedom to realize the desired face
    circuit while retaining robust Hurwitz.
  - A circuit certificate must cover all frequencies, not only the transition
    slab.
- Counterexample or obstruction risks:
  - Strong obstruction candidate if the face-circuit survives exact replay on
    full frequency and all four vertices.
  - Non-terminal if it only refutes the local alpha-exterior shard or the
    affine certificate family.
- Difference from current route:
  - Turns the observed `k4`/`k1` conflict into an exact target-level inverse
    design, rather than searching the same active set for a small certificate.
- Verifier checkability: medium

### Route 5: Transition-Informed Markov-Lukacs Dual, Not Finite Support
- Summary: Seek an exact all-frequency dual certificate using polynomial
  positivity identities shaped by the transition band.
- Key idea: Prior conic obstruction attempts did not find exact certificates,
  but the transition-band diagnostics now identify a narrow frequency window
  and specific active face families. Use those as an ansatz for a
  Markov-Lukacs or Positivstellensatz dual over compactified frequency, with
  algebraic multipliers tied to the transition interval. The certificate must
  cancel the six fixed numerator coefficients for the four vertex `F_SPR5`
  polynomials and leave a strict contradiction.
- Candidate lemmas:
  - Strict positivity of `F_SPR5(t)` on `[0,infty]` is equivalent to a
    compactified polynomial positivity condition with endpoint constraints.
  - A polynomial-multiplier dual identity with exact nonnegative certificates
    for each multiplier gives a no-common fixed-`P^5` obstruction.
  - Transition-local multipliers can be combined with complementary
    all-frequency certificates outside the band so the final result is not
    merely local.
- Required sources or definitions:
  - Computation Auditor for exact Gram/minor or Sturm certificates.
  - Exact endpoint box and robust Hurwitz ledger.
  - Strictness ledger distinguishing nonnegative boundary identities from
    strict no-common-`P^5` contradiction.
- Likely blockers:
  - Exact rational Gram matrices may not exist at low degree; algebraic
    certificates may be required.
  - Must avoid reusing old rational-row failed searches without new
    transition-informed multiplier structure.
  - Strictness at `t=0`, `t=infty`, and transition endpoints needs its own
    margin accounting.
- Counterexample or obstruction risks:
  - High-quality terminal obstruction if an exact dual identity is found for
    one robustly Hurwitz endpoint box.
  - If only approximate Gram data appears, it is a candidate-generation result,
    not proof evidence.
- Difference from current route:
  - Uses all-frequency polynomial identities instead of sampled supports,
    small Farkas combinations, or selector LP.
- Verifier checkability: high if exact identities are supplied

## Ranked Recommendation
1. Route 3: Projective Numerator Boundary and Escape Audit. It first decides
   whether the transition failure is a false certificate-family issue or a
   plausible target-level obstruction, while preserving exact `P^5` and
   fixed-`b` quantifiers.
2. Route 1: Transition-Tangency Inverse-Designed Endpoint Box. If the escape
   audit leaves no credible positive escape, this is the most direct route to
   an explicit robust-Hurwitz counterexample candidate with exact no-common
   certificates.
3. Route 5: Transition-Informed Markov-Lukacs Dual, Not Finite Support. This is
   the most verifier-friendly terminal format if exact polynomial identities
   can be found, and it avoids the already failed small-support searches.
4. Route 4: K4-Dominant Face-Circuit Inverse Design. This is a focused
   fallback using the strongest new diagnostic feature, but it risks reflecting
   the affine-selector ansatz rather than the true fixed-numerator problem.
5. Route 2: Continuous Active-Row Cone Obstruction. This is conceptually
   attractive, but it likely needs a nontrivial source or local bridge before a
   Computation Auditor can make it replayable.

## Search or Audit Needs
- Computation Auditor: exact projective numerator chart audit for a
  transition-guided endpoint box, including `b0=0` and coefficient-escape
  charts.
- Counterexample Hunter: inverse-design exact rational or algebraic endpoint
  boxes using transition-face equations, with robust Hurwitz margins recorded.
- Computation Auditor: exact no-common fixed-`P^5` certificate format, either
  CAD/Sturm-Habicht cell emptiness or Markov-Lukacs/Positivstellensatz dual
  identities.
- Source Theorem Scout only if Route 2 is activated: exact T-system,
  moment-cone, or oriented-matroid theorem package for the actual row curves.
- Definition Auditor not needed immediately unless a later packet questions
  Definition 11.1 exact-order `P^5`, the `b0=1` normalization chart, or the
  accepted quintic Kharitonov vertex signs.

BRAINSTORM_DONE output=/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_obstruction_first_1.md
