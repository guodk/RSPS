# Source Theorem Package: WSPR-Region-First Route

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/source-theorem-scout.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_packet_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/hb_slot_to_numerator_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/wspr_algorithm_failure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_local_papers_route_impact_1.md`
- `/home/gdk/guodk/RSPR/workspace/papers/YW2001j.pdf`, for Anderson/Yu-Wang 2001 scope context only.

No subagents were spawned. No `proof.tex`, `STATUS.md`, prompt, sketch,
lemma, or `/home/gdk/guodk/RSPR/workspace` file was edited.

## Theorem Candidate A: One-Denominator Monic WSPR Region

- Name: Definition 11.2/11.4 and Theorem 11.2, monic WSPR region for one Hurwitz denominator.
- Exact usable statement:
  Let `a(s) in H^n`. WSPR is the class of ratios `p(s)=b(s)/a(s)` with
  numerator `b(s) in P^{n-1}` and strict inequality
  `Re[p(j omega)] > 0` for every real `omega`. The WSPR region `Omega^W_a`
  is the coefficient set of all such `P^{n-1}` numerators. The monic WSPR
  slice `Omega^W_{1a}` consists of coefficient tuples
  `(x_1,...,x_{n-1})` for
  `b(s)=s^{n-1}+x_1 s^{n-2}+...+x_{n-1}` with `b(s)/a(s)` WSPR.
  For every `a(s) in H^n`, `Omega^W_{1a}` is nonempty, bounded, and convex
  in `R^{n-1}`.
- Quintic specialization:
  For one monic Hurwitz quintic denominator, the monic WSPR numerator class is
  `c(s)=s^4+x_1 s^3+x_2 s^2+x_3 s+x_4`, and
  `Omega^W_{1a} subset R^4`.
- Source or derivation route:
  Directly sourced from Definition 11.2, Definition 11.4, the monic-region
  notation, and Theorem 11.2 of the local chapter.
- Locator:
  - Definition 11.2 WSPR numerator class `P^{n-1}` and strict real-part condition: source lines 101-103.
  - Definition 11.4 WSPR region notation `Omega^W_a`: source lines 123-133.
  - Monic WSPR slice `Omega^W_{1a}`: source lines 193-239.
  - Theorem 11.2 statement: source lines 540-541.
  - Nonemptiness, convexity, boundedness proof locators: source lines 617-623 and 734-746.
  - Scope warning: `Omega^W_{1a}` is not open, while `Omega^W_a` as a cone is unbounded; source lines 757-769.
- Statement match: exact for one denominator; directly specialized to `n=5`.

### Candidate A Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Fixed denominator `a(s) in H^n` | yes | target robust Hurwitz hypothesis for every denominator; Kharitonov vertices via prior packets | supplied for each denominator/vertex |
| WSPR numerator has exact class `P^{n-1}` | yes | Definition 11.2, source lines 101-103 | usable |
| Monic WSPR slice is used, not the full cone | yes | source lines 193-239 | usable |
| Strict positive real part on all real frequencies | yes | Definition 11.2 | usable |
| Nonempty/bounded/convex only for one denominator | yes | Theorem 11.2 | usable, but one-denominator only |

### Candidate A Use

Candidate A supports WSPR-region-first as a bounded convex search/design
object for each Hurwitz denominator. It does not give a common point for four
quintic Kharitonov vertices.

## Theorem Candidate B: Finite Common WSPR Point to One Common Exact `P^5` SPR Numerator

- Name: finite-family WSPR-to-SPR perturbation bridge.
- Exact usable statement:
  Let `a_1(s),...,a_m(s)` be a finite family of monic Hurwitz quintics. Suppose
  one tuple `x=(x_1,x_2,x_3,x_4)` lies in
  `cap_i Omega^W_{1 a_i}`. Equivalently,
  `c(s)=s^4+x_1s^3+x_2s^2+x_3s+x_4` satisfies
  `c(s)/a_i(s) in WSPR` for every `i`.

  Choose one fixed monic quintic direction
  `alpha(s)=s^5+alpha_1s^4+...+alpha_5`; in applications one may take
  `alpha(s)=s^5`. For each denominator, Theorem 11.4 gives a positive
  allowance `delta_i>0` such that, for every `0 < epsilon < delta_i`,
  the perturbed numerator

  ```text
  b_epsilon(s) = c(s) + epsilon alpha(s)
  ```

  lies in the SPR region `Omega_{a_i}`. Since the family is finite,
  `epsilon_* = min_i delta_i > 0`. Thus any
  `0 < epsilon < epsilon_*` gives one common exact fifth-order real numerator
  `b_epsilon(s) in P^5` such that `b_epsilon(s)/a_i(s)` is SPR for all `i`.
  With `alpha(s)=s^5`, this is
  `b_epsilon(s)=epsilon s^5+s^4+x_1s^3+x_2s^2+x_3s+x_4`.
- Strictness:
  The input must be strict WSPR membership for every denominator, not a sampled
  or boundary numerical witness. The output is strict Definition 11.1 SPR
  membership for every denominator. The finite minimum is over positive
  one-denominator perturbation allowances; it is not a limit or closure
  argument.
- Source or derivation route:
  The one-denominator perturbation is Theorem 11.4. Section 11.5 applies the
  same idea to a finite family by first finding a point in the intersection of
  monic WSPR regions and then taking a sufficiently small `epsilon` so the
  perturbed coefficient vector lies in the intersection of SPR regions.
- Locator:
  - Theorem 11.4 statement and proof: source lines 914-1005.
  - Section 11.5 problem setup and WSPR-first design rationale: source lines 1422-1457.
  - Finite-family common WSPR intersection condition and bounded convex intersection: source lines 1478-1490.
  - Design procedure Steps 1-4, especially the common perturbation step: source lines 1534-1579.
  - Statement that the next sections guarantee existence only for low-order interval families or arbitrary-order two-polynomial convex combinations: source lines 1581-1585.
- Statement match: adapted/source-backed conditional bridge.

### Candidate B Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Finite family of Hurwitz quintic denominators | yes | four Kharitonov vertices under robust stability | supplied conditionally by target and vertex packages |
| One common monic quartic WSPR numerator | yes | `cap_i Omega^W_{1a_i} != empty` | open core obligation |
| Strict WSPR certificates for all real frequencies | yes | must come with the common point | open until a seed is proved |
| One common perturbation direction | yes | choose `alpha(s)=s^5` or any fixed monic quintic direction | supplied once chosen |
| Positive one-denominator perturbation allowances | yes | Theorem 11.4 | supplied after WSPR seed |
| Finite minimum `epsilon_* > 0` | yes | finite family plus positive allowances; Section 11.5 Step 4 supports common `epsilon` | usable conditional bridge |
| Exact-order terminal numerator `P^5` | yes | Definition 11.1 and leading coefficient `epsilon > 0` | supplied by perturbation |

### Candidate B Use

Candidate B is usable after, and only after, a common strict WSPR point is
proved for the finite family in question. For the target interval problem, the
finite family is the four Kharitonov vertices; after Candidate B supplies a
common `P^5` numerator for those four vertices, the fixed-numerator
Kharitonov SPR bridge transfers it to the whole interval family.

## Theorem Candidate C: Low-Order/Fourth-Order Interval Theorem and Anderson Claim Repair

- Name: low-order interval robust SPR synthesis; Anderson fourth-order claim.
- Exact usable statement in the source:
  The chapter states that its derived conditions are necessary and sufficient
  for robust SPR design of polynomial segments or low-order `n <= 4` interval
  polynomials. For interval families, the source has an earlier low-order
  theorem for `n <= 3` Kharitonov vertex families and then proves the
  fourth-order interval case. The fourth-order theorem says: if
  `F={a_i(s), i=1,2,3,4}` is the set of the four Kharitonov vertex polynomials
  of a fourth-order stable interval polynomial family `K`, then there exists a
  fixed polynomial `b(s)` such that `b(s)/a(s)` is strictly positive real for
  every `a(s) in K`.
- Anderson claim repair:
  The source identifies the fourth-order interval result as a rigorous proof of
  Anderson's claim. Lemma 11.15 supplies the key nonempty four-region
  intersection for fourth-order Kharitonov vertices; Theorem 11.9 completes the
  interval-family statement. The local PDF `YW2001j.pdf` has the title
  "Anderson's Claim on Fourth-Order SPR Synthesis is True" and its abstract
  states the same fourth-order stable interval-polynomial scope.
- Locator:
  - Chapter abstract/intro low-order scope: source lines 25-33 and 73-82.
  - Section 11.6 says the conditions are necessary and sufficient for low-order `(n <= 4)` polynomial segments or interval polynomials: source lines 1722-1726.
  - The `n <= 3` interval vertex WSPR theorem: source lines 2343-2362.
  - Fourth-order setup gives a positive answer for fourth-order stable interval families and segments: source lines 2386-2395.
  - Lemma 11.15 role in proving Anderson's claim: source lines 2749-2755.
  - Theorem 11.9 fourth-order interval statement: source lines 3262-3275.
  - Vertex-to-interval use after Theorem 11.9: source lines 3286-3292.
  - Higher-order warning: source lines 3310-3312 state the analogous higher-order `n >= 5` result is not known and is under investigation.
  - Bibliography item for Yu-Wang 2001 Anderson paper: source line 5134.
- Statement match: exact for `n <= 4` low-order scope; unavailable for `n=5`.

### Candidate C Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Order at most four | no for target, which is order five | source low-order theorem | blocker for direct use |
| Fourth-order interval family robustly/stably Hurwitz | no for target order | Theorem 11.9 setup | out of scope |
| Fixed numerator for every member of a fourth-order interval family | analogous only | Theorem 11.9 | usable only as low-order boundary |
| Extension from fourth to fifth order | yes if used for target | source lines 3310-3312 deny known extension | open |

### Candidate C Use

Candidate C is usable as scope and route-history evidence: the fourth-order
claim is repaired, and the low-order boundary is genuine. It must not be cited
as proving the fifth-order interval target. The source explicitly separates the
`n=5` case as the first higher-order interval case not settled by the low-order
theorem.

## Route Impact

- WSPR-region-first should remain active as a route design. The source gives a
  bounded convex monic WSPR region for each Hurwitz denominator and an
  explicit finite-family design pattern: find a common monic WSPR point, then
  use a small common perturbation to obtain an exact `P^5` SPR numerator.
- Direct SPR coefficient-positive sector arguments should be downgraded to
  local sufficient certificates only. A coefficientwise positive `SPR5`
  polynomial or cell certificate can prove a selected local box or selected
  numerator works, but the source does not make that sector a universal
  fifth-order interval theorem.
- The common WSPR intersection remains the open core obligation. For the
  quintic interval target this means proving, deriving, or exactly certifying
  a common point in the four monic WSPR regions of the Kharitonov vertices.
  Candidate A gives each region's one-denominator geometry; Candidate B lifts
  a finite common point; neither supplies universal four-way nonemptiness.
- The local packet `wspr_algorithm_failure_1.md` is positive local evidence
  for the WSPR encoding near one controlled endpoint box, not a universal
  theorem for all robustly Hurwitz fifth-order interval families.

## Circularity Audit

- Equivalent to target: a universal theorem that every robustly Hurwitz monic
  quintic interval family has nonempty four-way Kharitonov-vertex
  `cap_i Omega^W_{1k_i}` is not literally the target, because the target asks
  for a common exact `P^5` SPR numerator, not a quartic WSPR seed. However,
  combined with Candidate B and the fixed-numerator Kharitonov bridge, it would
  prove the target. It is therefore near-target and load-bearing.
- Stronger than target: yes as a method. Common WSPR is a sufficient route to
  common SPR, but it is not necessary in general; the source's Example 11.10
  shows a robust polytopic family with empty common monic WSPR intersection
  while a common SPR numerator exists, so WSPR failure alone is not a target
  obstruction.
- Independent warrant: fail/unclear for universal quintic interval families.
  The source guarantees common WSPR/SPR existence for low-order interval
  families and arbitrary-order two-polynomial convex combinations, not for
  fifth-order interval boxes. The chapter says the higher-order interval
  problem is open/conjectural at source lines 3310-3312, 3453-3458, and
  4932-4934.
- Required next action:
  Treat universal four-way WSPR nonemptiness as an open theorem obligation.
  It needs an independent source, a specialist-owned local derivation, or an
  exact computation/certificate route. It should not be hidden inside
  "WSPR-region-first" terminology or inferred from one-denominator convexity.

## Classification

`usable-conditional`

Candidate A is usable as one-denominator WSPR geometry. Candidate B is usable
as a conditional finite-family lift once a common strict WSPR point is supplied.
Candidate C is usable as low-order scope evidence and as a warning that the
source does not prove `n=5`. The missing universal four-way quintic WSPR
intersection remains unsourced and open.

SOURCE_THEOREM_SCOUT_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/source_theorem_wspr_region_first_1.md
