# Brainstorm Routes

## Constraint
max-verifiability

No conflict with the verified route history was found. The local constraint rules
out repeating the present fixed-selector LP, affine-selector LP, and small
active-cut Farkas searches as the main next move, so the routes below change the
certificate format. All routes are local transition-band strategies unless a
later atlas/bridge packet connects them to the accepted global target.

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/brainstormer.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_active_replay_l8_d10.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_serial15999976.md`

## Candidate Routes

### Route 1: Markov-Lukacs Numerator Certificate Sidecar
- Summary:
  Produce a rational numerator candidate for the transition band and certify
  every required one-variable frequency polynomial by exact Markov-Lukacs
  interval identities, not by Bernstein active cuts.
- Key idea:
  For each loaded row, Kharitonov vertex, and transition slab
  `[4041/8192,4043/8192]`, the sidecar records a rational numerator
  `b(s)`, a rational strict margin `eps>0`, and exact identities of the form
  `F(u)-eps = q0(u)^T G0 q0(u) + (u-L)(R-u) q1(u)^T G1 q1(u)` with rational
  positive-semidefinite Gram certificates. The auditor checks coefficient
  equality and PSD certificates only.
- Candidate lemmas:
  Markov-Lukacs interval certificate implies strict positivity of the
  compactified SPR polynomial on the frequency slab.
  The fixed-`b` Kharitonov bridge already recorded in the workspace determines
  which vertex rows must be certified.
  A finite atlas checksum can later lift local slab certificates only after
  every cell has its own accepted numerator ledger.
- Required sources or definitions:
  Definition 11.1 SPR convention from the problem file.
  The accepted fixed-`b` Kharitonov `SPR5` bridge.
  A one-variable Markov-Lukacs positivity certificate statement, preferably
  recorded explicitly if not already accepted in a prior computation packet.
- Likely blockers:
  The current fixed/affine searches suggest that finding the numerator may be
  the hard part.
  SDP rational reconstruction can return bulky Gram matrices.
  A pass is only local to the tested rows/slab until the atlas coverage ledger
  is supplied.
- Counterexample or obstruction risks:
  Failure to find rational Gram identities is not an obstruction to the target.
  A certificate for sampled rows cannot be presented as closure of all SD15
  children.
- Difference from current route:
  This is an exact identity certificate for all frequencies on the slab. It
  does not search or certify via fixed-selector active LP cuts, affine selector
  interpolation, or a small Farkas combination of active rows.
- Verifier checkability: high

### Route 2: Sturm-Habicht Root-Exclusion Replay Certificate
- Summary:
  Replace Bernstein replay for a proposed numerator by an exact root-count
  sidecar proving each SPR polynomial has no zero on the transition interval
  and has positive sign at one audited point.
- Key idea:
  The sidecar stores primitive integer polynomials for each required
  `F_{row,vertex}(u)`, squarefree data, signed subresultant or Sturm-Habicht
  sequences, endpoint sign tables at `4041/8192` and `4043/8192`, and the sign
  at a rational interior point. The auditor recomputes the sequence hashes and
  root counts.
- Candidate lemmas:
  Sturm-Habicht sign variation differences certify the number of real roots in
  a rational interval.
  Positivity at one point plus zero root count gives positivity on the whole
  interval.
  Compactified endpoint and infinity clauses must be listed separately if the
  frequency chart includes boundary conventions beyond the finite slab.
- Required sources or definitions:
  Exact compactified frequency variable used by the existing Bernstein runner.
  Accepted row polynomial construction for `F_SPR5`.
  Fixed-`b` Kharitonov bridge and exact degree convention for `b`.
- Likely blockers:
  If the candidate numerator has a true near-zero minimum, signs may require
  large integers or algebraic isolating intervals.
  This route certifies a supplied numerator; it does not itself explain why the
  active-face cycling occurs.
- Counterexample or obstruction risks:
  Root-count failure for one numerator is not a no-common-numerator certificate.
  The sidecar must not be generalized beyond the explicitly listed rows and
  slabs.
- Difference from current route:
  This is a root-exclusion certificate rather than a Bernstein coefficient or
  active-cut certificate. It can validate a candidate missed by max-depth-zero
  Bernstein tests without rerunning the same selector LP machinery.
- Verifier checkability: high

### Route 3: Continuous Positivstellensatz Dual For The Transition Template
- Summary:
  If the goal is to show that the current transition template cannot be solved
  by any numerator in a declared coefficient chart, use a continuous polynomial
  dual over frequency and numerator variables instead of a finite active-cut
  Farkas search.
- Key idea:
  Declare a compact coefficient chart for normalized numerators and the
  transition frequency interval. The sidecar records the generator inequalities
  for coefficient bounds, frequency bounds, strict margin normalization, and
  all active `k1/k2/k4` row polynomials. It then gives an exact SOS or
  preordering identity, with rational Gram certificates, showing infeasibility
  of that declared semialgebraic system.
- Candidate lemmas:
  A rational Positivstellensatz or quadratic-module identity certifies
  infeasibility of the declared compact semialgebraic system.
  The certificate obstructs only the declared template unless a separate bridge
  proves the template covers all allowed numerators for the local cell.
  Coefficient-chart compactification and normalization preserve the accepted
  `P^5` numerator convention.
- Required sources or definitions:
  Normalized numerator chart and coefficient bounds.
  Exact list of transition-band row polynomials included in the obstruction.
  Source or local statement for the SOS/preordering certificate format.
- Likely blockers:
  Degree growth can make the dual sidecar large.
  A chart obstruction is not a counterexample to the original theorem unless
  every admissible numerator chart is covered.
  The current failed small Farkas probes may indicate a higher-degree dual is
  needed.
- Counterexample or obstruction risks:
  It is easy to overstate this route: it can only be terminal for a declared
  local template after coverage of all coefficient charts and all relevant rows.
  It is not a no-common-`P^5` obstruction by itself.
- Difference from current route:
  The certificate is continuous in frequency and numerator coefficients. It is
  not a Farkas combination of a small sampled active-cut set and does not depend
  on affine selector endpoints.
- Verifier checkability: high if degree and chart count stay small; medium if
  the Gram sidecar becomes large

### Route 4: Algebraic Minimax Active-Face Barrier Certificate
- Summary:
  Turn the observed `k1/k2/k4` cycling into a finite algebraic minimax
  diagnostic that either produces a positive numerator witness or certifies a
  local barrier for a declared numerator chart.
- Key idea:
  Work with the full continuous lower envelope over the recurring transition
  faces, including the left-edge `k1 (1,1,0,1,1,0,6)` replay face and the
  `k4`-dominated affine active set. The sidecar records the chosen active
  systems, resultants or KKT equations, isolating boxes for all candidate
  extrema, endpoint cases, and rational interval evaluations proving the
  certified lower-bound sign.
- Candidate lemmas:
  On a compact semialgebraic chart, the minimum of the active lower envelope
  occurs at enumerated boundary or KKT candidates.
  Sturm-Habicht or rational interval evaluation validates the sign of each
  isolated candidate.
  A positive lower bound gives a numerator witness; a nonpositive certified
  optimum obstructs only the declared active-face template.
- Required sources or definitions:
  Exact active-face polynomial extraction for the transition reports.
  The coefficient normalization and bounds used for the minimax chart.
  Accepted distinction between template obstruction and target obstruction.
- Likely blockers:
  Active-face enumeration can be incomplete if it only includes the faces seen
  in the latest diagnostics.
  KKT systems may be singular near selector-boundary faces.
  Algebraic numbers require isolating data and exact sign ledgers.
- Counterexample or obstruction risks:
  A barrier for the observed active faces is not a global no-common-numerator
  proof unless all omitted faces are certified inactive or harmless.
  If the coefficient chart is too narrow, the result is only a strategy
  diagnostic.
- Difference from current route:
  This route studies the continuous optimum and its algebraic critical set. It
  is not another fixed-selector or affine-selector search, and it is not a small
  linear active-cut contradiction.
- Verifier checkability: medium-high

### Route 5: Finite Audited Transition Atlas With Assembly Ledger
- Summary:
  If a single transition-band certificate remains elusive, build a finite
  audited atlas whose cells each have an exact positivity sidecar and a coverage
  checksum, while keeping a separate assembly obligation for any use of
  frequency-local charts.
- Key idea:
  The atlas manifest partitions only the already isolated band
  `[4041/8192,4043/8192]` and, if needed, the relevant family-coordinate rows.
  Each cell contains a certificate type from Route 1 or Route 2, not a raw
  selector search log. The manifest records rational endpoints, parent-child
  coverage, non-overlap conventions, row serial ranges, numerator identifiers,
  certificate hashes, and an explicit `global_uncovered_remainder` field.
- Candidate lemmas:
  A finite rational interval atlas with disjoint interiors and matching
  endpoint conventions covers the declared transition band.
  Per-cell exact positivity certificates are reusable only for the cells named
  in the manifest.
  If different numerators are used on different frequency cells, a Sketcher
  bridge is required before this can support the original fixed-numerator
  target.
- Required sources or definitions:
  Accepted compactified frequency coordinate and endpoint convention.
  Exact row/cell ownership convention from the current SD14 shard001 lane.
  Assembly bridge conditions separating allowed family-cell variation from
  disallowed frequency-dependent numerator variation.
- Likely blockers:
  A frequency-local numerator atlas may be only diagnostic without a new bridge.
  The atlas could grow if each cell needs a different certificate.
  The Computation Auditor must reject any missing or duplicated coverage field.
- Counterexample or obstruction risks:
  A per-frequency atlas with different numerators is not a proof of the target
  unless a valid fixed-numerator assembly bridge is later supplied.
  The route should not become blind subdivision; every split must be justified
  by a finite coverage manifest and exact certificate sidecar.
- Difference from current route:
  This route changes the artifact from search transcripts to an audited finite
  atlas with sidecar hashes and coverage checksums. It avoids server-scale
  blind subdivision unless each generated cell is part of a replayable finite
  manifest.
- Verifier checkability: high for coverage and per-cell certificates; low for
  any unproved frequency-local assembly bridge until Sketcher isolates it

### Route 6: Feasible-Set Intersection Certificate By Exact Interval Cones
- Summary:
  Certify the transition band by constructing complete rational inner/outer
  descriptions of the feasible numerator set on each frequency subslab, then
  proving a common intersection or a certified empty intersection.
- Key idea:
  For each audited frequency subslab, produce a convex certificate object such
  as a rational polytope outer approximation plus Markov-Lukacs inner witness
  constraints for all row polynomials on the whole subslab. The sidecar either
  gives one rational numerator lying in every subslab certificate or gives a
  Helly-style minimal empty subfamily with exact continuous certificates for
  each member.
- Candidate lemmas:
  The per-slab certificate describes a sound subset or superset of feasible
  numerators, depending on whether the branch seeks a witness or obstruction.
  Helly certificates apply only after the feasible sets are verified convex in
  the chosen normalized coordinates.
  A common rational point across all certified subslabs gives a fixed numerator
  for the transition band.
- Required sources or definitions:
  Convexity status of the normalized numerator feasible sets for the selected
  one-variable positivity representation.
  Exact per-slab certificate semantics: inner witness versus outer obstruction.
  Helly or separating-hyperplane theorem statement if used.
- Likely blockers:
  Feasible sets may not be exactly polyhedral unless the positivity certificate
  format is fixed in advance.
  An empty intersection certificate must use complete continuous constraints,
  not only sampled active cuts.
  Outer approximations can produce false obstruction unless audited very
  carefully.
- Counterexample or obstruction risks:
  Empty approximate intersections are not mathematical obstructions.
  If convexity is not established for the chosen representation, this route
  should be downgraded to diagnostic only.
- Difference from current route:
  The object being certified is a finite family of feasible sets with exact
  intersection data, not a single fixed or affine selector trajectory and not a
  small Farkas search among terminal active cuts.
- Verifier checkability: medium

## Ranked Recommendation
1. Route 1: Markov-Lukacs Numerator Certificate Sidecar. It has the smallest
   positive-certificate sidecar, the clearest ComputationAuditor replay
   obligations, and no dependence on the failed fixed/affine active-cut search
   format.
2. Route 4: Algebraic Minimax Active-Face Barrier Certificate. It directly
   addresses the observed transition mechanism and can explain whether the
   `k1/k2/k4` cycling is a real local barrier or only a search artifact.
3. Route 3: Continuous Positivstellensatz Dual For The Transition Template. It
   is the cleanest exact obstruction format if positive witness routes fail,
   but it must be kept local to the declared template.
4. Route 2: Sturm-Habicht Root-Exclusion Replay Certificate. It is a compact
   positive replay format and a good fallback when Markov-Lukacs Gram sidecars
   are too bulky.
5. Route 6: Feasible-Set Intersection Certificate By Exact Interval Cones. It
   is useful if the branch needs to compare many local frequency slabs while
   preserving one common numerator, but it needs a careful convexity ledger.
6. Route 5: Finite Audited Transition Atlas With Assembly Ledger. It should be
   used only after a clear assembly bridge is isolated, or as a strictly local
   diagnostic atlas with coverage checksum and no target-level claim.

## Search or Audit Needs
- Computation Auditor: exact Markov-Lukacs sidecar verifier, Sturm-Habicht
  replay verifier, algebraic minimax/KKT sidecar verifier, and continuous SOS
  dual verifier.
- Sketcher: needed before any frequency-local or multi-chart atlas is used as
  proof evidence for a fixed numerator.
- Source Theorem Scout: only if the precise Markov-Lukacs, Positivstellensatz,
  Sturm-Habicht, Helly, or convex feasible-set theorem statement is not already
  accepted in the workspace.
- Definition Auditor: only if the compactified frequency endpoint convention or
  exact `P^5` normalization is found to differ from the accepted reading.
- No server-scale blind subdivision. Any subdivision route must come with a
  finite atlas manifest, certificate hashes, row ownership fields, and a
  coverage checksum.

BRAINSTORM_DONE output=/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_new_exact_certificate_1.md
