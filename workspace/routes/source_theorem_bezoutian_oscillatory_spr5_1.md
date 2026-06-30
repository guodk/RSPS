# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/target_contract.md`, with active branch context from `routes/synthesis_4.md`, rank 8
- Proof obligation: exact fixed-denominator Bezoutian/Hermite SPR criterion plus any independent oscillatory/sign-regular/matrix-completion theorem producing one common `b in P^5` for the four Kharitonov vertices, with vertex-dependent certificates allowed and no common-`P` storage assumption
- Candidate theorem name: Bezoutian/Hermite fixed-denominator SPR criterion and oscillatory/sign-regular four-cone completion theorem
- Research/query outputs: local source chapter, prior route packets, and focused external searches listed below
- Output file: `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_4.md`
- `routes/brainstorm_after_recovery_known_theorem_1.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`

No local `memory.md` was present in the RSPR workspace; project-level
`/data/guodk/project/InformalProver/memory.md` was read. No `proof.tex`, proof
candidate, canonical decomposition, or `STATUS.md` was edited. No agents were
spawned.

## Sources And Searches

| Source or query | Relevant content found | Use status |
|---|---|---|
| Local source Definition 11.1/11.2, around lines 87-105 | SPR uses `b(s) in P^n`, `a(s) in H^n`, and strict imaginary-axis positivity; WSPR uses `P^{n-1}` | usable definition source |
| Local source Proposition 11.2, around lines 138-143 | For fixed Hurwitz `a`, the SPR region `Omega_a` is a non-empty open convex cone | fixed-denominator geometry only |
| Local source Theorem 11.5, around lines 1194-1238 | Fixed-denominator SPR/WSPR is exactly characterized by positivity of the even-frequency numerator polynomial and the complete discrimination system | usable fixed-denominator algebraic criterion |
| Local source Bezoutian note, around lines 1138-1140 | The discriminant sequence in Theorem 11.5 can be constructed from principal submatrices of the Bezout matrix of `f` and `f'` | usable Bezoutian implementation detail |
| `routes/computation_spr5_encoding_1.md` | Exact quintic `F_SPR5(t)` and certificate formats for positivity on `t>=0`; `b0>0` normalization audit | usable fixed-denominator encoding |
| `routes/source_theorem_kyp_order5_1.md` | Strict KYP gives a complete fixed-family formulation with one common `b` and separate vertex certificates `P_i`, but no universal feasibility theorem | scope boundary; avoid common-`P` |
| `routes/source_theorem_hb_interlacer_1.md` | Hermite-Biehler and common denominator root-slot structure are sourced; no numerator bridge | scope boundary |
| `routes/source_theorem_obreschkoff_wspr_lift_1.md` | Finite-family WSPR-to-`P^5` lift is conditional; common-WSPR existence is unsourced | scope boundary |
| External searches: `"Bezoutian" "positive real" "strictly positive real"`, `"Hermite matrix" "strictly positive real"`, `"positive real rational function" "Bezoutian"` | Found standard fixed-system positive-real/Bezoutian themes, but no exact theorem giving common `b` for Kharitonov vertex cones | no usable common-numerator theorem |
| External searches: `"oscillatory matrix" "completion" theorem sign regular`, `"sign-regular" matrix completion theorem`, `"totally positive matrix completion" theorem` | Found sign-regular interval/matrix and total-positivity completion themes; no theorem with hypotheses/conclusion matching the four affine SPR numerator cones | no usable completion theorem |

## Theorem Candidate
- Name: Fixed-denominator Bezoutian/Hermite criterion for Definition 11.1 SPR.
- Exact usable statement:

Let

```text
a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 in H^5
```

and

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5 in P^5.
```

Define

```text
F_a,b(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

Then `b(s)/a(s)` is SPR under Definition 11.1 if and only if
`F_a,b(t)>0` for every `t>=0`. Equivalently, the even polynomial
`f_a,b(omega)=F_a,b(omega^2)` has positive leading coefficient and no real
zero. By local Theorem 11.5, this no-real-zero condition is decidable from the
revised sign list of the complete discrimination sequence, which may be
constructed from principal submatrices of the Bezout matrix of `f_a,b` and
`f'_a,b`.

- Source or derivation route:
  - Definition 11.1 from the local chapter fixes `b in P^5`, `a in H^5`, and
    strict positivity.
  - Theorem 11.5 in the same chapter gives the complete discrimination system
    criterion for the even-frequency numerator.
  - The local Bezoutian note states that the relevant discriminant sequence can
    be constructed using the Bezout matrix of `f` and `f'`.
  - `routes/computation_spr5_encoding_1.md` records the exact quintic
    specialization of `F_a,b(t)`.
- Locator:
  - Definition 11.1/11.2: `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, around lines 87-105.
  - Bezoutian construction note: same source, around lines 1138-1140.
  - Theorem 11.5: same source, around lines 1194-1238.
  - Exact `F_SPR5`: `routes/computation_spr5_encoding_1.md`.
- Statement match: adapted/exact for one fixed Hurwitz denominator in the local Definition 11.1 convention.

## Component Theorem Audit

### Candidate A: fixed-denominator algebraic criterion

- Exact usable statement:
  For a fixed `a in H^5`, membership of `b in Omega_a` is exactly the strict
  half-line positivity of `F_a,b(t)`, or equivalently the complete
  discrimination/Bezoutian no-real-root test for `f_a,b(omega)`.
- Source or derivation route:
  Local Definition 11.1, local Theorem 11.5, and the audited `F_SPR5`
  expansion.
- Statement match:
  Exact for fixed denominators and exact-order-five numerators.
- Use status:
  Usable as a fixed-denominator criterion and as a per-vertex certificate
  format. It is not a theorem that a common numerator exists.

### Candidate B: affine positive-definite Hermite/Bezoutian cone in `b`

- Exact usable statement one might want:
  For each fixed vertex `k_i`, there is a Hermite/Bezoutian matrix `H_i(b)`,
  affine in the numerator coefficients, such that `H_i(b)>0` is equivalent to
  `b/k_i` being SPR.
- Source or derivation route:
  Not recovered in this exact form. The local Bezoutian criterion is a
  discrimination sequence for `f_i(omega;b)` and `f'_i(omega;b)`, not an
  affine positive-definite cone in `b`. The strict affine LMI formulation
  already exists through KYP in `routes/source_theorem_kyp_order5_1.md`, with
  vertex-dependent matrices `P_i`.
- Statement match:
  unavailable as stated.
- Use status:
  Not usable as new theorem content. If a future route needs affine matrix
  inequalities, the already audited separate-`P_i` KYP packet is the available
  exact fixed-family encoding.

### Candidate C: oscillatory/sign-regular four-cone completion theorem

- Exact usable statement needed here:

```text
Let k_1,...,k_4 be the Kharitonov vertices of a robustly Hurwitz stable monic
quintic interval family. Let H_i(b) or an equivalent Bezoutian/Hermite object
encode Definition 11.1 SPR for b/k_i, with certificates allowed to depend on
i. Then the denominator Bezoutian/Hermite data are oscillatory or strictly
sign-regular in a way that forces

  intersection_i { b in P^5 : b/k_i is SPR } != empty.

The theorem must produce or guarantee one common exact-order-five numerator
b, without imposing one common storage matrix or using WSPR-only evidence.
```

- Source or derivation route:
  unavailable. Searches found no independent oscillatory, sign-regular,
  total-positive, or matrix-completion theorem with this quantifier pattern.
  Standard sign-regular interval theorems certify sign-regularity for all
  matrices in an interval once matrix entries or vertices are given; total
  positivity completion theorems complete one partial matrix under structural
  minor hypotheses. They do not choose a common numerator parameter satisfying
  four different SPR cones.
- Locator:
  no exact locator found in the local chapter, prior route packets, or focused
  external searches.
- Statement match: unavailable.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family with accepted coefficient order | yes | `problem_5th_interval_family.md`, `sketch/target_contract.md` | supplied |
| Robust Hurwitz stability of `K` | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices are Hurwitz | yes | target accepted reading; local Lemma 11.3 | supplied under robust stability |
| Fixed numerator independent of denominator | yes | target statement | supplied |
| Numerator class is exact `P^5` | yes | Definition 11.1 and `sketch/target_contract.md` | supplied; excludes WSPR-only terminal use |
| No monicity requirement on `b` | yes | Definition 11.1; `routes/computation_spr5_encoding_1.md` | supplied |
| For fixed `a`, denominator has no imaginary-axis zeros | yes | `a in H^5` | supplied |
| For fixed `a`, SPR is equivalent to `F_a,b(t)>0` on `t>=0` | yes | local Theorem 11.5; computation audit | supplied |
| Bezoutian/discrimination test for `f_a,b` | useful | local source note on Bezout matrix of `f` and `f'` | supplied as fixed-denominator test |
| Same `b` satisfies all four vertex tests | yes for target reduction | not supplied by fixed-denominator criteria | open blocker |
| Independent oscillatory/sign-regular theorem forcing nonempty four-cone intersection | yes for this branch to be terminal | no source found | open blocker |
| Common storage matrix `P` | no | explicitly rejected by prior KYP audit and assignment | not required; must not be imposed |
| Fixed-numerator vertex-to-interval reduction | yes after one common `b` exists | local Lemma 11.4 | supplied, conditional |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Definition 11.1 exact-order-five convention | local Definition 11.1; target contract | supported |
| Fixed-denominator half-line polynomial criterion | local Theorem 11.5; `routes/computation_spr5_encoding_1.md` | supported |
| Bezoutian implementation of the no-real-root test | local Bezoutian note for the complete discrimination sequence | supported for fixed denominator |
| Each vertex can have its own certificate matrix/test | fixed-denominator criterion and prior separate-`P_i` KYP audit | supported |
| One common `b` exists because four vertex criteria are separately feasible | no theorem; false as a logical inference | blocker |
| Oscillatory/sign-regular denominator structure forces common numerator | no source found; would be the core positive lemma | open/local-derivation blocker |
| Common-`P` storage completeness | prior KYP audit rejects as stronger than target without source | rejected |
| WSPR-only or common-WSPR evidence settles the target | target contract and WSPR lift audit reject without a `P^5` lift | rejected |
| One common vertex numerator implies one interval-family numerator | local Lemma 11.4 | supported only after common `b` |

## Circularity and Strength Audit
- Equivalent to target: NO for the fixed-denominator Bezoutian/Hermite
  criterion; YES/near-YES for a universal theorem asserting the four
  Kharitonov vertex cones always have a common `b in P^5` under robust
  Hurwitz stability.
- Stronger than target: YES if the theorem requires a common storage matrix
  or common certificate; YES if it requires common WSPR as an intermediate
  without proof that this sufficient route is forced by robust stability.
- Independent warrant: PASS for the fixed-denominator Definition 11.1
  criterion; FAIL/UNCLEAR for the oscillatory/sign-regular matrix-completion
  theorem that would create the common numerator.

## Equivalence Smoke Tests
- Exact-match:
  The fixed-denominator criterion is not the target. The proposed completion
  theorem, once combined with Lemma 11.4, is the positive target in matrix
  language.
- Reformulation:
  Expanding `Re[b(j omega)/a(j omega)]>0` gives affine polynomial
  inequalities in `b`; Bezoutian or Hermite tests only repackage those
  inequalities for each fixed denominator.
- Parameter:
  Positive scaling can normalize `b0=1` only after using the fact that SPR
  forces `b0>0`; no source theorem may silently restrict to monic numerators.
- Extremal-domain:
  Strict positivity is on the full half-line `t>=0`, including `0` and
  infinity through the leading coefficient. A weak or closure-based matrix
  criterion needs a separate margin bridge.
- Rigidity:
  Oscillatory matrices have strong eigenvalue and variation-diminishing
  consequences, but no recovered theorem states that such properties choose a
  common parameter in four affine SPR cones.
- Boundary:
  Hurwitz stability is needed before the denominator sign reduction and before
  any positive-real matrix criterion applies.
- Strength:
  Common-`P`, WSPR, pairwise intersection, and generic matrix completion are
  stronger or different statements and do not preserve the target without
  extra bridges.
- Source-dependence:
  The local chapter explicitly says the higher-order interval-family synthesis
  problem is open/conjectural; no independent source was found overriding that
  warning for the Bezoutian/oscillatory route.

## Use in Current Proof
- Supported obligation:
  - For any fixed Hurwitz quintic denominator, Definition 11.1 SPR for an
    exact-order-five numerator is exactly checkable by `F_SPR5(t)>0` on
    `t>=0`.
  - The same fixed-denominator check may be expressed through the complete
    discrimination sequence and Bezout matrix of `f(omega)=F_SPR5(omega^2)`
    and `f'(omega)`.
  - Vertex-dependent certificates are allowed for fixed-denominator checking;
    this is consistent with the prior separate-`P_i` KYP audit.
- Limitations:
  - Fixed-denominator criteria alone are only encodings of four separate
    membership conditions.
  - No independent oscillatory, sign-regular, or matrix-completion theorem was
    recovered that turns the four Kharitonov vertex cones into a nonempty
    common intersection in `P^5`.
  - This packet supplies no universal interval-family theorem and no
    counterexample.
- Required next action:
  - Do not dispatch Generator on a proof that cites only Bezoutian/Hermite
    fixed-denominator tests.
  - If the branch is kept, the smallest missing mathematical item is a local
    four-cone completion lemma or direct construction, owned by Sketcher or
    Generator/Computation Auditor after a precise lemma statement. It should
    be treated as the core positive bridge, not as a sourced theorem.
  - Alternatively route to another branch with independent construction or
    obstruction evidence.

## Classification

`needs-local-derivation`

The fixed-denominator Bezoutian/Hermite criterion is usable only as a
Definition 11.1 certificate/encoding. The load-bearing theorem that would
produce one common exact-order-five numerator for the four Kharitonov vertices
was not found, and the desired oscillatory/sign-regular completion statement is
target-equivalent or near target-equivalent unless independently sourced.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_bezoutian_oscillatory_spr5_1.md
