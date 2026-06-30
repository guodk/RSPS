# One-Parameter SPR5 Continuation Bridge Plan

## Scope And Classification

Classification: `LOCAL_BRIDGE_ISOLATION`.

This file isolates a narrow one-parameter local certificate route for the
centered interval family

```text
c=(5,10,10,5,1),
a_j^-(r)=(1-r)c_j,
a_j^+(r)=(1+r)c_j.
```

It uses the fixed numerator

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

This is an exact-order-five numerator in the accepted `P^5` convention because
the leading coefficient is `b0=1>0`. The numerator is fixed for the whole
one-parameter family and does not depend on the selected denominator inside an
interval family.

This is not a proof of the original universal fifth-order interval-family
problem. It does not assert a global common-numerator theorem and does not give
an obstruction.

## Inputs Read

- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_6.md`
- `sketch/bernstein_cell_certificate_bridge_plan_1.md`
- `routes/bernstein_cell_spr5_certificate_1.md`
- `routes/qe_cad_common_spr5_decision_atlas_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/computation_spr5_encoding_1.md`

No source theorem is introduced here. The fixed-numerator Kharitonov
vertex-to-interval step remains the explicit source-audit obligation already
recorded in `sketch/target_contract.md`.

## Fixed One-Parameter Objects

For `0<=r`, the accepted Kharitonov vertices of the centered family are

```text
k1(r)=(5-5r, 10+10r, 10+10r, 5-5r, 1-r),
k2(r)=(5+5r, 10-10r, 10-10r, 5+5r, 1+r),
k3(r)=(5+5r, 10+10r, 10-10r, 5-5r, 1+r),
k4(r)=(5-5r, 10-10r, 10+10r, 5+5r, 1-r).
```

For a vertex `a=(a1,...,a5)` and
`b(s)=b0s^5+b1s^4+b2s^3+b3s^2+b4s+b5`, use the audited polynomial

```text
F_{a,b}(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

For a Hurwitz denominator, Definition 11.1 SPR is equivalent to
`F_{a,b}(t)>0` for every `t>=0`.

Substituting `b=(s+1)^5`, the four centered rows are

```text
k1: 1, 5-35r, 10+95r, 10+90r, 5-25r, 1-r
k2: 1, 5+35r, 10-95r, 10-90r, 5+25r, 1+r
k3: 1, 5+15r, 10+95r, 10-90r, 5-25r, 1+r
k4: 1, 5-15r, 10-95r, 10+90r, 5+25r, 1-r
```

These entries are the coefficients of `F_{k_i(r),b}(t)` in descending powers
`t^5,t^4,...,t^0`.

## Already Certified Evidence

### Centered Bernstein Cell `0<=r<=1/10`

`routes/bernstein_cell_spr5_certificate_1.md` certifies the cell
`0<=r<=1/10` with the same fixed numerator `b=(s+1)^5`.

Certified data:

- all four centered Kharitonov vertices have strict Hurwitz determinant
  margins on the whole cell;
- the compactified polynomials
  `hat F_i(u;r)=(1-u)^5F_{k_i(r),b}(u/(1-u))` have exact degree-five
  Bernstein coefficients with strict rational lower bounds;
- the minimum Bernstein lower bound over the four vertices is `1/20`;
- `t=0` is included by the positive constant coefficients;
- `t=infinity` is included by `b0=1`;
- the numerator is one fixed exact `P^5` polynomial on the whole cell.

Status: exact local vertex certificate, and conditional local interval-family
certificate only after the fixed-numerator Kharitonov bridge is source-audited.

### Centered Coefficient/Sturm Cell `0<=r<=2/19`

`routes/positive_basis_spr5_cell_audit_1.md`,
`routes/one_pole_algebraic_cell_theorem_1.md`, and
`routes/qe_cad_common_spr5_decision_atlas_1.md` certify the larger centered
cell `0<=r<=2/19` with the same fixed numerator `b=(s+1)^5`.

Certified data:

- exact Sturm checks show every Hurwitz determinant polynomial for all four
  vertices has no root in `(0,2/19)` and has positive endpoint values;
- on `0<=r<=2/19`, every displayed coefficient of
  `F_{k_i(r),b}(t)` is nonnegative;
- the leading coefficient is always `1`;
- the constant coefficients are `1-r` for `k1,k4` and `1+r` for `k2,k3`, so
  they are strictly positive on the cell, with `1-r>=17/19`;
- hence `F_{k_i(r),b}(0)>0`, and for `t>0` the term `t^5` is strictly
  positive while all other terms are nonnegative;
- therefore `F_{k_i(r),b}(t)>0` for all `t>=0`, all `i=1,2,3,4`, and all
  `0<=r<=2/19`.

Status: exact local vertex certificate. It is larger than the Bernstein margin
cell, but it is not a global cover and it is not an obstruction.

The bound `2/19` is the endpoint of this simple coefficient-nonnegativity
certificate because the coefficient `10-95r` reaches zero there. Any
continuation past `2/19` needs a new all-frequency certificate, not just this
coefficient-cone argument.

### Local Boxes `A` And `B`

`routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` certifies two
additional rational endpoint boxes with the same numerator `b=(s+1)^5`.

Box `A`:

```text
l=(47/10,49/5,99/10,24/5,19/20),
u=(51/10,51/5,101/10,26/5,21/20).
```

Certified minimum Hurwitz determinant: `47/10`.
Certified minimum compactified Bernstein coefficient: `33/50`.

Box `B`:

```text
l=(9/2,39/4,19/2,19/4,9/10),
u=(11/2,41/4,21/2,21/4,11/10).
```

Certified minimum Hurwitz determinant: `9/2`.
Certified minimum compactified Bernstein coefficient: `9/20`.

Status: exact zero-dimensional/local positive controls. These boxes do not
cover a neighborhood unless a new sidecar supplies thickening data.

## Local Lemma DAG

```text
def:centered_ray
  -> cmp:SPR5_polynomial
  -> cert:centered_hurwitz_0_2_19
  -> cert:centered_F_positive_0_2_19
  -> lem:centered_vertex_SPR_0_2_19

cert:centered_bernstein_margin_0_1_10
  -> lem:centered_vertex_SPR_0_1_10_margin

cert:boxes_A_B
  -> lem:static_local_vertex_SPR_boxes

lem:centered_vertex_SPR_0_2_19
  -> bridge:centered_interval_certificate_conditional

sidecar:one_parameter_continuation_data
  -> lem:centered_vertex_SPR_extension
  -> bridge:centered_interval_certificate_conditional
```

Only the vertex statements are local generator-ready candidates after the
Orchestrator accepts the Computation Auditor data as exact certificate input.
The interval-family bridge remains conditional on the fixed-numerator
Kharitonov source audit. The original universal target remains blocked for
Generator and Verifier.

## Lemma Statements And Hypotheses

### `def:centered_ray`

- **Statement**: The one-parameter centered interval family is defined by
  `a_j^-(r)=(1-r)c_j`, `a_j^+(r)=(1+r)c_j` with
  `c=(5,10,10,5,1)`. Its four accepted Kharitonov vertices are the displayed
  `k1(r),...,k4(r)`.
- **Hypotheses**: `r` lies in the declared compact interval, usually
  `[0,2/19]` or a future sidecar interval.
- **Definition obligations**: accepted vertex signs must match the source
  Kharitonov pattern before any interval-family conclusion is used.
- **Added or strengthened hypotheses**: none for the local centered statement.

### `cmp:SPR5_polynomial`

- **Statement**: For each fixed Hurwitz monic quintic denominator `a`, the
  fixed numerator `b=(s+1)^5` gives Definition 11.1 SPR if and only if
  `F_{a,b}(t)>0` for every `t>=0`, where `F` is the audited polynomial above.
- **Hypotheses**: `a` is Hurwitz; `b0=1`; `b in P^5`.
- **Dependencies**: `routes/computation_spr5_encoding_1.md`.
- **Strictness obligations**: include `t=0`, `t=infinity`, and strict
  all-frequency positivity on `[0,infty)`.
- **Added or strengthened hypotheses**: none for fixed-denominator SPR
  encoding.

### `cert:centered_hurwitz_0_2_19`

- **Statement**: For every `r in [0,2/19]`, all four `k_i(r)` are Hurwitz.
- **Hypotheses**: exact fifth-order Hurwitz determinants
  `Delta1,...,Delta5` from `routes/computation_spr5_encoding_1.md` are
  evaluated on each `k_i(r)`.
- **Certificate data already supplied**: exact Sturm root counts proving no
  determinant roots in `(0,2/19)` and positive endpoint values.
- **Load-bearing obligation**: Hurwitz is required before the sign of
  `F_{a,b}` can be identified with `Re(b(j omega)/a(j omega))`.
- **Added or strengthened hypotheses**: none.

### `cert:centered_F_positive_0_2_19`

- **Statement**: For every `r in [0,2/19]`, every vertex `i`, and every
  `t>=0`, `F_{k_i(r),b}(t)>0`.
- **Hypotheses**:
  - the four displayed coefficient rows are exact;
  - every coefficient in the rows is nonnegative on `[0,2/19]`;
  - the leading coefficient is `1`;
  - the constant coefficient is at least `17/19` for `k1,k4` and at least
    `1` for `k2,k3`.
- **Proof obligation supplied by the certificate**: strict all-frequency
  positivity, including `t=0` and positive `t`.
- **Added or strengthened hypotheses**: none.

### `lem:centered_vertex_SPR_0_2_19`

- **Statement**: For every `r in [0,2/19]`, the fixed exact-order-five
  numerator `b(s)=(s+1)^5` makes `b(s)/k_i(r)(s)` Definition 11.1 SPR for
  each accepted Kharitonov vertex `i=1,2,3,4`.
- **Uses**: `def:centered_ray`, `cmp:SPR5_polynomial`,
  `cert:centered_hurwitz_0_2_19`, `cert:centered_F_positive_0_2_19`.
- **Dependency preconditions**:
  - all four vertices are Hurwitz;
  - the numerator is the same for all four vertices;
  - `b0=1`, so `b` is exact `P^5`;
  - `F_{k_i(r),b}(t)>0` for all `t>=0`.
- **Conclusion scope**: four-vertex local statement only.
- **Added or strengthened hypotheses**: none for the local centered ray.

### `lem:centered_vertex_SPR_0_1_10_margin`

- **Statement**: For every `r in [0,1/10]`, the fixed numerator
  `b=(s+1)^5` makes all four centered vertices SPR, with explicit compactified
  Bernstein margins.
- **Uses**: `routes/bernstein_cell_spr5_certificate_1.md`.
- **Certificate data**:
  - exact Hurwitz margins;
  - exact Bernstein coefficient lower bounds for all four compactified
    `hat F_i`;
  - minimum Bernstein lower bound `1/20`.
- **Use in this plan**: stronger local-margin seed. It is useful if a future
  sidecar wants perturbative thickening from a positive Bernstein margin.
- **Added or strengthened hypotheses**: none for the local margin cell.

### `lem:static_local_vertex_SPR_boxes`

- **Statement**: For endpoint boxes `A` and `B`, the fixed numerator
  `b=(s+1)^5` makes all four accepted vertices SPR.
- **Uses**: `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`.
- **Certificate data**:
  - exact Hurwitz determinant tables;
  - exact compactified Bernstein coefficient tables;
  - strict margins `33/50` for box `A` and `9/20` for box `B`.
- **Use in this plan**: local positive controls only. They do not supply a
  one-parameter continuation interval without new cell-thickening data.
- **Added or strengthened hypotheses**: none for these static local boxes.

### `bridge:centered_interval_certificate_conditional`

- **Statement**: Conditional on the exact fixed-numerator Kharitonov
  vertex-to-interval SPR bridge, if `lem:centered_vertex_SPR_0_2_19` holds,
  then for every `r in [0,2/19]` the fixed numerator `b=(s+1)^5` works for
  every denominator in the centered interval family `K(r)`.
- **Uses**: `lem:centered_vertex_SPR_0_2_19` plus the source-audited
  fixed-numerator Kharitonov bridge.
- **Bridge obligations not discharged here**:
  - exact fifth-order Kharitonov vertex pattern;
  - source-audited statement that one fixed numerator works on the full
    interval family when it works on the four accepted vertices;
  - Definition 11.1 compatibility, including exact `P^5`, strict positivity,
    and Hurwitz denominators;
  - same numerator fixed across the interval family.
- **Conclusion scope**: local centered interval ray only, not the original
  universal theorem.
- **Added or strengthened hypotheses**: the Kharitonov source bridge is a
  dependency obligation, not a new theorem asserted here.

## Continuation Sidecar Obligation

If the workflow wants to continue the centered ray beyond `2/19`, the next
Computation Auditor sidecar target should be

```text
routes/one_parameter_spr5_continuation_certificate_1.md
```

Required sidecar output:

1. Declare an exact interval, for example `[0,R]` or `[2/19,R]`, with
   rational or algebraic `R>2/19` and isolating data if algebraic.
2. Give exact Hurwitz certificates for all four `k_i(r)` on the declared
   interval: Sturm root counts with endpoint signs, Bernstein lower bounds,
   SOS/Markov-Lukacs identities, or an equivalent replayable sign certificate.
3. Give exact all-frequency positivity certificates for
   `F_{k_i(r),(s+1)^5}(t)>0` on the declared interval and `t>=0`.
4. If using compactification, write
   `G_i(u,r)=(1-u)^5F_{k_i(r),(s+1)^5}(u/(1-u))` and provide a finite
   rational or algebraic subdivision of the `(u,r)` rectangle with all final
   bivariate Bernstein coefficients bounded below by explicit positive
   margins.
5. If using a Sturm-over-parameter route, provide projection or
   sign-invariant data proving no zero of `F_i(t;r)` occurs for `t>=0`,
   together with strict boundary checks at `t=0` and `t=infinity`.
6. Record the strictness ledger:
   `b0=1`, `b in P^5`, `F_i(0;r)=a_{5,i}(r)>0`, compactified infinity value
   `1`, and no replacement by WSPR or lower-order evidence.
7. State explicitly that failure to extend past a proposed `R` is not an
   obstruction to the original target and not even an obstruction to other
   `P^5` numerators.

The coefficient-nonnegativity certificate currently stops at `2/19`; beyond
that point some displayed coefficients become negative. A continuation sidecar
must therefore certify positivity of the whole half-line polynomial, not just
reuse the coefficient-cone argument.

## New Obligations Versus Certified Facts

Already certified:

- fixed-denominator `F_SPR5` encoding and fifth-order Hurwitz checklist;
- centered Bernstein-margin cell `0<=r<=1/10`;
- centered coefficient/Sturm cell `0<=r<=2/19`;
- static local boxes `A` and `B`;
- fixed numerator `b=(s+1)^5` with `b0=1` and exact `P^5` status in all those
  local certificates;
- all-frequency vertex positivity for those local data.

New obligations:

- any extension of the centered ray beyond `2/19`;
- any thickening or one-parameter continuation through boxes `A` and `B`;
- any finite cover of the robust-Hurwitz endpoint domain;
- exact source audit of the fixed-numerator Kharitonov vertex-to-interval SPR
  bridge before interval-family conclusions are terminally used;
- exact source audit of the `P^5` degree convention if a terminal proof later
  depends on the definition rather than the already exact numerator
  `b=(s+1)^5`;
- any obstruction certificate ruling out all normalized exact `P^5`
  numerators.

## Handoff Classification

Do not send this plan to Generator for the original universal target.
Generator and Verifier remain blocked for the original problem.

The only possible Generator-ready local item is the four-vertex centered-ray
statement `lem:centered_vertex_SPR_0_2_19`, and only if the Orchestrator wants
a local proof from the already supplied exact computation certificates. The
local interval-family statement remains conditional until the fixed-numerator
Kharitonov bridge is source-audited.

Recommended next owner, if more exact data is wanted: Computation Auditor for
`routes/one_parameter_spr5_continuation_certificate_1.md`.

SKETCH_COMPLETE
Lemmas: 8 local bridge items
DAG: centered ray definition -> audited SPR5 encoding -> centered Hurwitz and
all-frequency positivity certificates -> local four-vertex SPR -> conditional
fixed-numerator Kharitonov interval bridge; continuation beyond `2/19` is a
new Computation Auditor sidecar obligation.
