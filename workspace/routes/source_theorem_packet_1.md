# Source Theorem Package

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `/home/gdk/data/RSPR/workspace/sources/interval_systems_robust_spr_synthesis.md`
- Web-visible records for refs. 61/62, including the University of Minnesota Conservancy record/PDF for "Robust Strictly Positive Real Synthesis for Polynomial Families of Arbitrary Order" and the ECC 2003/arXiv records for the polynomial-segment theorem.

## Audit Conclusion

No exact usable theorem was found in the local source text or readily cited records that settles the target fifth-order interval-family robust SPR synthesis problem.

The strongest available existence theorem for arbitrary order is a two-polynomial segment theorem. The source's interval-family existence theorem stops at low order, `n <= 4`. The source's high-order interval-family passages say the problem is under investigation/open/conjecturally positive, and the algorithmic material supplies tests and constructions when a common WSPR/SPR point is found, not a guaranteed existence theorem for fifth-order interval families.

## Theorem Candidates

### Candidate A: Target Fifth-Order Interval-Family Existence Theorem
- Name: Fifth-order interval-family robust SPR synthesis theorem.
- Exact usable statement needed here: If `K = {s^5 + a1 s^4 + a2 s^3 + a3 s^2 + a4 s + a5 : ai in [ai-, ai+]}` is robustly Hurwitz stable, then there exists one real polynomial `b(s)` such that `b(s)/a(s)` is SPR for every `a(s) in K`.
- Source or derivation route: Unavailable in the local source and not found in the checked readily cited records.
- Locator:
  - Problem statement: `problem_5th_interval_family.md`.
  - Local source abstract/introduction says the chapter's conditions are necessary and sufficient for polynomial segments or low-order `n <= 4` interval polynomials, while high-order families are only algorithmically illustrated.
  - Local source around the fourth-order section says the analogous higher-order `n >= 5` relationship is not known.
  - Local source final high-order passage says the higher-order stable interval-family question is still open and conjecturally positive.
  - External ref. 62 PDF/conservancy record states an arbitrary-order theorem for any two polynomials/convex combination and concludes that high-order interval-polynomial synthesis remains under investigation.
- Statement match: unavailable.

#### Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval polynomial family | yes | `problem_5th_interval_family.md` | supplied as target |
| Robust Hurwitz stability of the whole interval family | yes | target hypothesis; Kharitonov reading accepted in problem file | target hypothesis |
| Fixed numerator independent of `a(s)` | yes | target and Definition 11.1 convention | supplied as target |
| Existence theorem for all robustly stable fifth-order interval families | yes | no source found | open |

#### Circularity and Strength Audit
- Equivalent to target: YES.
- Stronger than target: NO, if stated exactly for `n = 5`; stronger if stated for all high-order interval families.
- Independent warrant: FAIL. No independent source or derivation route is recorded.

#### Use in Current Proof
- Supported obligation: none.
- Limitations: This is the target itself, not an external premise.
- Required next action: Do not cite as a theorem. Route to a new proof/counterexample branch.

### Candidate B: Low-Order Interval-Polynomial Theorem
- Name: Source Theorem 11.9, with Theorem 11.7 for `n <= 3` and the source summary for `n <= 4`.
- Exact usable statement as available:
  - Theorem 11.9: If `F = {ai(s), i = 1,2,3,4}` is the set of four Kharitonov vertex polynomials of a fourth-order stable interval polynomial family `K`, then there exists a fixed polynomial `b(s)` such that for every `a(s) in K`, `b(s)/a(s)` is strictly positive real.
  - The source also states that for low-order `n <= 4` stable polynomial segments or interval polynomials, a fixed SPR numerator exists.
- Source or derivation route: Local chapter, `sources/design_of_robust_strictly_positive_real_transfer_functions.md`.
- Locator:
  - Definitions 11.1-11.4: local source lines about 97-138.
  - Lemma 11.3/11.4 Kharitonov and interval vertex reduction: local source around lines 1790-1817.
  - Theorem 11.7: local source around lines 2347-2384.
  - Theorem 11.9: local source around lines 3262-3275.
  - Low-order summary: local source around lines 1712-1725 and 3313-3316.
- Statement match: adapted for `n <= 4`; unavailable for `n = 5`.

#### Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Interval family has order `n <= 4` | no, target has `n = 5` | Theorem 11.9/source summary | blocker |
| Four Kharitonov vertices are Hurwitz | yes in interval use | target robust stability implies this by accepted Kharitonov reading | supplied for target, but theorem order fails |
| Definition 11.1 SPR convention | yes | local source Definition 11.1 | supplied |

#### Circularity and Strength Audit
- Equivalent to target: NO.
- Stronger than target: NO.
- Independent warrant: PASS for `n <= 4`; FAIL as evidence for `n = 5`.

#### Use in Current Proof
- Supported obligation: historical boundary and low-order analogy only.
- Limitations: It explicitly stops before the first open case.
- Required next action: Do not use to close `n = 5`; a Sketcher would need a genuinely new fifth-order bridge or a Counterexample Hunter must search for obstruction.

### Candidate C: Arbitrary-Order Polynomial-Segment Theorem
- Name: Source Theorem 11.10; ref. 61 "Solution to the general robust strictly positive real synthesis problem for polynomial segments"; ref. 62 "Robust strictly positive real synthesis problem for polynomial families of arbitrary order."
- Exact usable statement as available: For any two monic `n`th-order Hurwitz polynomials
  `a(s) = s^n + a1 s^(n-1) + ... + an` and
  `b(s) = s^n + b1 s^(n-1) + ... + bn`, the necessary and sufficient condition for the existence of a polynomial `c(s)` such that `c(s)/a(s)` and `c(s)/b(s)` are both SPR is that the full segment `lambda b(s) + (1-lambda) a(s)` is Hurwitz for every `lambda in [0,1]`.
- Source or derivation route:
  - Local chapter, Section 11.7 and Theorem 11.10.
  - Ref. 61 ECC 2003 record/PDF has the same two-polynomial segment statement.
  - Ref. 62 Science in China/Conservancy PDF has the same main theorem, despite the broader title.
  - arXiv `math/0210452` record states the same abstract for polynomial segments.
- Locator:
  - Local source Theorem 11.10: lines around 3468-3485 and proof completion around 4094-4106.
  - Local source bibliography refs. 61-62: lines around 5144-5149.
  - Ref. 62 PDF: Theorem 1 lines 55-64 in the web extraction; conclusion lines 665-672 says high-order interval-polynomial synthesis is still under investigation.
  - ECC 2003 PDF: abstract and Theorem 1 state the same two-polynomial segment theorem.
- Statement match: adapted only to each two-point segment; not an interval-family theorem.

#### Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Exactly two endpoint polynomials | no, target interval has four Kharitonov vertices and a coefficient box | theorem statement | blocker |
| Segment between the two polynomials is Hurwitz stable | yes for segment use | follows for any two polynomials inside a robustly stable interval family, but only pairwise | supplied for pairwise use |
| One common numerator for those two endpoints | yes for segment | theorem conclusion | supplied pairwise only |
| One common numerator for all four Kharitonov vertices | yes for target via Lemma 11.4 | not implied by pairwise segment theorem | open bridge |
| Gluing/Helly/topological theorem upgrading pairwise or edgewise segment numerators to a four-way common numerator | yes if using this route | no source found | open |

#### Circularity and Strength Audit
- Equivalent to target: NO.
- Stronger than target: NO. It is stronger in order but weaker in family shape.
- Independent warrant: PASS for polynomial segments; FAIL as a full interval-family settlement.

#### Use in Current Proof
- Supported obligation: pairwise/segment feasibility for any two denominators in a robustly stable interval family.
- Limitations: Four pairwise common numerators may differ. The theorem does not supply a single `c(s)` common to the four Kharitonov vertices, nor to the whole fifth-order coefficient box.
- Required next action: If pursuing a positive proof, Sketcher must create a new fifth-order "four-vertex gluing" bridge obligation; Source Theorem Scout found no source theorem for that bridge.

### Candidate D: Interval Vertex Reduction
- Name: Source Lemma 11.4, attributed to Dasgupta and Bhagwat [18].
- Exact usable statement as available: If `F = {ai(s), i = 1,2,3,4}` is the set of the four Kharitonov vertex polynomials of an interval polynomial family `K`, then there exists a fixed polynomial `b(s)` such that for every `a(s) in K`, `b(s)/a(s)` is SPR if and only if `b(s)/ai(s)` is SPR for `i = 1,2,3,4`.
- Source or derivation route: Local chapter, Section 11.6; bibliography ref. 18.
- Locator: local source around lines 1790-1817.
- Statement match: exact reduction for interval families, but not an existence theorem.

#### Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| `K` is an interval polynomial family with four Kharitonov vertices | yes | target and source notation | supplied |
| A candidate fixed numerator `b(s)` is already available or quantified | yes | not supplied by lemma | open |
| SPR convention for all denominators | yes | Definition 11.1 | supplied |

#### Circularity and Strength Audit
- Equivalent to target: NO.
- Stronger than target: NO.
- Independent warrant: PASS as a reduction.

#### Use in Current Proof
- Supported obligation: It converts the target to existence of one numerator in the intersection of four vertex SPR regions.
- Limitations: It does not prove that this four-way intersection is nonempty for `n = 5`.
- Required next action: Use only as a bridge/reduction in a future DAG or obstruction certificate.

### Candidate E: WSPR-to-SPR Perturbation and Region Characterization
- Name: Source Theorem 11.4 plus Theorem 11.5 and the Section 11.5 design procedure.
- Exact usable statement as available:
  - Theorem 11.4: Given `a(s) in H_n`, any point in the monic WSPR region `Omega^W_{1a}` can be perturbed by sufficiently small positive `epsilon` in an arbitrary monic `n`th-order direction to obtain a point in the SPR region `Omega_a`.
  - Theorem 11.5: For a fixed Hurwitz denominator and candidate numerator, membership in SPR/WSPR is equivalent to a discriminant-sequence sign-change condition for the even polynomial coming from `Re(b(jw)/a(jw))`.
  - Section 11.5 gives a gridding/design algorithm: first look for a point in the intersection of monic WSPR regions, then perturb to SPR.
- Source or derivation route: Local chapter Sections 11.3-11.5.
- Locator:
  - Theorem 11.4: local source around lines 914-1005.
  - Theorem 11.5: local source around lines 1177-1250.
  - Design procedure: local source around lines 1422-1581.
- Statement match: algorithmic/conditional; not a guaranteed existence theorem for fifth-order interval families.

#### Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| All relevant denominators are Hurwitz | yes | target robust stability and Kharitonov reading | supplied |
| A common point in `cap_i Omega^W_{1 ai}` for all four fifth-order vertices | yes for this route | not supplied | open |
| Sufficiently small perturbation that works for all four vertices simultaneously | yes | follows if a common WSPR point exists, by finite intersection and Theorem 11.4 | bridge needed but plausible |
| Exact nonemptiness certificate for fifth-order four-way WSPR or SPR intersection | yes | no source found | open |

#### Circularity and Strength Audit
- Equivalent to target: NO.
- Stronger than target: NO.
- Independent warrant: PASS for membership tests and conditional perturbation; FAIL for guaranteed fifth-order interval-family existence.

#### Use in Current Proof
- Supported obligation: Provides a possible computational or constructive route once a common WSPR/SPR point is certified.
- Limitations: Empty common WSPR does not necessarily imply no common SPR; the source's Example 11.10 demonstrates this distinction for a stable polytopic family.
- Required next action: Computation Auditor for any exact WSPR/SPR intersection certificate; Counterexample Hunter only if moving toward explicit infeasibility.

### Candidate F: Ref. 59 Fifth-Order Convex-Combination Result
- Name: "Robust strictly positive real synthesis for convex combination of the fifth-order polynomials."
- Exact usable statement as available: The local source gives only the bibliography title. Read in context with Theorem 11.10 and the ref. 62 introduction, it concerns two endpoint polynomials in a fifth-order convex combination/segment.
- Source or derivation route: Bibliography ref. 59; indirectly subsumed by the arbitrary-order polynomial-segment theorem.
- Locator: local source bibliography around lines 5138-5141; ref. 62 PDF introduction says previous results covered endpoint convex combinations up to order 6 before proving the arbitrary-order segment theorem.
- Statement match: fifth-order, but segment-shaped; not interval-family-shaped.

#### Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Two fifth-order endpoint polynomials | no, target has an interval family/four Kharitonov vertices | ref. title/context | blocker |
| Stable convex combination of the two endpoints | yes for segment result | implied by robust interval stability for each chosen pair | pairwise only |
| Common numerator for all four Kharitonov vertices | yes for target | not supplied | open |

#### Circularity and Strength Audit
- Equivalent to target: NO.
- Stronger than target: NO.
- Independent warrant: PASS only as a special segment theorem if the cited paper is obtained; not enough for the interval target.

#### Use in Current Proof
- Supported obligation: Pairwise fifth-order sanity check.
- Limitations: Does not settle four-vertex or full interval-family synthesis.
- Required next action: Treat as historical/scope evidence; do not cite as target settlement.

## High-Order/Open-Problem Passages
- Local source abstract/introduction: The chapter says the algorithm works for low-order and high-order families, but the necessary-and-sufficient existence coverage is for polynomial segments or low-order `n <= 4` interval polynomials.
- Local fourth-order discussion: After Theorems 11.8 and 11.9, the source says it does not know whether the segment-to-interval relationship extends to higher-order `n >= 5` systems.
- Local post-example discussion: The source asks whether a higher-order stable interval polynomial family always has an SPR-invariant numerator, says this is still open, reports no counterexample, and conjectures a positive answer.
- Local conclusion and ref. 62 PDF conclusion: Both say high-order interval-polynomial SPR synthesis is still under investigation after proving arbitrary-order polynomial segments and low-order interval families.

## Covers Fifth-Order Interval Polynomials?

| Candidate | Covers `n = 5`? | Covers interval families? | Settles target? | Reason |
|-----------|-----------------|---------------------------|-----------------|--------|
| Target fifth-order theorem | yes | yes | no | no independent source found |
| Low-order interval theorem | no | yes | no | stops at `n <= 4` |
| Arbitrary-order segment theorem | yes | no | no | only two-polynomial segments |
| Interval vertex reduction | yes | yes | no | equivalence/reduction, not nonempty intersection |
| WSPR/SPR characterization and algorithm | yes | conditionally | no | tests or constructs after a witness; no guaranteed witness |
| Ref. 59 fifth-order convex-combination result | yes | no | no | fifth-order segment only |

## Non-Circularity Assessment

The only statement that would directly imply the workspace target is the target theorem itself or an all-high-order interval-family theorem. No independent source was found for either. The available segment theorem is independent and usable within its stated scope, but any step upgrading pairwise/segment existence to a single numerator for the four Kharitonov vertices is exactly the missing bridge and must not be hidden inside the citation. The algorithmic WSPR/SPR machinery is independent, but witness existence for the fifth-order four-way intersection remains an open obligation.

## Recommended Next Owner

Recommended next owner: Regulator/Synthesis to choose between the two non-source branches now that no theorem shortcut is available.

Concrete dispatch options:
- Positive route: Sketcher for a fifth-order four-vertex bridge DAG, with explicit obligations for common WSPR/SPR intersection or a segment-to-interval gluing lemma.
- Obstruction route: Counterexample Hunter for a robustly stable fifth-order interval candidate whose four vertex SPR regions have empty intersection, followed by Computation Auditor for any exact infeasibility certificate.

The source-theorem audit should not be used as proof support for the target. It supports only reductions, scope boundaries, and route selection.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_packet_1.md
