# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: active Synthesis 3 queued branch, `routes/synthesis_3.md`, rank 4, "Strict KYP/robust LMI completeness for order five"
- Proof obligation: `STATUS.md` active branch 20, requiring an exact strict positive-real/KYP theorem package for one common exact-order-five numerator over the four Kharitonov vertices
- Candidate theorem name: strict KYP / positive-real LMI completeness for the fifth-order four-vertex common SPR numerator problem
- Research/query outputs: local source packets and web/source searches listed below
- Output file: `routes/source_theorem_kyp_order5_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `routes/synthesis_3.md`
- `recovery/branch_recovery_after_synthesis_2.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_packet_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `sources/interval_systems_robust_spr_synthesis.md`

## Sources Searched

| Source or query | Result relevant to this audit | Use status |
|---|---|---|
| Local chapter `sources/design_of_robust_strictly_positive_real_transfer_functions.md` | Definition 11.1, Proposition 11.2, Theorem 11.1, Lemma 11.3, Lemma 11.4, Theorem 11.10, high-order open-problem passages, and bibliography entry for Henrion's LMI paper | Usable for the local SPR convention, exact `P^n` degree, vertex reduction, region convexity, two-polynomial segment theorem, and scope boundary |
| `routes/computation_spr5_encoding_1.md` | Exact `F_SPR5` all-frequency encoding, `b0>0`/`b0=1` scaling audit, Hurwitz checklist, and certificate formats | Usable for fixed-denominator SPR5 semantics and normalization |
| `routes/source_theorem_packet_1.md` | Prior source audit found no fifth-order interval-family theorem; available source theorem is two-polynomial segment only | Scope boundary |
| `routes/source_theorem_four_way_gluing_1.md` | No four-way common-numerator gluing theorem from Helly/KKM/common-convexity sources | Scope boundary |
| `routes/direct_spr_exact_lp_or_qe_2.md` | No exact no-common-SPR obstruction certificate found; several tested boxes had exact common SPR numerators | Non-terminal computational context |
| Boyd, El Ghaoui, Feron, Balakrishnan, *Linear Matrix Inequalities in System and Control Theory*, Section 2.7.2 / notes | Positive-real LMI equivalence for stable controllable systems with `D+D^T>0` | Usable fixed-system KYP/PR source, not a robust interval-family theorem |
| Haddad/Chellaboina-type exposition "Exponentially dissipative nonlinear dynamical systems: a nonlinear extension of strict positive realness", Theorem 4.3 | Strict positive-real KYP equations for a minimal linear system | Usable strict KYP source, modulo definition matching |
| NASA NTRS record for Lozano-Leal and Joshi, "Strictly positive real transfer functions revisited" | Confirms the strict SPR definition issue and relation to the Yakubovich-Kalman lemma; no downloadable theorem statement | Bibliographic/definition-scope support only |
| Search: `"Linear matrix inequalities for robust strictly positive real design" Henrion`, `"robust strictly positive real design" LMI interval polynomial common numerator`, `"strict positive realness of a family of polytopic plants" common Lyapunov` | Found bibliographic records and snippets for robust SPR LMI/design literature, but no exact theorem proving complete fifth-order interval-family common-numerator feasibility | No usable target theorem |
| Boyd LMI book, Chapter 5 quadratic stability notes | For general LDIs/polytopes, stability need not imply quadratic stability | Warning source: common Lyapunov/common-P restrictions are stronger than robust stability/SPR unless separately proved complete |

## Theorem Candidate
- Name: Strict KYP four-vertex LMI equivalence for common exact-order-five SPR numerator.
- Exact usable statement:

Let `K` be a monic quintic interval polynomial family and let
`k_1,...,k_4` be its accepted Kharitonov vertices.  Write

```text
k_i(s)=s^5+a_{i1}s^4+a_{i2}s^3+a_{i3}s^2+a_{i4}s+a_{i5},
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5.
```

For each vertex set

```text
A_i =
[ 0    1    0    0    0  ]
[ 0    0    1    0    0  ]
[ 0    0    0    1    0  ]
[ 0    0    0    0    1  ]
[-a_i5 -a_i4 -a_i3 -a_i2 -a_i1],

B = [0,0,0,0,1]^T,
D = b0,
C_i(b) =
[b5-b0 a_i5, b4-b0 a_i4, b3-b0 a_i3,
 b2-b0 a_i2, b1-b0 a_i1].
```

Then `C_i(b)(sI-A_i)^(-1)B + D = b(s)/k_i(s)`.

If the four vertices are Hurwitz, then for a fixed `b in P^5`,
`b(s)/k_i(s)` is SPR under the local Definition 11.1 for all
`i=1,...,4` if and only if there exist symmetric matrices
`P_i in R^{5 x 5}`, one for each vertex, such that

```text
P_i > 0,

M_i(b,P_i) :=
[ A_i^T P_i + P_i A_i      P_i B - C_i(b)^T ]
[ B^T P_i - C_i(b)                 -2 b0   ] < 0
```

for every `i=1,...,4`.

Consequently, for each fixed robustly Hurwitz quintic interval family `K`,

```text
exists b in P^5 such that forall a in K, b/a is SPR
```

is equivalent to the feasibility of the four strict KYP LMIs above for one
common `b` and four separate matrices `P_1,...,P_4`, together with Lemma
11.4's fixed-numerator interval-to-vertex reduction.

- Source or derivation route:
  - Definition 11.1 and Lemma 11.4 from the local chapter.
  - Fixed-system positive-real LMI theorem from the Boyd et al. LMI book.
  - Strict KYP theorem source from the exponentially dissipative systems paper, plus the strong-positive-real strict LMI form recorded in robust-control references.
  - Companion realization and normalization bridge from `routes/computation_spr5_encoding_1.md`.
- Locator:
  - Local Definition 11.1: `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, around lines 87-105.
  - Local Lemma 11.4: same source, around lines 1790-1817.
  - Local high-order open warning: same source, around lines 3311-3316 and 3455-3458.
  - Boyd et al. PR LMI equivalence: `https://web.stanford.edu/~boyd/lmibook/lmibook.pdf`, Section 2.7.2 / notes around displayed (2.48).
  - Strict KYP source: `https://123deta.com/document/y8gmx7r2-exponentially-dissipative-nonlinear-dynamical-nonlinear-extension-positive-realness.html`, Theorem 4.3.
  - Henrion LMI bibliographic entry: local source bibliography around lines 5046-5049; web records for "Linear matrix inequalities for robust strictly positive real design", IEEE TCSI 49(7), 1017-1020.
- Statement match: adapted. Exact for a fixed finite vertex set when separate `P_i` are allowed; unavailable as a universal fifth-order interval-family existence theorem.

## Component Theorem Audit

### Candidate A: Local Definition 11.1 and exact `P^5` convention

- Exact usable statement:
  `b(s)/a(s)` is SPR if `b(s) in P^n`, `a(s) in H_n`, and
  `Re[b(j omega)/a(j omega)] > 0` for every real `omega`.
- Source or derivation route:
  Local chapter Definition 11.1.
- Statement match:
  Exact for the target convention.
- Use status:
  Usable. It requires an exact fifth-order numerator, not WSPR and not a
  lower-order numerator. It does not impose numerator monicity.

### Candidate B: Fixed-system strict KYP / positive-real LMI

- Exact usable statement:
  For a stable finite-dimensional realization
  `G(s)=C(sI-A)^(-1)B+D` satisfying the standard controllability/minimality or
  strong-positive-real hypotheses in the cited KYP variant, strict positive
  realness is equivalent to a positive-definite storage matrix satisfying a
  strict KYP LMI. In the SISO zero-relative-degree case with `D=b0>0`, this is
  the displayed strict LMI `M(P)<0`.
- Source or derivation route:
  Boyd et al. for the PR LMI equivalence; strict KYP theorem source for the
  strict version; strong-positive-real LMI references for the nonminimal
  strict matrix inequality.
- Statement match:
  Exact for one fixed transfer function after matching the local strict
  frequency definition to the strong/strict KYP convention.
- Use status:
  Usable only as a fixed-denominator theorem. It is not by itself a robust
  interval-family theorem.

### Candidate C: Four-vertex separate-certificate LMI formulation

- Exact usable statement:
  For fixed Hurwitz vertices `k_i`, there exists one common exact-order-five
  numerator `b` making all four ratios SPR if and only if there exist one
  common `b` and four vertex-dependent positive matrices `P_i` satisfying the
  strict KYP LMIs above.
- Source or derivation route:
  Apply Candidate B separately to each vertex.
- Statement match:
  Exact for fixed four-vertex feasibility.
- Use status:
  Usable as a complete nonconservative feasibility formulation for a fixed
  vertex quadruple, provided separate `P_i` are allowed.

### Candidate D: Common-P robust LMI

- Exact usable statement one might hope for:
  There exists one common numerator `b` and one common matrix `P` satisfying
  all four strict vertex LMIs.
- Source or derivation route:
  No source found proving equivalence with robust SPR for this interval-family
  target. Common Lyapunov/common-storage conditions are standard sufficient
  certificates for stronger quadratic/common-storage properties.
- Statement match:
  Not exact for the target.
- Use status:
  Not usable as a complete theorem. A common `P` is sufficient if it satisfies
  the strict LMIs, but requiring it is an added hypothesis unless an independent
  completeness theorem is supplied. The exact formulation must allow separate
  `P_i`.

### Candidate E: Robust interval-family LMI completeness theorem

- Exact usable statement needed to prove the target:

```text
For every robustly Hurwitz stable monic quintic interval family K, the
four-vertex separate-certificate strict KYP LMI system above is feasible for
some common b in P^5.
```

- Source or derivation route:
  Unavailable. The local chapter explicitly leaves higher-order interval
  robust SPR synthesis under investigation/open, while its arbitrary-order
  theorem is only for two-polynomial segments.
- Statement match:
  This is essentially the reduced target statement in KYP variables.
- Use status:
  Not usable as an external theorem. It needs a local derivation or a new
  independent source.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic quintic interval family with coefficient order as in the target | yes | `problem_5th_interval_family.md` | supplied |
| Robust Hurwitz stability of every denominator in `K` | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices are Hurwitz | yes | Lemma 11.3 and accepted reading | supplied under robust stability |
| Fixed numerator independent of the denominator | yes | target statement and Lemma 11.4 | supplied |
| Numerator is exact order five, `b in P^5` | yes | Definition 11.1 and target reading | supplied; excludes WSPR/lower-order terminal use |
| No monicity requirement on numerator | yes | Definition 11.1; `routes/computation_spr5_encoding_1.md` | supplied |
| Optional normalization `b0=1` | useful for computation | strict SPR forces `b0>0`; positive scaling preserves SPR | supported as a chart, not part of original statement |
| Fixed-denominator state-space realization realizes `b/k_i` | yes for KYP | companion realization displayed above | bridge recorded |
| KYP strictness matches local Definition 11.1 | yes | Definition 11.1 plus `b0>0`/zero-relative-degree compactified strictness; strict KYP sources | supported but should be rechecked before terminal proof use |
| Separate certificate matrices `P_i` may be used | yes for completeness | fixed-system KYP applied to each vertex | supplied |
| A single common certificate matrix `P` is required | no | no source; would be stronger | blocker if imposed |
| Fixed-numerator vertex-to-interval reduction | yes after four-vertex feasibility | Lemma 11.4 | supplied |
| Universal feasibility of the four-vertex KYP LMIs for every robustly Hurwitz quintic interval family | yes to prove the target | no source found | open blocker |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Convert a fixed vertex ratio `b/k_i` to a state-space realization | companion realization above; standard controllable canonical form | supported |
| Strict KYP LMI is necessary and sufficient for one fixed ratio | KYP/positive-real sources | supported for fixed systems |
| One common `b` with separate `P_i` is necessary and sufficient for all four vertex ratios | separate application of KYP to each vertex | supported |
| `b0=1` normalization preserves the original `b in P^5` question | `routes/computation_spr5_encoding_1.md`; positive scaling bridge | supported as optional chart |
| Requiring one common `P` preserves completeness | no source; common-P is a stronger common-storage condition | blocker |
| Four vertex ratios imply all interval denominators for the same fixed `b` | local Lemma 11.4 | supported |
| Feasibility of the exact four-vertex KYP system for every robustly Hurwitz quintic interval family | no independent theorem found | open, target-equivalent bridge |
| Exact LMI feasibility for a given rational/algebraic family gives a replayable witness | strict LMI plus exact matrix inequalities can be certified by rational/algebraic margins | bridge to Computation Auditor, not a proof of universal target |

## Circularity and Strength Audit
- Equivalent to target: UNCLEAR for the fixed-family LMI equivalence by itself; YES for the universal claim that the exact four-vertex KYP system is feasible for every robustly Hurwitz quintic interval family.
- Stronger than target: YES if a common `P` matrix is required; YES if the theorem asserts feasibility for broader polytopic/state-space families under only robust stability; NO for the separate-`P_i` fixed-family equivalence.
- Independent warrant: PASS for fixed-denominator strict KYP and for Lemma 11.4; FAIL for universal fifth-order robust LMI feasibility; FAIL for common-P completeness.

## Equivalence Smoke Tests
- Exact-match: the universal feasibility statement for all robustly Hurwitz quintic interval families is the original target after Lemma 11.4 and KYP variable expansion.
- Reformulation: expanding KYP and state-space realizations changes `Re[b(jw)/a(jw)]>0` into strict matrix feasibility for fixed vertices. This is a sound fixed-family encoding, not an existence proof over all families.
- Parameter: `b0=1` is only a chart after proving `b0>0`; it must not be used to exclude lower-leading-coefficient cases before the scaling bridge.
- Extremal-domain: strict frequency positivity includes `t=0` and the high-frequency limit through `b0>0`; no weak closure or non-strict LMI may replace it without an epsilon/margin bridge.
- Rigidity: KYP certificates are not unique. There is no reason pairwise or per-vertex certificates should share one `P`.
- Boundary: Hurwitz stability is needed before the denominator is nonzero on the imaginary axis and before KYP stable-system hypotheses apply.
- Strength: common-P robust LMI feasibility is a strictly stronger certificate class than the target unless a completeness theorem is added.
- Source-dependence: the local SPR source states the higher-order interval-family synthesis problem is open/conjectural; an external theorem proving universal KYP feasibility would need an independent locator, and none was found.

## Use in Current Proof
- Supported obligation:
  - For any fixed robustly Hurwitz quintic interval family, the target
    existence question is exactly reducible to a strict four-vertex KYP LMI
    feasibility problem with one common numerator `b` and separate
    vertex-dependent certificates `P_i`.
  - A certificate may normalize to `b0=1` only after recording the scaling
    bridge.
  - A common-P certificate is sufficient but not necessary for the target.
- Limitations:
  - This packet does not prove that the strict KYP LMIs are feasible for all
    robustly Hurwitz quintic interval families.
  - No independent robust LMI theorem was found that makes common-P or vertex
    LMI feasibility complete for the original universal quantifier structure.
  - Fixed-denominator KYP must not be cited as a robust interval-family
    existence theorem.
- Required next action:
  - Do not dispatch Generator on a proof that only cites KYP.
  - If pursuing this branch positively, Sketcher/Generator would need a new
    local bridge lemma proving universal feasibility of the exact separate-`P_i`
    KYP system over robustly Hurwitz quintic Kharitonov quadruples.
  - If pursuing computation, Computation Auditor can use this packet as an
    exact per-instance feasibility/certificate format, not as terminal evidence
    for the universal target.

## Classification

`needs-bridge-lemma`

The fixed-denominator strict KYP theorem is an independent, usable component,
and it gives a nonconservative LMI formulation for any fixed four-vertex
instance when separate `P_i` certificates are allowed.  The missing bridge is
the universal statement that this exact LMI system is feasible for every
robustly Hurwitz stable monic quintic interval family.  That bridge is
target-equivalent in KYP variables and has no independent source in the
materials searched.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_kyp_order5_1.md
