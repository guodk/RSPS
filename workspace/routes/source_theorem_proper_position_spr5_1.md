# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/target_contract.md`, with active branch
  context from `STATUS.md`, rank 52
- Proof obligation: audit whether Definition 11.1 `SPR5` is exactly
  equivalent to a stable-pair, proper-position, Hermite-Kakeya-Obreschkoff,
  Obreschkoff, Borcea-Branden, real-stability, or Hurwitz-stable-pencil
  condition involving `a` and `b`, and whether robustly Hurwitz quintic
  interval vertices admit one common proper-position extension polynomial
  `b in P^5`
- Candidate theorem name: proper-position/stable-pair lift for Definition
  11.1 `SPR5`
- Research/query outputs: local packets listed below plus external locators in
  `Sources Checked`
- Output file: `routes/source_theorem_proper_position_spr5_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`
- `routes/source_theorem_tsystem_spr5_row_cone_1.md`
- `routes/source_theorem_cauer_routh_spr5_completion_1.md`
- `routes/synthesis_5.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- External locators and arXiv source text listed in `Sources Checked`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, proof candidate, or canonical decomposition was edited. No local
`memory.md` exists in this workspace.

## Sources Checked

| Source or query | Relevant content found | Use status |
|---|---|---|
| Local Definition 11.1/11.2, `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, lines 87-103 | `SPR` uses `b in P^n`, `a in H^n`, and strict positivity on the imaginary axis; `WSPR` uses `P^{n-1}` | usable definition source |
| Local Theorem 11.4, lines 914-998 | A strict WSPR point for one denominator can be perturbed into the same-denominator SPR region by a sufficiently small exact-degree direction | conditional WSPR-to-SPR bridge only |
| Local Theorem 11.5, lines 1177-1243 | Fixed-denominator Definition 11.1 is equivalent to strict positivity of the even-frequency numerator polynomial | usable fixed-denominator algebra |
| Local Lemma 11.4, lines 1800-1813 | A fixed numerator works for the full interval family iff it works for the four Kharitonov vertices | usable only after one common vertex numerator exists |
| Local open-problem passage, lines 3448-3458 | Higher-order interval-family robust SPR synthesis is recorded as open/conjectural | scope boundary |
| Borcea-Branden, *The Lee-Yang and Polya-Schur Programs I*, arXiv `0809.0401`, Definition `d-pp`, Lemma `krein`, Remark `r-krein`, Theorem `th-HKO` | Defines proper position by `g+i f` upper-half-plane stability; gives the stable-extension equivalence `f+z g` and the HKO linear-combination theorem; right-half-plane version gives a nonnegative real-part condition | usable for weak/open half-plane stable-pair facts |
| Leake, "A representation theoretic explanation of the Borcea-Branden characterization", Math. Z. 300 (2022), open-access Definition 4.8 and Proposition 4.9, `https://link.springer.com/article/10.1007/s00209-021-02825-4` | Restates Borcea-Branden proper position and multivariate Hermite-Biehler/HKO in accessible notation | locator/restatement only |
| Ellard-Smigoc, arXiv `1701.07912` | Classical Hermite-Biehler root interlacing for Hurwitz polynomials; already used in `routes/source_theorem_hb_interlacer_1.md` | denominator geometry only |
| Focused searches: `proper position stable polynomial positive real rational`, `stable pair polynomial positive real ratio`, `Hermite Kakeya Obreschkoff positive real Hurwitz pencil`, `Borcea Branden proper position positive real` | Found proper-position/HKO sources and fixed-pair stable-extension facts, but no theorem producing one common `P^5` extension for four robust Hurwitz Kharitonov vertices | no common-extension source found |

## Theorem Candidate A: Borcea-Branden Proper Position / HKO

- Name: Borcea-Branden proper position and multivariate
  Hermite-Kakeya-Obreschkoff theorem.
- Exact usable statement:

  For real polynomials `f,g` in upper-half-plane stability variables,
  Borcea-Branden define `f << g` by stability of `g+i f`. For nonproportional
  `f,g`, their Lemma `krein` gives equivalent open-half-plane formulations,
  including stability of the one-extra-variable pencil

  ```text
  f(z) + z_{n+1} g(z)
  ```

  and a nonnegative imaginary-part condition for `f/g` in the upper
  half-plane. Their right-half-plane variant says that the corresponding
  condition is `Re(f/g) >= 0` in the open right half-plane. Their HKO theorem
  says that all nonzero real linear combinations `alpha f + beta g` are
  stable iff one of the two proper-position orientations holds.
- Source or derivation route:
  Borcea-Branden arXiv `0809.0401`, Definition `d-pp`, Lemma `krein`,
  Remark `r-krein`, and Theorem `th-HKO`; Leake Definition 4.8 and
  Proposition 4.9 are a later open-access restatement.
- Locator:
  `https://arxiv.org/abs/0809.0401`;
  `https://link.springer.com/article/10.1007/s00209-021-02825-4`.
- Statement match: adapted, not exact. These theorems are open-half-plane and
  weak/nonnegative at the quotient level. Definition 11.1 is strict on the
  boundary line and uses left-Hurwitz denominators plus same-degree real
  numerators.

## Theorem Candidate B: Fixed-Pair Strict SPR Stable Extension

- Name: fixed-denominator strict positive-real stable-extension bridge.
- Exact usable statement needed here:

  Let

  ```text
  a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 in H^5
  b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5 in P^5
  ```

  with real coefficients. Put `RHP={z: Re z>0}` and

  ```text
  B_a,b(s,u)=b(s)+u a(s).
  ```

  Definition 11.1 for `b/a` is equivalent to the following strict
  right-half-plane quotient condition:

  ```text
  Re(b(z)/a(z)) > 0 for every z with Re z >= 0,
  including z=infinity through b0>0.
  ```

  Equivalently, after recording the endpoint convention, `B_a,b(s,u)` has no
  zeros for `Re s >= 0` and `Re u >= 0`, with `a in H^5` and the exact-degree
  condition `b0>0`. The open version with `Re s>0`, `Re u>0` is exactly the
  Borcea-Branden right-half-plane stable-extension form but gives only
  `Re(b/a) >= 0` in the open half-plane unless a strict boundary/margin bridge
  is added.
- Source or derivation route:
  Local Definition 11.1 and Theorem 11.5 give the fixed-denominator strict
  boundary condition as `F_SPR5(t)>0` for all `t>=0`. Borcea-Branden Lemma
  `krein` and Remark `r-krein` give the open-half-plane stable-extension
  equivalence. A local bridge is still needed to pass from open
  Borcea-Branden stability to the strict closed-boundary Definition 11.1
  convention at `t=0`, all finite imaginary-axis points, and infinity.
- Locator:
  local source lines 87-103 and 1177-1243; `routes/computation_spr5_encoding_1.md`;
  arXiv `0809.0401`, Lemma `krein` and Remark `r-krein`.
- Statement match: adapted. It is exact only after a local strictness and
  half-plane-convention bridge is written.

## Theorem Candidate C: Common Proper-Position Extension For Four Vertices

- Name: common proper-position/stable-pair extension for robust Hurwitz
  quintic Kharitonov quadruples.
- Exact usable statement needed here:

  ```text
  Let k_1,...,k_4 be the four monic quintic Kharitonov vertices of a
  robustly Hurwitz stable fifth-order interval polynomial family. Then
  there exists one real exact-order-five polynomial b(s) in P^5 such that,
  for every i=1,...,4, the pencil

      b(s)+u k_i(s)

  is strict right-half-plane stable in the closed-boundary sense above.
  Equivalently, b(s)/k_i(s) satisfies Definition 11.1 SPR for all four
  vertices.
  ```

- Source or derivation route:
  unavailable. This is exactly the common-numerator intersection problem in
  stable-extension language once the fixed-pair bridge and Lemma 11.4 are
  applied. No Borcea-Branden, HKO, Obreschkoff, Hermite-Biehler, real-rooted
  interlacing, Hurwitz-pencil, or proper-position source found in this audit
  supplies the all-four-vertices extension.
- Locator:
  none found. The local chapter explicitly records the higher-order
  interval-family problem as open/conjectural.
- Statement match: unavailable and near target-equivalent.

## Convention And Transform Audit

| Issue | Audit result | Status |
|---|---|---|
| Source Definition 11.1 numerator class | The target numerator is `b in P^5`, exact order five. | supported |
| Hidden monic numerator restriction | None in Definition 11.1. A `b0=1` chart is valid only after strict SPR forces `b0>0`; it is not a theorem hypothesis. | supported |
| Boundary `t=0` | Definition 11.1 includes `omega=0`; fixed-denominator encoding gives `F_i(0)=a_{i5} b5>0`. | supported as requirement |
| Boundary at infinity | Exact order and strict high-frequency behavior force `b0>0`; open stable-pair theorems do not by themselves record this as a strict endpoint. | open bridge if using stable-pair language |
| Open vs closed half-plane | Borcea-Branden stability is open-domain nonvanishing; Definition 11.1 is strict on the imaginary-axis boundary. | convention risk |
| Upper vs right half-plane | Borcea-Branden proper position is usually stated for upper-half-plane real stability. The target uses left-Hurwitz denominators and right-half-plane analyticity of `b/a`. Rotation/Cayley transforms must be recorded before using the notation. | DefinitionAuditor recommended if route continues |
| Real coefficients under rotation | The naive rotation from right half-plane to upper half-plane can introduce complex coefficients, so unqualified "real stable proper position of `a` and `b`" is not safe. | convention risk |
| HKO/Obreschkoff real-rooted linear combinations | These theorems concern real-rootedness/upper-half-plane real stability of real linear combinations. They do not assert Definition 11.1 for Hurwitz-denominator rational functions. | not target-matching |
| Hurwitz convex pencil `alpha a + beta b` | Stability of positive or convex combinations is not equivalent to SPR. It misses the real-part inequality; earlier segment theorems remain pairwise only. | rejected as exact equivalence |

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family with source coefficient order | yes | `problem_5th_interval_family.md`; `sketch/target_contract.md` | supplied |
| Robust Hurwitz stability of `K` | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices are Hurwitz | yes | accepted reading; local Lemma 11.3 | supplied under robust stability |
| Fixed-numerator vertex-to-interval reduction | yes for terminal target | local Lemma 11.4 | conditional after common `b` exists |
| Exact fixed-denominator `F_SPR5(t)>0` encoding | yes | `routes/computation_spr5_encoding_1.md`; local Theorem 11.5 | supplied |
| Borcea-Branden proper-position/pencil theorem | useful | arXiv `0809.0401`, Lemma `krein`, Theorem `th-HKO` | supplied for open/weak stable-pair facts |
| Strict closed-boundary bridge from Borcea-Branden open stability to Definition 11.1 | yes if using proper position as equivalent to SPR | not written as an accepted lemma | open bridge |
| One common `b in P^5` for all four vertex stable-extension conditions | yes | no source found | open core blocker |
| Pairwise proper position or pairwise segment numerator | not enough | prior segment/gluing packets | rejected as terminal |
| Common WSPR numerator | not enough by itself | `routes/source_theorem_obreschkoff_wspr_lift_1.md` | non-terminal unless lifted |
| Low-order interval theorem | not enough | local Theorem 11.9; source open passage | order blocker |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Definition 11.1 exact `P^5`, no monic numerator restriction | local source; target contract | supported |
| Fixed denominator `b/a` SPR iff `F_SPR5(t)>0` on `[0,infty)` | local Theorem 11.5; computation audit | supported |
| Borcea-Branden proper position and HKO statements | arXiv `0809.0401`; Leake restatement | supported for their own open-half-plane scope |
| Stable extension `b(s)+u a(s)` encodes nonnegative positive-real quotient in the open right half-plane | Borcea-Branden Remark `r-krein` after right-half-plane convention | supported/adapted |
| Strict boundary bridge for Definition 11.1 at `t=0`, finite boundary, and infinity | local analytic bridge must be stated and checked | open bridge |
| The stable-extension polynomial has real coefficients in the chosen convention | direct right-half-plane formulation preserves real coefficients; upper-half-plane rotation may not | convention bridge |
| HKO/Obreschkoff real-rooted linear-combination theorem implies common `SPR5` numerator | no source; wrong quantifier/domain pattern | rejected |
| Proper-position cones for four vertices have common point | no source found; equivalent to common numerator after fixed-pair bridge | open local-derivation blocker |
| One common vertex numerator implies interval-family numerator | local Lemma 11.4 | conditional support |
| Failure of a proper-position extension is a target obstruction | only if converted to exact no-common-`P^5` SPR certificate | not currently supported |

## Circularity and Strength Audit
- Equivalent to target:
  - Fixed-pair stable-extension equivalence: NO; it is an encoding for one
    supplied denominator and numerator.
  - Common proper-position extension for all four Kharitonov vertices: YES
    after Lemma 11.4 and the strict fixed-pair bridge.
- Stronger than target:
  - A common WSPR seed, common monic numerator, common storage matrix, or
    fixed simple proper-position orientation is stronger or different unless
    completeness is proved.
  - A universal common-extension theorem in proper-position language is not
    weaker than the target; it is the reduced target.
- Independent warrant:
  - Borcea-Branden proper-position/HKO theorems: PASS for open-half-plane
    real-stability claims.
  - Exact Definition 11.1 strict stable-extension bridge: UNCLEAR until a
    local bridge lemma or DefinitionAuditor packet fixes conventions.
  - Four-vertex common extension: FAIL/UNCLEAR; no independent source or
    derivation route is recorded.

## Equivalence Smoke Tests
- Exact-match:
  The all-four common stable-extension theorem becomes the original
  fixed-numerator vertex problem after unpacking Definition 11.1.
- Reformulation:
  Replacing `Re(b/a)>0` by `b+u a` stable is a useful fixed-pair
  reformulation. Requiring one `b` to satisfy it for four vertices is the
  same common-intersection problem, not a sourced theorem.
- Parameter:
  Proper-position statements involving all real linear combinations or a
  parameter `u` do not optimize or choose the common numerator.
- Extremal-domain:
  Borcea-Branden open stability gives a weak/nonnegative quotient condition.
  Definition 11.1 needs strict boundary positivity on the full compactified
  frequency line.
- Rigidity:
  No recovered uniqueness, total-order, or interlacing rigidity forces four
  fixed-denominator proper-position cones to share a point.
- Boundary:
  Degenerate interval boxes and coincident Kharitonov vertices are allowed.
  Any common-extension theorem must handle them without imposing generic
  distinctness.
- Strength:
  A theorem lowering the four-cone intersection problem to pairwise proper
  position, real-rooted interlacing, or a common extension family would be a
  new strong positive theorem for the first open interval case.
- Source-dependence:
  The local source chapter explicitly leaves higher-order interval robust SPR
  synthesis open; generic proper-position/HKO citations do not settle it.

## Use in Current Proof
- Supported obligation:
  - Proper-position/stable-pair theory can encode a fixed pair `a,b` after
    choosing the right half-plane convention.
  - The safest target-aligned encoding is the two-variable pencil
    `b(s)+u a(s)` with `s,u` in the right half-plane, plus a strict
    closed-boundary/margin condition.
  - The encoding matches no monic-numerator restriction and can accommodate
    exact `P^5` numerators if `b0>0` is recorded.
- Limitations:
  - Standard Borcea-Branden proper position is not itself Definition 11.1:
    it is usually upper-half-plane, open-domain, and weak/nonnegative unless
    strict boundary data are added.
  - HKO/Obreschkoff real-rooted-only statements, pairwise proper position,
    pairwise segment synthesis, common WSPR, low-order interval results, and
    fixed-denominator tests do not imply one common numerator for all four
    vertices.
  - No theorem was found that robustly Hurwitz quintic interval vertices
    admit one common proper-position extension polynomial `b in P^5`.
- Required next action:
  - Do not send this packet to Generator or Verifier as proof support.
  - If this route is kept, the next smallest mathematical work is a local
    derivation route: first a DefinitionAuditor or Sketcher-owned convention
    bridge for the strict right-half-plane stable-extension equivalence, then
    a Sketcher-owned lemma statement for the four-vertex common-extension
    claim. That common-extension lemma should be treated as a new core lemma,
    not as an external source theorem.
  - If no local derivation route is plausible, route away from proper position
    rather than citing HKO or Borcea-Branden as the missing common-numerator
    theorem.

## Classification

`needs-local-derivation`

The fixed-pair stable-extension/proper-position machinery is real and useful
as an encoding after half-plane and strictness conventions are audited. The
load-bearing theorem needed by this branch, however, is the assertion that the
four Kharitonov vertices of every robustly Hurwitz quintic interval family
share one exact-order-five proper-position extension polynomial. No independent
source for that assertion was found, and after the fixed-pair equivalence plus
Lemma 11.4 it is the original common numerator target in different language.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_proper_position_spr5_1.md
