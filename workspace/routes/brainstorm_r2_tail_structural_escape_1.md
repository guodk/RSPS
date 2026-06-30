# Brainstorm Routes

## Constraint
`bypass-current-dag`, `construction-first`, and `max-verifiability`.

Additional local constraint: another same-style `q2` side-1 high-side
bisection is forbidden as the default route. The computation artifacts below
are treated only as local finite evidence. This packet does not claim a proof,
counterexample, no-common-`P^5` obstruction, full R2 closure, or branch
exhaustion.

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/brainstormer.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/memory/index.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/r2_frequency_tail_recursion_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_selector_repair_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`

## Local Evidence Snapshot
- The three audited split packets are `PASS_AUDIT` only for their declared
  finite universes. Each checks `4096 * 5 * 2 = 40960` children and repeats the
  same signature: for `q2,q3,q5,h4`, side `0` closes for all `4096` parents and
  side `1` remains `frequency_residual` for all `4096` parents; `q1` closes
  only three side-0 children and leaves `8189` residual children.
- The diagnostic packet records matched ancestry for the latest `4096`
  depth42 `q2` side-1 residual rows through depth40 and depth38. It also
  records side-sibling closures, the stable three `q1` exceptions, selector
  evolution, and a common latest blocker at
  `k2/hatF/(1,1,1,1,1,1,5)`.
- The selector repair probe tested a small exact selector family and deeper
  no-bisection replay on five representative rows. It found no passing
  selector in that sample and routed to constrained Brainstormer. This is route
  evidence only, not a no-common-`P^5` statement.

## Candidate Routes

### Route 1: Exact Alternative Positivity Sidecar For The Common Blocker
- Summary: Replace the Bernstein-depth failure format on the latest `4096`
  `q2` side-1 residual parents with a different exact positivity certificate
  for the same row/slab data, without producing another child generation.
- Key idea: The repeated blocker is concentrated at
  `k2/hatF/(1,1,1,1,1,1,5)`. For each latest parent, extract the exact
  univariate frequency polynomial or row polynomial behind this blocker and
  certify positivity on the recorded rational slab by Sturm, subresultant,
  Markov-Lukacs, SOS-over-rationals, or another replayable exact interval
  method. This tests whether the residual tail is a certificate-format artifact
  rather than a true local positivity failure.
- Candidate lemmas:
  - A local certificate-format equivalence obligation: an exact positivity
    certificate for the extracted row/slab implies the same local
    `frequency_positive` conclusion that the current Bernstein check failed to
    provide.
  - A finite stratification obligation: if the `4096` parents split by
    `B.stats`, slab interval, or source label, each stratum must have an exact
    certificate template and a checksum-backed member list.
- Required sources or definitions:
  - Exact `P^5` and strict positive real convention from the accepted target.
  - The runner/helper convention for `hatF`, slabs, and `CheckResult` fields.
  - A source theorem only if the chosen positivity format is not locally
    derivable from standard exact polynomial positivity on a rational interval.
- Next owner: `ComputationAuditor`.
- File target:
  `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_alternative_positivity_certificate_probe_1.md`
- Finite/source evidence needed:
  - The latest `4096`-row universe with source spans and checksums.
  - Exact extracted row polynomials for the common `k2/hatF` blocker and their
    rational slabs.
  - Per-parent or per-stratum exact positivity certificate data, plus replay of
    `H.ok`/Hurwitz fields already used by the local computation.
  - A comparison ledger explaining why this certificate format is materially
    different from depth-only Bernstein replay and from q2-side1 bisection.
- Exact acceptance condition:
  - `PASS_AUDIT` if all `4096` latest parents are certified, or if every parent
    is assigned to an exact finite stratum with a replayable positivity
    certificate and no unclassified residual class.
  - `NEEDS_MORE_EVIDENCE` is acceptable only if the residual subset is named by
    exact labels, slabs, blocker data, and a non-default next owner.
  - Not acceptable: sampled-only evidence, floating-only certificates, another
    q2 side-1 child list, or terminal proof/obstruction language.
- Failure handoff:
  - To `Sketcher` if the failed certificate data isolate an endpoint/collar or
    recurrence obligation.
  - To `SourceTheoremScout` only after a precise theorem-shaped positivity
    statement and preconditions are written.
  - To `CounterexampleHunter` only if the packet produces exact local
    infeasibility data strong enough to become an obstruction-risk template.
- Likely blockers: exact polynomial extraction may expose very large rational
  coefficients; Markov-Lukacs/SOS certificates may need careful rational
  reconstruction; a per-parent certificate could be too verbose unless
  compressed by exact strata.
- Counterexample or obstruction risks: failure of this format would not imply
  no common `P^5`; it would only rule out this local certificate replacement.
- Difference from current route: changes the certificate format on the same
  finite parents instead of subdividing the high side again or perturbing the
  existing selectors.
- Verifier checkability: high, after Computation Auditor supplies exact
  certificates and a finite coverage checksum.

### Route 2: Active-Row Selector Synthesis Instead Of Selector Perturbation
- Summary: Construct new selectors from the active finite inequalities rather
  than perturbing the existing selector list.
- Key idea: Treat the latest `4096` parents as a finite selector-synthesis
  problem. Use the common failed row, recorded slabs, side-sibling successes,
  and strict `P^5` positivity constraints to solve for new exact numerator
  coefficients by rational LP/QE/CAD or exact linear-feasibility-with-margin
  methods. The selector may be per exact stratum rather than global over all
  `4096` rows, but every stratum must be replayable.
- Candidate lemmas:
  - Active-row sufficiency obligation: a proposed selector from the finite
    synthesis stage must still pass the full local `frequency_positive` replay,
    not only the active-row inequalities used to construct it.
  - Selector-atlas obligation: the finite atlas of selectors covers the latest
    `4096` parents with exact membership predicates and strict `P^5`
    coefficient checks.
- Required sources or definitions:
  - Exact numerator normalization and strict positive coefficient convention
    used by the current local `P^5` checks.
  - Exact formula for the finite inequalities used in synthesis and their
    relation to the all-frequency replay.
- Next owner: `ComputationAuditor`.
- File target:
  `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_active_row_selector_synthesis_1.md`
- Finite/source evidence needed:
  - Exact active-row inequality table for the common `k2/hatF` blocker.
  - Candidate selector formulas, rational reconstruction logs, and strict
    positivity/normalization checks.
  - Full replay results for every selected parent/stratum, including first
    failing row if replay fails.
  - If infeasibility is found for a local stratum, exact dual or CAD witness
    data, clearly marked as local obstruction-risk evidence only.
- Exact acceptance condition:
  - Accept if the packet yields an exact selector atlas covering all `4096`
    latest parents and every selector passes full local replay with strict
    margins.
  - Partial accept if it certifies a proper exact subset and records a
    replayable residual family with a different next mechanism.
  - Reject if it only repeats the 11-selector perturbation sample, uses sampled
    frequency evidence, or reports solver failure without exact replay data.
- Failure handoff:
  - To `Route 1` if active-row selectors fail but extracted polynomial
    positivity still looks plausible.
  - To `CounterexampleHunter` if exact infeasibility certificates appear for a
    local limiting cell or stratum.
  - To `Sketcher` if the successful selectors reveal a stable endpoint or state
    partition requiring a bridge plan.
- Likely blockers: active-row inequalities may not be sufficient for
  all-frequency positivity; exact rational feasibility may become large; the
  right selector may depend on endpoint coordinates in a way not captured by a
  small finite atlas.
- Counterexample or obstruction risks: exact infeasibility for one local
  selector family is not a no-common-`P^5` obstruction. Only a separately
  audited all-`P^5` infeasibility certificate could become obstruction-ready.
- Difference from current route: changes from small perturbations of existing
  selectors to construction of selectors from exact finite constraints.
- Verifier checkability: high for a finite audited selector atlas; medium if
  the synthesis stage leaves only feasibility diagnostics.

### Route 3: `q2` High-Endpoint Collar Transform
- Summary: Replace the infinite-looking high-side chain by an endpoint/collar
  problem in a transformed coordinate.
- Key idea: The operator behind the repeated tail is the exact high-side map
  `T_q2^+([L,U])=[(L+U)/2,U]`. Side-0 siblings are locally certified, so the
  unresolved chain is a nested collar approaching the upper `q2` endpoint of
  each matched ancestor. Introduce a collar coordinate such as
  `eta=(U-q2)/(U-L)` or a raw endpoint-distance variable, then attempt to
  certify the endpoint face plus a rational one-sided collar that covers all
  further high-side descendants.
- Candidate lemmas:
  - Endpoint-face certificate obligation: the exact `q2=U` limiting face for
    each finite stratum has a strict local positivity certificate or an exact
    first blocker.
  - Collar-persistence obligation: strict endpoint margins and derivative or
    Sturm data imply positivity for `0 <= eta <= eta0`, with `eta0` covering
    every future iterate of `T_q2^+` after a recorded depth.
  - Side-sibling coverage obligation: the already audited side-0 closures are
    incorporated as coverage of the complementary half, not as proof of the
    high-side collar.
- Required sources or definitions:
  - Exact endpoint-box conventions from the computation reports.
  - An interval positivity or Taylor/Sturm margin rule for transferring an
    endpoint certificate to a rational collar.
- Next owner: `Sketcher`.
- File target:
  `/home/gdk/guodk/RSPR/workspace/sketch/r2_q2_high_endpoint_collar_bridge_plan_1.md`
- Finite/source evidence needed:
  - Endpoint transform ledger for all `4096` latest parents and their depth38
    and depth40 ancestors.
  - Exact upper endpoint classes and possible compression by base label or
    slab.
  - Computation sidecar targets for endpoint-face positivity and collar-margin
    certificates.
  - Treatment of the three stable `q1` exceptions as finite exceptions or as
    excluded states by exact label/endpoint predicates.
- Exact acceptance condition:
  - Accept the Sketcher packet only if it states a finite bridge-plan DAG with
    exact endpoint variables, finite ledgers, and computation/source sidecars.
  - It must specify how a certified collar covers all future high-side iterates
    and must not assert that shrinking boxes alone gives closure.
  - It is not generator-ready unless the endpoint and collar sidecars are later
    supplied and audited.
- Failure handoff:
  - To `ComputationAuditor` for Route 1 if the endpoint transform is exact but
    needs certificate-format testing.
  - To `SourceTheoremScout` only if the Sketcher names a precise theorem, such
    as an interval-polynomial collar theorem with exact hypotheses.
  - To `CounterexampleHunter` if the endpoint face produces an exact local
    infeasibility or robust-Hurwitz boundary-risk template.
- Likely blockers: the limiting face may be degenerate or lie on a strictness
  boundary; endpoint positivity may not persist uniformly across all `4096`
  parents; the exact collar width could vary by stratum.
- Counterexample or obstruction risks: a failed endpoint face is only an
  obstruction-risk signal until a full exact local infeasibility certificate is
  produced.
- Difference from current route: changes coordinates and target shape from
  repeated dyadic high-side bisection to endpoint/collar certification.
- Verifier checkability: medium now; high after exact endpoint/collar sidecars
  and a finite coverage checksum.

### Route 4: Finite Tail Automaton With Escape States
- Summary: Compress the repeated tail into a finite state machine and require
  each cycle to have an escape certificate, endpoint collar, or exact
  obstruction-risk label.
- Key idea: The labels, ancestry chains, `B.stats` buckets, slabs, and selector
  identities already show structured repetition. Build an exact state
  partition of the latest `4096` parents by base label, endpoint interval,
  blocker slab, `B.stats`, and side-sibling selector pattern. Then compute the
  transition induced by one `T_q2^+` step symbolically on endpoint intervals,
  not by producing a new high-side child list. A state is acceptable only if it
  has a certified exit route.
- Candidate lemmas:
  - State-cover obligation: every latest parent belongs to exactly one finite
    state with a replayable membership predicate.
  - Transition obligation: the exact `q2` high-side transform maps each state
    into a listed state or into a certified endpoint/collar state.
  - Escape obligation: every directed cycle has a strict certificate, a
    monotone potential with a certified stopping rule, or a routed
    obstruction-risk probe.
- Required sources or definitions:
  - Exact endpoint and label conventions for the reports.
  - A precise definition of any potential or state invariant used to break
    cycles.
- Next owner: `ComputationAuditor`.
- File target:
  `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_state_machine_escape_ledger_1.md`
- Finite/source evidence needed:
  - A `4096`-row state assignment table with checksums and source spans.
  - Exact state transition formulas under `T_q2^+`, not another split output.
  - For each terminal or escape state, a link to a certificate format, selector
    synthesis, endpoint collar, or obstruction-risk packet.
  - A failure ledger for states whose transition is an unresolved self-loop.
- Exact acceptance condition:
  - Accept if the automaton covers all `4096` parents and every cycle has an
    exact escape route or a named next owner.
  - Partial accept if it isolates a small exact unresolved state family and
    routes it to Route 1, Route 3, or Route 5.
  - Reject if the state machine is merely a relabeling of the next q2 side-1
    bisection or if cycles have no exact escape condition.
- Failure handoff:
  - To `Sketcher` if a clean recurrence-plus-escape statement emerges.
  - To `Route 1` if states differ mainly by polynomial positivity format.
  - To constrained Brainstormer again only if no finite state compression is
    obtained.
- Likely blockers: too many exact states may appear; the transition may be an
  unresolved self-loop for most states; labels may be less meaningful than
  endpoint data.
- Counterexample or obstruction risks: a self-loop without an escape measure is
  not an obstruction. It only marks the current structural compression as
  inadequate.
- Difference from current route: replaces child generation by an exact
  transition/escape ledger over finite states.
- Verifier checkability: high for the finite automaton ledger; medium for any
  theorem-shaped escape it proposes.

### Route 5: Limit-Cell Obstruction-Risk Probe
- Summary: Probe the limiting high-side cell for exact feasibility or
  infeasibility, using it as a route diagnostic rather than a terminal
  counterexample claim.
- Key idea: If repeated `T_q2^+` refinement approaches a `q2` upper endpoint
  where the same `k2/hatF` row remains negative, the limit cell may explain why
  the current certificate family stalls. Construct the exact boundary or
  near-boundary local cell from the matched ancestry and ask whether a common
  strict `P^5` numerator exists for that local cell. A feasible result can seed
  a new selector; an infeasible result can become an obstruction-risk template
  requiring separate review.
- Candidate lemmas:
  - Limit-cell construction obligation: the endpoint or near-endpoint cell is
    exactly derived from the audited tail ancestry and preserves the relevant
    robust-Hurwitz side conditions.
  - Feasibility-transfer obligation: a feasible strict numerator at the limit
    face must be transferable to a collar before it can help the tail.
  - Infeasibility-transfer obligation: local infeasibility must specify whether
    it applies only to the limiting face, to a rational collar, or to the
    original fifth-order target.
- Required sources or definitions:
  - Exact robust-Hurwitz and `P^5` feasibility convention.
  - Exact LSIP/Farkas, Markov-Lukacs/SOS, CAD/QE, or KYP certificate format if
    infeasibility is claimed.
- Next owner: `CounterexampleHunter`.
- File target:
  `/home/gdk/guodk/RSPR/workspace/routes/counterexample_r2_q2_high_limit_cell_obstruction_probe_1.md`
- Finite/source evidence needed:
  - Exact limit or rational near-limit endpoint boxes from the `4096` ancestry
    ledger.
  - Robust-Hurwitz determinant margins or boundary classification for those
    boxes.
  - Either candidate feasible numerator data for reuse by a construction route
    or an exact no-common-`P^5` certificate plan for a strictly stated local
    cell.
  - A statement separating local limit-cell evidence from the original target.
- Exact acceptance condition:
  - Accept as obstruction-risk only if it outputs a replay-ready exact local
    cell, exact feasibility/infeasibility evidence, and a required next auditor
    or reviewer.
  - It must not claim a counterexample to the original problem unless a later
    fresh verification pipeline proves the original accepted target is
    refuted.
  - If the limit cell is feasible, the packet should hand off to Route 2 or
    Route 3 rather than continuing obstruction language.
- Failure handoff:
  - To `ComputationAuditor` Route 1 if the limit cell is feasible but needs a
    positivity certificate format.
  - To `Sketcher` Route 3 if the limit cell suggests a collar theorem.
  - To `Regulator` if local feasibility and infeasibility signals conflict.
- Likely blockers: strictness may fail at the exact limit; local infeasibility
  may not transfer to any positive-width collar; robust-Hurwitz margins may
  require separate exact boundary handling.
- Counterexample or obstruction risks: this is the only route here that
  intentionally explores obstruction risk. It must remain local and
  non-terminal until exact transfer and verification exist.
- Difference from current route: changes from constructive tail closure to
  exact boundary/limit-cell diagnosis.
- Verifier checkability: medium for the initial candidate; high only after a
  full exact local certificate and proof-review route.

## Ranked Recommendation
1. Route 1, exact alternative positivity sidecar. It is the most directly
   verifiable escape from the current blocker: same finite `4096` parents,
   same common failed row, no new bisection, and a clear `PASS_AUDIT` style
   acceptance condition.
2. Route 3, `q2` high-endpoint collar transform. If Route 1 fails or produces
   endpoint-structured residuals, this is the best structural bridge because it
   targets the actual nested high-side geometry rather than the report labels.
3. Route 2, active-row selector synthesis. This is construction-first and could
   generate a new selector atlas, but it should not just repeat the small
   perturbation probe.
4. Route 4, finite tail automaton. This is useful if the current ledgers
   compress by exact state and reveal an escape measure, but it risks becoming
   a relabeling unless transitions and cycle exits are explicit.
5. Route 5, limit-cell obstruction-risk probe. This is justified only after
   constructive/certificate routes fail or expose exact limiting infeasibility
   data. It must remain non-terminal.

## Search or Audit Needs
- Immediate audit need: a fresh `ComputationAuditor` packet for Route 1, with
  exact polynomial extraction, positivity certificates, and a finite coverage
  checksum for the latest `4096` q2-side1 parents.
- Conditional source-theorem need: `SourceTheoremScout` only if Route 1 or
  Route 3 names an exact theorem-shaped positivity/collar/recurrence statement
  with stated preconditions. No broad theorem search should be activated from
  the present brainstorm alone.
- Conditional definition need: `DefinitionAuditor` only if an alternative
  positivity format changes the accepted `SPR` or `P^5` convention. It should
  not be needed for a purely local exact-polynomial certificate sidecar.
- Computation artifacts from the three audits, the diagnostic packet, and the
  selector repair probe remain local finite evidence only.

## Recommended Next Owner And File Target
- Recommended next owner: `ComputationAuditor`
- Recommended next file target:
  `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_alternative_positivity_certificate_probe_1.md`
- Required guard: the packet must not prepare another same-style q2-side1
  side-1 bisection and must not claim proof, counterexample,
  no-common-`P^5`, full R2 closure, or branch exhaustion.

BRAINSTORM_DONE output=/home/gdk/guodk/RSPR/workspace/routes/brainstorm_r2_tail_structural_escape_1.md
BRAINSTORMER_DONE recommended_next_owner=ComputationAuditor recommended_file=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_alternative_positivity_certificate_probe_1.md
