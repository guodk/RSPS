# Target Contract

## Source
- Problem file: `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`.
- Exact target passage: lines 18-28 ask whether every robustly Hurwitz stable monic fifth-order interval family
  `K={s^5+a_1s^4+a_2s^3+a_3s^2+a_4s+a_5 : a_i in [a_i^-,a_i^+]}` admits one fixed real polynomial `b(s)` such that `b(s)/a(s)` is strictly positive real for every `a(s) in K`.
- Local definitions read:
  - Source Definition 11.1, lines 90-98: `P^n` is the set of nth-order real polynomials, `H^n` is the set of nth-order Hurwitz stable polynomials, and `p(s)=b(s)/a(s)` is SPR when `b(s) in P^n`, `a(s) in H^n`, and `Re p(j omega)>0` for every real `omega`.
  - Problem accepted reading, lines 32-35: robustly Hurwitz stable means every member of `K` is Hurwitz stable; SPR uses Definition 11.1; `b(s)` is fixed across all denominators in `K`.
  - Source low-order and open-problem passages: Theorem 11.9 proves the fourth-order interval case, while lines 3311-3313 and 3453-3458 state that the higher-order interval case is open and conjecturally positive.

## Logical Shape
- Requested result: proof or counterexample.
- Main assertion form: universal theorem with an existential witness depending on the interval family.
- Quantifier order and dependencies:
  `For all` real interval endpoints `a_i^- <= a_i^+`, `i=1,...,5`, defining a monic fifth-order interval family `K`, if `K` is robustly Hurwitz stable, `then there exists` a real polynomial `b(s) in P^5`, depending on `K` but not on the selected `a(s) in K`, such that `for all a(s) in K`, `b(s)/a(s) in SPR`.
- Hypotheses:
  - `K` is the displayed monic fifth-order interval family with closed real coefficient intervals.
  - `K` is robustly Hurwitz stable, equivalently every `a(s) in K` lies in `H^5`.
- Conclusions:
  - There is one fixed numerator `b(s)` with real coefficients and source-admissible degree.
  - For every denominator `a(s) in K`, Definition 11.1 holds for `p(s)=b(s)/a(s)`.

## Answer Polarity and Resolution Criteria
- Accepted reading of the question: universal theorem, with a witness polynomial for each admissible interval family.
- Ambiguity audit:
  - The wording "Does there always exist" and the background low-order theorem make this a universal claim over all robustly stable fifth-order interval families.
  - A positive example is not enough. A single counterexample interval family is enough only if it satisfies robust Hurwitz stability and no admissible `b(s) in P^5` can work.
- What would prove the target: an arbitrary-family proof constructing or sourcing a common `b(s) in P^5` and verifying Definition 11.1 for all `a(s) in K`, or equivalently for the accepted Kharitonov vertex reduction with a final bridge back to `K`.
- What would refute the target: one explicit monic fifth-order interval family `K` that is robustly Hurwitz stable, together with a proof that no real `b(s) in P^5` satisfies Definition 11.1 for every `a(s) in K`.
- Single example sufficient? NO for proving the accepted reading.
- Single counterexample sufficient? YES, if all hypotheses and the nonexistence conclusion are proved under Definition 11.1.

## Displayed Conditions and Formula Roles
| Item | Text or label | Role in target | Notes |
|------|---------------|----------------|-------|
| Interval family | `s^5+a_1s^4+a_2s^3+a_3s^2+a_4s+a_5`, `a_i in [a_i^-,a_i^+]` | hypothesis / domain | Monic fifth-order family; endpoints are real and intervals may be degenerate unless later ruled out. |
| Robust Hurwitz stability | every `a(s) in K` has roots in the open left half-plane | hypothesis | Accepted in problem; Kharitonov theorem reduces stability checking to vertices. |
| Fixed numerator | one real polynomial `b(s)` independent of `a(s)` | conclusion / witness | `b` may depend on the interval family `K`; it is not required to be monic by Definition 11.1. |
| Degree convention for `b(s)` | `b(s) in P^5` | definition obligation resolved from source, with audit note | Definition 11.1 uses `b(s) in P^n` for denominator order `n`; hence the target numerator is exact order 5, not merely degree at most 5 or WSPR order 4. |
| SPR condition | `b(s)/a(s)` is strictly positive real | conclusion | Means Definition 11.1: denominator in `H^5` and `Re[b(j omega)/a(j omega)]>0` for all real `omega`. |
| Low-order theorem | source Theorem 11.9 for fourth-order interval families | background, not a hypothesis | It establishes `n=4`; it cannot be applied to `n=5`. |
| High-order open passage | source says higher-order interval problem is open/conjectural | status context | It prevents treating the fifth-order case as settled by the source chapter. |

## Direction Ledger
No equivalence or biconditional is the main target.

| Direction | Assumptions for this direction | Conclusion for this direction | Owner |
|-----------|--------------------------------|-------------------------------|-------|
| main implication | `K` is a robustly Hurwitz stable monic fifth-order interval family | there exists a fixed real `b(s) in P^5` such that `b(s)/a(s) in SPR` for every `a(s) in K` | open route; not generator-ready |

## Named Objects and Construction Semantics
| Object | Accepted definition or construction rule | Source | Replacement/object bridge needed? |
|--------|------------------------------------------|--------|-----------------------------------|
| `P^n` | exact nth-order real polynomials of `s` | source lines 90-91 | YES: source-audit exact order vs at-most-order before final proof. |
| `H^n` | exact nth-order Hurwitz stable polynomials, all roots in the open left half-plane | source lines 91-92 | NO. |
| SPR | Definition 11.1: `b in P^n`, `a in H^n`, and strict positive real part on the imaginary axis for all real frequencies | source lines 94-98 | NO unless a later Definition Auditor changes the accepted convention. |
| WSPR | Definition 11.2 uses numerator in `P^{n-1}` | source lines 101-103 | YES for any route using WSPR; empty WSPR intersection is not a counterexample to the SPR target. |
| Fifth-order Kharitonov vertices | For the monic quintic, the standard/source alternating vertices are expected to be `k1=s^5+a_1^-s^4+a_2^+s^3+a_3^+s^2+a_4^-s+a_5^-`, `k2=s^5+a_1^+s^4+a_2^-s^3+a_3^-s^2+a_4^+s+a_5^+`, `k3=s^5+a_1^+s^4+a_2^+s^3+a_3^-s^2+a_4^-s+a_5^+`, `k4=s^5+a_1^-s^4+a_2^-s^3+a_3^+s^2+a_4^+s+a_5^-` | inferred from source Lemma 11.3 display and standard Kharitonov alternation | YES: exact quintic vertex pattern should be source-audited because the source display uses an ellipsis. |
| Robust-stability Kharitonov reduction | `K` robustly stable iff the four Kharitonov vertices are in `H^5` | problem accepted reading and source Lemma 11.3 | NO for target reading; final proof should cite exact theorem. |
| Fixed-`b` SPR vertex reduction | For an interval family, a fixed `b` works for all `a in K` iff it works for the four Kharitonov vertices | source Lemma 11.4 | YES: load-bearing source-theorem audit needed for exact preconditions and SPR convention. |

## Kharitonov-Vertex Reduction Status
- Stability reduction: accepted for this workspace. Robust Hurwitz stability of `K` may be checked on the four Kharitonov vertices.
- SPR verification reduction for a specified `b`: provisionally available from source Lemma 11.4; it should be audited before supporting a proof or counterexample.
- Existence reduction: once Lemma 11.4 is accepted, the target is equivalent to proving that every robustly stable fifth-order Kharitonov quadruple arising from an interval family admits one common `b(s) in P^5` that is SPR for all four vertices.
- Non-reduction warning: proving that each vertex separately has some numerator is insufficient. The same `b(s)` must work for all vertices.
- Low-order warning: Theorem 11.9 proves the analogous interval result only for fourth order. The source explicitly does not settle `n >= 5`.

## Obstruction Requirements
- Exact claim an obstruction would refute: the main universal implication.
- Hypotheses that the proposed object must satisfy:
  - explicit real intervals for all five coefficients;
  - the resulting monic quintic interval family is robustly Hurwitz stable;
  - the accepted Kharitonov vertices are correctly formed and Hurwitz stable.
- Accepted definitions and construction semantics required:
  - Definition 11.1 SPR with `b(s) in P^5`;
  - fixed-`b` vertex reduction, if the obstruction is proved using only vertices;
  - exact frequency-domain or equivalent semialgebraic characterization of `Re[b(j omega)/a(j omega)]>0`.
- Conclusion failure that must be shown:
  - no real exact-order-five polynomial `b(s)` works for every `a(s) in K`;
  - equivalently, after source audit, no common `b(s) in P^5` works for all four Kharitonov vertices.
- Insufficient obstruction:
  - empty intersection of monic WSPR regions alone;
  - failure of a particular constructive algorithm;
  - examples showing only that a low-order proof pattern does not generalize.

## Open Reading Obligations
- Confirm from the source or a Definition Auditor that `P^n` means exact degree `n`, not degree at most `n`; the source wording strongly indicates exact degree.
- Confirm that Definition 11.1 imposes no independent monicity or Hurwitz-stability requirement on `b(s)` beyond `b(s) in P^5` and the strict positive-real inequality.
- Source-audit Lemma 11.4 for the full interval-family SPR reduction, including whether it applies under Definition 11.1 for all orders and for exact-order numerators.
- Source-audit the exact fifth-order Kharitonov vertex signs, because the chapter display suppresses higher coefficients with an ellipsis.
- If a proof route uses WSPR regions or the WSPR-to-SPR perturbation, source-audit the exact theorem statement and preconditions; WSPR is not the target condition.

## Branching Consequence
- Proof branch may proceed: YES for route exploration and conditional DAG design.
- Generator-ready terminal proof branch: NO until the Lemma 11.4 source audit, exact SPR inequality package, and either a positive core lemma or explicit counterexample candidate are supplied.
- Required next owner if blocked: Source Theorem Scout for reduction/definition theorem audits; Counterexample Hunter or Brainstormer/Synthesis for route selection; Computation Auditor for any symbolic or finite feasibility certificate.
