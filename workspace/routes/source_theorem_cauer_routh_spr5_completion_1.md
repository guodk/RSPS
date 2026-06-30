# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/target_contract.md`, with active branch
  context from `STATUS.md`, rank 51
- Proof obligation: audit whether Cauer, Routh, continued-fraction, Brune, or
  positive-real ladder criteria give a non-circular source theorem that
  synthesizes one common exact `P^5` numerator for the four quintic
  Kharitonov denominators through shared positive ladder parameters or
  Routh/Cauer ratios
- Candidate theorem name: Cauer/Routh/continued-fraction/Brune positive-real
  completion for same-degree quintic rational functions with one shared
  numerator over four fixed denominators
- Research/query outputs: local route packets, local source chapter, and
  external locators listed below
- Output file: `routes/source_theorem_cauer_routh_spr5_completion_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`
- `routes/source_theorem_tsystem_spr5_row_cone_1.md`
- `routes/synthesis_5.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- external search locators listed in `Sources Checked`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, proof candidate, or canonical decomposition was edited. The companion
activity log is `logs/source_theorem_cauer_routh_spr5_completion_1.md`.

## Sources Checked

| Source or query | Relevant content found | Use status |
|---|---|---|
| Local Definition 11.1, `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, lines 87-103 | Accepted SPR convention: `b in P^n`, `a in H^n`, and strict imaginary-axis real-part positivity; WSPR uses `P^{n-1}` | usable definition source |
| Local Theorem 11.5, lines 1177-1243 | Fixed-denominator SPR/WSPR is equivalent to strict positivity of the even-frequency polynomial and a discrimination-sequence test | usable fixed-denominator criterion |
| Local Lemma 11.3 and Lemma 11.4, lines 1792-1813 | Kharitonov robust stability reduction and fixed-numerator interval-to-four-vertex SPR reduction | usable final bridge after a common vertex numerator exists |
| Local Theorem 11.9 and open passage, lines 3262-3292 and 3448-3458 | Fourth-order interval result is proved; higher-order interval synthesis is stated as open/conjectural | scope boundary |
| `routes/computation_spr5_encoding_1.md` | Exact quintic `F_SPR5(t)`, `b0>0` normalization audit, strictness certificate formats, Hurwitz checklist | usable fixed-denominator algebra |
| `routes/source_theorem_pr_interpolation_hb_slots_1.md` | PR interpolation sources give one free interpolant or fixed-denominator tests, not one common numerator for four denominators | scope boundary |
| `routes/source_theorem_kyp_order5_1.md` | Strict KYP gives a fixed-family formulation with one common `b` and separate vertex certificates, but no universal feasibility theorem | scope boundary |
| `routes/source_theorem_bezoutian_oscillatory_spr5_1.md` | Fixed-denominator Bezoutian/Hermite criteria are encodings only; no four-cone completion theorem found | scope boundary |
| `routes/direct_hb_two_quadratic_spr5_audit_1.md` | Full `P^5` two-quadratic steering has exact local witnesses but no universal endpoint or HB-slot rule | computation context |
| D. D. Siljak, "New algebraic criteria for positive realness", J. Franklin Inst. 291 (1971), 109-120, DOI `10.1016/0016-0032(71)90014-7` | Routh-Hurwitz-style algebraic criteria for positive realness of fixed real rational functions and matrices | usable fixed-function testing source, not synthesis existence |
| Brune, "Synthesis of a finite two-terminal network whose driving-point impedance is a prescribed function of frequency", J. Math. Phys. 10 (1931), 191-236; bibliographic locator `https://books.google.com/books/about/Synthesis_of_a_Finite_Two_terminal_Netwo.html?id=0tCSmgEACAAJ` and MIT thesis locator from search results | Classical Brune realization: rational positive-real immittance is realizable by a finite passive one-port with transformers/couplings | usable fixed-function realization source, not common-numerator theorem |
| Nokia Bell Labs "Introduction to Formal Realizability Theory II", `https://www.nokia.com/bell-labs/publications-and-media/publications/introduction-to-formal-realizability-theory-ii/` | States a matrix positive-real passive-network realization theorem as a direct generalization of Brune's process | usable realization context only |
| Weinberg, *Network Analysis and Synthesis* locator `https://dokumen.pub/network-analysis-and-synthesis.html`, especially Cauer/Brune sections around Cauer expansions and Brune procedure | Cauer continued fractions synthesize special ladder classes; Brune procedure realizes a given positive-real function by element extraction | source context; fixed-function only |
| Focused searches: `positive real Cauer continued fraction theorem passive network synthesis`, `Brune theorem positive real rational function passive network synthesis`, `Routh Hurwitz positive real function criterion theorem`, `Cauer Routh common numerator interval positive real ladder` | Found fixed-function PR tests/realizations and special ladder forms; no theorem found with four fixed denominators and one shared numerator/ladders | no usable common-completion theorem |

## Theorem Candidate

### Candidate A: Fixed-Denominator Routh/Hurwitz Positive-Real Criterion
- Name: Siljak/Routh-Hurwitz algebraic positive-real criterion, with local
  Definition 11.1 specialization by Theorem 11.5.
- Exact usable statement:

  For a fixed Hurwitz quintic

  ```text
  a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5
  ```

  and a real exact-order-five numerator

  ```text
  b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
  ```

  `b(s)/a(s)` is SPR under Definition 11.1 if and only if the audited
  half-line polynomial

  ```text
  F_a,b(t)>0,    t>=0,
  ```

  where `F_a,b` is the `F_SPR5` polynomial in
  `routes/computation_spr5_encoding_1.md`. Equivalently, the even polynomial
  `F_a,b(omega^2)` passes a no-real-root/positive-leading-coefficient test,
  expressible by discrimination sequences or Routh-Hurwitz-type determinants.
- Source or derivation route:
  Local Definition 11.1 and Theorem 11.5; exact quintic expansion from
  `routes/computation_spr5_encoding_1.md`; Siljak's paper as an external
  Routh-Hurwitz positive-real testing source.
- Locator:
  local source lines 97-103 and 1177-1243; DOI
  `10.1016/0016-0032(71)90014-7`.
- Statement match: exact/adapted for one fixed denominator. It is not a
  synthesis theorem for a common numerator over four denominators.

### Candidate B: Cauer/Stieltjes Continued-Fraction Ladder Criterion
- Name: Cauer continued-fraction synthesis for special passive ladder
  immittance classes.
- Exact usable statement:

  A rational immittance belonging to the appropriate RC, RL, LC, or Stieltjes
  subclass can be realized by a corresponding finite Cauer ladder exactly when
  its terminating continued-fraction expansion has the required positive
  element coefficients, with the Cauer I/II endpoint conventions determined by
  zeros and poles at `0` and infinity. Conversely, such a positive ladder
  gives a positive-real immittance.
- Source or derivation route:
  Cauer synthesis as recorded in classical network-synthesis sources, with
  Weinberg's Cauer-expansion sections as an accessible locator.
- Locator:
  `https://dokumen.pub/network-analysis-and-synthesis.html`, Cauer sections
  around lines 9660-9690; Cauer, *Synthesis of Linear Communication Networks*,
  McGraw-Hill, 1958, as the classical source.
- Statement match: adapted but not target-matching. It treats one fixed
  immittance and special ladder subclasses. A general same-degree quintic SPR
  ratio need not have a simple all-positive scalar Cauer continued fraction
  without Brune/Bott-Duffin-style extraction, transformers, or topology changes.

### Candidate C: Brune Positive-Real Realization Theorem
- Name: Brune passive one-port realization theorem.
- Exact usable statement:

  A scalar rational immittance is positive real if and only if it is realizable
  as the driving-point impedance or admittance of a finite passive one-port
  network, with Brune's process giving a finite realization using RLC elements
  and ideal transformers or coupled inductors.
- Source or derivation route:
  Brune's 1931 paper/thesis; modern passive-network summaries and Bell Labs
  realizability notes.
- Locator:
  Brune bibliographic locator above; Bell Labs page
  `https://www.nokia.com/bell-labs/publications-and-media/publications/introduction-to-formal-realizability-theory-ii/`;
  Weinberg Brune-procedure section around lines 10736-10838.
- Statement match: adapted but wrong shape. It realizes a supplied
  positive-real rational function; it does not choose a numerator for fixed
  denominators, and it does not couple four denominator vertices through one
  shared numerator.

### Candidate D: Common Cauer/Routh/Brune Ladder Completion Needed Here
- Name: common-ladder positive-real completion for robust Hurwitz quintic
  Kharitonov quadruples.
- Exact usable statement needed for this branch:

  ```text
  Let k_1,...,k_4 be the four monic quintic Kharitonov vertices of a
  robustly Hurwitz stable fifth-order interval polynomial family. Then there
  exists a finite positive ladder/Routh/Cauer/Brune parameter vector theta,
  depending only on the interval family, such that the declared recurrence
  produces one real exact-order-five numerator b_theta(s) in P^5 and, for
  every i=1,...,4, the ratio b_theta(s)/k_i(s) satisfies Definition 11.1 SPR.

  The theorem must not impose numerator monicity beyond optional positive
  scaling after b0>0 is proved, must include strict boundary positivity at
  t=0 and infinity, and must have a final fixed-numerator Kharitonov
  vertex-to-interval bridge.
  ```
- Source or derivation route:
  No independent source was found. The fixed-function criteria above would
  verify a chosen `b` or realize a chosen ratio. They do not prove nonemptiness
  of a common admissible ladder-parameter region from robust Hurwitz interval
  data.
- Locator:
  unavailable. The local source instead records the higher-order interval
  synthesis problem as open/conjectural at lines 3448-3458.
- Statement match: unavailable. After Lemma 11.4 and fixed-denominator
  criteria, this is the original positive target in ladder coordinates.

## Same-Degree And Strictness Audit

| Issue | Audit result | Status |
|---|---|---|
| Same-degree `b/a` with `b in P^5` | Definition 11.1 requires the numerator to be in exact `P^n`; for `n=5`, the target is exact-order-five. Same-degree ratios are therefore not only allowed but required under the accepted reading. | supported |
| Hidden monic numerator restriction | Definition 11.1 imposes no monicity condition on `b`. Positive scaling may normalize `b0=1` only after strict SPR forces `b0>0`; this is a chart choice, not a hypothesis. | supported |
| Strict boundary positivity | Local SPR requires `Re[b(j omega)/a(j omega)]>0` for every real `omega`, equivalent in the fixed-denominator quintic encoding to `F_i(t)>0` on all `t>=0`, including `t=0` and the high-frequency leading term. Classical PR/Brune sources are usually non-strict and need a strictness/margin bridge before Definition 11.1 use. | supported as requirement; open for any constructed ladder |
| Fixed-numerator vertex-to-interval bridge | Local Lemma 11.4 supports transferring one fixed `b` from all four Kharitonov vertices to the whole interval family. It cannot create the common `b`; it applies only after one is supplied. | conditional support |

## Common Ladder Parameter Audit

For one fixed denominator and one supplied numerator, Euclidean, Cauer,
Routh, or Brune extraction variables are functions of the pair `(a,b)` and can
serve as membership certificates for `b/a`.

For four fixed denominators, a single numerator `b` generally gives four
different extraction tables. Treating ladder variables as a common synthesis
object is therefore not a consequence of the fixed-function theorem. A valid
route must first define one of the following objects and prove it is
target-preserving:

- a shared parameter vector `theta` whose recurrence with each `k_i` produces
  the same numerator `b_theta`;
- four vertex-dependent ladder certificates coupled by explicit equations
  enforcing one common `b`;
- a positive region in ladder/Routh-ratio coordinates whose projection to
  numerator space is contained in the intersection of the four SPR regions.

No source checked proves that robust Hurwitz interval data make any such
common region nonempty. Without that theorem, the ladder variables are an
encoding or a sufficient construction family, not proof support.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family with accepted coefficient order | yes | `problem_5th_interval_family.md`; `sketch/target_contract.md` | supplied |
| Robust Hurwitz stability of the interval family | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices are Hurwitz | yes | local Lemma 11.3; accepted reading | supplied under robust stability |
| Exact fifth-order numerator class `b in P^5` | yes | Definition 11.1; target contract | supplied |
| No numerator monicity restriction | yes | Definition 11.1; computation audit scaling bridge | supplied |
| Fixed-denominator Cauer/Routh/Brune criterion applies to `b/k_i` | yes as a certificate format | fixed-function PR/Routh/Cauer/Brune sources, with strictness matching | supported only after a candidate `b` is supplied |
| Classical PR criterion matches Definition 11.1 strictness | yes | local strict `F_i(t)>0`; external PR sources are non-strict unless strengthened | open strictness bridge for external ladder sources |
| Cauer simple continued fraction covers all same-degree quintic SPR ratios | no if general PR is allowed | classical Cauer applies to special ladder subclasses; Brune/Bott-Duffin needed for general PR | not supplied/rejected as universal assumption |
| Brune realization variables can be chosen as one common synthesis object across all four denominators | yes for desired branch | no source found | open blocker |
| Robust Hurwitz interval data imply nonempty common admissible ladder region | yes for positive branch | no source found; local source says high-order interval synthesis is open | open near-target blocker |
| Ladder recurrence yields one numerator independent of vertex | yes if using shared parameters | no recurrence and proof supplied | open blocker |
| Strict margins at `t=0`, finite `t`, and infinity for all four vertices | yes | computation audit gives certificate formats | open for any constructed ladder |
| Fixed-numerator vertex-to-interval transfer | yes after common vertex numerator | local Lemma 11.4 | supported conditional |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Definition 11.1 exact `P^5` convention | local source lines 87-103; target contract | supported |
| Fixed-denominator `F_SPR5(t)>0` criterion | local Theorem 11.5; `routes/computation_spr5_encoding_1.md` | supported |
| Routh-Hurwitz positive-real algebraic testing | Siljak 1971 and local Theorem 11.5 | supported for fixed functions |
| Cauer continued-fraction positive ladder theorem | classical Cauer/Weinberg sources | supported only for special fixed ladder classes |
| Brune realization of a fixed positive-real rational immittance | Brune 1931; Bell Labs/Weinberg locators | supported for fixed functions |
| Same-degree numerator and no monic restriction | local Definition 11.1 and scaling audit | supported |
| External non-strict PR to local strict SPR | must show strict boundary positivity or exact margin | open bridge |
| One common numerator from four separate fixed-denominator ladder tests | no theorem; logically not implied by separate feasibility | blocker |
| Common positive ladder/Routh-ratio parameter region is nonempty under robust Hurwitz data | no source found; equivalent/near-equivalent to positive target after Lemma 11.4 | open local-derivation blocker |
| Endpoint and degeneracy handling for interval boxes, including degenerate intervals | no common ladder theorem handles duplicates or boundary cells | open bridge |
| One common vertex numerator implies whole interval-family result | local Lemma 11.4 | supported conditional |

## Circularity and Strength Audit
- Equivalent to target:
  - Fixed-denominator Routh/Cauer/Brune criteria: NO.
  - A theorem asserting a nonempty common admissible ladder region for every
    robustly Hurwitz quintic Kharitonov quadruple: YES/near-YES after the
    accepted vertex reduction.
- Stronger than target:
  - Requiring one simple Cauer ladder topology, RC/RL/LC/Stieltjes subclass, or
    common Brune topology may be stronger than the target unless a completeness
    theorem proves no loss.
  - Requiring monic `b` is an unjustified strengthening and is rejected.
  - Requiring common storage/KYP data is not part of this branch and remains a
    stronger certificate class unless separately proved complete.
- Independent warrant:
  - Fixed-function Routh/Cauer/Brune criteria: PASS for their own scopes.
  - Common ladder completion from robust Hurwitz interval data: FAIL/UNCLEAR;
    no independent source or derivation route is recorded.

## Equivalence Smoke Tests
- Exact-match:
  The sourced fixed-function criteria are not the target. The missing common
  ladder theorem is the reduced target once Lemma 11.4 is applied.
- Reformulation:
  Replacing `F_i(t)>0` by positive Euclidean, Routh, Cauer, or Brune
  extraction coefficients is a fixed-denominator reformulation. It does not
  create a common numerator.
- Parameter:
  Optimizing or choosing ladder parameters to make the four extracted
  numerators coincide is a new quantified feasibility problem, not part of the
  classical theorem.
- Extremal-domain:
  Strict positivity must include `t=0` and infinity. A non-strict passive
  realization or closure of ladder parameters needs an explicit margin bridge.
- Rigidity:
  No source gives uniqueness or rigidity of a ladder certificate that would
  force four fixed-denominator certificates to share numerator coefficients.
- Boundary:
  Degenerate interval boxes are allowed. Any mixed branch or common-ladder
  theorem must handle coincident Kharitonov vertices and endpoint cases.
- Strength:
  A universal common-ladder theorem with one fixed topology or positive
  coefficient pattern would be a strong sufficient theorem for the open
  fifth-order interval case and needs an independent proof.
- Source-dependence:
  The local chapter explicitly leaves higher-order interval-family synthesis
  open/conjectural; a broad network-synthesis citation cannot override that
  without the exact common-numerator theorem.

## Use in Current Proof
- Supported obligation:
  - Cauer/Routh/Brune material can be used to certify or realize a fixed
    rational function after a candidate numerator is already given.
  - Routh/discrimination/Cauer-style variables may be useful as coordinates for
    a future local construction or exact computation branch.
  - Same-degree exact `P^5` numerators are compatible with Definition 11.1, and
    no monic numerator restriction is allowed.
- Limitations:
  - Fixed-denominator tests, free positive-real synthesis, passive realization
    of one supplied function, WSPR-only procedures, low-order interval results,
    numerical ladder tuning, and common-storage/KYP conditions are not enough.
  - No theorem was found proving that robust Hurwitz quintic interval data
    imply a nonempty common Cauer/Routh/Brune ladder-parameter region.
  - A forced common simple ladder topology may miss valid common numerators;
    failure of such a topology is not an obstruction to the target.
- Required next action:
  - Do not dispatch Generator on a proof citing only Cauer, Routh, Brune, or
    continued fractions.
  - If the branch is kept, Sketcher should first state a narrow local bridge
    lemma, for example: define the ladder/Routh parameter space, prove its
    projection is exactly or sufficiently inside the four-vertex common SPR
    region, and isolate the new claim that robust Hurwitz data make it
    nonempty.
  - Generator or Computation Auditor should only be activated after that local
    bridge lemma or certificate format is made precise.

## Classification

`needs-local-derivation`

The fixed-function Routh, Cauer, and Brune theorem components are real and
usable as certificate or coordinate tools, but the load-bearing common
completion theorem was not found. The missing claim that every robustly
Hurwitz quintic Kharitonov quadruple has a nonempty shared positive
ladder/Routh-parameter region is the core positive target in new coordinates,
not a sourced theorem and not a small normalization or strictness bridge.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_cauer_routh_spr5_completion_1.md
