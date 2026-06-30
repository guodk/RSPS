# Brainstorm Routes

## Constraint
construction-first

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

### Route 1: Fixed Numerator, Piecewise Positivity Charts
- Summary: Build a certificate in which the numerator coefficients are one exact global vector `p=(1,p1,p2,p3,p4,p5)`, while the positivity proof over `[4041/8192,4043/8192]` is allowed to use different exact frequency charts and different local positive bases on subintervals.
- Key idea: The piecewise object is the proof chart, not the numerator. For each chart `I_j`, pull the same global `F_SPR5(row,vertex,p;u)` back to a local variable `x in [0,1]` and certify positivity with a chart-local Bernstein, Sturm, or Markov-Lukacs certificate. This permits frequency-local proof data without violating the fixed-`b` target.
- Candidate lemmas:
  - Chart-cover obligation: exact rational intervals cover `[4041/8192,4043/8192]`, with endpoint conventions and overlap/adjacency checksum.
  - Pullback identity obligation: for each row, vertex, and chart, the recorded local polynomial equals the standard frequency-domain numerator after the exact chart substitution and positive denominator clearing.
  - Fixed-numerator obligation: every chart uses the same recorded global `p`; any local coordinates must map back to that same `p`.
  - Local strictness obligation: each chart certificate gives a strictly positive lower margin, including chart endpoints.
  - Four-vertex/Kharitonov obligation: the local certificate ledger must cover the accepted four vertex conditions needed for fixed-`b` SPR use.
- Required sources or definitions:
  - Definition 11.1 SPR convention and admissible quintic numerator convention from the problem file.
  - Existing fixed-`b` Kharitonov bridge status, if this local row certificate is later lifted beyond the shard diagnostic.
  - Exact compactified frequency variable and Bernstein/Sturm/Markov-Lukacs certificate definitions used by the current computation lane.
- Likely blockers:
  - Finding a global `p` is still required; local selectors `p_j` alone are not proof-usable.
  - The current data only covers representative rows, so a later Computation Auditor must define the exact row universe before proof use.
  - Strict margins near the left-edge replay face `k1 (1,1,0,1,1,0,6)` may be small and need algebraic or high-precision rationalization.
- Counterexample or obstruction risks:
  - If all admissible global `p` vectors fail in the transition band, this route will only produce a certificate-format failure.
  - A chart ledger that silently changes numerator across charts would be invalid for the target.
- Difference from current route:
  - This is not a fixed/affine selector LP over one slab. It changes the certificate side: one fixed numerator may have many local proof charts, each with its own exact positivity certificate.
- Verifier checkability: high

### Route 2: Common-Spine Local Coordinate Certificate
- Summary: Allow each frequency chart to use its own well-conditioned local coordinate vector `q_j`, but require exact transition equations `T_j q_j = p_*` to a single global numerator spine `p_*`.
- Key idea: The failed affine selector runs used the same coefficient coordinates across the whole transition band. A common-spine certificate would let local charts use different bases, scalings, or endpoint-normalized coordinates while an explicit algebraic spine guarantees that all charts still represent the same polynomial `b(s)`.
- Candidate lemmas:
  - Coordinate-transition obligation: each matrix or rational map `T_j` from chart coordinates to standard `P^5` coefficients is recorded exactly and has certified domain/nondegeneracy conditions.
  - Spine-equality obligation: all local chart data satisfy `T_j q_j = p_*` exactly, not approximately and not only on chart endpoints.
  - Normalization obligation: `p_*` satisfies the accepted normalization/degree convention and does not rely on monic-only evidence unless that convention is accepted.
  - Local certificate obligation: in each chart, positivity is certified after substituting `T_j q_j`, with no frequency-dependent numerator coefficients.
  - Boundary consistency obligation: adjacent chart certificates share endpoint convention and cannot leave a one-point gap at `4041/8192`, `2021/4096`, or `4043/8192`.
- Required sources or definitions:
  - Exact standard coefficient basis for `P^5`.
  - Definition of the local bases, e.g. Bernstein-in-frequency, active-face coordinates, or endpoint-scaled coordinates.
  - Fixed-`b` target convention to rule out frequency-dependent numerator charts.
- Likely blockers:
  - A convenient coordinate basis may improve conditioning but cannot bypass true infeasibility of a single global numerator.
  - Transition maps may introduce denominators whose positivity must be checked on the chart domain.
  - Existing scripts may need a new certificate schema rather than small parameter changes.
- Counterexample or obstruction risks:
  - If local charts only close by using incompatible `p` spines, the route gives obstruction pressure against the current atlas, not a proof.
- Difference from current route:
  - Affine selector LP varied `p` with frequency. This route varies only the coordinate representation and records exact equality to one fixed `p_*`.
- Verifier checkability: high

### Route 3: Active-Face Switch Certificate With Algebraic Breakpoints
- Summary: Construct a transition-band certificate around the observed `k1/k2/k4` active-face switch, using one or more exact rational/algebraic breakpoints and local face-dominance certificates.
- Key idea: The diagnostics show `k4` cuts dominate the affine active set, while recursive replay fails near the left edge at `k1 (1,1,0,1,1,0,6)`. Instead of searching another affine selector, isolate the switch geometry: record exact coefficient families for the recurring faces, choose a fixed candidate `p_*`, and certify positivity by face-specific envelopes on subcharts.
- Candidate lemmas:
  - Active-family ledger obligation: exact formulas for the recurring `k1`, `k2`, `k3`, and `k4` coefficient families on the transition band.
  - Breakpoint obligation: each proposed switch point is rational or algebraic with an isolating interval and a proof-side rule assigning adjacent closed/open chart intervals.
  - Dominance obligation: on each chart, non-active faces have exact lower bounds or are dominated by the certified face envelope.
  - Fixed-candidate obligation: the same `p_*` is substituted into every face envelope.
  - Replay-compatibility obligation: the max-depth-zero face ledger and recursive replay face ledger are reconciled, especially the difference between `k4` LP terminal cuts and `k1` left-edge replay failures.
- Required sources or definitions:
  - Current active cut ledgers from the affine conflict probes.
  - Exact Bernstein coefficient convention for indices such as `(1,1,0,1,1,0,6)`.
  - Algebraic-number certificate format if breakpoints are not rational.
- Likely blockers:
  - The current active set is diagnostic-only and may omit a face needed for a proof certificate.
  - Dominance over all non-active faces may be as hard as the original positivity check unless the ledger is small.
  - The route may need exact algebraic arithmetic over a nontrivial field.
- Counterexample or obstruction risks:
  - A verified active-face conflict for every fixed `p_*` in the chart domain would redirect toward an obstruction packet for this certificate family.
  - A switch envelope that only explains one row, such as `serial15999976`, may not generalize to all required rows.
- Difference from current route:
  - It uses the failure structure discovered by the affine LP instead of rerunning the affine LP. The certificate is a piecewise face-envelope proof with exact breakpoints.
- Verifier checkability: medium

### Route 4: Chart-Cone Intersection Certificate
- Summary: Treat each frequency chart as defining a convex cone or semialgebraic feasible region of fixed numerator coefficients, then certify that the chart regions have a common exact point.
- Key idea: Frequency-local charts become proof-usable only after they are glued to one fixed numerator. The certificate should not merely list local selectors. It should record local feasible regions `C_j` and either a common point `p_* in intersection C_j` with local certificates, or an exact finite-dimensional separation certificate showing why the chart atlas cannot be glued.
- Candidate lemmas:
  - Chart-region obligation: each `C_j` is defined by exact sufficient positivity certificates on the chart, not by sampled frequencies or solver status.
  - Common-point obligation: a single exact `p_*` is recorded and verified against every chart certificate.
  - Alternative-certificate obligation: if no common point is found, a Farkas/Motzkin/Positivstellensatz-style certificate must specify the exact finite chart constraints it separates.
  - Helly-dimension obligation: any Helly-style reduction must state the ambient coefficient dimension and the exact finite family of certified convex constraints.
  - Strictness obligation: gluing through closed charts retains strict positive margins, not only nonnegative boundary values.
- Required sources or definitions:
  - Linear/semi-infinite positivity encoding for `F_SPR5`.
  - Exact alternatives for convex chart systems if a no-gluing result is pursued.
  - Dimension and normalization convention for the numerator coefficient space.
- Likely blockers:
  - If the chart regions are represented by only active cuts, the certificate is not enough for proof use.
  - A Helly or separation theorem would need source-theorem or local-derivation support before becoming load-bearing.
  - Exact common-point construction could collapse back into a hard global selector problem unless chart certificates are stronger than the current active-cut LP.
- Counterexample or obstruction risks:
  - A valid no-gluing certificate would only obstruct this chart atlas unless it covers all possible fixed numerators under the accepted encoding.
- Difference from current route:
  - The current route searches a particular fixed or affine selector family. This route asks for a gluing certificate for local proof cones, with an explicit common point or exact separation.
- Verifier checkability: medium

### Route 5: Piecewise Multiplier Certificate For One Fixed `p`
- Summary: Use different positive-polynomial multipliers or Gram/Bernstein witnesses on each frequency chart while keeping the numerator fixed.
- Key idea: Instead of requiring all coefficients in a single Bernstein chart to be positive, certify each local polynomial by a chart-specific identity such as a Markov-Lukacs representation on a rational interval, a Bernstein subdivision with recorded positive lower bounds, or a low-degree Positivstellensatz identity. The multipliers may be piecewise; the numerator may not be.
- Candidate lemmas:
  - Local identity obligation: for each chart, row, and vertex, record an exact identity expressing the pulled-back `F_SPR5` as a positive-polynomial certificate on `[0,1]`.
  - Gram/minor obligation: if SOS or Markov-Lukacs is used, record rational PSD certificates or exact algebraic PSD data, not floating solver output.
  - Denominator obligation: every denominator introduced by compactification or multiplier clearing is positive on the chart.
  - Assembly obligation: the finite set of local identities covers the full transition band and preserves strictness at shared endpoints.
  - Global numerator obligation: all identities substitute the same `p`.
- Required sources or definitions:
  - Markov-Lukacs/SOS theorem package for positivity on a compact interval, if that representation is used.
  - Exact rational PSD certificate format.
  - Existing compactified frequency convention in the `F_SPR5` scripts.
- Likely blockers:
  - Exact PSD rationalization can be expensive for high-degree pullbacks.
  - If the margin is very small, rational Gram data may need algebraic certificates.
  - This still requires a way to choose `p`; the multiplier route only broadens how positivity is certified.
- Counterexample or obstruction risks:
  - Failure of one multiplier degree bound is not evidence against a fixed numerator.
  - A local multiplier certificate must not depend on a chart-local numerator.
- Difference from current route:
  - The certificate changes from raw Bernstein coefficient positivity or active-cut LP to exact local polynomial identities.
- Verifier checkability: high

### Route 6: Neighbor-Selector Transfer With Exact Residual Ledger
- Summary: Use the already closed adjacent slices to construct a fixed transition candidate `p_*` from neighboring selectors, then certify the transition band by an exact residual identity rather than by affine interpolation of selectors.
- Key idea: Direct affine interpolation between adjacent closed-slice selectors did not close any representative row. A different construction is to choose one fixed `p_*` from the adjacent data, expand each transition-band polynomial as a known adjacent certificate plus an exact residual, and certify the residual separately on the transition charts.
- Candidate lemmas:
  - Candidate-selection obligation: the rule producing `p_*` from neighboring selectors is exact and returns one fixed numerator.
  - Residual identity obligation: each local `F(row,vertex,p_*;u)` is decomposed into recorded adjacent certificate terms plus an exact residual polynomial.
  - Residual positivity obligation: the residual is certified by a local positive basis, Sturm certificate, or multiplier identity on each chart.
  - Non-transfer obligation: if adjacent certificates use different numerators, the ledger must state exactly where their use stops and where the fixed `p_*` certificate begins.
  - Scope obligation: adjacent-slice closure data cannot be counted as transition-band closure without the residual ledger.
- Required sources or definitions:
  - Exact adjacent closed-slice selector data and their certificate ledgers.
  - Positive-basis or residual positivity certificate format.
- Likely blockers:
  - Neighbor selectors may point in incompatible directions across the `k1/k2/k4` transition.
  - The residual may not have a useful sign structure.
  - This route depends on adjacent certificate data being available in a form that can be replayed exactly.
- Counterexample or obstruction risks:
  - If every natural neighbor-derived `p_*` fails at the left-edge `k1` replay face, this route should be abandoned rather than tuned repeatedly.
- Difference from current route:
  - It does not make `p` affine in frequency. It uses neighboring certificates only to propose and decompose one fixed candidate.
- Verifier checkability: medium

## Ranked Recommendation
1. Route 1: Fixed Numerator, Piecewise Positivity Charts. This best matches the accepted fixed-`b` target while permitting frequency-local proof data. It also produces the clearest bridge obligations for a Verifier: one numerator, exact chart cover, exact local positivity identities.
2. Route 2: Common-Spine Local Coordinate Certificate. This is the most direct construction-first upgrade from the failed fixed/affine coordinate searches because it allows local chart conditioning without allowing frequency-dependent numerators.
3. Route 3: Active-Face Switch Certificate With Algebraic Breakpoints. This uses the actual transition-band diagnostics and could explain why `k4` dominates the affine LP while `k1` dominates recursive replay.
4. Route 5: Piecewise Multiplier Certificate For One Fixed `p`. This is highly proof-usable if a candidate `p` is found, but it may be heavier computationally than Routes 1-2.
5. Route 4: Chart-Cone Intersection Certificate. This is useful as a gluing or obstruction framework, but it risks collapsing back into a global feasibility search unless the chart certificates are exact and strong.
6. Route 6: Neighbor-Selector Transfer With Exact Residual Ledger. This is worth trying only if adjacent closed-slice certificates are readily replayable; the prior affine interpolation failure makes it lower priority.

## Search or Audit Needs
- Computation Auditor: define a new exact certificate schema for frequency-local charts that records one global numerator, chart maps, local positivity certificates, strict margins, and coverage checksum.
- Definition Auditor or Source Theorem Scout if needed: confirm the normalized `P^5` coefficient convention and any Markov-Lukacs/SOS/Helly theorem package before it becomes load-bearing.
- Computation Auditor: extract exact active-face coefficient families for the recurring `k1/k2/k4` transition faces if Route 3 is pursued.
- Verifier later: fresh review only after a specialist-owned artifact gives a complete local certificate; the present diagnostics remain exploratory and non-terminal.

BRAINSTORM_DONE output=/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_piecewise_chart_bridge_1.md
