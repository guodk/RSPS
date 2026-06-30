# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_4.md`
- `routes/brainstorm_after_recovery_direct_constructive_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/positive_basis_spr5_constructor_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- Supporting context: `sketch/hb_slot_to_numerator_bridge_plan_1.md`,
  `logs/hb_slot_template_wspr_audit_1.md`,
  `logs/positive_basis_spr5_constructor_1.md`, and
  `logs/direct_spr_exact_lp_or_qe_2.md`.

No subagents were spawned. No `proof.tex`, proof candidate, canonical lemma
DAG, or `STATUS.md` was edited. The companion activity log is
`logs/direct_hb_two_quadratic_spr5_audit_1.md`.

## Finite Universe
- Parameters:
  - Four denominator vertices, with
    ```text
    E_i(t)=a_{1i}t^2-a_{3i}t+a_{5i},  O_i(t)=t^2-a_{2i}t+a_{4i}.
    ```
  - Full exact-order-five numerator split
    ```text
    B_e(t)=b1 t^2-b3 t+b5,
    B_o(t)=b0 t^2-b2 t+b4,
    ```
    using the normalized chart `b0=1` when testing feasibility.
  - The exact SPR condition for each vertex is
    ```text
    F_i(t)=B_e(t)E_i(t)+t B_o(t)O_i(t)>0
    for every t>=0.
    ```
  - HB denominator-slot data are used only as geometry:
    ```text
    e_{i1}<o_{i1}<e_{i2}<o_{i2}
    ```
    and the global strict separations recorded in
    `routes/source_theorem_hb_interlacer_1.md`.
- Constraints:
  - The route is direct `P^5` SPR. WSPR, `b0=0`, and the refuted quartic
    template are not terminal evidence.
  - Candidate acceptance requires exact all-frequency positivity, checked by
    Sturm root counts for every substituted `F_i(t)`.
  - Positive scaling justifies `b0=1`, because strict SPR forces `b0>0`.
- Boundary cases:
  - `t=0` is included through `F_i(0)=a_{5i}b5>0`.
  - `t=infinity` is included through the leading coefficient `b0=1>0`.
  - The HB diagnostic pair uses closed rational root data but is not itself a
    terminal interval-family obstruction or proof.

This audit is not an exhaustive CAD/QE proof over all robustly Hurwitz
quintic interval families. It is an exact diagnostic and finite-menu audit of
the direct two-quadratic steering architecture.

## Exhaustiveness
- Argument:
  - For every displayed candidate numerator, the exact identity
    `F_i=B_eE_i+tB_oO_i` was expanded over `Q[t]`.
  - For each substituted polynomial, exact Sturm sequences showed
    `F_i(0)>0`, positive leading coefficient, and zero roots in `(0,infty)`.
    This covers all frequencies for that candidate and those vertices.
  - A finite rational root-pair menu was also tested on the HB
    slot-template diagnostic pair. That search is exhaustive only for the
    displayed finite root set and scale set recorded in the log.
- Symmetry or quotient reductions:
  - Only the accepted even-frequency reduction `omega -> t=omega^2>=0` was
    used.
- Missing cases:
  - No universal rule was found for choosing the roots or scales of `B_e` and
    `B_o` from interval endpoints or HB slots.
  - No CAD/QE, exact cell decomposition, or symbolic sign-table certificate
    was produced for the full continuum of possible root/scale choices.
  - No exact refutation of all full `P^5` two-quadratic numerators was
    obtained for any robust interval box.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` through
    `uv run python -B -u -`.
  - The replay outputs and finite-menu scope are recorded in
    `logs/direct_hb_two_quadratic_spr5_audit_1.md`.

### Full Split Formula
For
```text
b(s)=b0s^5+b1s^4+b2s^3+b3s^2+b4s+b5
```
and
```text
a_i(jomega)=E_i(t)+jomega O_i(t),  t=omega^2,
```
one has exactly
```text
Re(b(jomega) overline(a_i(jomega))) =
B_e(t)E_i(t)+tB_o(t)O_i(t).
```
This is the same `F_SPR5` polynomial audited in
`routes/computation_spr5_encoding_1.md`, but grouped into the two numerator
quadratics requested in the assignment.

### HB Slot-Template Counterexample Diagnostic
The WSPR template counterexample from
`routes/hb_slot_template_wspr_audit_1.md` has two denominators:
```text
A=s^5+s^4+(411/100)s^3+(11/5)s^2+(3131/1000)s+21/100,
B=s^5+s^4+(22/5)s^3+(39/10)s^2+(96/25)s+29/10.
```
Their HB root data satisfy the global slot inequalities:
```text
A: E roots 1/10, 21/10; O roots 101/100, 31/10.
B: E roots 1, 29/10;   O roots 6/5, 16/5.
```

The old WSPR template is refuted there, but a direct full `P^5` split works.
One exact witness is
```text
B_e(t)=(t-1/10)(t-3/2),
B_o(t)=(t-201/200)(t-31/10),
```
so
```text
b(s)=s^5+s^4+(821/200)s^3+(8/5)s^2+(6231/2000)s+3/20.
```
Substitution gives
```text
F_A(t)=t^5-(1443/200)t^4+(386361/20000)t^3
       -(1088873/50000)t^2+(18177261/2000000)t+63/2000,
F_B(t)=t^5-(1501/200)t^4+(7807/400)t^3
       -(100907/5000)t^2+(168463/25000)t+87/200.
```
Exact Sturm signs give variation pairs `(V(0),V(infty))=(2,2)` for both
`F_A` and `F_B`, hence zero positive roots. Since the constant and leading
coefficients are positive, this proves `F_A(t),F_B(t)>0` on `[0,infty)`.

Conclusion from this diagnostic: the HB WSPR template refutation does not
refute the broader direct full-`P^5` two-quadratic architecture.

### Stress-Box Diagnostics
The known stress boxes from `routes/direct_spr_exact_lp_or_qe_2.md` were
replayed through the full split using the exact binomial atoms already
certified in `routes/positive_basis_spr5_constructor_1.md`.

For `b_rho(s)=(s+rho)^5`,
```text
B_e(t)=rho(5t^2-10rho^2 t+rho^4),
B_o(t)=t^2-10rho^2t+5rho^4.
```
Thus the full split has real quadratic roots
```text
B_e roots: rho^2(1 +/- 2/sqrt(5)),
B_o roots: rho^2(5 +/- 2sqrt(5)).
```

| box | exact `rho` | Sturm variation pairs for `k1,k2,k3,k4` |
|---|---:|---|
| endpoint cell `r=1/10` | `1` | `(2,2),(1,1),(2,2),(2,2)` |
| positive seed | `91/200` | `(2,2),(1,1),(2,2),(1,1)` |
| `stress1` | `3/2` | `(2,2),(2,2),(2,2),(2,2)` |
| `stress2` | `87/100` | `(1,1),(1,1),(1,1),(1,1)` |
| `stress3` | `69/50` | `(2,2),(2,2),(2,2),(2,2)` |

These are exact all-frequency positive certificates for the tested boxes.
However, the successful quadratic-root placements do not stabilize into a
single HB-slot rule. For example, in the HB diagnostic witness the roots sit
on or inside denominator root slots and gaps; in the stress-box binomial
witnesses, the first and second roots of `B_e` and `B_o` move across different
global slot regions. These placements are useful diagnostics, not a universal
slot-steering theorem.

### Negative Diagnostics
- The denominator-200 binomial scan on the HB diagnostic pair found no
  successful `rho=m/200` for `1<=m<=1000`; the direct rational root-pair
  witness above shows this is only a binomial-subfamily failure.
- The coefficient-midpoint numerator was already exactly refuted on the three
  stress boxes in `routes/positive_basis_spr5_constructor_1.md`; this remains
  a deterministic-rule failure only, not an SPR-target obstruction.
- No exact contradiction was found for the full two-quadratic `P^5` family.

## Conclusion Mapping
- Computation result:
  - `HB_SPR_STEERING_NO_CERT`.
  - Flexible full-`P^5` choices of `B_e` and `B_o` can produce exact positive
    all-frequency witnesses on the HB slot-template diagnostic and on all
    accumulated stress boxes.
  - No repeatable universal root/scale rule from global HB slots was found.
  - No declared full-`P^5` steering architecture was exactly refuted, except
    for narrower deterministic subfamilies already known to fail, such as the
    coefficient-midpoint rule and finite binomial anchor menus.
- Mathematical claim supported:
  - The refuted WSPR template
    `C(t)=(t-r1)(t-r3), L(t)=lambda(r2-t)` should not be promoted to a
    refutation of direct SPR steering.
  - The full two-quadratic split remains a viable non-terminal constructive
    search direction.
- Remaining proof obligations:
  - State an endpoint-defined or HB-slot-defined rule for choosing the roots
    and scales of `B_e,B_o`, or give an exact finite cell decomposition with
    candidate choices.
  - Certify the rule on the full semialgebraic HB slot domain using Sturm
    sign tables, CAD/QE, exact SOS/Markov-Lukacs identities, or another
    replayable certificate.
  - Before terminal target use, discharge the fixed-numerator
    Kharitonov-vertex-to-interval SPR bridge recorded in
    `sketch/target_contract.md`.
  - Do not use local examples, sampled searches, WSPR evidence, or solver
    status as terminal evidence.

## Recommendation
NEEDS_MORE_EVIDENCE.

The best continuation is not Generator handoff yet. A useful next computation
branch would either search for an endpoint-defined single- or two-root anchor
rule for `B_e,B_o`, or produce a CAD/QE-style cell certificate for a declared
finite menu of two-quadratic choices.

COMPUTATION_AUDITOR_DONE output=routes/direct_hb_two_quadratic_spr5_audit_1.md
