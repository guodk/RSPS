# Source Theorem Package

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_1.md`
- `/home/gdk/data/RSPR/workspace/routes/brainstorm_positive_1.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/routes/source_theorem_packet_1.md`
- `/home/gdk/data/RSPR/workspace/logs/source_theorem_scout_1.md`
- `/home/gdk/data/RSPR/workspace/sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- External theorem locators:
  - Ellard and Smigoc, `arXiv:1701.07912`, PDF lines 35-68, for the Hermite-Biehler theorem in the even/odd convention: `https://arxiv.org/pdf/1701.07912`.
  - Marcus, Spielman, and Srivastava, "Interlacing Families I", PDF lines 287-299 and 367-370, for common interlacing: `https://www.cs.yale.edu/homes/spielman/PAPERS/Marcus_Spielman_SrivastavaIFI.pdf`.

No local `memory.md` was found under `/home/gdk/data/RSPR/workspace` or its parent workspace during this audit.

## Theorem Candidate

### Candidate A: Hermite-Biehler For Monic Quintics
- Name: Hermite-Biehler theorem, specialized to a monic fifth-order real polynomial.
- Exact usable statement:
  Let
  ```text
  a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5
  ```
  and write
  ```text
  a(s)=p(s^2)+s q(s^2),
  p(z)=a1 z^2+a3 z+a5,
  q(z)=z^2+a2 z+a4.
  ```
  Equivalently, on the imaginary axis with `t=omega^2`,
  ```text
  a(j omega)=E_a(t)+j omega O_a(t),
  E_a(t)=a1 t^2-a3 t+a5,
  O_a(t)=t^2-a2 t+a4.
  ```
  In this convention, `a` is Hurwitz stable if and only if:
  - the roots of `E_a(t)=p(-t)` and `O_a(t)=q(-t)` are real, positive, and simple;
  - the leading coefficients of `q` and `p` have the same sign; for a monic
    quintic this says `a1>0`;
  - if
    ```text
    E_a(t)=a1(t-e1)(t-e2),  O_a(t)=(t-o1)(t-o2),
    ```
    with increasing positive roots, then
    ```text
    0 < e1 < o1 < e2 < o2.
    ```
  This is the `t=omega^2` form of the source theorem's order
  `0 < x_e1 < x_o1 < x_e2 < x_o2 < ...`; square roots preserve the order.
- Source or derivation route:
  Ellard-Smigoc state the classical Hermite-Biehler theorem for
  `f(x)=p(x^2)+x q(x^2)`: stability is equivalent to real distinct roots of
  `p(-x^2)` and `q(-x^2)`, the leading-sign condition, and the alternating
  root order. This is directly adapted by setting `f=a`.
- Locator:
  `https://arxiv.org/pdf/1701.07912`, lines 35-68. The local computation audit
  records the same imaginary-axis decomposition in
  `routes/computation_spr5_encoding_1.md`, lines 68-85.
- Statement match: adapted.

### Candidate B: Common-Interlacing / Obreschkoff-Type Criterion
- Name: Common interlacing criterion, also an Obreschkoff-type real-rootedness
  criterion.
- Exact usable statement:
  If `f_1,...,f_k` are univariate polynomials of the same degree with positive
  leading coefficients, then they have a common interlacing if and only if
  every nonnegative linear combination
  ```text
  lambda_1 f_1 + ... + lambda_k f_k
  ```
  is real-rooted. For quadratics, this means: if the roots of `f_i` are
  `r_i1 <= r_i2`, a common linear interlacer exists exactly when
  ```text
  max_i r_i1 <= min_i r_i2.
  ```
- Source or derivation route:
  Marcus-Spielman-Srivastava give the definition of common interlacing and
  Lemma 4.5, citing Dedieu, Fell, and Chudnovsky-Seymour antecedents. This is
  enough for the finite four-vertex quadratic use here.
- Locator:
  `https://www.cs.yale.edu/homes/spielman/PAPERS/Marcus_Spielman_SrivastavaIFI.pdf`,
  lines 287-299 and 367-370.
- Statement match: adapted.

### Candidate C: Common-Interlacer Implies Common WSPR/SPR Numerator
- Name: proposed Hermite-Biehler/common-interlacer numerator bridge.
- Exact usable statement needed here:
  From the robust-stability-induced interlacing of the four quintic denominator
  pairs `(E_i,O_i)`, construct one quartic WSPR numerator
  ```text
  c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4
  ```
  such that `c(s)/a_i(s)` is WSPR for all four Kharitonov vertices, or one
  quintic numerator `b(s) in P^5` such that `b(s)/a_i(s)` is SPR for all four.
- Source or derivation route:
  No usable source theorem was found. Hermite-Biehler and the common-interlacing
  criterion give root structure for denominator pieces. They do not by
  themselves solve the affine positivity constraints
  ```text
  F_WSPR5_i(t)>0  for all t>=0, i=1,2,3,4
  ```
  or the corresponding quintic SPR constraints from
  `routes/computation_spr5_encoding_1.md`, lines 92-169.
- Locator:
  unavailable as a sourced theorem. The local source instead warns that the
  higher-order interval-polynomial SPR-invariant numerator question is open at
  `sources/design_of_robust_strictly_positive_real_transfer_functions.md`,
  lines 3451-3458.
- Statement match: unavailable.

## Even/Odd Decomposition And Sign Convention

For every monic quintic denominator in the source coefficient convention,
```text
a(j omega)
  = (a1 omega^4 - a3 omega^2 + a5)
    + j(omega^5 - a2 omega^3 + a4 omega).
```
With `t=omega^2`,
```text
E_a(t)=a1 t^2-a3 t+a5,
O_a(t)=t^2-a2 t+a4.
```
The Hermite-Biehler order for a Hurwitz monic quintic is therefore
```text
0 < root_1(E_a) < root_1(O_a) < root_2(E_a) < root_2(O_a).
```
This is the sign convention relevant to `a(j omega)`, not the increasing order
of the negative roots of `p(z)=a1 z^2+a3 z+a5` and `q(z)=z^2+a2 z+a4`.

For a monic WSPR numerator
```text
c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4,
```
the corresponding imaginary-axis pieces are
```text
C(t)=t^2-x2 t+x4,
L(t)=x3-x1 t,
c(j omega)=C(t)+j omega L(t).
```
For a fixed Hurwitz denominator, WSPR is exactly
```text
C(t)E_a(t)+t L(t)O_a(t)>0 for all t>=0,
```
which is the `F_WSPR5(t)` polynomial in
`routes/computation_spr5_encoding_1.md`, lines 148-164. This positivity
condition is not identical to saying that `C` or `L` is a common interlacer of
the denominator pieces.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family in the source coefficient order | yes | `problem_5th_interval_family.md`; `sketch/target_contract.md` | supplied |
| Robust Hurwitz stability of every member of `K` | yes | target hypothesis | supplied as hypothesis |
| Kharitonov reduction for stability | yes for vertex language | `sources/...`, Lemma 11.3, lines 1792-1796; accepted reading in problem file | supplied |
| Fixed-numerator interval-to-vertex SPR reduction | yes for terminal target | `sources/...`, Lemma 11.4, lines 1800-1813 | supplied as source reduction, but not a numerator existence theorem |
| SPR numerator class is `P^5`; WSPR numerator class is `P^4` | yes | Definition 11.1/11.2, `sources/...`, lines 90-103 | supplied |
| Hermite-Biehler strict root order for each Hurwitz quintic | yes | Ellard-Smigoc theorem locator above | supplied |
| Every even/odd piece from the interval family participates in a Hurwitz polynomial | yes | because coefficients split independently in `K` | supplied by target family shape |
| Common interlacer criterion for finite real-rooted quadratics | yes for denominator common separators | MSS Lemma 4.5 locator above | supplied |
| Theorem converting denominator common separators to a common WSPR or SPR numerator | yes for this branch to be terminal | no source found | open blocker |
| Simultaneous WSPR-to-SPR perturbation for four vertices | needed only after a common WSPR numerator exists | Theorem 11.4, `sources/...`, lines 914-999, plus finite-minimum bridge | plausible bridge, still must be written |

## Robust-Stability Interlacing Audit

Robust Hurwitz stability does give strong common interlacing data for the
denominator pieces. Let
```text
E_K={a1 t^2-a3 t+a5 : ai in [ai-,ai+] for i=1,3,5},
O_K={t^2-a2 t+a4 : ai in [ai-,ai+] for i=2,4}.
```
For every `E in E_K` and `O in O_K`, the polynomial
```text
s O(s^2)+E(s^2)
```
belongs to the interval family `K`, hence is Hurwitz stable by hypothesis.
Hermite-Biehler therefore gives, for the sorted positive roots,
```text
e1(E) < o1(O) < e2(E) < o2(O)
```
for every such pair. Compactness of the closed coefficient box and strict
Hurwitz stability give positive separation margins; in particular,
```text
sup_E e1(E) < inf_O o1(O),
sup_O o1(O) < inf_E e2(E),
sup_E e2(E) < inf_O o2(O).
```
Consequences:
- The even quadratics in `E_K`, hence the even pieces of the four Kharitonov
  vertices, have a common linear interlacer.
- The odd quadratics in `O_K`, hence the odd pieces of the four Kharitonov
  vertices, have a common linear interlacer.
- More strongly, the even and odd root slots are globally separated in the
  order `E_1` slot, `O_1` slot, `E_2` slot, `O_2` slot.

This is useful denominator geometry, but it is not yet a common numerator. The
missing step is an exact bridge from these global root slots to positivity of
`C E_i + t L O_i` for one common numerator choice, or directly to positivity
of the quintic SPR numerators `F_SPR5_i`.

## Obreschkoff/Common-Interlacer Use Audit

The common-interlacing theorem can be used non-circularly in two limited ways:

1. Denominator-piece certification:
   Because robust stability plus Hermite-Biehler implies all convex
   combinations in the even-piece family and odd-piece family are real-rooted,
   the common-interlacing theorem independently certifies common linear
   interlacers for those quadratic families.

2. Candidate bridge testing:
   If Sketcher proposes a numerator construction whose validity reduces to
   real-rootedness of a finite same-degree family or all its nonnegative linear
   combinations, the common-interlacing theorem is an admissible source for
   that subclaim.

The theorem cannot currently be used to assert a common WSPR or SPR numerator.
Its conclusion is a common interlacing polynomial for already-given
real-rooted polynomials. The numerator synthesis problem asks for coefficients
`x1,...,x4` or `b0,...,b5` satisfying strict positivity inequalities against
four different denominators. That is a different quantifier pattern.

## Circularity and Strength Audit
- Equivalent to target:
  - Hermite-Biehler alone: NO.
  - Common-interlacing theorem alone: NO.
  - "common interlacer implies common WSPR/SPR numerator" bridge: UNCLEAR; if
    stated for every robustly stable fifth-order interval family, it is a new
    core lemma strong enough, with source reductions, to settle the target
    positively.
- Stronger than target:
  - Hermite-Biehler/common-interlacing denominator structure: NO.
  - A universal common-WSPR bridge: YES relative to a WSPR subclaim, but it
    would imply the target after Theorem 11.4 and Lemma 11.4.
- Independent warrant:
  - Hermite-Biehler: PASS.
  - Common-interlacing criterion: PASS.
  - Numerator bridge: FAIL/UNCLEAR; no independent source found.

## Use in Current Proof
- Supported obligation:
  - Exact Hermite-Biehler statement specialized to monic quintics.
  - Correct `a(j omega)` even/odd decomposition and root-order convention.
  - A non-circular source for common interlacers of finite real-rooted
    quadratic denominator families.
  - Audit that robust Hurwitz stability gives common denominator root slots for
    the four Kharitonov vertices.
- Limitations:
  - No theorem found says those common denominator root slots imply a common
    WSPR numerator.
  - No theorem found says empty or nonempty WSPR intersection is equivalent to
    the accepted SPR target.
  - The local source explicitly marks the higher-order interval-family
    SPR-invariant numerator question as open.
- Route status:
  Currently blocked as a terminal route. It is viable only as a
  sufficient-subclass or lemma-discovery sidecar unless a new bridge lemma is
  supplied.
- Required next action:
  Recommended next owner is Sketcher only for a narrow bridge DAG, with
  Computation Auditor as a sidecar for the algebraic inequalities. Do not send
  this directly to Generator as a proof route.

## Bridge Obligations If Sketcher Keeps The Route

| Obligation | Proposed owner | Exact requirement |
|------------|----------------|-------------------|
| HB-to-global-slot lemma | Sketcher | State a lemma using `E_K` and `O_K` that robust stability implies the global root-slot inequalities above, with compactness/strictness separated from Hermite-Biehler. |
| Numerator parameterization | Sketcher | Decide whether the route targets WSPR `c(s)=s^4+x1s^3+x2s^2+x3s+x4` or direct SPR `b(s) in P^5`; do not mix them. |
| Slot-to-WSPR construction | Sketcher, then Computation Auditor | Give explicit `C(t)=t^2-x2t+x4` and `L(t)=x3-x1t` from the global slots, and prove `C(t)E_i(t)+tL(t)O_i(t)>0` on `t>=0` for all four vertices. |
| Exact positivity audit | Computation Auditor | Certify the resulting inequalities symbolically, e.g. by sign-table, Sturm, exact SOS, or CAD over the declared slot inequalities. |
| Simultaneous WSPR-to-SPR lift | Sketcher | If WSPR succeeds, use source Theorem 11.4 for each vertex and a finite minimum over four vertices to choose one positive `epsilon`; record the exact direction polynomial and strictness margin. |
| Vertex-to-interval bridge | Sketcher | Use source Lemma 11.4 only after a single common SPR numerator for the four vertices has been obtained. |
| Non-circularity check | Verifier later | Confirm the slot-to-WSPR lemma is not merely a restatement of common WSPR/SPR existence under renamed variables. |

## Classification

`needs-bridge-lemma`

The sourced theorems are usable for denominator interlacing structure, but no
usable theorem was found that turns that structure into a common numerator for
the fifth-order interval-family target.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_hb_interlacer_1.md
