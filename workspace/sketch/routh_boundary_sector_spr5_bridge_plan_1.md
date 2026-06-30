# Routh Boundary Sector SPR5 Bridge Plan

## Scope And Classification

Classification: `focused-bridge-plan`.

This is a repair plan for Synthesis 7 rank 4: boundary-stratified
Routh-ratio cover plus compact interior core. It is not a proof of the
fifth-order interval-family target, not a counterexample, and not a
computation sidecar. Its purpose is to state the exact domain, sector
definitions, certificate formats, and handoff obligations needed before a
future Computation Auditor can attempt a global cover again.

The usable non-terminal inputs are:

- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`: fixed supplied
  numerator bridge from the four accepted Kharitonov vertices to the full
  interval family, exact Definition 11.1 `P^5`, strictness, and quintic vertex
  signs.
- `routes/computation_spr5_encoding_1.md`: exact Hurwitz determinant checklist
  and exact `F_SPR5(t)` all-frequency polynomial.
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`: endpoint-compatible
  Routh-ratio coordinates, inverse map `Phi`, and endpoint-sharing equations.
- `sketch/certificate_atlas_assembly_bridge_plan_1.md`: conditional
  finite-atlas assembly ledger.
- Local positive packets: exact centered ray/cell and boxes `A/B`; these are
  reusable seed/regression cells only and are not global evidence.

## Exact Domain To Stratify

### Raw Endpoint Domain

Let

```text
x=(l1,u1,...,l5,u5)
```

and let the accepted Kharitonov vertices be

```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

The raw robust-Hurwitz endpoint domain is

```text
D_raw = {x in R^10 :
  lm <= um for m=1,...,5,
  k_i(x) is Hurwitz for i=1,...,4}.
```

Using the fifth-order determinant checklist from
`routes/computation_spr5_encoding_1.md`, this is the semialgebraic set given
by `lm<=um` and all leading Hurwitz determinants of all four vertices strictly
positive. Degenerate intervals `lm=um` are included. Hurwitz-boundary points
are excluded, but a cover must handle arbitrarily close approach to them from
inside `D_raw`.

### Routh-Ratio Domain

For one Hurwitz quintic `a`, set

```text
r_m(a)=Delta_m(a)/Delta_{m-1}(a),  m=1,...,5,  Delta_0=1.
```

For each vertex use positive variables

```text
r_i=(r_i1,r_i2,r_i3,r_i4,r_i5) in R_{>0}^5,  i=1,...,4.
```

The inverse map from `routes/computation_routh_ratio_spr5_cell_cover_1.md` is

```text
q_i = r_i4 + r_i2 r_i5/r_i3,

Phi_1(r_i)=r_i1,
Phi_2(r_i)=r_i2 + r_i3/r_i1 + q_i/r_i2,
Phi_3(r_i)=r_i3 + r_i1 q_i/r_i2,
Phi_4(r_i)=q_i + r_i5/r_i1,
Phi_5(r_i)=r_i5.
```

Write `A_im=Phi_m(r_i)`. The endpoint-compatible Routh-ratio domain is

```text
D_R = {r in R_{>0}^{20} :
  A_11=A_41 <= A_21=A_31,
  A_22=A_42 <= A_12=A_32,
  A_23=A_33 <= A_13=A_43,
  A_14=A_34 <= A_24=A_44,
  A_15=A_45 <= A_25=A_35 }.
```

After clearing only the positive denominators `r_i1 r_i2 r_i3`, this is an
exact semialgebraic description. It is not the product of four independent
positive orthants; the endpoint-sharing equations and inequalities are part of
the domain.

Required bridge before computation use:

```text
D_raw <-> D_R
```

The Computation Auditor must record the two directions explicitly:

- from `x in D_raw`, apply the Routh-ratio map to the four Hurwitz vertices;
- from `r in D_R`, recover endpoints by the displayed equalities/inequalities,
  form the accepted vertices, and use positivity of the ratios to recover
  Hurwitz positivity of all four vertices.

### Compactified Working Domain

For boundary and infinity bookkeeping, the preferred working variables are

```text
y_im = r_im/(1+r_im),   r_im = y_im/(1-y_im),   0 < y_im < 1.
```

Let `D_Y` be the image of `D_R` under this coordinate change, with all
endpoint-sharing equations and inequalities cleared by the positive
denominators from `y_im` and `1-y_im`. The closure of `D_Y` in `[0,1]^20` is
only a compactification for certificates and coverage. Points with `y_im=0`
or `y_im=1` are not raw Hurwitz endpoint families unless a sidecar proves a
separate limiting interpretation. Strict `SPR5` must always be proved on the
open raw sector, not merely on a limiting boundary object.

No lower-dimensional denominator scaling slice is currently accepted. If a
future sidecar uses any additional slice or quotient, it must supply the
inverse/lift map, the transported numerator formula, and a proof that one
fixed numerator for the sliced object gives one fixed numerator for the
original interval family.

## Boundary, Infinity, And Degenerate Sectors

The next computation should use a finite stratification manifest. The manifest
must declare rational thresholds and exact labels before any positivity
search. A usable format is:

```text
0 < eps0 < eps1 < 1/2.

LOW(im):      0 < y_im <= eps1
MID(im):      eps0 <= y_im <= 1-eps0
HIGH(im):     1-eps1 <= y_im < 1
```

Overlap is allowed if a deterministic selection rule is supplied. Equivalent
ratio-variable definitions using `r_im <= R0`, `R0 <= r_im <= R1`, and
`r_im >= R1` are also acceptable.

### Hurwitz-Boundary Sectors

A Hurwitz-boundary sector is a cell or collar in which at least one Routh ratio
approaches zero:

```text
I0 = {(i,m) : y_im is LOW}.
```

These sectors cover approach to `Delta_m=0` from inside the open Hurwitz
domain. A certificate may factor out positive monomials in small ratios, but
it may not replace the sector by the boundary equation `r_im=0` unless it also
proves a lifting statement back to every sufficiently small positive `r_im`.

### Infinity Sectors

An infinity sector is a cell or collar in which at least one Routh ratio is
unbounded:

```text
Iinf = {(i,m) : y_im is HIGH}.
```

Certificates should use either the compactified `y` variables or reciprocal
variables `z_im=1/r_im`. Clearing powers of `1-y_im` or `z_im` is allowed only
with a sign ledger proving the cleared factors are positive on the open sector.
No proof may use only the limiting polynomial at `z_im=0`.

### Degenerate-Interval Sectors

For coefficient slot `m`, define endpoint slack functions in ratio variables:

```text
w1 = A_21 - A_11 = A_31 - A_41,
w2 = A_12 - A_22 = A_32 - A_42,
w3 = A_13 - A_23 = A_43 - A_33,
w4 = A_24 - A_14 = A_44 - A_34,
w5 = A_25 - A_15 = A_35 - A_45.
```

On `D_R`, all `wm>=0`. A degenerate stratum is specified by a subset
`E subset {1,...,5}`:

```text
wm=0 for m in E,
wm>0 for m notin E.
```

If the compact-core computation excludes small positive widths, it must also
declare exact width collars, for example `0<=wm<=eta_m` after a stated
clearing/normalization, and prove that these collars together with the core
cover all `wm>=0`. No certificate may divide by `wm` without a complementary
stratum or collar covering `wm=0`.

### Compact Interior Core

After all declared LOW, HIGH, and width-collar cases are removed, the residual
compact core should be a closed semialgebraic subset of `D_Y` of the form

```text
eps0 <= y_im <= 1-eps0 for all i,m,
wm >= eta_m for every width treated as nondegenerate,
endpoint-sharing equations and inequalities,
plus any additional sign-invariant cell constraints.
```

The exact constants `eps0, eta_m` are Computation Auditor choices, but they
must be rational or algebraic with isolating data. The core is the only part
where a uniform strict margin such as

```text
hat F_i(u) - delta_C >= 0 on C x [0,1],  delta_C>0
```

should be expected. Boundary and infinity sectors may instead need factored
strict certificates whose margins vanish only on excluded compactification
faces.

## Numerator Template Obligations

Every cell, whether sector, collar, or compact core, must supply one fixed
exact-order-five real numerator for the interval family represented by that
endpoint point. The normalized chart is

```text
b_C(s)=s^5+B1_C(r)s^4+B2_C(r)s^3+B3_C(r)s^2+B4_C(r)s+B5_C(r).
```

This chart is valid only because strict `SPR5` forces `b0>0` and positive
scaling preserves `F_SPR5>0`. If a sidecar uses an unnormalized template, it
must record `b0_C(r)>0` and the positive-scaling bridge to `b0=1`.

For each cell `C`, the selector ledger must include:

- exact formula for each `Bj_C`, rational or algebraic over the cell
  parameters;
- denominator sign proof for rational selectors;
- defining polynomials, branch rules, and isolating intervals for algebraic
  selectors;
- proof that the selected `b_C` depends only on the endpoint family and not on
  the denominator chosen inside the interval family;
- `b0=1` or `b0>0`, exact `P^5`, and rejection of `b0=0`, WSPR, lower-order,
  one-pole-only, or monic-only substitutions;
- sector/collar lifting if the selector is found from a limiting template.

For sector cells, an asymptotic expression is not enough. The sidecar must
give the actual finite numerator for every interior raw endpoint point and
prove all positive factors used in clearing or rescaling are positive in that
interior.

## Certificate Formats

### Hurwitz Certificates

For ratio-coordinate cells, the preferred Hurwitz certificate is:

```text
r_im > 0 for all i,m,
Delta_m(k_i)=prod_{q=1}^m r_iq > 0.
```

This certifies the four accepted vertices are Hurwitz, provided the
`D_raw <-> D_R` bridge and endpoint-sharing equations are included. If a cell
is expressed in coefficient variables or mixed variables, it must instead
provide the determinant signs from `routes/computation_spr5_encoding_1.md` by
exact Bernstein bounds, Sturm-over-cell, CAD signs, Positivstellensatz/SOS, or
another replayable exact method.

### All-Frequency `F_SPR5` Certificates

For vertex `i`, define

```text
E_i(t)=A_i1 t^2 - A_i3 t + A_i5,
O_i(t)=t^2 - A_i2 t + A_i4,

B_e(t)=B1_C t^2 - B3_C t + B5_C,
B_o(t)=t^2 - B2_C t + B4_C,

F_i(t)=B_e(t)E_i(t) + t B_o(t)O_i(t).
```

This is the normalized `b0=1` specialization of the exact `F_SPR5` polynomial.
The cell certificate must prove

```text
F_i(t)>0 for all cell parameters in C and all t>=0,
for i=1,2,3,4.
```

The mandatory endpoint checks are:

- `t=0`: `F_i(0)=A_i5 B5_C`; since `A_i5=r_i5>0`, the sidecar must prove
  `B5_C>0` or an equivalent strict positive product.
- `t=infinity`: in the normalized chart the leading coefficient is `1`; in an
  unnormalized chart it is `b0_C>0`.
- no weak replacement: `F_i>=0` is insufficient unless a separate exact
  no-zero argument proves strict positivity on the whole half-line.

Acceptable exact formats include:

- compactified Bernstein: with `u=t/(1+t)`,
  `hat F_i(u)=(1-u)^5 F_i(u/(1-u))`, give exact Bernstein coefficients on
  `C x [0,1]` and strict lower bounds;
- Sturm-over-CAD or Sturm-Habicht: projection/sign data for cell parameters
  and exact root-count proof that no zero occurs, plus positive value at
  `t=0`;
- Markov-Lukacs/SOS: an exact identity
  `F_i(t)-epsilon_i(1+t)^5=sigma0(t)+t sigma1(t)` on core cells, or a
  factored variant on boundary sectors with all factors positive in the open
  sector;
- Positivstellensatz or hand-checkable inequality chains, provided every
  denominator and clearing factor has an exact sign ledger.

Boundary and infinity sectors may use factored certificates of the form

```text
hat F_i(u;params) = M_i(params) G_i(u;params),
M_i(params)>0 on the open sector,
G_i >= epsilon_i > 0 on the compact sector closure.
```

The factor `M_i` may vanish on the compactification boundary only if that
boundary is not part of `D_raw`. This records strict positivity in the raw
domain without falsely claiming a strict limit at an excluded face.

## Coverage And Selection Obligations

A future global sidecar must include a stratification manifest with:

- exact coordinate system: `D_R`, `D_Y`, or a proved sliced/lifted domain;
- rational or algebraic thresholds used for LOW/MID/HIGH and width collars;
- finite sector labels `(I0,Iinf,E,collar-data)` and a cell ID for every leaf;
- cell definitions as semialgebraic equations/inequalities after allowed
  denominator clearing;
- parent/subdivision tree or projection-cell list;
- for every generated leaf, status `certified`, `empty`, or `subdivided`;
- exact empty-cell certificates for discarded leaves;
- exact proof that the union of certified leaves covers the declared domain;
- a checksum table listing total generated leaves, certified leaves, empty
  leaves, subdivided internal nodes, and uncovered remainder `NONE`.

Overlap is allowed only with an explicit selection rule. Acceptable rules:

```text
least lexicographic certified cell containing the point;
sector-priority rule: boundary collars, then infinity collars, then
degenerate-width collars, then compact core;
or proof that every overlapping certified cell supplies a valid numerator.
```

The selected numerator must be one numerator for the endpoint family and must
not depend on the selected denominator inside the family. The final interval
step may cite `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` only
after the selected numerator is certified for all four accepted vertices.

## Reusable Local Positive Packets

The following packets may be used as seed cells, regression tests, or known
certified leaves if they are embedded into the declared Routh/compactified
domain with exact coordinate conversion and coverage-tree placement:

| Packet | Reusable content | Boundary of use |
|---|---|---|
| `routes/bernstein_cell_spr5_certificate_1.md` | Centered cell `0<=r<=1/10`, `b=(s+1)^5`, exact Hurwitz and Bernstein margins. | Local one-parameter cell only. |
| `routes/qe_cad_common_spr5_decision_atlas_1.md` | Centered cell `0<=r<=2/19` and boxes `A/B`, exact local positive data. | No CAD decision atlas or global cover. |
| `routes/one_parameter_spr5_continuation_certificate_1.md` | Centered ray `0<=r<=1/4`, `b=(s+1)^5`, exact Sturm/continuation certificate. | Centered ray only. |
| `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` | Exact positive boxes `A/B`; algebraic LSIP no-cert data. | Local positives only; no obstruction or cover. |

None of these packets may be cited as global coverage, boundary coverage, or
obstruction evidence without a new coverage checksum placing it inside the
global atlas.

## Handoff Targets

### Primary Computation Auditor Target

Suggested target:

```text
routes/routh_boundary_sector_subdivision_spr5_cover_1.md
```

Required first milestone:

```text
ROUTH_BOUNDARY_SECTOR_MANIFEST_READY
```

with `D_raw <-> D_R`, compactified `D_Y`, boundary/infinity/degenerate-sector
definitions, thresholds, leaf manifest, and coverage checksum. This milestone
does not require numerator selectors, but it must make the global domain and
sector split replayable.

Required second milestone:

```text
ROUTH_BOUNDARY_SECTOR_CERTIFICATES_READY
```

with one strict full-`P^5` selector per certified sector/collar/core cell,
four-vertex Hurwitz certificates, four all-frequency `F_i(t)>0` certificates,
endpoint and infinity strictness ledgers, and overlap/selection rule.

If a single sidecar attempts both milestones, it must keep the manifest and
certificate sections separate so a Verifier can audit coverage independently
from positivity.

### Fallback Owner

If the boundary stratification itself cannot be made well-defined, the next
owner depends on the blocker:

- Definition Auditor: if the ambiguity concerns degenerate interval inclusion,
  exact `P^5`/normalization, accepted Kharitonov signs, or boundary convention.
- Sketcher: if the issue is that the Routh-ratio/compactified domain needs a
  different bridge-plan formulation while the target conventions are clear.
- Regulator: if the failure mixes domain, computation, and source-definition
  blockers and the next owner is not clear from the sidecar.

Do not send this branch to Generator, ProofReview, or Verifier merely because
the stratification is hard or incomplete.

## Generator And Verifier Gates

Generator remains blocked for the original target. This bridge plan supplies
no global cover, no numerator selector, no proof candidate, and no
counterexample. Generator can be considered only after a specialist-owned
Computation Auditor sidecar supplies the full manifest, complete certified
leaves, exact strict `P^5` selectors, Hurwitz and all-frequency certificates,
coverage checksum, overlap/selection rule, and final fixed-`b` Kharitonov
bridge ledger.

Verifier remains blocked for the original target. Fresh verification should be
staged only after a complete sidecar exists:

1. structural verification of target preservation, `D_raw <-> D_R` or slice
   transport, sector coverage, degenerate intervals, overlap selection, and
   exact `P^5` dependence;
2. detailed verification of every Hurwitz certificate, every all-frequency
   `F_SPR5` certificate including `t=0` and infinity, strictness/factor
   ledgers, algebraic branch data, and fixed-`b` Kharitonov citation;
3. only then, verification of any Generator-assembled proof candidate.

This plan is non-terminal. It proves neither the universal fifth-order
interval-family theorem nor any obstruction.

## Bridge DAG Summary

```text
dom:D_raw
  -> dom:D_R_endpoint_compatible
  -> dom:D_Y_compactified
  -> strat:boundary_infinity_degenerate_manifest
  -> strat:finite_cells_with_checksum

cell:C
  + sel:strict_full_P5_numerator_on_C
  + cert:ratio_or_determinant_Hurwitz_for_4_vertices
  + cert:all_frequency_F_SPR5_positive_for_4_vertices
  + cert:t0_and_infinity_strictness
  -> lem:cell_four_vertex_common_SPR5

lem:cell_four_vertex_common_SPR5
  + src:fixed_b_Kharitonov_vertex_to_interval_bridge
  -> lem:cell_interval_family_SPR5

strat:finite_cells_with_checksum
  + rule:overlap_selection
  + all lem:cell_interval_family_SPR5
  -> thm:conditional_global_cover_assembly
```

SKETCH_COMPLETE
Lemmas: 13 bridge/obligation nodes
DAG: raw endpoint domain -> endpoint-compatible Routh-ratio domain ->
compactified boundary/infinity/degenerate stratification -> finite
sector/core cells with checksum -> strict full-`P^5` per-cell selectors plus
Hurwitz and all-frequency certificates -> fixed-`b` Kharitonov interval
bridge -> conditional global-cover assembly. No global atlas is currently
supplied.
