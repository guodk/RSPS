# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/target_contract.md`, with active
  branch context from `STATUS.md`, rank 55
- Proof obligation: audit whether Definition 11.1 `SPR5` can be represented
  by a finite positive measure or truncated moment functional in a way that
  yields one common exact `P^5` numerator for the four fixed quintic
  Kharitonov denominators through simultaneous moment extension or recurrence
  constraints
- Candidate theorem name: Herglotz/Riesz-Herglotz/Nevanlinna positive-measure
  and truncated moment positive-real completion for same-degree quintic
  rational functions with one common numerator
- Research/query outputs: local route packets listed below and external
  locators in `Sources Checked`
- Output file: `routes/source_theorem_herglotz_moment_spr5_completion_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/source_theorem_tsystem_spr5_row_cone_1.md`
- `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- `routes/source_theorem_cauer_routh_spr5_completion_1.md`
- `routes/source_theorem_proper_position_spr5_1.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, proof candidate, or canonical decomposition was edited. The companion
activity log is `logs/source_theorem_herglotz_moment_spr5_completion_1.md`.

## Sources Checked

| Source or query | Relevant content found | Use status |
|---|---|---|
| Local Definition 11.1/11.2, `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, lines 87-103 | `P^n` is exact order, `SPR` requires `b in P^n`, `a in H^n`, and strict `Re p(j omega)>0`; `WSPR` uses `P^(n-1)` | usable target definition |
| Local Theorem 11.5 and `routes/computation_spr5_encoding_1.md` | Fixed-denominator `SPR5` is exactly `F_SPR5(t)>0` on `t>=0`, with `b0>0` normalization only after strictness | usable fixed-denominator bridge |
| Local Lemma 11.3/11.4, source lines 1792-1813 | Kharitonov robust stability reduction and fixed-numerator interval-to-four-vertex SPR reduction | usable final bridge only after common vertex numerator exists |
| Local Theorem 11.9/open passages, source lines 3262-3313 and 3453-3458 | Fourth-order interval theorem is proved; higher-order interval-family synthesis is explicitly open/conjectural | scope boundary |
| Bhattacharyya-Bhowmik-Kumar, "Herglotz's representation and Caratheodory's approximation", arXiv `https://arxiv.org/abs/2311.15568`, ar5iv lines 17-24 and 71-75 | Modern locator for the classical disk Herglotz representation by positive Borel measures for holomorphic functions with nonnegative real part | usable one-function representation |
| Luger-Nedic, "An integral representation for Herglotz-Nevanlinna functions in several variables", arXiv `https://arxiv.org/abs/1705.10562`, DOI `10.1016/j.jmaa.2018.11.072` | Records the Herglotz-Nevanlinna/Pick representation framework; the one-variable specialization is the standard upper-half-plane formula | usable one-function representation |
| Agler-Tully-Doyle-Young, "Nevanlinna representations in several variables", JFA 270 (2016), open-access ScienceDirect locator `https://www.sciencedirect.com/science/article/pii/S0022123616000513` | States the classical positive-measure Cauchy-transform viewpoint for Pick functions as the one-variable base case | source context |
| Caratheodory-Toeplitz extension problem locator `https://encyclopediaofmath.org/wiki/Carath%C3%A9odory-Toeplitz_extension_problem` and references there to Foias-Frazho and Gohberg-Goldberg-Kaashoek | Truncated trigonometric moment/Caratheodory coefficient solvability is Toeplitz positive semidefiniteness; strict positive boundary Wiener extension uses Toeplitz positive definiteness | usable standard theorem locator, not target-matching |
| Byrnes-Landau-Lindquist rational covariance extension locator `https://econpapers.repec.org/bookchap/sprsprchp/978-1-4612-2012-1_5f13.htm` and SIAM Review reference page `https://epubs.siam.org/doi/10.1137/S0036144501392194` | Rational covariance extension parameterizes positive-real rational functions with a specified Laurent/covariance window and degree data | useful context, wrong quantifier shape |
| Curto-Fialkow, "Truncated K-moment problems in several variables", arXiv `https://arxiv.org/abs/math/0507067` | Moment matrix positivity plus rank-preserving/localizing extensions give representing measures in truncated K-moment settings | usable moment-extension context, not simultaneous common-numerator theorem |
| Focused searches: `Herglotz positive real fixed denominator common numerator moment completion`, `rational positive real Herglotz representation denominator numerator recurrence`, `truncated moment simultaneous positive real completion four denominators`, `rational covariance extension common numerator fixed denominators` | Found one-function, one-denominator, trigonometric moment, covariance-extension, and fixed-instance material; no theorem with four fixed quintic denominators and one common numerator conclusion | no usable common-completion source found |

## Theorem Candidate

### Candidate A: Riesz-Herglotz Representation On The Disk
- Name: Riesz-Herglotz representation for Caratheodory functions.
- Exact usable statement:

  Let `F` be holomorphic on the unit disk and satisfy `Re F(z) >= 0`. Then
  there is a finite positive Borel measure `sigma` on the unit circle and a
  real constant `gamma` such that

  ```text
  F(z) = i gamma + integral_T ((zeta + z)/(zeta - z)) d sigma(zeta).
  ```

  The measure is unique in the scalar disk case. The Taylor coefficients of
  `F` are the trigonometric moments of `sigma`:

  ```text
  F(z) = i gamma + sigma(T) + 2 sum_{k>=1} c_k z^k,
  c_k = integral_T conjugate(zeta)^k d sigma(zeta).
  ```

  If `F` is rational and extends continuously to the unit circle with
  `Re F(e^{i theta}) > 0`, then its representing measure has an absolutely
  continuous part with positive rational density on the circle; this is a
  strictness/regularity specialization, not part of the bare nonnegative
  theorem.
- Source or derivation route:
  Classical Herglotz/Riesz theorem; modern locator in
  Bhattacharyya-Bhowmik-Kumar arXiv `2311.15568`.
- Locator:
  `https://arxiv.org/abs/2311.15568`; ar5iv lines 17-24 and 71-75.
- Statement match: adapted. It represents one transformed positive-real
  rational function. It does not fix a denominator or couple four denominators
  through one numerator.

### Candidate B: Nevanlinna/Herglotz Representation On The Upper Half-Plane
- Name: Herglotz-Nevanlinna/Pick representation.
- Exact usable statement:

  Let `h` be analytic on the upper half-plane and satisfy `Im h(z) >= 0`.
  Then there are `alpha in R`, `beta >= 0`, and a positive Borel measure
  `nu` on `R` satisfying the standard growth condition such that

  ```text
  h(z) = alpha + beta z
       + integral_R (1/(lambda - z) - lambda/(1 + lambda^2)) d nu(lambda).
  ```

  Equivalently, after absorbing the weight into a finite measure, one often
  writes the kernel in the form `(1 + lambda z)/(lambda - z)`.

  For a right-half-plane positive-real function `p`, the transform

  ```text
  h(z) = i p(-i z)
  ```

  is a Herglotz-Nevanlinna function on the upper half-plane.
- Source or derivation route:
  Classical Nevanlinna representation; modern locators in Luger-Nedic and
  Agler-Tully-Doyle-Young.
- Locator:
  `https://arxiv.org/abs/1705.10562`;
  `https://www.sciencedirect.com/science/article/pii/S0022123616000513`.
- Statement match: adapted. It is a one-function representation. For rational
  strict `SPR5` functions with nonreal Hurwitz poles, the representing measure
  need not be finite atomic on the real line; the positive density is a
  boundary-density object. The theorem does not encode one common numerator.

### Candidate C: Truncated Trigonometric Moment / Caratheodory-Toeplitz
- Name: Caratheodory-Toeplitz coefficient and trigonometric moment theorem.
- Exact usable statement:

  Given complex numbers `c_0,...,c_p` with `c_-k=conj(c_k)`, there is a
  finite positive measure `sigma` on the unit circle with these Fourier
  coefficients through order `p` if and only if the Toeplitz matrix

  ```text
  T_p = (c_{j-k})_{0<=j,k<=p}
  ```

  is positive semidefinite. The corresponding Caratheodory function has
  Taylor expansion

  ```text
  F(z) = i gamma + c_0 + 2 c_1 z + ... + 2 c_p z^p + O(z^(p+1)).
  ```

  In the strict Wiener-algebra boundary-density variant, positive definite
  Toeplitz data give strictly positive circle densities and infinitely many
  extensions.
- Source or derivation route:
  Classical Caratheodory-Toeplitz theorem; online locator above with standard
  references to Foias-Frazho and Gohberg-Goldberg-Kaashoek.
- Locator:
  `https://encyclopediaofmath.org/wiki/Carath%C3%A9odory-Toeplitz_extension_problem`.
- Statement match: adapted. It gives moment feasibility for one finite
  moment window. It does not impose a prescribed quintic denominator and does
  not prove nonemptiness after four denominator-dependent common-numerator
  linear equations are added.

### Candidate D: Hamburger/Stieltjes Moment Theorems
- Name: truncated Hamburger and Stieltjes moment representation.
- Exact usable statement:

  In one real variable, a finite sequence is a truncated Hamburger moment
  sequence precisely when the associated Hankel moment matrix has the required
  positive semidefinite extension conditions; for support in `[0,infty)`,
  Stieltjes conditions add shifted Hankel/localizing positivity. Flat or
  rank-preserving extensions yield finitely atomic representing measures.

  A rational Stieltjes transform of a positive measure is a special Pick
  function. In the purely rational finite-atomic case its poles lie on the
  support line and residues have the corresponding positivity signs.
- Source or derivation route:
  Classical Hamburger/Stieltjes moment theory, with modern truncated K-moment
  locator in Curto-Fialkow arXiv `math/0507067`.
- Locator:
  `https://arxiv.org/abs/math/0507067`.
- Statement match: not target-matching. Stieltjes subclasses impose real
  support and pole restrictions. A generic Hurwitz quintic denominator may
  have nonreal left-half-plane roots, so robust Hurwitz `SPR5` is not a
  Stieltjes rational subclass. Hamburger/Stieltjes moment extensions are also
  one-sequence existence theorems, not four-denominator common-projection
  theorems.

### Candidate E: Rational Covariance Extension / Positive Rational Extension
- Name: rational covariance extension problem.
- Exact usable statement:

  Given a positive covariance/Laurent window and degree data, rational
  covariance extension theory parameterizes rational strictly positive-real
  extensions of bounded degree, often by a Schur polynomial or spectral-zero
  parameter, with existence and uniqueness/well-posedness statements in the
  standard setting.
- Source or derivation route:
  Byrnes-Georgiou-Lindquist/Byrnes-Landau-Lindquist rational covariance
  extension literature.
- Locator:
  `https://econpapers.repec.org/bookchap/sprsprchp/978-1-4612-2012-1_5f13.htm`;
  `https://epubs.siam.org/doi/10.1137/S0036144501392194`.
- Statement match: wrong shape for this target. The source problem fixes a
  moment/covariance window and parameterizes one positive-real rational
  extension. It does not start from four fixed continuous-time quintic
  denominators and prove that their numerator projections intersect.

### Candidate F: Simultaneous Herglotz-Moment Completion Needed Here
- Name: simultaneous positive-measure/moment completion for four fixed
  `SPR5` denominators and one common numerator.
- Exact usable statement needed:

  ```text
  Let k_1,...,k_4 be the four monic quintic Kharitonov vertices of a
  robustly Hurwitz stable fifth-order interval family. After the Cayley
  transform s=(1+z)/(1-z), write

    A_i(z) = (1-z)^5 k_i((1+z)/(1-z)).

  Then there exist positive trigonometric moment functionals, or positive
  Borel measures sigma_i on the unit circle, and one real polynomial B(z)
  of degree at most five with B(1)>0, such that

    F_i(z) = B(z)/A_i(z)

  is the Caratheodory transform of sigma_i for every i, has strict positive
  real part on the unit circle, and the inverse Cayley transform of B is one
  real exact-order-five polynomial b(s) satisfying Definition 11.1 for all
  k_i.

  Equivalently, the denominator recurrence constraints from the four A_i,
  together with the equations identifying the same numerator projection B,
  always have a strictly positive moment solution under robust Hurwitz
  interval data.
  ```

- Source or derivation route:
  unavailable. No Herglotz, Caratheodory-Toeplitz, truncated moment,
  Stieltjes, rational covariance extension, or local source theorem found in
  this audit proves this simultaneous nonempty moment region.
- Locator:
  none found. The local source chapter instead marks the higher-order
  interval-family synthesis problem as open/conjectural.
- Statement match: unavailable and near target-equivalent after the accepted
  fixed-numerator Kharitonov reduction.

## Denominator-Recurrence Audit

For one fixed vertex, the Cayley transform gives

```text
A_i(z) = sum_{r=0}^5 A_{i,r} z^r,
B(z)   = sum_{m=0}^5 B_m z^m,
F_i(z) = B(z)/A_i(z) = sum_{m>=0} g_{i,m} z^m.
```

Because `A_i` has no zeros in the closed disk when `k_i` is Hurwitz, the
fixed-denominator recurrence is

```text
B_m = sum_{r=0}^{min(5,m)} A_{i,r} g_{i,m-r},       0 <= m <= 5,
0   = sum_{r=0}^5 A_{i,r} g_{i,m-r},                m >= 6.
```

The Riesz-Herglotz theorem identifies the coefficients `g_{i,m}` with
trigonometric moments of a positive measure, up to the conventional factor
`2` for nonzero Fourier modes and a possible imaginary constant. Since the
target polynomials have real coefficients, a usable moment packet would also
need the conjugation-symmetry bridge that makes the relevant moments real.

For a single denominator, these equations are a representation or membership
encoding. For four denominators, the common numerator requirement is the
additional set of equations

```text
sum_r A_{1,r} g_{1,m-r}
 = sum_r A_{2,r} g_{2,m-r}
 = sum_r A_{3,r} g_{3,m-r}
 = sum_r A_{4,r} g_{4,m-r},        0 <= m <= 5,
```

with each moment sequence positive and each tail satisfying its own recurrence.
If one tries to use a single common moment sequence instead of four
vertex-dependent measures, the equations become even stronger:
`A_i(z) F(z)` must have the same degree-five truncation for all `i`. No source
or local packet shows that robust Hurwitz interval data imply either version
is feasible.

Thus the recurrence constraints can be written exactly, but coupling them
through one common numerator projection is the load-bearing missing theorem.
It is not a consequence of Herglotz representation, Toeplitz moment
positivity, or rational covariance extension by itself.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family with accepted coefficient order | yes | `problem_5th_interval_family.md`; `sketch/target_contract.md` | supplied |
| Robust Hurwitz stability of the interval family | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices are Hurwitz | yes | local Lemma 11.3; accepted reading | supplied under robust stability |
| Exact numerator class `b in P^5` | yes | local Definition 11.1; target contract | supplied |
| No hidden monic numerator restriction | yes | Definition 11.1; computation audit | supplied |
| Strict all-frequency boundary positivity | yes | Definition 11.1; `F_SPR5(t)>0` encoding | supplied as requirement, open for any constructed moment solution |
| Cayley transform preserves real coefficients and exact degree | yes for disk moment use | elementary transform; must record `B(1)>0` as `b0>0` | bridge needed in any proof attempt |
| Riesz-Herglotz positive measure represents each transformed ratio | yes for one fixed ratio | classical theorem | supported for one function |
| Moment measure has strict positive boundary density | yes for Definition 11.1 strictness | not supplied by bare Herglotz theorem; follows only after `F_SPR5>0` or an explicit margin | open strictness bridge |
| Truncated Toeplitz/Hankel positivity gives a positive measure | useful | Caratheodory-Toeplitz and moment sources | supported for one sequence |
| Fixed denominator recurrence determines a rational ratio | yes | recurrence displayed above | supported as encoding |
| Four denominator recurrences have one common numerator projection | yes for this branch | no source found | open core blocker |
| Robust Hurwitz data imply nonempty simultaneous moment region | yes for positive route | no source found; local chapter says higher-order interval synthesis is open | open near-target blocker |
| Stieltjes support/pole assumptions hold for generic Hurwitz quintics | no | robust Hurwitz allows nonreal poles | rejected as universal route |
| Common moment functional/storage object is target-equivalent or stronger | yes if imposed | not a target hypothesis | must not be assumed |
| Fixed vertex numerator transfers to whole interval family | yes after common `b` exists | local Lemma 11.4 | supported conditional |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Definition 11.1 exact `P^5`, real coefficients, no monic numerator | local source and target contract | supported |
| Fixed-denominator `SPR5` iff `F_SPR5(t)>0` on `[0,infty)` | `routes/computation_spr5_encoding_1.md`; local Theorem 11.5 | supported |
| Strictness at `t=0` | `F_i(0)=a_{i5} b5`; Hurwitz gives `a_{i5}>0` | open until constructed `b5>0` or margin is supplied |
| Strictness at infinity | exact `P^5` SPR forces `b0>0`; normalized chart may set `b0=1` only after this | supported as chart, open for any unnormalized construction |
| Cayley transform from right half-plane SPR to disk Caratheodory function | standard conformal transform | bridge must be recorded in proof text |
| Riesz-Herglotz representation for one transformed ratio | classical theorem | supported |
| Nevanlinna upper-half-plane representation for one transformed ratio | classical theorem | supported |
| Truncated trigonometric moment Toeplitz criterion | Caratheodory-Toeplitz theorem | supported for one moment sequence |
| Hamburger/Stieltjes moment extension | classical/truncated moment sources | supported for their own support sets, not generic `SPR5` denominators |
| Fixed denominator recurrence from moments to numerator | algebraic coefficient comparison | supported as encoding |
| Common numerator projection across four recurrences | no source or proof found | open blocker |
| Simultaneous moment feasibility from robust Hurwitz Kharitonov data | no source found; near-equivalent to target | open local-derivation blocker |
| One free positive-real function or free denominator solves target | not implied | rejected |
| Fixed-denominator membership, separate moment tests, or separate measures solve target | not implied without common projection proof | rejected |
| Common KYP/storage, WSPR-only, low-order, or non-strict boundary representation solves target | excluded by target contract and prior packets | rejected |
| One common vertex numerator implies full interval-family numerator | local Lemma 11.4 | supported conditional |

## Circularity and Strength Audit
- Equivalent to target:
  - Riesz-Herglotz, Nevanlinna, Caratheodory-Toeplitz, and truncated moment
    representation theorems: NO. They represent or complete one positive
    function or one moment sequence.
  - A theorem asserting that every robustly Hurwitz quintic Kharitonov
    quadruple has a feasible simultaneous moment region with one common
    exact `P^5` numerator: YES/near-YES after the accepted vertex reduction
    and the Cayley/`F_SPR5` bridges.
- Stronger than target:
  - YES if the route requires one common measure, one common covariance
    window, a Stieltjes subclass, finite atomicity, a common KYP/storage
    object, numerator monicity, or WSPR as a terminal substitute.
  - NO for using separate vertex-dependent measures merely as encodings of
    the four fixed-denominator SPR regions.
- Independent warrant:
  - PASS for the one-function Herglotz/Nevanlinna representation theorems.
  - PASS for one-sequence Toeplitz/Hankel moment criteria.
  - FAIL/UNCLEAR for the simultaneous four-denominator common-numerator
    completion theorem; no independent source or derivation route is recorded.

## Equivalence Smoke Tests
- Exact-match:
  The sourced representation and moment theorems are not the target. The
  missing simultaneous moment completion theorem becomes the reduced target
  once Lemma 11.4 is applied.
- Reformulation:
  Expanding `Re[b(j omega)/k_i(j omega)]>0` gives `F_i(t)>0`. Herglotz
  moments and recurrences repackage the same fixed-denominator inequalities;
  they do not create a common numerator.
- Parameter:
  Rational covariance extension parameters or Schur/spectral-zero choices
  select one positive-real extension from moment data. Choosing parameters so
  that four fixed denominator projections share one numerator is a new
  quantified feasibility problem.
- Extremal-domain:
  Bare Herglotz and moment positivity are non-strict or interior statements.
  Definition 11.1 needs strict boundary positivity for every real frequency,
  including `t=0` and infinity.
- Rigidity:
  No uniqueness theorem forces four fixed-denominator Herglotz measures or
  recurrences to yield the same numerator projection.
- Boundary:
  Degenerate interval boxes are allowed; any simultaneous theorem would have
  to handle coincident vertices without generic distinctness assumptions.
- Strength:
  Stieltjes, finite-atomic, common-measure, monic, common-storage, or WSPR-only
  restrictions are stronger or different from the accepted target.
- Source-dependence:
  The local chapter explicitly marks higher-order interval-family robust SPR
  synthesis as open/conjectural. A Herglotz-moment citation cannot override
  that without the exact simultaneous common-numerator theorem.

## Use in Current Proof
- Supported obligation:
  - For a supplied strict `SPR5` ratio, Herglotz/Riesz-Herglotz/Nevanlinna
    theory gives a positive-measure representation after the correct
    half-plane transform.
  - For one fixed denominator, moment coefficients and denominator recurrence
    give a valid encoding of the numerator and of rationality.
  - Truncated Toeplitz/Hankel positivity can be used as a certificate format
    for one moment sequence, and rational covariance extension can be used as
    context for one positive-real extension problem.
- Limitations:
  - These sources do not prove that four robustly Hurwitz quintic Kharitonov
    denominators have one common exact `P^5` numerator.
  - Fixed-denominator moment tests, one free positive-real function, one free
    denominator, common-storage KYP, low-order interval theorems, WSPR-only
    lifts without an exact `P^5` bridge, Stieltjes subclasses, finite atomic
    representations, and non-strict boundary Herglotz statements are not
    enough.
  - Infeasibility of a proposed moment subclass is not a target obstruction
    unless it is proved equivalent to no common Definition 11.1 numerator.
- Required next action:
  - Do not dispatch Generator or Verifier on a proof citing only
    Herglotz/Nevanlinna/moment representation.
  - If this route is kept, Sketcher must first isolate a new local lemma:
    the exact simultaneous moment-completion/common-projection statement,
    including Cayley degree bridges, real-coefficient symmetry, strict margins
    at `t=0` and infinity, and the final fixed-numerator Kharitonov bridge.
    That lemma is the core positive theorem and should not be treated as an
    external source theorem.
  - Since this is the rank-6 route after the prior Synthesis 5 branches have
    also returned no terminal theorem or certificate, the operational next
    owner should be Regulator for `routes/regulator_after_synthesis_5_1.md`
    unless the Orchestrator deliberately opens a new local-derivation branch.

## Classification

`needs-local-derivation`

The Herglotz, Nevanlinna, Riesz-Herglotz, Caratheodory-Toeplitz, and
truncated moment components are valid one-function or one-sequence
representation theorems. The load-bearing claim needed here is the
simultaneous nonemptiness of a four-denominator moment region whose projection
is one common real exact-order-five numerator. No independent source for that
claim was found, and after the standard bridges it is the original common
numerator problem in moment language.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_herglotz_moment_spr5_completion_1.md
