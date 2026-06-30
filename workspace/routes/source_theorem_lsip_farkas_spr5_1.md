# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/target_contract.md`, with active
  Synthesis 4 branch rank 3 in `routes/synthesis_4.md`
- Proof obligation: `STATUS.md` active branch 28, requiring an exact
  linear semi-infinite programming / Gordan-Stiemke / Motzkin-Farkas
  alternative for normalized common `SPR5` feasibility
- Candidate theorem name: strict affine LSIP alternative with finite-support
  Farkas certificate over a compact index set
- Research/query outputs: local route packets listed below and web/source
  locators in `Sources Searched`
- Output file: `routes/source_theorem_lsip_farkas_spr5_1.md`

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
- `routes/brainstorm_after_recovery_obstruction_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/direct_spr_farkas_search_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/source_theorem_packet_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`

## Sources Searched

| Source or query | Result relevant to this audit | Use status |
|---|---|---|
| Local chapter `sources/design_of_robust_strictly_positive_real_transfer_functions.md` | Definition 11.1 gives the exact `P^5` SPR convention; Lemma 11.4 gives the fixed-numerator interval-to-vertex reduction; high-order interval-family passages mark the universal problem as open/conjectural | Usable for SPR convention and final interval bridge only |
| `routes/computation_spr5_encoding_1.md` | Exact affine row formula for normalized `F_SPR5(t;1,b1,...,b5)`, `b0=1` scaling, Hurwitz checklist, and finite-frequency Farkas certificate format | Usable for local encoding and normalization |
| `routes/direct_spr_farkas_search_1.md` and `routes/direct_spr_exact_lp_or_qe_2.md` | Prior finite-row searches found no exact obstruction and several exact positive witnesses; they used the same affine row format | Non-terminal computational context only |
| NEOS Guide, "Semi Infinite Programming" (`https://neos-guide.org/guide/types/semi-infinite/`) | Defines continuous LSIP as affine constraints over a compact index set with continuous coefficient functions | Background source for LSIP model |
| Hettich and Kortanek, "Semi-infinite programming: theory, methods, and applications", SIAM Review 35 (1993), DOI `10.1137/1035089` | Review record says LSIP duality brings finite LP algebra into semi-infinite programming | Background source for LSIP duality |
| Charnes, Cooper, and Kortanek, "Duality in Semi-Infinite Programs and Some Works of Haar and Caratheodory", Management Science 9 (1963), DOI `10.1287/mnsc.9.2.209` | Classical Haar/Caratheodory finite-support duality source | Source context for finite-support LSIP duals |
| Winkler, "Extreme Points of Moment Sets", Math. Oper. Res. 13 (1988), DOI `10.1287/moor.13.4.581`; Winkler arXiv `1204.0249` | Moment-set extreme points have finite atomic representations controlled by the number of moment restrictions | Source context for support reduction |
| Shapiro, "Lectures on Stochastic Programming: Modeling and Theory" notes, Richter-Rogosinski theorem locator | States the finite-support moment replacement theorem and the `q+1` support optimization consequence | Usable source for the support bound route |
| Search terms: `linear semi-infinite programming Farkas lemma continuous compact index set finite support Caratheodory`, `Gordan Stiemke theorem alternative strict inequalities`, `Haar dual finite support semi-infinite linear programming` | Found standard LSIP/Farkas/Haar-duality sources, but no single source with exactly the strict affine statement in this workspace's notation | The exact strict theorem is recorded below by local finite-dimensional separation from these standard ingredients |

## Theorem Candidate
- Name: Compact strict affine LSIP / Gordan-Stiemke-Farkas alternative with
  finite support.
- Exact usable statement:

Let `A` be a nonempty compact Hausdorff space. Let
`q:A -> R` and `v:A -> R^d` be continuous, and set

```text
f_alpha(x) = q(alpha) + v(alpha).x,   x in R^d.
```

Exactly one of the following alternatives holds.

1. Strict uniform feasibility:

```text
there exist x in R^d and delta > 0 such that
f_alpha(x) >= delta for every alpha in A.
```

2. Finite-support nonnegative dual certificate:

```text
there exist alpha_1,...,alpha_m in A and lambda_j >= 0,
not all zero, such that

sum_j lambda_j v(alpha_j) = 0 in R^d,
sum_j lambda_j q(alpha_j) <= 0.
```

The two alternatives are mutually exclusive. If the second alternative holds,
the support may be chosen finite with `m <= d+1` by the moment/extreme-point
support theorem applied to the constraints
`int v dmu = 0` and `mu(A)=1`; ordinary Caratheodory in `R^(d+1)` gives the
weaker fallback `m <= d+2`. For the normalized `SPR5` chart `d=5`, the usable
support bound is therefore `m <= 6` when the moment-support reduction is
accepted, with a conservative Caratheodory fallback `m <= 7`.

Equivalently, in measure form the dual certificate is a finite nonnegative
Borel measure `mu` on `A`, nonzero, with

```text
int_A v dmu = 0,        int_A q dmu <= 0.
```

Normalizing `mu(A)=1` gives the finite-support probability certificate above.

- Source or derivation route:
  - Continuous LSIP model: NEOS Guide and standard LSIP references
    Hettich-Kortanek and Goberna-Lopez.
  - Finite-support/Haar dual context: Charnes-Cooper-Kortanek.
  - Support bound: moment/extreme-point support theorems such as
    Richter-Rogosinski/Winkler; Shapiro's notes give a directly checkable
    locator for replacing moment measures by finite support and for the
    `q+1` optimization support consequence.
  - Exact strict alternative in this notation: finite-dimensional convex
    separation applied to the compact set
    `S={(v(alpha),q(alpha)): alpha in A}` and the closed convex ray
    `{0} x (-infty,0]`, followed by the support theorem above. This derivation
    is independent of the robust SPR target and depends only on finite
    dimensional convexity.
- Locator:
  - NEOS Guide continuous linear SIP definition:
    `https://neos-guide.org/guide/types/semi-infinite/`, lines 62-69 in the
    web extraction.
  - Hettich-Kortanek SIAM Review record:
    `https://iro.uiowa.edu/esploro/outputs/journalArticle/Semi-infinite-programming-theory-methods-and-applications/9984963100402771`,
    lines 17-35 in the web extraction.
  - Charnes-Cooper-Kortanek Management Science record:
    `https://pubsonline.informs.org/doi/10.1287/mnsc.9.2.209`.
  - Shapiro notes Richter-Rogosinski locator:
    `https://sites.gatech.edu/alexander-shapiro/files/2021/03/core.pdf`,
    lines around 1882-1953 in the web extraction.
  - Local Definition 11.1:
    `sources/design_of_robust_strictly_positive_real_transfer_functions.md`,
    around lines 90-101.
  - Local Lemma 11.4:
    `sources/design_of_robust_strictly_positive_real_transfer_functions.md`,
    around lines 1790-1817.
- Statement match: adapted. The theorem is exact for fixed continuous affine
  inequalities over a compact index set. It is not an existence theorem for
  all fifth-order interval families.

## Application To Normalized Common `SPR5`

Let the four accepted Kharitonov vertices be
`k_i(s)=s^5+a_i1 s^4+a_i2 s^3+a_i3 s^2+a_i4 s+a_i5`.
In the normalized exact-order-five numerator chart

```text
b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
x=(b1,b2,b3,b4,b5) in R^5,
```

the audited row from `routes/computation_spr5_encoding_1.md` is

```text
F_i(t;x) = q_i(t) + v_i(t).x,   t >= 0,
```

with

```text
q_i(t) = t^5 - a_i2 t^4 + a_i4 t^3,

v_i(t) =
( a_i1 t^4 - a_i3 t^3 + a_i5 t^2,
 -t^4 + a_i2 t^3 - a_i4 t^2,
 -a_i1 t^3 + a_i3 t^2 - a_i5 t,
  t^3 - a_i2 t^2 + a_i4 t,
  a_i1 t^2 - a_i3 t + a_i5 ).
```

Compactify `t in [0,infty]` by `u=t/(1+t) in [0,1]`, with
`t=u/(1-u)` for `u<1`, and define

```text
hat_F_i(u;x) = (1-u)^5 F_i(u/(1-u);x),  0 <= u < 1,
hat_F_i(1;x) = 1.
```

Then `hat_F_i(u;x)=hat_q_i(u)+hat_v_i(u).x` is continuous affine in `x` on
`[0,1]`. The endpoint `u=1` is continuous because the normalized leading
coefficient is `b0=1`, and all `x`-dependent terms are multiplied by at least
one factor of `(1-u)`.

Set

```text
A = {1,2,3,4} x [0,1],
f_(i,u)(x) = hat_F_i(u;x).
```

For fixed Hurwitz vertices, the common normalized `SPR5` vertex feasibility
condition is exactly

```text
there exists x in R^5 such that F_i(t;x)>0
for every t>=0 and i=1,2,3,4.
```

Because `A` is compact and `f` is continuous, this is equivalent to the
uniform-margin alternative in the theorem.

The dual certificate can be written in the uncompactified finite-frequency row
format used by the computation packets. If `u_j<1`, put
`t_j=u_j/(1-u_j)`; positive factors `(1+t_j)^(-5)` can be absorbed into the
nonnegative multipliers. Thus a replayable finite obstruction certificate is:

```text
choose support rows (i_j,t_j), t_j in [0,infty), and lambda_j >= 0,
not all zero, such that

sum_j lambda_j v_i_j(t_j) = 0 in R^5,
sum_j lambda_j q_i_j(t_j) <= 0.
```

Support at `u=1` is never needed in a dual obstruction certificate: it has
`hat_v=0` and `hat_q=1`, so removing such rows preserves the variable
cancellation and only decreases the constant sum.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Compact index set `A` | yes | compactified `{1,2,3,4} x [0,1]` | supplied after compactification |
| Continuity of `q` and `v` on `A` | yes | polynomial row formula after multiplying by `(1-u)^5` | supplied |
| Affineness in decision variables | yes | `F_SPR5` row in `routes/computation_spr5_encoding_1.md` | supplied |
| Decision dimension `d=5` | yes | normalized chart `x=(b1,...,b5)` | supplied |
| Strict inequalities converted to uniform margin | yes | compactness and continuity of `A` and `f` | supplied |
| `t=0` included | yes | `u=0`, row gives `a_i5 b5` | supplied |
| Continuity and positivity at `t=infty` | yes | `u=1`, normalized leading term `hat_F_i(1)=1` | supplied |
| Normalization `b0=1` preserves exact `P^5` feasibility | yes | strict SPR forces `b0>0`; positive scaling preserves SPR in `routes/computation_spr5_encoding_1.md` | supplied as chart |
| Denominators are Hurwitz | yes for SPR interpretation | target robust stability plus Kharitonov vertices; exact checks needed for a candidate box | supplied as hypothesis, candidate-specific certificate still needed |
| Four vertices suffice for the whole interval family for fixed `b` | yes for terminal target use | local Lemma 11.4; prior source packets | supplied as separate bridge |
| Finite support bound | yes for certificate search | moment support theorem; fallback ordinary Caratheodory | supplied: `<=6` accepted, `<=7` conservative |
| Exact support frequencies and multipliers | yes for an obstruction artifact | not produced by this source package | open for Computation Auditor |
| Explicit robustly Hurwitz bad interval box | yes for target obstruction | not produced by this source package | open for Counterexample Hunter/Computation Auditor |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Continuous strict affine alternative on compact `A` | finite-dimensional separation plus standard LSIP/Farkas context | supported |
| Mutual exclusivity of primal margin and dual certificate | direct weighted-sum check | supported |
| Finite support certificate | Haar/Caratheodory and moment-support sources | supported |
| Support bound for `x in R^5` | moment support theorem gives `<=6`; ordinary Caratheodory gives fallback `<=7` | supported |
| `t in [0,infty]` compactification | explicit `u=t/(1+t)` bridge above | supported |
| Continuity at infinity | normalized compactified row has limit `1` | supported |
| Compact strict feasibility equals all-frequency strict SPR row positivity | compactness of `A`; Definition 11.1 and `F_SPR5` encoding | supported |
| Certificate in compactified rows equals original finite-frequency Farkas format | positive scaling of rows by `(1+t)^(-5)` | supported |
| Fixed four-vertex obstruction implies interval-family obstruction | local Lemma 11.4, if a bad box and exact certificate are supplied | conditional |
| Numerical LP infeasibility implies theorem certificate | no; theorem requires exact support and multipliers | blocker if used |

## Equivalence Smoke Tests

- Exact-match: NO. The theorem is a general fixed-instance affine inequality
  alternative, not the universal fifth-order interval-family SPR assertion.
- Reformulation: NO for the target. Applying it to `F_SPR5` only says a fixed
  four-vertex instance is either feasible or has a finite dual certificate.
  It does not assert which side holds for all robust interval families.
- Parameter: NO. No endpoint boxes, numerator coefficients, or frequencies are
  optimized to prove the universal target.
- Extremal-domain: PASS after audit. The noncompact half-line is replaced by
  the compact interval `[0,1]`, and the infinity endpoint is handled by the
  normalized leading coefficient.
- Rigidity: PASS. No equality case or uniqueness is needed.
- Boundary: PASS with obligations. The theorem includes `t=0` and `t=infty`;
  a terminal obstruction still needs exact Hurwitz stability and Lemma 11.4.
- Strength: NO as a fixed-instance certificate theorem. It is weaker than a
  universal existence or universal obstruction theorem.
- Source-dependence: PASS. The theorem is warranted by convex separation and
  LSIP/Haar-duality sources, not by the SPR target.

## Circularity and Strength Audit
- Equivalent to target: NO.
- Stronger than target: NO.
- Independent warrant: PASS.

The only potentially target-bearing use is negative: if a later computation
packet supplies one explicit robustly Hurwitz interval box and an exact finite
dual certificate, then the certificate would rule out every normalized common
`P^5` SPR numerator for that fixed box. This package by itself supplies no
such box and no such certificate.

## Use in Current Proof
- Supported obligation:
  - The fixed-instance normalized common `SPR5` feasibility problem over the
    four Kharitonov vertices has a complete strict affine alternative.
  - Failure of normalized common feasibility is certifiable by finitely many
    exact frequency rows with nonnegative multipliers canceling all five
    numerator variables and leaving a nonpositive constant.
  - Computation Auditor may search for certificates with support at most `6`
    under the moment-support bound, and should retain `7` as a conservative
    fallback if a verifier declines the sharper support theorem.
- Limitations:
  - This is not a theorem proving existence of a common numerator for all
    robustly Hurwitz fifth-order interval families.
  - It is not a counterexample or target obstruction without an explicit
    interval box, exact robust Hurwitz certificate, accepted Kharitonov
    vertices, and exact dual multipliers.
  - Numerical LP solver status, sampled infeasibility, row limits, or floating
    multipliers do not satisfy the theorem's certificate side.
  - Empty WSPR evidence and common-`P` KYP evidence remain non-terminal under
    the accepted target.
- Required next action:
  - Queue Computation Auditor for an exact finite-support obstruction search
    using the row format above, preferably starting with support bound `6` and
    retaining the `7`-row fallback.
  - If Computation Auditor produces a candidate certificate, route it through
    obstruction review and fresh Verifier only after exact endpoint boxes,
    Hurwitz determinants, dual multipliers, and Lemma 11.4 use are all recorded.
  - Do not dispatch Generator on this package alone.

## Classification

`usable`

The theorem package is usable as a certificate-completeness theorem for fixed
normalized common `SPR5` instances. It is not terminal evidence for either side
of the original fifth-order interval-family problem until paired with an
explicit fixed interval family and an exact finite-support dual certificate.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_lsip_farkas_spr5_1.md
