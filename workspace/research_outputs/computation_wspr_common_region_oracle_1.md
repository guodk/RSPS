# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/source_theorem_wspr_region_first_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/wspr_algorithm_failure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/certificate_atlas_assembly_bridge_plan_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. This packet
designs an auditable computational obligation for the source-backed
WSPR-region-first route; it does not supply a common-WSPR certificate.

## Finite Universe
- Parameters:
  - One monic quintic denominator vertex
    ```text
    a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5.
    ```
  - One monic quartic WSPR numerator
    ```text
    c_x(s)=s^4+x1 s^3+x2 s^2+x3 s+x4,
    x=(x1,x2,x3,x4).
    ```
  - Frequency variable `t=omega^2`, with `t>=0`.
  - For an interval family with endpoints `l_j<=u_j`, the accepted Kharitonov
    vertices in coefficient order `(a1,...,a5)` are
    ```text
    k1=(l1,u2,u3,l4,l5),
    k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5),
    k4=(l1,l2,u3,u4,l5).
    ```
- Constraints:
  - Each vertex used by this oracle must be Hurwitz, either inherited from a
    robust-Hurwitz cell certificate or checked by exact Hurwitz determinants.
  - WSPR is Definition 11.2 data: the numerator is quartic, not terminal
    Definition 11.1 `P^5` SPR evidence.
  - The source-backed positive route is:
    common strict WSPR point for the four vertices, then a finite-family
    WSPR-to-`P^5` perturbation, then the fixed-`b` Kharitonov SPR bridge.
- Boundary cases:
  - `t=0` is included by the constant term below.
  - Infinity behavior must be handled in positivity certificates, either by
    the leading term, compactification, Sturm signs at infinity, or an exact
    margin certificate.
  - Degenerate endpoint intervals and coincident vertices may not be dropped
    from any cell-level or atlas-level use.

## Exhaustiveness
- Argument:
  - For a fixed Hurwitz quintic denominator,
    ```text
    a(j omega)=E_a(t)+j omega O_a(t),
    E_a(t)=a1 t^2-a3 t+a5,
    O_a(t)=t^2-a2 t+a4.
    ```
    Hence
    ```text
    |a(j omega)|^2 = E_a(t)^2 + t O_a(t)^2 > 0
    ```
    for all `t>=0`. The sign of `Re(c_x(j omega)/a(j omega))` is therefore
    the sign of the real numerator polynomial.
  - Substituting the quartic numerator slots
    `b0=0,b1=1,b2=x1,b3=x2,b4=x3,b5=x4` into the audited `SPR5` numerator
    gives the fixed-denominator WSPR polynomial
    ```text
    W_a(x,t)
      = (a1-x1) t^4
        + (x3-a1 x2+a2 x1-a3) t^3
        + (a1 x4-a2 x3+a3 x2-a4 x1+a5) t^2
        + (-a3 x4+a4 x3-a5 x2) t
        + a5 x4.
    ```
  - Thus, for a fixed Hurwitz vertex `a`, the explicit real-polynomial
    inequalities in this oracle are
    ```text
    t >= 0,
    W_a(x,t) > 0 for every t>=0.
    ```
    Equivalently, `x` lies in the monic WSPR region `Omega^W_{1a}` for that
    denominator.
- Symmetry or quotient reductions:
  - Only the even-frequency quotient `omega -> t=omega^2` is used.
  - A compactified half-line variable `u=t/(1+t)` may be used for Bernstein or
    SOS certificates, but the certificate must record the exact transformed
    polynomial and the endpoint `u=1` check.
- Missing cases:
  - NONE for the fixed-denominator encoding above.
  - The common four-vertex existence theorem is not supplied by the encoding.
  - Existing SPR5 atlas cells do not automatically become WSPR cells unless
    the displayed `W_a(x,t)` inequalities are certified on them.

## Evidence

### Four-Vertex Common WSPR Feasibility Task
For an explicit endpoint instance or for one exact atlas cell `C`, define
`a^{(i)}(y)=k_i(y)` for `i=1,...,4`, where `y` denotes the endpoint or cell
parameters. The common-WSPR feasibility problem is:

```text
Find x=(x1,x2,x3,x4)
such that, for i=1,2,3,4,
  k_i(y) is Hurwitz,
  W_{k_i(y)}(x,t)>0 for every t>=0.
```

For a single endpoint instance, `x` may be a rational point or an algebraic
point with defining polynomial and isolating data. For a cell, the selector
may be:

```text
1. a constant rational/algebraic x_C;
2. a rational-function selector x_C(y), with denominator sign certificates;
3. a finite subcell selector list with a coverage checksum.
```

The selector must be common to all four vertices of the same interval family.
It may depend on the endpoint family or cell parameters, but not on the
particular denominator selected inside the interval family.

### Exact Positive Certificate
A Verifier-acceptable positive certificate for a fixed endpoint instance must
contain:

- the four accepted vertices `k1,...,k4` with no sign-convention drift;
- exact Hurwitz certificates for all four vertices, unless already imported
  from a verified robust-Hurwitz certificate;
- one exact `x`;
- for each `i=1,...,4`, the expanded polynomial `W_i(t)=W_{k_i}(x,t)`;
- an exact proof that `W_i(t)>0` on `[0,infty)`.

Acceptable exact positivity formats include:

```text
Sturm:
  W_i(0)>0,
  exact Sturm sequence,
  zero roots in (0,infty),
  positive leading/infinity sign.

Markov-Lukacs/SOS:
  W_i(t) - eta_i (1+t)^d = sigma0_i(t) + t sigma1_i(t),
  eta_i in Q_{>0},
  sigma0_i and sigma1_i exact sums of squares,
  d declared, normally d=4 after padding.

Bernstein:
  compactify t=u/(1-u),
  hat W_i(u)=(1-u)^4 W_i(u/(1-u)),
  prove all Bernstein coefficients on u in [0,1] are positive
  or bounded below by a rational eta_i>0.

CAD/QE or Sturm-Habicht:
  exact projection/resultant data, sign-invariant cells, sample signs,
  and a replayable conclusion that no nonpositive point exists.
```

Floating roots, sampled frequencies, numerical LP/SDP status, or a plotted
minimum are not audit-grade evidence unless converted to one of the exact
formats above.

### Interval Margins
For cell-level certification, prefer a margin certificate. With cell
parameters `y in C`, either prove directly

```text
W_{k_i(y)}(x_C(y),t)>0 for all y in C, t>=0,
```

or provide exact rational margins

```text
W_{k_i(y)}(x_C(y),t) - eta_i (1+t)^4 >= 0,
eta_i in Q_{>0},
```

after clearing only denominators whose signs are certified on `C`. A
compactified Bernstein certificate should list:

- cell ID and exact raw cell inequalities;
- closure convention and endpoint inclusion;
- vertex formulas on the cell;
- selector formula and denominator sign ledger;
- compactified polynomials `hat W_i(y,u)`;
- Bernstein degree and coefficient lower bounds;
- strict endpoint records for `t=0` and `t=infinity`;
- subcell checksum if subdivision is used.

If no uniform margin is found on a cell, the permitted outcomes are subdivide,
record pointwise evidence as non-terminal diagnostics, or return a precise
blocker. A failed numerical search is not an empty-intersection certificate.

### Exact Empty Common-WSPR Certificate
An exact proof that the four monic WSPR regions have empty intersection is
allowed as route evidence but is not a counterexample to the original SPR
target. Such a certificate must prove

```text
for every x in R^4, there exist i in {1,2,3,4} and t>=0
such that W_{k_i}(x,t) <= 0.
```

Acceptable formats include exact CAD/QE with projection cells and sample
signs, an exact Positivstellensatz certificate for a closed margin formulation,
or another replayable semialgebraic infeasibility certificate. It must state
whether it proves emptiness for a single endpoint instance, one cell, or a
covered atlas. Even a correct empty-WSPR certificate only rejects the
WSPR-region-first route for that scope; it does not prove no common `P^5` SPR
numerator exists.

### Optional Explicit Lift Check
After a common strict WSPR seed `x` is certified, an exact `P^5` lift can be
audited separately. For

```text
b_epsilon(s)=epsilon s^5+c_x(s),  epsilon>0,
```

the audited formulas give

```text
F^{SPR}_{i,epsilon}(t)
  = W_{k_i}(x,t) + epsilon t^3 O_{k_i}(t),
O_{k_i}(t)=t^2-a2_i t+a4_i.
```

The lift certificate should either provide a rational `epsilon>0` and exact
positivity certificates for all four `F^{SPR}_{i,epsilon}`, or provide exact
allowance bounds proving the chosen epsilon is below every one-denominator
allowance. This lift is separate from the common-WSPR oracle.

### Handling Existing Atlas Cells And Boxes
Existing Routh/BND/Bernstein routes may be used as domains or regression
cells, but their data must be translated into this WSPR oracle explicitly.

- For raw endpoint boxes, form the four accepted vertices from
  `(l1,u1,...,l5,u5)` and certify the `W_i` inequalities over the box.
- For Routh-ratio cells, retain the inverse map, positive denominator ledger,
  endpoint-sharing equations, and sign-preserving denominator clearing. Four
  independent Hurwitz ratio orthants are not the interval-family endpoint
  domain.
- For selected `BND_(2,4)` or other atlas leaves, record the selected leaf
  only as the cell domain. The previous `SPR5` selector certificate does not
  certify WSPR unless the quartic `x` and all four `W_i` positivity checks are
  newly supplied.
- For mixed collars, alpha-boundary cells, or subdivision shards, include the
  exact parent/child IDs and closure convention so a later atlas checksum can
  distinguish local evidence from coverage.
- If cells overlap, either every containing cell must supply a valid WSPR seed
  or a deterministic least-index selection rule must be recorded.
- If a cell-level WSPR seed is later lifted to `P^5`, the final interval use
  must cite the fixed-numerator Kharitonov bridge packet; WSPR alone cannot be
  merged as target proof.

## Conclusion Mapping
- Computation result:
  - `COMMON_WSPR_REGION_ORACLE_SPECIFIED`.
  - The fixed-denominator real-polynomial inequalities are the four quartic
    half-line positivity constraints `W_{k_i}(x,t)>0`.
  - The audit-grade certificate format is specified for point instances,
    cell selectors, exact margins, positivity checks, and optional emptiness.
- Mathematical claim supported:
  - This packet supports future Computation Auditor work by making the common
    WSPR obligation replayable and verifier-checkable.
  - A future positive certificate of this form would supply the open common
    WSPR seed required by the source-backed WSPR-region-first route.
  - After a separate exact lift and fixed-`b` vertex-to-interval bridge, such
    a seed could support the original positive SPR target.
- Remaining proof obligations:
  - No common WSPR point is supplied here.
  - No universal four-way common-WSPR theorem is proved here.
  - No finite global atlas cover is supplied here.
  - No WSPR-to-`P^5` epsilon is supplied here.
  - Existing BND/Routh/Bernstein SPR5 atlas data remain local/non-terminal
    unless re-certified under the WSPR inequalities above.

## Recommendation
NEEDS_MORE_EVIDENCE.

Use this packet as the computation-obligation specification for the next
common-WSPR sidecar. Do not route a Generator or final Verifier on the basis of
this specification alone. Common WSPR success still requires a separate exact
lift to a common `P^5` SPR numerator; common WSPR emptiness does not by itself
disprove common SPR, as recorded in the source-theorem package.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md
