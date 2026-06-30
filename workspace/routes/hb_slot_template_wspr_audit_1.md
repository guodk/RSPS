# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_2.md`
- `routes/synthesis_3.md`
- `sketch/hb_slot_to_numerator_bridge_plan_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/wspr_algorithm_failure_1.md`

No subagents were spawned. No proof text, `proof.tex`, or `STATUS.md` was
edited. The companion activity log is `logs/hb_slot_template_wspr_audit_1.md`.

## Finite Universe
- Parameters:
  - Four denominator-side vertices. Vertices 1 and 2 are the denominator `A`;
    vertices 3 and 4 are the denominator `B`.
  - For `A`:
    ```text
    E_A(t)=(t-1/10)(t-21/10),
    O_A(t)=(t-101/100)(t-31/10).
    ```
    Hence
    ```text
    a_A(s)=s^5+s^4+(411/100)s^3+(11/5)s^2
           +(3131/1000)s+21/100.
    ```
  - For `B`:
    ```text
    E_B(t)=(t-1)(t-29/10),
    O_B(t)=(t-6/5)(t-16/5).
    ```
    Hence
    ```text
    a_B(s)=s^5+s^4+(22/5)s^3+(39/10)s^2
           +(96/25)s+29/10.
    ```
  - Template parameters:
    ```text
    1 < r1 < 101/100,
    6/5 < r2 < 21/10,
    29/10 < r3 < 31/10,
    lambda > 0.
    ```
  - Template numerator pieces:
    ```text
    C(t)=(t-r1)(t-r3),  L(t)=lambda(r2-t).
    ```
- Constraints:
  - The source HB slot input is satisfied:
    ```text
    max e1 = 1 < 101/100 = min o1,
    max o1 = 6/5 < 21/10 = min e2,
    max e2 = 29/10 < 31/10 = min o2.
    ```
  - Each denominator is Hurwitz by the accepted Hermite-Biehler reading:
    ```text
    A: 0 < 1/10 < 101/100 < 21/10 < 31/10,
    B: 0 < 1 < 6/5 < 29/10 < 16/5.
    ```
  - The audited WSPR numerator condition is exactly
    ```text
    F_i(t)=C(t)E_i(t)+t lambda (r2-t)O_i(t)>0
    ```
    for all `t >= 0` and all four vertices.
- Boundary cases:
  - The slot inequalities are strict; no endpoint equality is used.
  - The refutation uses the exact frequencies `t=3/4` for `A` and `t=18/5`
    for `B`, both strictly inside the sign regimes used below.
  - This is a denominator-side slot counterexample to the template implication,
    not a Kharitonov interval-family obstruction and not a counterexample to
    the accepted SPR target.

## Exhaustiveness
- Argument:
  - For any admissible `r1,r2,r3`, all-frequency WSPR positivity implies
    positivity at the two exact frequencies `t=3/4` and `t=18/5`.
  - At `t=3/4` for denominator `A`, the signs force a lower bound on
    `lambda`.
  - At `t=18/5` for denominator `B`, the signs force an upper bound on
    `lambda`.
  - The lower bound is strictly larger than the upper bound, uniformly over
    the full admissible slot box for `r1,r2,r3`.
- Symmetry or quotient reductions:
  - Only the already-audited `omega -> t=omega^2 >= 0` WSPR encoding is used.
  - No sampled-frequency search, floating minimization, CAD, SDP, LP, or
    solver-status inference is used.
- Missing cases: NONE for the declared HB slot-template implication. The
  original SPR target remains untouched.

## Evidence
- Scripts/tables:
  - Exact rational replay used Python standard-library `fractions.Fraction`
    only; the replay code and output are recorded in
    `logs/hb_slot_template_wspr_audit_1.md`.

### Uniform Lower Bound From `A`

At `t=3/4`, for denominator `A`, one has

```text
1/10 < 3/4 < r1 < 101/100 < r2 < 21/10 < r3 < 31/10.
```

Therefore `C(3/4)E_A(3/4)<0` and
`(3/4)(r2-3/4)O_A(3/4)>0`. Positivity of `F_A(3/4)` implies

```text
lambda >
 ((r1-3/4)(r3-3/4)(3/4-1/10)(21/10-3/4))
 /
 ((3/4)(r2-3/4)(101/100-3/4)(31/10-3/4)).
```

Using `r1>1`, `r3>29/10`, and `r2<21/10`, the right side is strictly larger
than

```text
 ((1-3/4)(29/10-3/4)(3/4-1/10)(21/10-3/4))
 /
 ((3/4)(21/10-3/4)(101/100-3/4)(31/10-3/4))
 = 215/282.
```

Thus every template satisfying `F_A(3/4)>0` must satisfy

```text
lambda > 215/282.
```

### Uniform Upper Bound From `B`

At `t=18/5`, for denominator `B`, one has

```text
1 < r1 < 101/100 < r2 < 21/10 < r3 < 31/10
  < 16/5 < 18/5.
```

Therefore `C(18/5)E_B(18/5)>0` and
`(18/5)(r2-18/5)O_B(18/5)<0`. Positivity of `F_B(18/5)` implies

```text
lambda <
 ((18/5-r1)(18/5-r3)(18/5-1)(18/5-29/10))
 /
 ((18/5)(18/5-r2)(18/5-6/5)(18/5-16/5)).
```

Using `r1>1`, `r3>29/10`, and `r2<21/10`, the right side is strictly smaller
than

```text
 ((18/5-1)(18/5-29/10)(18/5-1)(18/5-29/10))
 /
 ((18/5)(18/5-21/10)(18/5-6/5)(18/5-16/5))
 = 8281/12960.
```

Thus every template satisfying `F_B(18/5)>0` must satisfy

```text
lambda < 8281/12960.
```

### Contradiction

The exact comparison is

```text
215/282 - 8281/12960 = 75193/609120 > 0.
```

Hence the two necessary conditions on `lambda` are incompatible. No admissible
choice of `r1,r2,r3,lambda` can make the slot-template WSPR numerator positive
for all four declared vertices.

## Conclusion Mapping
- Computation result:
  - `HB_TEMPLATE_REFUTED`.
  - The source HB global slot inequalities alone do not imply existence of the
    proposed slot-template parameters `r1,r2,r3,lambda` giving one common
    quartic WSPR numerator.
- Mathematical claim supported:
  - The specific HB slot-template positivity implication selected by
    Synthesis 3 is false as a denominator-side implication from the accepted
    slot inequalities.
  - This rejects only the template
    ```text
    C(t)=(t-r1)(t-r3), L(t)=lambda(r2-t).
    ```
- Remaining proof obligations:
  - This is not a counterexample to the original fifth-order robust SPR
    synthesis target.
  - This is not an empty common-WSPR certificate for any interval family.
  - WSPR remains non-terminal for the accepted target.
  - Next owner should be Orchestrator to pop the active Synthesis 3 branch
    queue; the next queued owner in `routes/synthesis_3.md` is Source Theorem
    Scout for four-way convex/Helly/KKM gluing specialized to SPR numerator
    regions.

## Recommendation
ROUTE_REPAIR_NEEDED for the HB slot-template branch. Do not send this WSPR
template route to Verifier as a terminal result.

COMPUTATION_AUDITOR_DONE output=routes/hb_slot_template_wspr_audit_1.md
