# Problem: 5th-Order Interval Family Robust SPR Synthesis

Source context:

- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `sources/interval_systems_robust_spr_synthesis.md`

## Background

For a monic interval polynomial family

```math
K=\{a(s)=s^n+a_1s^{n-1}+a_2s^{n-2}+\cdots+a_n:\ a_i\in[a_i^-,a_i^+],\ i=1,\dots,n\},
```

the cited chapter proves that for low-order stable interval polynomial families `n <= 4`, robust Hurwitz stability guarantees the existence of a fixed polynomial `b(s)` such that `b(s)/a(s)` is strictly positive real for every `a(s) in K`. The chapter explicitly says the corresponding high-order interval-family problem is open and conjecturally positive.

## Target For This Workspace

Settle the first open case `n = 5`:

> Let
>
> ```math
> K=\{a(s)=s^5+a_1s^4+a_2s^3+a_3s^2+a_4s+a_5:\ a_i\in[a_i^-,a_i^+],\ i=1,\dots,5\}
> ```
>
> be a robustly Hurwitz stable interval polynomial family. Does there always exist a fixed real polynomial `b(s)` such that `b(s)/a(s)` is strictly positive real for every `a(s) in K`?

## Accepted Reading

- `robustly Hurwitz stable`: every polynomial in `K` has all roots in the open left half-plane. By Kharitonov theorem, for interval polynomials this can be checked on the four Kharitonov vertex polynomials.
- `strictly positive real`: use the source chapter Definition 11.1 unless a later Definition Auditor packet records a different accepted convention.
- `fixed b(s)`: one polynomial, independent of `a(s)`, with real coefficients and admissible degree under the source definition.
- Terminal result: either a verified proof for all robustly stable fifth-order interval families, or a verified counterexample or obstruction under this accepted reading.

## Initial Obligations

| Obligation | Owner | Status |
|---|---|---|
| Confirm the exact target contract and degree convention for `b(s)` in Definition 11.1 | Sketcher / Definition Auditor if needed | open |
| Decide whether the fifth-order case should be attacked as a proof or counterexample search first | Brainstormer/Synthesis | open |
| If proving: produce a lemma DAG that bridges Kharitonov vertices/segments to the full fifth-order interval family | Sketcher | open |
| If refuting: produce an explicit robustly stable fifth-order interval family and prove no common SPR numerator exists | Counterexample Hunter, then Verifier | open |
| Any finite enumeration or symbolic inequality reduction must be audited | Computation Auditor | open |
