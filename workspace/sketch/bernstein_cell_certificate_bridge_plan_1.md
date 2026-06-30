# Bernstein Cell Certificate Bridge Plan

## Scope
This branch states a local certificate bridge for exact `SPR5` verification.
It is not a proof of the universal fifth-order interval-family theorem, not a
common-numerator construction for all robustly Hurwitz quintic interval
families, and not an obstruction.

The accepted target remains the universal question from
`problem_5th_interval_family.md`: for each robustly Hurwitz monic quintic
interval family, find one fixed real exact-order-five numerator
`b(s) in P^5` that is SPR for every denominator in that family, or produce an
exact counterexample. This file only records how a supplied numerator, or a
declared endpoint cell with supplied numerator data, can be certified.

## Fixed Notation
For a monic quintic denominator

```text
a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5
```

and a real quintic numerator

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
```

use the audited polynomial from `routes/computation_spr5_encoding_1.md`:

```text
F_{a,b}(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

For a Hurwitz denominator, `b/a` is Definition 11.1 SPR exactly when
`F_{a,b}(t)>0` for every `t>=0`.

Compactify the half-line by

```text
u=t/(1+t),  t=u/(1-u),  u in [0,1],
hat F_{a,b}(u)=(1-u)^5 F_{a,b}(u/(1-u)).
```

If

```text
F_{a,b}(t)=sum_{m=0}^5 f_m t^m,
```

then

```text
hat F_{a,b}(u)=sum_{m=0}^5 f_m u^m(1-u)^(5-m)
             =sum_{m=0}^5 beta_m binom(5,m)u^m(1-u)^(5-m),
beta_m=f_m/binom(5,m).
```

The `beta_m` are the degree-five Bernstein coefficients. A sidecar may instead
use an exact degree elevation or subdivision; then the sidecar must record the
new Bernstein coefficient table and its exact derivation from these `beta_m`.

For interval endpoints write

```text
l_j=a_j^-,  u_j=a_j^+,  l_j<=u_j,
```

and use the accepted Kharitonov vertices

```text
k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
```

The exact vertex sign pattern and fixed-numerator vertex-to-interval SPR
reduction remain final-use source obligations from `sketch/target_contract.md`.

## Certificate DAG

```text
def:SPR5_target
  -> cmp:F_SPR5
  -> norm:exact_P5_strictness
  -> cert:compact_bernstein_pair
  -> cert:four_vertex_fixed_b
  -> bridge:fixed_b_kharitonov_interval

cell:endpoint_data
  -> cell:hurwitz_persistence
  -> cell:bernstein_affine_or_bounded_persistence
  -> cert:four_vertex_cell
  -> bridge:fixed_b_kharitonov_interval

cover:global_robust_domain
  -> cover:finite_bernstein_cells
  -> cell:bernstein_affine_or_bounded_persistence on every cell
  -> thm:universal_positive_route
```

The first two chains are local or conditional. The final chain is not
established. `cover:finite_bernstein_cells` is an open Computation Auditor
obligation if this branch is later used for a global proof route.

## Bridge Items

### `def:SPR5_target`
- **Statement shape**: Definition 11.1 uses a Hurwitz denominator
  `a in H^5`, a real exact-order-five numerator `b in P^5`, and
  `Re(b(j omega)/a(j omega))>0` for every real `omega`.
- **Dependencies**: `problem_5th_interval_family.md`,
  `sketch/target_contract.md`, source Definition 11.1.
- **Status**: accepted target reading, with exact-order convention still to be
  source-audited before terminal proof use.
- **Load-bearing obligations**:
  - preserve exact `P^5`, not WSPR or lower-order numerator evidence;
  - preserve one fixed numerator for all denominators in one interval family.

### `cmp:F_SPR5`
- **Statement shape**: For a fixed Hurwitz monic quintic `a` and exact quintic
  real numerator `b`, Definition 11.1 SPR is equivalent to
  `F_{a,b}(t)>0` on `[0,infty)`, with `F_{a,b}` as displayed above.
- **Dependencies**: `routes/computation_spr5_encoding_1.md`,
  `def:SPR5_target`.
- **Status**: computation-audited fixed-denominator encoding.
- **Load-bearing obligations**:
  - exact coefficient substitution for each supplied vertex;
  - exact Hurwitz certificate for each supplied denominator before using
    denominator positivity;
  - no use of WSPR or `b0=0` terminal evidence.

### `cert:compact_bernstein_pair`
- **Statement shape**: Let `a` be one supplied Hurwitz monic quintic and let
  `b in P^5` be one supplied real numerator. If every degree-five Bernstein
  coefficient `beta_m` of `hat F_{a,b}` is strictly positive, then
  `F_{a,b}(t)>0` for every `t>=0`, including `t=0` and the compactified
  endpoint `t=infinity`.
- **Dependencies**: `cmp:F_SPR5`, elementary Bernstein positivity on `[0,1]`.
- **Certificate data required**:
  - exact coefficients `f_m` of `F_{a,b}` in ascending powers of `t`;
  - exact Bernstein coefficients `beta_m=f_m/binom(5,m)`, or exact elevated
    or subdivided Bernstein coefficients derived from them;
  - exact strict margins `beta_m >= epsilon_m > 0`, with
    `epsilon_m` rational or algebraic and sign-certified.
- **Boundary obligations**:
  - `m=0` records `F(0)=a5 b5`;
  - `m=5` records the compactified infinity value `b0`;
  - both must be strictly positive, not only nonnegative.
- **Status**: local certificate lemma. It verifies one fixed
  vertex/numerator pair only.
- **Not supported by this item**:
  - no construction of `b`;
  - no conclusion for the other three vertices;
  - no interval-family conclusion;
  - no global coverage.

### `cert:four_vertex_fixed_b`
- **Statement shape**: For one supplied endpoint box and one supplied real
  exact `P^5` numerator `b`, if all four accepted Kharitonov vertices are
  Hurwitz and `cert:compact_bernstein_pair` succeeds for `(k_i,b)`,
  `i=1,2,3,4`, then the same numerator `b` is SPR for all four vertices.
- **Dependencies**: four instances of `cert:compact_bernstein_pair`,
  exact Hurwitz determinant checklist from `routes/computation_spr5_encoding_1.md`.
- **Certificate data required**:
  - exact endpoint box and the four vertex coefficient tuples;
  - exact Hurwitz determinant signs or margins for every vertex;
  - one identical numerator coefficient tuple `b`, not four vertex-dependent
    numerators;
  - four Bernstein margin tables, one for each vertex.
- **Status**: fixed-instance local four-vertex certificate.
- **Non-terminal warning**: This item alone proves only a vertex certificate.
  The interval-family conclusion requires the conditional source bridge
  `bridge:fixed_b_kharitonov_interval`.

### `cell:endpoint_data`
- **Statement shape**: A declared endpoint cell `C` is an exact set of endpoint
  variables, in endpoint coordinates or accepted Routh/Hurwitz ratio
  coordinates, together with a declared numerator datum.
- **Allowed numerator datum**:
  - one constant numerator `b_C` used for every endpoint box in `C`; or
  - a selector `b_C(x)` depending on the endpoint parameters `x`, where for
    each fixed interval family `K(x)` the resulting numerator is fixed across
    all denominators in that family.
- **Dependencies**: `routes/computation_routh_ratio_spr5_cell_cover_1.md` if
  ratio coordinates are used; otherwise endpoint-cell definitions supplied by
  the Computation Auditor sidecar.
- **Status**: data declaration, not proof evidence.
- **Fixed-numerator warning**: A selector may depend on the interval family,
  because the target allows `b` to depend on `K`. It must not depend on the
  individual denominator `a in K(x)`.

### `cell:hurwitz_persistence`
- **Statement shape**: On a declared cell `C`, all four Kharitonov vertices
  remain Hurwitz if the exact Hurwitz determinant inequalities for those
  vertices are certified strictly positive throughout `C`.
- **Dependencies**: fifth-order Hurwitz determinant checklist in
  `routes/computation_spr5_encoding_1.md`.
- **Certificate data required**:
  - exact determinant polynomials or rational functions for every vertex;
  - exact strict lower bounds or exact sign-invariant certificates over `C`;
  - handling of degenerate interval cases allowed by `l_j=u_j`;
  - if ratio coordinates are used, proof that positive denominators were
    cleared without changing inequality signs.
- **Status**: local cell stability obligation.

### `cell:bernstein_affine_or_bounded_persistence`
- **Statement shape**: On a declared endpoint cell `C`, a Bernstein certificate
  persists if every compactified Bernstein coefficient for every vertex has an
  exact positive lower bound on `C`.
- **Affine variant**:
  - If each relevant Bernstein coefficient is affine in the cell parameters,
    the sidecar may certify positivity by exact vertex/corner checks for a box
    cell, by exact linear programming/Farkas data for a polytope, or by another
    replayable affine lower-bound certificate.
- **Bounded variant**:
  - If the coefficients are not affine, the sidecar must provide exact lower
    bounds by a declared method such as Bernstein coefficients in the parameter
    variables, Sturm-over-CAD, Markov-Lukacs/SOS with a strict margin,
    Positivstellensatz data, or exact interval bounds with proof that all
    dependency and monotonicity assumptions hold.
- **Dependencies**: `cert:compact_bernstein_pair`, `cell:endpoint_data`,
  `cell:hurwitz_persistence`.
- **Certificate data required**:
  - formulas for every coefficient being bounded;
  - exact field and isolating intervals for algebraic constants, if any;
  - exact lower margins `delta_{i,m,C}>0` for all vertices and Bernstein
    coefficient indices;
  - explicit basis degree and any subdivision tree used.
- **Status**: local endpoint-cell certificate. It does not assert that such
  cells cover the robust-Hurwitz domain.

### `cert:four_vertex_cell`
- **Statement shape**: For every endpoint point `x` in a declared cell `C`, if
  `cell:hurwitz_persistence` and
  `cell:bernstein_affine_or_bounded_persistence` hold for the declared
  numerator datum, then for that interval family `K(x)` the declared numerator
  works for all four Kharitonov vertices.
- **Dependencies**: `cell:hurwitz_persistence`,
  `cell:bernstein_affine_or_bounded_persistence`,
  `cert:four_vertex_fixed_b`.
- **Status**: conditional local cell-to-vertices bridge.
- **Non-terminal warning**: A certified cell is not a universal proof unless a
  separate exact finite cover of the whole robust-Hurwitz endpoint domain is
  supplied.

### `norm:exact_P5_strictness`
- **Statement shape**: Every certificate must record exact `P^5` status,
  strictness, normalization, and compactification endpoint behavior.
- **Dependencies**: `def:SPR5_target`, `cmp:F_SPR5`.
- **Obligations**:
  - `b0>0`: strict positivity of `F_{a,b}` at infinity forces `b0>0`; any
    normalized chart `b0=1` must record the positive-scaling bridge and must
    rule out only normalized representatives after this bridge is applied.
  - Exact order: `b0=0` is outside the accepted exact `P^5` target and cannot
    be used as terminal positive evidence.
  - `t=0`: the certificate must include `F(0)=a5 b5>0`; since Hurwitz
    vertices have `a5>0`, the Bernstein margin at `u=0` supplies the required
    strict constant behavior.
  - `t=infinity`: the certificate must include the compactified endpoint
    `hat F(1)=b0>0`.
  - Strictness: nonnegative Bernstein coefficients with only endpoint
    positivity are insufficient unless the sidecar supplies another exact
    argument proving no zero on `[0,1]`. The preferred certificate is a
    positive margin for every final Bernstein coefficient after any
    subdivision/elevation.
  - Numerator dependence: for a cell selector, `b_C(x)` may depend on the
    endpoint family `K(x)` but not on the selected denominator inside that
    interval family.
- **Status**: mandatory ledger item for all Bernstein sidecars.

### `bridge:fixed_b_kharitonov_interval`
- **Statement shape**: Conditional on the exact fixed-numerator Kharitonov
  SPR reduction, if one real exact `P^5` numerator `b` works for the four
  accepted Kharitonov vertices of a robustly Hurwitz interval family `K`, then
  the same `b` works for every denominator `a in K`.
- **Dependencies**:
  - exact fifth-order Kharitonov vertex pattern;
  - source Lemma 11.4 or equivalent fixed-numerator interval-to-vertices SPR
    theorem, with Definition 11.1 preconditions;
  - `cert:four_vertex_fixed_b` or `cert:four_vertex_cell`.
- **Status**: conditional final bridge. It is not reproved here and must be
  source-audited before any terminal proof candidate uses it.
- **Preconditions to record later**:
  - one common numerator, fixed across the family;
  - all denominators in the interval family are Hurwitz, supplied by robust
    Hurwitz stability or Kharitonov stability reduction;
  - no mismatch between exact `P^5` SPR and WSPR conventions;
  - accepted vertex signs match the source theorem.

### `cover:finite_bernstein_cells`
- **Statement shape**: A global positive proof route would need a finite set
  of declared cells `C_j` covering the full robust-Hurwitz endpoint domain,
  with one valid local certificate on every cell and no uncovered cases.
- **Dependencies**: `cell:bernstein_affine_or_bounded_persistence`,
  `bridge:fixed_b_kharitonov_interval`.
- **Status**: open Computation Auditor obligation. No current route packet
  establishes such a finite cover.
- **Required global data**:
  - exact definition of the robust-Hurwitz endpoint domain, including
    degenerate intervals and approach to Hurwitz-boundary interiors;
  - finite coverage certificate for the union of cells;
  - per-cell numerator datum and fixedness ledger;
  - per-cell Hurwitz determinant margins;
  - per-cell Bernstein positivity margins for all four vertices;
  - coverage checksum or replay tree;
  - final source-audited Kharitonov fixed-numerator bridge.

## Computation Auditor Sidecar Ledger

### Local sidecar: `routes/bernstein_cell_spr5_certificate_1.md`
The sidecar should be treated as local unless it explicitly supplies a finite
global cover. Required fields:

| Ledger item | Required content | Terminal status if present |
|---|---|---|
| Scope | fixed endpoint box, declared endpoint cell, or declared finite list of cells | local unless full-domain coverage is separately certified |
| Coefficient field | rationals or algebraic field with defining polynomials and isolating data | data only |
| Vertices | exact `k1,...,k4` tuples from accepted endpoint pattern | source bridge still needed for terminal interval use |
| Numerator datum | exact `b`, normalized `b0=1` representative with scaling ledger, or cell selector fixed per interval family | local certificate input |
| Hurwitz data | exact determinant signs/margins for all four vertices, or cellwise lower-bound certificates | needed for denominator positivity |
| `F_SPR5` substitution | exact `f_{i,m}` coefficient table for every vertex and numerator datum | encoding replay |
| Compactification | exact `hat F_i(u)=(1-u)^5F_i(u/(1-u))` and Bernstein basis degree | encoding replay |
| Bernstein margins | exact positive margins for all final Bernstein coefficients after any elevation or subdivision | local SPR certificate |
| Endpoint checks | explicit `t=0`, infinity, `b0>0`, `a5 b5>0`, and strictness ledger | mandatory |
| Cell persistence | affine lower-bound proof or bounded-coefficient proof over the declared cell | local cell certificate |
| Interval bridge | status of fixed-numerator Kharitonov theorem preconditions | conditional until source-audited |
| Non-terminal statement | explicit note that failure to find such margins is not an obstruction | mandatory |

### Global sidecar: `routes/bernstein_subdivision_spr5_positive_cover_1.md`
This file should be requested only if the branch attempts a universal positive
proof. It must contain all local sidecar data plus:

```text
finite index set J;
exact cells C_j;
coverage proof that union_j C_j is the full robust-Hurwitz endpoint domain;
per-cell numerator datum b_j or b_j(x);
per-cell four-vertex Hurwitz certificate;
per-cell compactified Bernstein positivity certificate;
explicit handling of degenerate intervals;
explicit handling of cells approaching Hurwitz-boundary limits;
coverage checksum or replayable subdivision tree.
```

Current status: open. Local cells, stress boxes, one-pole witnesses, sampled
margins, missing tools, and denominator-anchored scans are not substitutes for
this cover.

## Plan-Verification Gates

### Gate A: Plan-level structural check
A Verifier or Regulator reviewing this plan should reject any downstream
artifact that:

- states or implies a universal common-numerator theorem from a local
  Bernstein cell;
- uses one cell, one stress box, one-pole witnesses, sampled margins, or tool
  absence as terminal proof;
- lets the numerator vary with the individual denominator inside one interval
  family;
- drops exact `P^5` status, strictness, `b0>0`, `t=0`, or infinity checks;
- uses WSPR evidence without a separate audited lift.

### Gate B: Local certificate acceptance
Before accepting a local proof DAG for a supplied endpoint box or declared
cell, a Verifier would need:

- exact vertex construction and exact denominator Hurwitz certificates;
- exact numerator data and exact `P^5`/normalization ledger;
- exact `F_SPR5` coefficient tables;
- exact Bernstein coefficient and margin tables;
- exact cell lower-bound certificates if a cell, not just a point, is claimed;
- confirmation that the conclusion is local and conditional on the interval
  bridge when an interval-family statement is mentioned.

### Gate C: Global proof acceptance
Before any global positive proof route could be accepted, a Verifier would
need:

- a complete finite cover of the full robust-Hurwitz endpoint domain;
- no uncovered boundary, degenerate-interval, or cell-adjacency cases;
- exact per-cell numerator selectors fixed per interval family;
- exact per-cell Hurwitz and Bernstein strictness certificates;
- source-audited fixed-numerator Kharitonov vertex-to-interval bridge;
- a specialist-owned proof candidate assembled from these data.

This gate is currently closed because no global finite cover exists.

### Gate D: Obstruction acceptance
Failure of a Bernstein certificate is not an obstruction. A no-common-`P^5`
obstruction would require a separate exact packet with:

- explicit robustly Hurwitz endpoint box;
- accepted Kharitonov vertices and Hurwitz determinant table;
- exact proof that every normalized exact `P^5` numerator fails, by LSIP,
  SOS, KYP, CAD/QE, Positivstellensatz, or another replayable certificate;
- proof-review acceptance before Verifier handoff.

## Recommended Next Owner
Next owner should be Computation Auditor for the local sidecar
`routes/bernstein_cell_spr5_certificate_1.md`, if exact Bernstein data are to
be produced for a supplied numerator or declared cell.

If the branch is upgraded to a universal positive route, the next owner remains
Computation Auditor, but the target must become
`routes/bernstein_subdivision_spr5_positive_cover_1.md` and the finite cover
must be treated as open until exact coverage and per-cell certificates are
written.

Generator and Verifier remain blocked for the original target from this file
alone.

SKETCH_COMPLETE
Lemmas: 11 bridge items
DAG: exact SPR5 encoding and strictness ledger -> local compactified
Bernstein pair -> four-vertex fixed numerator -> conditional Kharitonov
interval bridge; endpoint-cell persistence and global finite cover remain
sidecar obligations
