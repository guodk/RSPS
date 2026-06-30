# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_1.md`
- `/home/gdk/data/RSPR/workspace/sources/design_of_robust_strictly_positive_real_transfer_functions.md`, especially Definitions 11.1 and 11.2, the coefficient formula preceding Theorem 11.1, Theorem 11.5, Lemma 11.4, and the high-order open-problem warning near Example 11.10.

## Finite Universe
- Parameters:
  - Denominator coefficients `a1,...,a5` in
    `a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`.
  - General SPR numerator coefficients `b0,...,b5` in
    `b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`.
  - Monic WSPR numerator coefficients `x1,...,x4` in
    `c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4`.
  - Frequency variable `omega in R`, reduced to `t=omega^2 >= 0`.
- Constraints:
  - The denominator must be Hurwitz stable. For fixed `a`, this supplies
    `|a(j omega)|^2 > 0` for every real `omega`.
  - SPR under Definition 11.1 uses an admissible exact fifth-order numerator
    `b in P^5`. The source imposes no monicity condition on `b`.
  - WSPR under Definition 11.2 uses an admissible fourth-order numerator
    `c in P^4`; the monic chart above is the source's normalized WSPR region
    chart, not the accepted terminal target.
- Boundary cases:
  - `t=0` is included and gives the constant numerator constraints
    `a5 b5 > 0` for SPR and `a5 x4 > 0` for the monic WSPR chart.
  - `t=infinity` is encoded by the leading coefficient: `b0 > 0` for SPR,
    and `a1-x1 > 0` for the displayed WSPR chart.
  - A Hurwitz denominator has no imaginary-axis root, so no denominator zero
    occurs at any `t >= 0`.
  - The case `b0=0` is not an exact `P^5` SPR numerator. It may describe a
    lower-order or WSPR-like numerator, but it cannot be used as terminal SPR
    evidence under the accepted target without a separate definition change.

This audit is not a finite enumeration. It is a symbolic semialgebraic
encoding audit. The only quotient reduction is the even-frequency reduction
`omega -> t=omega^2`.

## Exhaustiveness
- Argument:
  - For real coefficients,
    `Re(b(j omega)/a(j omega)) =
    Re(b(j omega)a(-j omega))/|a(j omega)|^2`.
  - The source formula gives
    `Re(b(j omega)/a(j omega)) =
    (sum_{l=0}^n c_l omega^{2(n-l)})/|a(j omega)|^2`,
    where
    `c_l=sum_{k=0}^n a_k x_{2l-k}(-1)^{l+k}`,
    `a_0=1`, and out-of-range `a_i,x_i` are zero.
  - For `n=5`, this accounts for all products in
    `b(j omega)a(-j omega)`. Odd powers are purely imaginary and drop out.
  - Since `omega^2` maps `R` onto `[0,infty)`, strict positivity for every
    real `omega` is exactly strict positivity of the derived real polynomial
    on `[0,infty)`, once Hurwitz stability gives denominator positivity.
- Symmetry or quotient reductions:
  - Only the symmetry `omega` and `-omega` is used. No Kharitonov, interval,
    monic, or WSPR-to-SPR reduction is performed in this audit.
- Missing cases: NONE for a fixed Hurwitz quintic denominator and the displayed
  SPR/WSPR numerator classes. Interval-family and fixed-numerator vertex
  reductions remain separate source-theorem obligations.

## Evidence

### Denominator Positivity
For
`a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`,
one has

```text
a(j omega)
  = (a1 omega^4 - a3 omega^2 + a5)
    + j(omega^5 - a2 omega^3 + a4 omega).
```

With `t=omega^2`,

```text
D_a(t) := |a(j omega)|^2
        = (a1 t^2 - a3 t + a5)^2
          + t(t^2 - a2 t + a4)^2.
```

If `a in H^5`, then `D_a(t)>0` for all `t>=0`: otherwise
`a(j omega)=0` for some real `omega`, contradicting open left-half-plane
stability. Therefore the sign of the real part is exactly the sign of the
polynomial numerator below.

### Exact SPR5 Numerator
Let

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5.
```

The exact even-frequency numerator is

```text
N_SPR5(omega)
  = b0 omega^10
    + (a1 b1 - a2 b0 - b2) omega^8
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) omega^6
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) omega^4
    + (-a3 b5 + a4 b4 - a5 b3) omega^2
    + a5 b5.
```

Equivalently, in `t=omega^2`,

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

Thus, for a fixed Hurwitz denominator `a` and an exact fifth-order real
numerator `b`, Definition 11.1 is equivalent to

```text
F_SPR5(t) > 0 for every t >= 0.
```

The denominator condition is already supplied by `a in H^5` through
`D_a(t)>0`. Strict positivity of `F_SPR5` also forces `b0>0`; hence a
positive scaling may normalize `b0=1` in a search, but that normalization is
a chart choice and must be explicitly recorded in any infeasibility proof.

### WSPR Quartic Numerator For Quintic Denominators
For the WSPR chart

```text
c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4,
```

embed `c` into the general quintic numerator slots by

```text
b0=0, b1=1, b2=x1, b3=x2, b4=x3, b5=x4.
```

Substitution in `F_SPR5` gives the WSPR numerator

```text
F_WSPR5(t)
  = (a1 - x1) t^4
    + (x3 - a1 x2 + a2 x1 - a3) t^3
    + (a1 x4 - a2 x3 + a3 x2 - a4 x1 + a5) t^2
    + (-a3 x4 + a4 x3 - a5 x2) t
    + a5 x4.
```

For a fixed Hurwitz quintic denominator `a`, the displayed monic WSPR chart
is equivalent to

```text
F_WSPR5(t) > 0 for every t >= 0.
```

This WSPR condition is non-terminal for the accepted target. A common WSPR
quartic numerator can only support the target after an audited lift or
perturbation bridge to a common `P^5` SPR numerator. Empty common WSPR
intersection is not a counterexample to the accepted SPR target.

### Fifth-Order Hurwitz Checklist
For a monic quintic

```text
h(s)=s^5+alpha1 s^4+alpha2 s^3+alpha3 s^2+alpha4 s+alpha5,
```

the Hurwitz matrix is

```text
H =
[ alpha1  alpha3  alpha5  0       0      ]
[ 1       alpha2  alpha4  0       0      ]
[ 0       alpha1  alpha3  alpha5  0      ]
[ 0       1       alpha2  alpha4  0      ]
[ 0       0       alpha1  alpha3  alpha5 ].
```

Let `Delta_k` be the leading `k by k` principal determinant. Then

```text
Delta1 = alpha1,

Delta2 = alpha1 alpha2 - alpha3,

Delta3 = alpha1 alpha2 alpha3
         - alpha1^2 alpha4
         - alpha3^2
         + alpha1 alpha5,

Delta4 = alpha4 Delta3
         - alpha5(alpha1 alpha2^2
                  - alpha1 alpha4
                  - alpha2 alpha3
                  + alpha5)

       = alpha1 alpha2 alpha3 alpha4
         - alpha1 alpha2^2 alpha5
         + alpha2 alpha3 alpha5
         - alpha1^2 alpha4^2
         - alpha3^2 alpha4
         + 2 alpha1 alpha4 alpha5
         - alpha5^2,

Delta5 = alpha5 Delta4.
```

The exact Routh-Hurwitz condition is

```text
Delta1 > 0, Delta2 > 0, Delta3 > 0, Delta4 > 0, Delta5 > 0.
```

Equivalently, a verifier may check

```text
alpha_i > 0 for i=1,...,5,
Delta2 > 0,
Delta3 > 0,
Delta4 > 0.
```

The coefficient-positivity checks are redundant with Hurwitz stability but
are useful in certificates. For interval-family robust stability, this
checklist should be applied exactly to the four accepted Kharitonov vertices;
the vertex pattern and the fixed-numerator interval reduction are source
obligations outside this computation audit.

### Positivity Certificates On `[0,infty)`
For a univariate polynomial `P(t)` with exact rational or algebraic
coefficients, either of the following is verifier-checkable.

1. Sturm certificate:
   - Give the exact Sturm sequence for `P`.
   - Prove `P(0)>0`.
   - Prove the number of roots in `(0,infty)` is zero by exact sign variations
     at `0` and `+infty`.
   - Then `P(t)>0` for every `t>=0`.

2. Markov-Lukacs/SOS certificate:
   - Give an exact identity
     `P(t)=sigma0(t)+t sigma1(t)`,
     where `sigma0` and `sigma1` are sums of squares over the exact coefficient
     field, with degree bounds matching `deg P`.
   - For strict positivity, give a rational `epsilon>0` and certify
     `P(t)-epsilon(1+t)^d = sigma0(t)+t sigma1(t)` on `[0,infty)`, where
     `d=deg P` or a declared upper degree. This compactifies the check at
     infinity and records an explicit strictness margin.

Numerical roots, sampled plots, floating SDP Gram matrices, or solver status
messages are evidence only. They become audit-grade only after conversion to
exact Sturm signs, exact SOS identities, or another exact semialgebraic
certificate.

### Strictness Margins
A strict SPR or WSPR certificate should avoid replacing `>` by `>=` without a
margin. Acceptable exact margin formats include:

```text
F_i(t) - epsilon_i(1+t)^d >= 0 on [0,infty),
epsilon_i in Q_{>0},
```

for every denominator or vertex `i`, with the nonnegativity certified by
Sturm or SOS. For the SPR5 numerator, `d=5` is natural; for the displayed
WSPR chart, `d=4` is natural. A margin asserted only from floating minima is
not exact evidence.

### Infeasibility Certificates For Common SPR Constraints
For fixed Hurwitz denominators `a^(i)`, common SPR feasibility is

```text
exists b0,...,b5:
  b0 != 0 and F_i(t;b0,...,b5)>0 for all t>=0 and all i.
```

Since strict positivity forces `b0>0`, an obstruction search may normalize
`b0=1`. A verifier-checkable infeasibility certificate must explicitly justify
that normalization and then rule out all remaining real variables
`b1,...,b5`.

Exact certificate formats include:

1. Finite-frequency Motzkin/Farkas contradiction:
   - Choose exact sample points `t_m in Q_{\ge 0}` and exact denominators
     `a^(i)`.
   - The necessary conditions are affine strict inequalities
     `F_i(t_m;1,b1,...,b5)>0`.
   - Give rational nonnegative multipliers, not all zero, whose linear
     combination cancels every `b1,...,b5` coefficient and leaves a constant
     `<= 0`. This contradicts the strict positivity of the multiplied sum.
   - This is terminal for infeasibility because it uses only necessary
     frequency constraints.

2. Exact CAD/QE cover:
   - Give a quantifier-elimination or CAD certificate over `b1,...,b5` showing
     that every cell contains some exact `i` and exact `t>=0` with
     `F_i(t)<=0`.
   - The certificate must include projection polynomials, sign-invariant cell
     data, and exact rational or algebraic sample points sufficient for
     independent replay.

3. Positivstellensatz/SOS infeasibility:
   - State the semialgebraic system, including `b0=1`, strictness margin
     variables if used, and `t>=0`.
   - Provide an exact polynomial identity certificate with rational or
     algebraic coefficients. A floating SDP dual ray is only a guide until it
     is rationalized and checked exactly.

For any common-SPR obstruction, monic-only infeasibility is not enough unless
the `b0>0` normalization has been proved valid for every admissible SPR
numerator. WSPR infeasibility is also not enough unless an audited theorem
upgrades it to SPR infeasibility.

## Conclusion Mapping
- Computation result:
  - The exact quintic SPR numerator is `F_SPR5(t)` above.
  - The exact monic WSPR quartic numerator for quintic denominators is
    `F_WSPR5(t)` above.
  - Hurwitz stability of the denominator supplies the exact denominator
    positivity `D_a(t)>0` on `[0,infty)`.
  - Fifth-order Hurwitz stability has an exact determinant checklist suitable
    for rational or algebraic vertex certificates.
- Mathematical claim supported:
  - This audit supplies the semialgebraic encoding needed by obstruction,
    positive-bridge, and exact feasibility branches for fixed quintic
    denominators or Kharitonov vertices.
  - It does not prove the fifth-order interval-family target and does not
    verify any candidate interval family.
- Remaining proof obligations:
  - Source-audit or adopt the exact `P^5` degree convention and the absence of
    numerator monicity as terminal-use definitions.
  - Source-audit the fifth-order Kharitonov vertex sign pattern and Lemma 11.4
    fixed-numerator interval-to-vertices reduction before using four vertices
    as a terminal interval-family bridge.
  - Provide actual exact feasibility or infeasibility certificates for any
    proposed denominators.
  - Provide an audited WSPR-to-SPR lift before treating WSPR evidence as
    target-relevant terminal evidence.

## Recommendation
PASS_AUDIT for the SPR5/WSPR5 encoding and certificate checklist. This is a
sidecar computation audit only; it is not terminal evidence for the accepted
target without exact branch-specific certificates and fresh verification.

COMPUTATION_AUDITOR_DONE output=routes/computation_spr5_encoding_1.md
