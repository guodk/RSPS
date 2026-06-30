# Brainstorm Routes

## Constraint
Exact semialgebraic escape routes for the 780 pending local strict
alpha-exterior children. Allowed mechanisms are CAD/QE, open-face positivity,
Positivstellensatz/SOS/Farkas-style certificates, stronger Bernstein
subdivision, and determinant-factor exploitation. The scope remains local to
`r=1/4`, selected `BND_(2,4)`, and the strict alpha-exterior layer. The target
remains an exact `P^5` numerator checked through `F_SPR5(t)>0`; no WSPR,
lower-order numerator, theorem/global-cover, counterexample, obstruction, or
branch-exhaustion claim is made here.

## Inputs Read
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`

## Candidate Routes

### Route 1: Raw Open-Face Bad-Set QE For Existing `P^5` Selectors
- Summary: For each pending child, test the actual raw open cell rather than
  the closed certificate box by asking whether a selected/Hurwitz point and a
  compactified frequency `u in [0,1]` can make a fixed exact-degree-five
  selector fail.
- Key idea: The previous failures are often closed-box artifacts from
  auxiliary faces such as `h_j=U_j`, `h_j=alpha`, or `h_5=U_5`. Formulate the
  bad set
  `raw child + selected BND_(2,4) + Hurwitz + F_i(u)<=0` for `i=1,...,4`,
  first for `(s+1)^5` and then for the rank-114 `b_alpha`. CAD/QE emptiness of
  that bad set would be an open-face positivity certificate for the chosen
  exact `P^5` numerator on the child.
- Candidate lemmas: None to prove here; later artifacts would need a
  replayable semialgebraic certificate that bad-set emptiness implies
  `F_SPR5(t)>0` on the raw selected-Hurwitz contribution, with endpoint
  `u=0` and infinity `u=1` separately recorded.
- Required sources or definitions: Existing `F_SPR5` encoding, fixed-`b`
  Kharitonov bridge checksum, `Q(alpha)` arithmetic, raw-cell ownership and
  auxiliary-face priority from the alpha-exterior plan.
- Likely blockers: CAD over five height variables plus frequency may be large;
  `Q(alpha)` coefficients need exact algebraic-number support; if QE returns a
  bad sample, that sample is only local route data, not terminal evidence.
- Counterexample or obstruction risks: A genuine failing raw point for both
  existing selectors would block this route for that child but would not be a
  no-common-`P^5` obstruction.
- Difference from current route: Current packets tested whole closed boxes and
  height corners. This route uses the selected/Hurwitz semialgebraic
  constraints and removes auxiliary closed faces by exact open inequalities.
- Verifier checkability: high if the next owner writes a replayable CAD/QE
  packet with exact cell certificates; medium if the certificate is tool-heavy.
- Next owner: Computation Auditor for a pilot on representative size-1 and
  size-2 children with upper-face failures, then batched replay if successful.

### Route 2: Selected-Hurwitz Emptiness CAD Before Selector Search
- Summary: Attempt to empty children by deciding the semialgebraic system
  consisting only of raw child bounds, selected `BND_(2,4)`, and four-vertex
  Hurwitz inequalities.
- Key idea: Whole-box Bernstein signs did not show emptiness, but the actual
  selected-Hurwitz intersection may still be empty after all predicates are
  imposed together. Start with the high-payoff systems near the all-high
  corner and the all-`Hi0` complement rows where `k2,Delta4` has the auxiliary
  alpha-zero pattern.
- Candidate lemmas: None to prove here; a later computation packet would need
  exact unsatisfiability certificates for
  `S_11,...,S_23>0`, `S_24<=0`, and `Delta_m(k_i)>0` on each raw child.
- Required sources or definitions: Accepted selected-leaf predicates,
  fifth-order Hurwitz determinant formulae, `Q(alpha)` sign arithmetic, and
  child priority ledger.
- Likely blockers: Some children may be genuinely selected-Hurwitz nonempty;
  CAD may split many cells; strict inequalities require open-cell bookkeeping.
- Counterexample or obstruction risks: Nonempty selected-Hurwitz samples are
  route diagnostics only and must not be treated as target counterexamples.
- Difference from current route: Current packets asked whether a single
  predicate had a whole-box sign. This route decides the conjunction of all
  selected and Hurwitz predicates.
- Verifier checkability: high for exact CAD/QE emptiness certificates; medium
  for large batches unless accompanied by hashes and replay commands.
- Next owner: Computation Auditor. Regulator may reprioritize only after a
  pilot reports which child families empty or remain nonempty.

### Route 3: Boundary-Saturated Positivstellensatz/SOS Certificates
- Summary: Search for exact algebraic certificates proving fixed-selector
  `F_SPR5` positivity on the raw selected-Hurwitz semialgebraic set, using
  open-face inequalities as constraints rather than expanding over the full
  closed box.
- Key idea: Encode strict raw faces with positive generators such as
  `h_j-alpha`, `U_j-h_j`, band factors, selected predicates, Hurwitz
  determinants, `u`, and `1-u`. For each vertex and selector, seek an identity
  of the form "positive margin plus constrained nonnegative combination equals
  `F_i(u)`" over `Q(alpha)`, using SOS, Markov-Lukacs in `u`, Handelman on
  boxes, or a Farkas-style linear certificate where the chosen relaxation is
  linear.
- Candidate lemmas: Later owners would need only the standard soundness bridge
  for the certificate format used; this brainstorm packet does not state or
  prove such a theorem.
- Required sources or definitions: Exact Positivstellensatz/Handelman/SOS
  certificate convention if not already accepted, `F_SPR5`, `Q(alpha)` signs,
  raw child generators, and fixed-`b` Kharitonov bridge.
- Likely blockers: Exact SOS over `Q(alpha)` can be expensive; rational
  reconstruction may fail; certificates may need low-degree tuning by child
  family.
- Counterexample or obstruction risks: Failure to find a certificate is not
  evidence that no certificate or no numerator exists.
- Difference from current route: Current packets used Bernstein positivity on
  the closed box. This route uses semialgebraic side constraints as part of
  the positivity certificate.
- Verifier checkability: high if the certificate is an explicit algebraic
  identity with independently checkable nonnegative pieces; medium if it
  depends on a large external SOS transcript.
- Next owner: Computation Auditor for exact certificate search and replay;
  Source Theorem Scout only if a new certificate theorem statement is needed
  before the format can carry a later proof packet.

### Route 4: Directed Bernstein Subdivision With Open-Face Ledgers
- Summary: Continue Bernstein methods, but subdivide the actual failure
  variables and frequency slabs instead of replaying the coarse Lo/Mid/Hi0
  complement split and the full strict-coordinate range.
- Key idea: The sidecars identify recurring first-failure locations: low
  frequency near `u=0`, high-frequency slabs, `k1` upper-face failures, `k2`
  mid-frequency failures, and `h_5=U_5` endpoint zeros. Use those signatures
  to split strict coordinates away from `U_j`, split frequency slabs around
  bad Bernstein indices, and run selected/Hurwitz pruning before selector
  positivity. Each terminal subbox should be either selected-empty,
  Hurwitz-empty, fixed-selector positive, rank-114-selector positive, or
  returned with a precise bad-set sample.
- Candidate lemmas: Standard Bernstein sign enclosure and subdivision
  monotonicity only; no new mathematical theorem should be asserted here.
- Required sources or definitions: Existing Bernstein conversion, exact
  slab endpoints, `Q(alpha)` sign routine, child checksums, and raw/auxiliary
  face priority.
- Likely blockers: Subdivision blowup across 780 children; open faces require
  a disciplined ledger so closed auxiliary faces are not counted as raw
  coverage; some children may need a different selector route.
- Counterexample or obstruction risks: Persistent mixed signs or samples are
  local blockers only.
- Difference from current route: Current packets made one complement-band
  refinement and no targeted strict-coordinate/frequency refinement. This
  route is adaptive in subdivision only, not in selector design.
- Verifier checkability: high if every leaf has a compact machine-readable
  sign certificate and checksum; medium if the subdivision tree is too large.
- Next owner: Computation Auditor, preferably after Route 1 or Route 2 pilots
  identify which child families deserve fine subdivision.

### Route 5: Determinant And Frequency-Factor Exploitation
- Summary: Factor the load-bearing determinant and frequency polynomials on
  the alpha-exterior chart, then certify signs of lower-degree residuals after
  removing known boundary factors.
- Key idea: Repeated zeros at the all-high alpha point and at upper
  coefficient faces suggest exploitable factors such as `P(alpha)`,
  `h_j-alpha`, `U_j-h_j`, and `a_5(k_i)`. Work in
  `Q(alpha)[h_1,...,h_5,u]`; factor or pseudo-factor `k2,Delta4`,
  selected predicates, and the fixed-selector `F_i(u)` on relevant masks.
  Then use factor-sign ledgers to reduce emptiness or positivity checks to
  lower-degree residuals before applying CAD or Bernstein.
- Candidate lemmas: Later packets would need exact factorization identities
  and sign ledgers for every retained factor; this packet proposes only the
  route.
- Required sources or definitions: Hurwitz determinant formulae, selected
  predicates, `F_SPR5`, algebraic reduction modulo `P(alpha)`, and accepted
  sign rules on raw open faces.
- Likely blockers: Some apparent factors may be artifacts of specialization;
  pseudo-factorization over `Q(alpha)` may not reduce enough; residual signs
  may still need CAD/Bernstein.
- Counterexample or obstruction risks: A residual sign change is not target
  obstruction evidence without a separate exact no-common-`P^5` certificate.
- Difference from current route: Current packets treated full polynomials as
  black-box Bernstein inputs. This route extracts algebraic structure first
  and should especially help high-strict masks and closed-face zero failures.
- Verifier checkability: high for explicit factor identities and residual sign
  certificates; medium if factorization is heuristic without replayable
  algebra.
- Next owner: Computation Auditor for exact factor ledger. If a nonstandard
  algebraic-number factor certificate is introduced, Source Theorem Scout or
  Definition Auditor is not needed; only computation replay is.

## Ranked Recommendation
1. Route 1: Raw Open-Face Bad-Set QE. Best immediate payoff because many
   failures are explicitly closed-face artifacts, and a successful pilot could
   reuse the existing fixed `P^5` selectors without entering adaptive-selector
   design.
2. Route 2: Selected-Hurwitz Emptiness CAD. This can close children before any
   numerator search and is most promising near the all-high alpha boundary
   where `k2,Delta4` already shows strong negative Bernstein bias.
3. Route 5: Determinant And Frequency-Factor Exploitation. This is a good
   multiplier for Routes 1, 2, and 4 because it may reduce degrees and explain
   the recurring zero/failure signatures.
4. Route 4: Directed Bernstein Subdivision. This is the most operationally
   robust fallback, but it risks a large leaf count if run before QE/factor
   triage.
5. Route 3: Boundary-Saturated Positivstellensatz/SOS Certificates. This has
   strong checkability when successful, but exact certificate search over
   `Q(alpha)` is likely the highest setup cost.

## Search or Audit Needs
- Computation Auditor: exact CAD/QE pilot on a small representative set, with
  at least one size-1 upper-face failure, one size-2 all-`Hi0` row, and one
  size-4 child.
- Computation Auditor: determinant/frequency factor ledger over `Q(alpha)` for
  `k2,Delta4`, `S_24`, and the first recurring fixed-selector/rank-114
  failing `F_SPR5` coefficients.
- Source Theorem Scout: only needed if a later owner wants to use a
  Positivstellensatz/SOS/Handelman/Farkas certificate theorem not already
  accepted in this workspace.
- No definition audit need is visible from this route packet; the exact
  `P^5` numerator and fixed-`b` Kharitonov bridge readings should be preserved.

BRAINSTORMER_DONE output=routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md
