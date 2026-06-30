# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/target_contract.md`, with active branch
  context from `routes/synthesis_5.md`, rank 1
- Proof obligation: audit whether positive-real interpolation at
  Hermite-Biehler critical frequencies can turn finite sign/interpolation data
  from the four quintic Kharitonov denominators into one common exact
  `b(s) in P^5` and all-frequency SPR positivity
- Candidate theorem name: positive-real/Nevanlinna-Pick/Caratheodory-Fejer/
  Hermite/Cauer-Stieltjes interpolation at HB critical frequencies, with fixed
  denominator and common-numerator bridges
- Research/query outputs: local route packets, local source chapter, and
  focused external locators listed below
- Output file: `routes/source_theorem_pr_interpolation_hb_slots_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_5.md`
- `recovery/branch_recovery_after_synthesis_4.md`
- `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/brainstorm_after_recovery_known_theorem_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`

No local `memory.md` exists in the RSPR workspace. No `proof.tex`, proof
candidate, canonical decomposition, `STATUS.md`, problem file, or sketch file
was edited. No agents were spawned.

## Locators Searched Or Checked

| Source or query | Relevant content found | Use status |
|---|---|---|
| Local source Definition 11.1/11.2, lines 90-103 | `P^n` means nth-order real polynomial; SPR uses `b in P^n`, `a in H^n`, and strict `Re p(j omega)>0`; WSPR uses `P^{n-1}` | usable definitions |
| Local source Theorem 11.4, lines 914-998 | A strict WSPR numerator for one fixed denominator can be perturbed by small positive `epsilon` in any monic degree-`n` direction to an SPR numerator | usable only after a common WSPR seed |
| Local source Theorem 11.5, lines 1177-1243 | Fixed-denominator SPR/WSPR reduces to positivity of the even-frequency polynomial and a complete discrimination system | usable fixed-denominator encoding |
| Local source Lemma 11.3/11.4, lines 1792-1813 | Kharitonov stability reduction and fixed-numerator interval-to-four-vertex SPR reduction | usable final reductions, conditional on a common vertex numerator |
| Local source open-problem passage, lines 3448-3458 | Higher-order interval-family robust SPR synthesis remains open/conjectural in the source chapter | blocks broad citation as settled |
| `routes/source_theorem_hb_interlacer_1.md` | Hermite-Biehler root order and global HB denominator slots from robust Hurwitz stability are sourced | usable denominator geometry |
| `routes/source_theorem_obreschkoff_wspr_lift_1.md` | Common-WSPR existence from HB slots is unsourced; finite WSPR-to-`P^5` lift is conditional | scope boundary |
| `routes/source_theorem_bezoutian_oscillatory_spr5_1.md` | Fixed-denominator Bezoutian/Hermite criteria are encodings only; no four-cone completion theorem found | scope boundary |
| `routes/computation_spr5_encoding_1.md` | Exact `F_SPR5`, `F_WSPR5`, Hurwitz checklist, strictness and `b0=1` normalization audit | usable algebraic sidecar |
| Antoulas, Systems & Control Letters 54 (2005), PDF lines 317-356 | Classical positive-real interpolation by one rational function: Pick matrix positivity is necessary/sufficient; minimal degree statements | usable source for one free interpolant only |
| VT MTNS analytic-interpolation note, PDF lines 75-122 | Continuous-time positive-real interpolation with degree at most `n`; Pick matrix criterion; parameterization by free Hurwitz denominator/spectral zeros | usable source for one free denominator only |
| Agler-Lykova-Young, arXiv:1011.1399, PDF lines 22-30 and 73-117 | Boundary Caratheodory-Fejer problem for one Pick-class function; Hankel-matrix solvability criterion | usable boundary-interpolation source only |
| Focused web queries for `positive real interpolation fixed denominator`, `prescribed denominator`, `HB critical frequencies`, `Cauer Stieltjes positive real interpolation`, `Pick matrix fixed numerator` | No theorem found with the required four fixed denominators and one shared numerator conclusion | no usable common-numerator source |

## Theorem Candidate

### Candidate A: Classical Positive-Real Pick Interpolation
- Name: continuous-time positive-real Nevanlinna-Pick interpolation.
- Exact usable statement from the source:
  Given finitely many self-conjugate interpolation pairs `(s_j,w_j)` with
  interpolation nodes in the open right half-plane, there exists a real rational
  positive-real function `f` of bounded degree interpolating the data only when
  the associated Pick matrix

  ```text
  P_{jk} = (w_j + conjugate(w_k))/(s_j + conjugate(s_k))
  ```

  is positive semidefinite, with the usual rank/minimal-degree refinements.
- Source or derivation route:
  Antoulas records the standard Pick matrix criterion for positive-real
  rational interpolation. The VT analytic-interpolation note records the same
  continuous-time degree-constrained shape and the free Hurwitz denominator
  parameterization.
- Locator:
  Antoulas PDF lines 317-356 and VT PDF lines 75-122.
- Statement match: adapted, but not target-matching. The theorem constructs
  one rational function with a free denominator. It does not prescribe the four
  fixed denominators `k_i` and does not couple four functions through one common
  numerator polynomial `b`.

### Candidate B: Boundary Caratheodory-Fejer / Boundary Pick Interpolation
- Name: boundary Caratheodory-Fejer interpolation in the Pick class.
- Exact usable statement from the source:
  Given a real boundary node and prescribed Laurent/Taylor coefficients, decide
  whether there is a Pick-class function satisfying the boundary interpolation
  data; in the Agler-Lykova-Young form, solvability is characterized by
  positivity conditions on associated Hankel matrices.
- Source or derivation route:
  Rotate the right-half-plane positive-real convention to the upper-half-plane
  Pick convention. HB critical frequencies `s=j omega` are boundary nodes, so
  this is the relevant standard boundary-interpolation family if derivative or
  boundary-value interpolation is imposed.
- Locator:
  Agler-Lykova-Young arXiv:1011.1399, especially problem statement lines 22-30
  and Theorem 1.2 lines 73-117.
- Statement match: adapted, but not target-matching. It is a one-function
  boundary interpolation theorem. It does not fix a denominator, does not
  produce one numerator shared by four different denominator functions, and
  does not by itself give Definition 11.1 strict boundary positivity for
  `b/k_i`.

### Candidate C: HB-Critical-Frequency Common Numerator Theorem Needed Here
- Name: positive-real interpolation at HB critical frequencies with fixed
  denominators and one common exact `P^5` numerator.
- Exact usable statement needed for this branch:

  ```text
  Let k_1,...,k_4 be the four monic quintic Kharitonov vertices of a
  robustly Hurwitz stable fifth-order interval family. For

    k_i(j omega)=E_i(t)+j omega O_i(t),  t=omega^2,
    E_i(t)=a_{1i}t^2-a_{3i}t+a_{5i},
    O_i(t)=t^2-a_{2i}t+a_{4i},

  assume the HB roots have the strict global slot order forced by robust
  Hurwitz stability. Then a finite positive-real interpolation or
  Pick/Hermite/Hankel matrix condition at the roots of the E_i and O_i
  produces one real exact-order-five polynomial

    b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,  b0>0,

  such that, for every i=1,...,4,

    F_i(t)=Re numerator of b(j omega)/k_i(j omega)>0

  for every t>=0. No monicity condition on b is imposed beyond possible
  positive scaling after b0>0 is proved.
  ```

- Source or derivation route:
  No independent source was found. Standard positive-real interpolation
  theorems construct a free positive-real interpolant. The fixed-denominator
  local theorems characterize membership once `b` is supplied. Neither source
  supplies the missing common-numerator bridge.
- Locator:
  unavailable as a theorem. The local source instead warns that the higher-order
  interval-family synthesis problem is open at lines 3448-3458.
- Statement match: unavailable.

## HB Critical-Frequency Data

For a vertex denominator

```text
k_i(s)=s^5+a_{1i}s^4+a_{2i}s^3+a_{3i}s^2+a_{4i}s+a_{5i},
```

the audited imaginary-axis split is

```text
k_i(j omega)=E_i(t)+j omega O_i(t),  t=omega^2,
E_i(t)=a_{1i}t^2-a_{3i}t+a_{5i},
O_i(t)=t^2-a_{2i}t+a_{4i}.
```

Robust Hurwitz stability supplies the inputs as follows:

- Kharitonov Lemma 11.3 reduces robust Hurwitz stability of the interval family
  to Hurwitz stability of the four accepted vertices.
- `routes/source_theorem_hb_interlacer_1.md` records the Hermite-Biehler
  convention for monic quintics: each Hurwitz vertex has positive simple roots
  ordered

  ```text
  0 < e_{i1} < o_{i1} < e_{i2} < o_{i2},
  ```

  where `E_i(e_{ir})=0` and `O_i(o_{ir})=0`.
- Because the even coefficients `(a1,a3,a5)` and odd coefficients `(a2,a4)`
  vary independently in the interval family, robust stability gives the same
  HB separation for every even/odd piece pair in the box. Compactness and
  strict Hurwitz stability give strict global slots for the four vertices:

  ```text
  max_i e_{i1} < min_i o_{i1},
  max_i o_{i1} < min_i e_{i2},
  max_i e_{i2} < min_i o_{i2}.
  ```

These are denominator data only. They do not by themselves construct a
numerator.

For a direct exact quintic numerator, write

```text
b(j omega)=B_e(t)+j omega B_o(t),
B_e(t)=b1 t^2-b3 t+b5,
B_o(t)=b0 t^2-b2 t+b4.
```

Then the fixed-denominator SPR numerator is

```text
F_i(t)=B_e(t)E_i(t)+t B_o(t)O_i(t).
```

At HB critical frequencies the all-frequency inequality forces the finite sign
conditions

```text
B_o(e_{i1}) > 0,    B_o(e_{i2}) < 0,
B_e(o_{i1}) < 0,    B_e(o_{i2}) > 0.
```

These conditions are necessary interpolation/sign data. No sourced theorem was
found proving that these finite signs, even with global HB slots and a Pick or
Hankel matrix condition, imply `F_i(t)>0` on the whole half-line for all four
vertices.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family in the accepted coefficient order | yes | `problem_5th_interval_family.md`; `sketch/target_contract.md` | supplied |
| Robust Hurwitz stability of the full interval family | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices are Hurwitz | yes | local Lemma 11.3; target reading | supplied |
| Exact fifth-order Kharitonov vertex pattern | yes | local source display has ellipsis; `sketch/target_contract.md` records accepted quintic pattern | provisionally supplied; final proof still needs audit |
| Fixed numerator independent of denominator | yes | target statement | supplied |
| Definition 11.1 numerator class is exact `P^5` | yes | local source lines 90-103; target contract | supplied |
| No hidden monic-numerator restriction | yes | Definition 11.1 imposes `b in P^5`, not monicity; `routes/computation_spr5_encoding_1.md` records `b0>0` normalization only as a scaling chart | supplied |
| Strict all-frequency boundary positivity | yes | Definition 11.1; `F_SPR5(t)>0` encoding | supplied as requirement, open for any constructed `b` |
| HB critical frequencies are positive, simple, globally slotted | yes | `routes/source_theorem_hb_interlacer_1.md` | supplied for denominator geometry |
| Standard positive-real Pick theorem for finite interior interpolation | optional source input | Antoulas; VT note | supplied, but wrong shape |
| Boundary Caratheodory-Fejer/Pick theorem for boundary data | optional source input | Agler-Lykova-Young | supplied, but wrong shape |
| Interpolation theorem with four fixed denominators and one common numerator | yes for this branch to work | no source found | open blocker |
| Pick/Hermite/Hankel matrix positivity follows from HB slots | yes if a matrix route is used | no source or certificate found | open blocker |
| Finite HB sign/interpolation data imply `F_i(t)>0` for all `t>=0` | yes | no source or certificate found | open blocker |
| Common vertex numerator transfers to the whole interval family | yes after common `b` exists | local Lemma 11.4, lines 1800-1813 | supplied, conditional |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Definition 11.1 exact `P^5` convention | local source lines 90-103; target contract | supported |
| `F_SPR5(t)>0` fixed-denominator encoding | `routes/computation_spr5_encoding_1.md`; local Theorem 11.5 | supported |
| HB denominator roots and global slots from robust Hurwitz stability | `routes/source_theorem_hb_interlacer_1.md` | supported |
| Critical-frequency finite signs for `B_e,B_o` | algebraic specialization of `F_i=B_eE_i+tB_oO_i` at roots of `E_i,O_i` | supported as necessary data |
| Classical PR/NP Pick matrix theorem | Antoulas and VT locators | supported for one free interpolant |
| Boundary CF/Hermite theorem | Agler-Lykova-Young locator | supported for one Pick-class function |
| Translate standard PR interpolation to one fixed denominator `k_i` | not supplied; standard theorem leaves denominator free | open bridge |
| Couple four interpolants through one shared polynomial numerator `b` | no source found | open bridge; near-target |
| HB slot order makes the required Pick/Hermite/Hankel matrix positive | no source found | open bridge/local derivation |
| Finite critical data imply half-line positivity of each `F_i` | no source found; exact Sturm/SOS/CAD certificate would suffice for a concrete construction | open bridge |
| Strictness upgrade from nonnegative PR/Pick class to Definition 11.1 strict boundary positivity | standard theorems are usually non-strict or interior-positive; local strict margin needed | open bridge |
| Fixed-numerator vertex-to-interval transfer | local Lemma 11.4 | supported only after one common vertex numerator exists |

## Circularity and Strength Audit
- Equivalent to target:
  - Classical one-function Pick interpolation: NO.
  - Boundary Caratheodory-Fejer interpolation: NO.
  - A theorem saying HB-slot critical-frequency data for every robust quintic
    Kharitonov quadruple produce one common exact `P^5` numerator with
    `F_i>0` for all `i`: YES/near-YES after the accepted Kharitonov and
    fixed-numerator interval reductions.
- Stronger than target:
  - Requiring a common WSPR seed or prescribed Pick/Hankel positivity is a
    stronger sufficient route than the target if it is claimed universally.
  - Requiring monic numerator is an unjustified strengthening and is rejected.
  - Requiring one common storage/certificate matrix is stronger than the
    target and is rejected by prior KYP/Bezoutian packets.
- Independent warrant:
  - Standard PR/NP and boundary CF interpolation: PASS for their own
    one-function statements.
  - Fixed-denominator membership encoding: PASS.
  - Shared-numerator, four-fixed-denominator HB interpolation bridge: FAIL/
    UNCLEAR; no independent source or derivation is recorded.

## Equivalence Smoke Tests
- Exact-match:
  The standard interpolation theorem is not the target. The missing common
  HB interpolation theorem would become the reduced positive target once
  combined with Lemma 11.4.
- Reformulation:
  Expanding `Re[b(j omega)/k_i(j omega)]>0` gives the affine half-line
  inequalities `F_i(t)>0`. A Pick matrix for a free interpolant does not
  reformulate those four shared-numerator inequalities.
- Parameter:
  Degree-bounded interpolation allows a free denominator or spectral-zero
  parameter. Choosing that parameter to equal each fixed `k_i` while retaining
  one common numerator is a new constraint, not part of the source theorem.
- Extremal-domain:
  HB critical points are finite boundary samples. The target requires strict
  positivity on all `t>=0`, including `0` and infinity.
- Rigidity:
  No recovered theorem says the positive-real interpolant satisfying the finite
  data must have denominator `k_i`, or that four such interpolants have one
  common numerator.
- Boundary:
  Interior Pick theorems do not directly cover `s=j omega` boundary nodes.
  Boundary CF theorems cover boundary jets for one Pick function, not four
  coupled fixed-denominator functions.
- Strength:
  Any universal finite-HB-data-to-common-`P^5` theorem would be a strong new
  sufficient theorem for the first open interval case and must be independently
  proved or sourced.
- Source-dependence:
  The local source chapter explicitly leaves higher-order interval-family
  synthesis open; a broad interpolation citation cannot override this without
  an exact theorem statement and precondition ledger.

## Use in Current Proof
- Supported obligation:
  - Standard positive-real interpolation theorems can be cited only as
    one-function interpolation tools.
  - HB critical frequencies and their necessary sign constraints are correctly
    identified.
  - Fixed-denominator all-frequency positivity is exactly the audited
    `F_SPR5(t)>0` condition.
- Limitations:
  - No theorem found turns the finite HB critical-frequency signs into
    all-frequency positivity.
  - No theorem found enforces the required fixed denominators.
  - No theorem found couples four positive-real interpolants through one common
    exact-order-five numerator.
  - No monic-only, WSPR-only, fixed-denominator-only, pairwise, sampled, or
    numerical interpolation statement is enough for the original target.
- Required next action:
  - Do not send this branch to Generator or Verifier as a proof route.
  - If retained, the smallest missing item is a sharply stated bridge lemma:
    either a sourceable fixed-denominator/common-numerator PR interpolation
    theorem, or an exact local semialgebraic/Sturm/SOS/CAD derivation proving
    that a declared HB-slot interpolation construction yields `F_i(t)>0` for
    all four vertices.
  - Recommended next owner: Sketcher only to isolate such a narrow bridge
    statement at `sketch/pr_interpolation_hb_slots_bridge_plan_1.md`, with
    Computation Auditor as sidecar for exact all-frequency certificates. If no
    precise bridge statement is proposed, pop the next Synthesis 5 branch.

## Classification

`needs-bridge-lemma`

The standard positive-real interpolation sources are independently available,
but they do not match the fixed-denominator, shared-numerator, exact-`P^5`,
strict all-frequency problem. The load-bearing HB-slot-to-common-numerator and
finite-data-to-half-line-positivity bridges remain open obligations.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_pr_interpolation_hb_slots_1.md
