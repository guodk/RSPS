# Adaptive Selector Plan For Pending Strict Alpha-Exterior Cells

## Scope

Classification: `restartable-computation-plan`.

This Sketcher artifact is a local computation plan only. It is not a proof,
not a counterexample, not an obstruction, not a full alpha-exterior closure,
not a full `BND_(2,4)` cover, not a 46-leaf atlas cover, and not branch
exhaustion. No subagents were spawned.

Assigned local blocker:

```text
r = 1/4,
selected leaf BND_(2,4),
strict alpha-exterior cells after rank-333 refinement,
780 pending refined children,
fixed (s+1)^5 and rank-114 b_alpha closed-box certificates failed.
```

The failures in ranks 334-337 are certificate-format blockers. They do not
show that the pending raw selected-Hurwitz contributions are nonempty, and they
do not show that any child lacks an exact common `P^5` numerator.

## Context Checksums

The next computation packet should record fresh checksums. These are the
checksums read by this sketch:

```text
0a7ceab1b57217db1f2555bc53dd2743b47503e3d697eede31dd3eb89e95754c  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
d4965d302ed17536ccd9c8663233e04f22ac620a011a6da3e0d8faeb874503aa  routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md
d5afe0988754fb7696baf58da947d160206d6f42cec6bdd7399b4d5c6775244a  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md
d8ac7f7120c7be7a0cc3fcee5f93b9496cc4dcee2f4f13dbe272b48aa60766ad  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md
e0344dc7bd75d5bc28f9406c47f5035577d86d6b26b010a89bd357f00cdc9d6b  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md
366973580f67e0c781a02141cd163d7f906b9c887f7a82bfa9cba62b0f88e173  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726  routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Constants And Chart

Use the inherited constants:

```text
H = 23/1000
G = 4817457/102400000
P(h) = 256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000,12043643/256000000)
U = (15/4, 15/2, 15/2, 15/4, 3/4)
coefficient base field = Q(alpha)
```

The local height chart remains:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5)
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5)

k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

Selected `BND_(2,4)` means:

```text
Delta_0=1
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i)
S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0
S_24 <= 0
```

## Pending Cell Families

The pending universe is exactly the rank-333 refined strict-alpha children
from all nonempty strict masks except the already empty `AX_12345`.

For `J subset {1,2,3,4,5}`, `1 <= |J| <= 4`, define the raw child

```text
AX_J__B1B2B3B4B5:
  alpha < h_j < U_j       for j in J and Bj=Strict,
  h_j in band Bj          for j notin J,
  selected BND_(2,4),
  Delta_1,...,Delta_5 > 0 for k1,k2,k3,k4.
```

The complement bands are:

```text
Lo_j:  0 <= h_j <= H
Mid_j: H <= h_j <= G
Hi0_j: G <= h_j <= alpha
```

The count ledger is:

```text
|J|=4: binom(5,4)*3   = 15
|J|=3: binom(5,3)*9   = 90
|J|=2: binom(5,2)*27  = 270
|J|=1: binom(5,1)*81  = 405
total pending refined children = 780
```

The normalized closed certificate coordinates are:

```text
Strict_j: h_j = alpha + (U_j-alpha)x_j, 0 <= x_j <= 1
Lo_j:     h_j = H x_j,                  0 <= x_j <= 1
Mid_j:    h_j = H + (G-H)x_j,           0 <= x_j <= 1
Hi0_j:    h_j = G + (alpha-G)x_j,       0 <= x_j <= 1
```

Raw ownership excludes strict-slot faces `x_j=0` and `x_j=1`. Those faces are
auxiliary closed evidence only.

## Selector Policy

The target numerator must remain exact order five. A valid selector for a cell
or subcell must have the form

```text
b_C(s)=s^5+c1_C s^4+c2_C s^3+c3_C s^2+c4_C s+c5_C
```

or an explicitly declared positive-scaling equivalent with `b0>0`. The
preferred chart is `b0=1`. This normalization is allowed because strict SPR
forces the leading frequency coefficient `b0` to be positive.

Allowed selector modes:

1. `cell_constant`: one tuple `(c1_C,...,c5_C)` in the exact field, fixed on
   the whole certified child or subcell.
2. `cell_affine`: coefficients
   ```text
   c_m(y)=c_{m,0}+sum_{q=1}^5 c_{m,q} y_q
   ```
   in normalized height coordinates. This is allowed only if, for each
   parameter point, the same resulting `b_C(s;y)` is used for all four
   Kharitonov vertices and all frequencies.
3. `rank114_perturbation`: a declared finite-dimensional perturbation of
   `b_alpha`, for example
   ```text
   b_alpha(s)+lambda_1 v_1(s)+...+lambda_d v_d(s),
   ```
   with exact directions and exact parameters.

Forbidden selector evidence:

```text
b0=0;
WSPR or quartic numerator evidence without an audited lift;
monic-only infeasibility or monic-only feasibility when b0 normalization is
  not justified;
selector depending on frequency t, vertex i, or a denominator inside K;
floating SDP, numerical root, sampled-frequency, or plotting status as a
  certificate.
```

Every accepted selector must certify `c5_C>0` on the raw cell or subcell. This
is required by the `t=0` condition because each Hurwitz vertex has `a5>0` on
raw points.

## Fields

Field priority:

1. Use `Q(alpha)` for subdivisions, selectors, and certificates when possible.
2. If a selector requires an algebraic extension
   ```text
   K_C = Q(alpha, theta_1,...,theta_m),
   ```
   the packet must record:
   ```text
   minimal_polynomials:
   isolating_intervals_or_boxes:
   embedding_order:
   denominator_nonzero_signs:
   coefficient_reduction_rules:
   exact sign oracle:
   ```
3. Numeric approximations may guide a search but cannot appear as certificate
   evidence unless converted to exact rational or algebraic data.

Subcell endpoints should be rational affine combinations of `0,H,G,alpha,U_j`
whenever possible. A typical strict-slot subdivision endpoint is

```text
h_j = alpha + q (U_j-alpha),  q in Q, 0 <= q <= 1.
```

## Exact SPR5 Positivity Constraints

For each accepted vertex denominator

```text
a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5
```

and selector

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
```

use the audited polynomial

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5.
```

Compactify by

```text
u = t/(1+t),  0 <= u <= 1,
hat F_i(u,h) = (1-u)^5 F_i(u/(1-u),h).
```

The positive certificate must prove, for `i=1,2,3,4`,

```text
hat F_i(u,h) > 0
```

on the declared raw selected-Hurwitz contribution and all `0 <= u <= 1`.
Endpoint requirements:

```text
u=0: a5_i(h) * c5_C(h) > 0 on raw points
u=1: b0_C(h) = 1 > 0, or declared b0_C(h)>0 if unnormalized
```

## Finite Certificate Shapes

A next Computation Auditor may certify a child or subcell by any of the
following exact finite shapes.

### Shape A: Empty Selected-Leaf Or Hurwitz Cell

Accepted empty-cell certificates:

```text
selected-leaf empty:
  one of S_11,...,S_15,S_21,S_22,S_23 <= 0 on the raw cell,
  or S_24 > 0 on the raw cell;

Hurwitz empty:
  some Delta_m(k_i) <= 0 on the raw cell;

semialgebraic empty:
  the closed box plus raw-open ownership, selected predicates, and Hurwitz
  predicates are inconsistent by exact CAD/QE or exact Positivstellensatz.
```

If the certificate uses only a closed box, it must state which closed faces are
auxiliary and why the raw open cell is empty.

### Shape B: Closed-Box Positive Selector

For a fixed cell or subcell and a fixed selector candidate, it is acceptable to
use the standard closed-box certificate:

```text
selected predicates:
  S_11,...,S_23 have strictly positive Bernstein coefficients,
  S_24 has nonpositive Bernstein coefficients;

Hurwitz predicates:
  Delta_1,...,Delta_5 for k1,...,k4 have strictly positive Bernstein
  certificates, or the accepted reduced Hurwitz checklist plus coefficient
  positivity is recorded;

frequency predicates:
  for each vertex and frequency slab, all Bernstein coefficients of hat F_i
  are strictly positive.
```

For `cell_constant` selectors, `hat F_i` is affine in the height variables.
The certificate may therefore reduce the height check to the corners if the
packet records the multilinear interpolation formula and all corner frequency
certificates.

### Shape C: Open-Face Positive Selector

Closed-box positivity is not required on faces outside raw ownership. This
shape is meant for the failures on auxiliary faces such as `h_j=U_j`.

The packet must record:

```text
raw_open_faces_excluded:
boundary_face_restrictions:
zero_or_negative_boundary_witnesses:
face_factor_or_normal_derivative_ledger:
strict_interior_certificate:
```

Acceptable open-face proofs include:

1. Nonnegative closure plus exact zero-locus control:
   ```text
   hat F_i >= 0 on the closed certificate box,
   every zero lies on declared auxiliary faces,
   after factoring the active boundary factors, the remaining polynomial has
   a positive Bernstein, Sturm, CAD, or SOS certificate.
   ```
2. Weighted strictness:
   ```text
   hat F_i - epsilon * M_C(h) >= 0 on the closed box,
   epsilon in K_C, epsilon>0,
   M_C(h)>0 exactly on the raw open ownership and vanishes only on declared
   auxiliary faces.
   ```
3. Semialgebraic implication:
   ```text
   raw cell constraints + selected BND_(2,4) + Hurwitz + 0<=u<=1
     imply hat F_i>0,
   ```
   certified by exact CAD/QE, exact SOS/Positivstellensatz, or another
   replayable exact method.

If a selector has a negative value on an auxiliary face, it cannot be accepted
by simply discarding that face. The packet must either prove that no raw
selected-Hurwitz point approaches the negative face, split off a neighboring
empty region, or reject that selector for the current cell.

### Shape D: Adaptive Selector LP Certificate

For a fixed subcell, frequency slab list, and selector family, form all
Bernstein coefficients of the required `hat F_i` polynomials. For
`cell_constant`, `cell_affine`, and finite perturbation families, those
coefficients are linear in the unknown selector parameters.

A finite LP-style selector certificate should record:

```text
selector_family:
unknown_order:
normalization: b0=1
linear_inequality_rows:
row_field:
strict_margin_variable: eta
solution_vector:
eta_value:
exact row evaluations:
```

Acceptance requires exact verification that every relevant row is `>= eta`
with `eta>0`, plus exact endpoint and infinity ledgers. Solver status alone is
not a certificate.

## Adaptive Work Order

### Pass 0: Failure Taxonomy

For each of the 780 children, classify the first known failures from ranks
334-337:

```text
selected_box_blocker:
Hurwitz_box_blocker:
fixed_selector_failure_location:
rank114_selector_failure_location:
failure_on_auxiliary_upper_face: 0 | 1
failure_on_alpha_lower_face: 0 | 1
failure_on_band_overlap_face: 0 | 1
failure_in_raw_interior_candidate: 0 | 1 | unknown
```

Do not retry the same whole-box fixed-selector test unless the cell or
certificate shape has changed.

### Pass 1: Open-Face And Out-Bound Split

Before searching for new selectors, try to repair certificate-format failures
caused by upper strict faces:

```text
strict upper face h_j=U_j:
  assigned to OUT_j Hurwitz-boundary bookkeeping;
  not raw strict-exterior ownership.
```

For each child whose first failure is on `h_j=U_j`, attempt one of:

```text
open-face Shape C certificate;
semialgebraic proof that selected-Hurwitz raw points stay away from the
  bad face by an exact inequality U_j-h_j >= rho_C > 0;
subdivide in z_j=(U_j-h_j)/(U_j-alpha) and certify or empty the near-face
  pieces separately.
```

The last alternative should use rational thresholds, for example

```text
z_j in [1/2,1], [1/4,1/2], [1/8,1/4], ..., (0,2^-d],
```

with the final near-face piece requiring Shape C or semialgebraic emptiness.

### Pass 2: Per-Child Constant Selector Search

For each child not closed by Pass 1, solve the exact finite selector row system
for a `cell_constant` selector over `Q(alpha)`:

```text
b_C(s)=s^5+c1 s^4+c2 s^3+c3 s^2+c4 s+c5.
```

Use as rows:

```text
all height-corner and frequency-slab Bernstein coefficients from the 40-slab
union used in rank 336,
the rank-114 vertex-specific slabs,
endpoint rows u=0 and u=1,
c5 >= eta,
eta > 0.
```

If the LP rows are infeasible, record the exact infeasible row subset only as a
certificate-format blocker unless it is a valid all-frequency necessary
infeasibility certificate for every possible `P^5` numerator. Do not label it
as no-common-`P^5` evidence without the obstruction certificate shape from
`routes/computation_spr5_encoding_1.md`.

### Pass 3: Subdivision Then Selector Search

If a whole child has no accepted constant selector, subdivide before changing
the target.

Allowed subdivision families:

```text
strict-coordinate subdivision:
  h_j = alpha + q(U_j-alpha), q in Q, for j in J;

upper-distance subdivision:
  z_j = (U_j-h_j)/(U_j-alpha), z_j intervals with rational endpoints;

complement-band subdivision:
  split Lo, Mid, or Hi0 by rational fractions in its normalized variable;

frequency subdivision:
  split u-slabs at rational endpoints, or algebraic endpoints only with a
  declared field and sign ledger;

sign-guided subdivision:
  split by exact CAD projection cells or by signs of named blocking
  selected/Hurwitz/frequency polynomials.
```

Subcell ids should extend the existing child id:

```text
AX_J__B1B2B3B4B5__SD<depth>__<ordered_subdivision_code>
```

Every subdivision packet must give:

```text
parent_child_id:
subdivision_rule:
children_expected:
children_list_or_digest:
raw_ownership_for_each_child:
closed_box_for_each_child:
overlap_priority:
```

### Pass 4: Cell-Affine Selector Search

If repeated constant selectors fail on small subcells without an empty-cell
certificate, try a `cell_affine` selector. This preserves the target because
each parameter point receives one exact fifth-order numerator that is shared
by all four vertices.

Required additional checks:

```text
b0(h)=1 for every h;
c5(h)>0 on the raw selected-Hurwitz contribution;
the selector does not depend on vertex, frequency, or denominator choice;
all products in hat F_i are expanded exactly over the declared field;
the fixed-b Kharitonov bridge is applied pointwise to each h.
```

The certificate should again use Shape B, C, or D after expanding the
polynomial dependence in height.

### Pass 5: Exact Semialgebraic Fallback

If selectors fail only because the full closed box contains non-selected or
non-Hurwitz points, switch to a semialgebraic certificate on the actual raw
selected-Hurwitz subset:

```text
cell box constraints,
raw open ownership,
S_11,...,S_23>0,
S_24<=0,
Delta_m(k_i)>0,
0<=u<=1,
hat F_i(u,h)>0.
```

Accepted methods are exact CAD/QE, exact Positivstellensatz/SOS with stated
strictness handling, or an equivalent replayable exact certificate. Floating
or sampled evidence may guide cell choice but is not sufficient.

## Overlap And Open-Face Handling

Use the rank-329 priority:

```text
1. below-alpha ranks own raw points with max h_j < alpha;
2. alpha-boundary packets own max h_j = alpha, excluding duplicates by their
   recorded priority;
3. strict mask AX_J owns raw points with strict-alpha set
   J={j: h_j>alpha};
4. lower strict faces h_j=alpha are auxiliary for AX_J and assigned to smaller
   masks or boundary;
5. upper strict faces h_j=U_j are OUT_j Hurwitz-boundary/out-bound auxiliary
   faces;
6. complement band faces at H,G,alpha follow the closed-face priority from
   ranks 333-337.
```

A positive certificate must distinguish:

```text
raw_ownership:
closed_certificate_box:
auxiliary_faces_used:
faces_excluded_from_count:
duplicate_faces:
```

No packet may count the same closed face both as a certified strict-exterior
cell and as an alpha-boundary, lower-window, mixed-collar, or out-bound cell.

## Machine-Readable Fields For Next Packets

Each child, subcell, selector, or summary packet should include:

```text
packet_id:
rank_or_sidecar:
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field:
cell_layer: strict_exterior
parent_cell_id:
cell_id:
strict_alpha_mask_J:
band_word_B1B2B3B4B5:
raw_ownership:
closed_certificate_box:
normalization:
subdivision_rule:
subdivision_depth:
children_expected:
children_processed:
children_digest:
selected_leaf_status: certified | empty | blocked | not_tested
selected_leaf_certificate_shape:
Hurwitz_status: certified | empty | blocked | not_tested
Hurwitz_certificate_shape:
selector_mode: fixed | rank114 | cell_constant | cell_affine | perturbation | none
selector_formula:
selector_field:
selector_extension_data:
normalization_b0:
c5_positive_status:
fixed_selector_tested: 0 | 1
rank114_selector_tested: 0 | 1
adaptive_selector_count_delta:
frequency_certificate_shape:
frequency_slab_count:
frequency_slab_endpoints:
open_face_certificate_status:
auxiliary_upper_face_status:
alpha_lower_face_status:
band_overlap_status:
t0_endpoint_status:
infinity_status:
strict_margin_eta:
empty_cell_certificate_status:
certified_strict_exterior_cell_count_delta:
empty_strict_exterior_cell_count_delta:
pending_alpha_exterior_cell_count_delta:
blocked_child_count_delta:
source_artifact_checksums:
local_alpha_exterior_status: open | partial | checksum_closed | blocked
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings:
```

A batch summary should additionally include:

```text
pending_input_children_expected: 780
pending_input_children_processed:
children_empty:
children_certified_by_fixed_selector:
children_certified_by_rank114_selector:
children_certified_by_cell_constant_selector:
children_certified_by_cell_affine_selector:
children_certified_by_open_face_certificate:
children_requiring_subdivision:
new_subchildren_expected:
new_subchildren_pending:
blocked_cells:
representative_blocker_rows:
```

## Risk Gates

Before any packet is accepted as progress, check:

```text
P5_GATE:
  b0>0 is recorded, preferably b0=1; b0=0 and WSPR evidence are rejected.

FIXED_B_GATE:
  the same selector is used for all four accepted vertices for the same
  interval-family parameter point.

FIELD_GATE:
  all selector coefficients, endpoints, signs, and denominators are exact in
  Q(alpha) or a declared algebraic extension.

OPEN_FACE_GATE:
  zeros or failures on h_j=alpha, h_j=U_j, H/G band faces, or alpha-boundary
  faces are either excluded by raw ownership with a valid Shape C certificate,
  handled by an empty-neighborhood certificate, or rejected.

STRICTNESS_GATE:
  endpoint u=0 and infinity u=1 are included; a positive margin or exact
  zero-locus/factor ledger is supplied where closed-boundary infimum is zero.

SEMIALGEBRAIC_GATE:
  if selected/Hurwitz constraints are used to remove bad box points, the
  implication is certified by exact CAD/QE, SOS/Positivstellensatz, or another
  replayable exact method.

LANGUAGE_GATE:
  no fixed-selector failure, LP infeasibility in a restricted row system,
  subdivision blocker, or local pending table is described as a theorem,
  counterexample, obstruction, no-common-P5 result, global cover, or branch
  exhaustion.
```

## Next-Owner Instructions

Next owner:

```text
Computation Auditor
```

Suggested target file:

```text
routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
```

Required context:

```text
STATUS.md
problem_5th_interval_family.md
sketch/target_contract.md
sketch/routh_bnd24_alpha_exterior_plan_1.md
sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
routes/computation_spr5_encoding_1.md
routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md
routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md
routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md
routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md
routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md
```

Work order:

1. Build the 780-child table from the rank-333/ranks-334-337 ledgers and
   record a digest.
2. Classify each failure by raw-interior, auxiliary upper face, lower alpha
   face, band overlap, frequency slab, or selected/Hurwitz box blocker.
3. Apply open-face/out-bound repair before searching new selectors on cells
   whose first failures live on `h_j=U_j`.
4. Run exact `Q(alpha)` cell-constant selector LP searches with the `b0=1`
   normalization and `c5>0`.
5. Certify successful selectors by Shape B, C, or D; otherwise subdivide with
   exact child lists and repeat on the new subcells.
6. If full-box methods keep failing because bad points are outside the
   selected-Hurwitz subset, switch to a semialgebraic certificate on the actual
   raw selected-Hurwitz constraints.
7. Return a local non-terminal batch summary with certified, empty,
   subdivided, and still-pending counts.

Stopping conditions for this branch:

```text
local progress:
  at least one pending child is emptied, certified, or replaced by a finite
  restartable subchild list with exact checksum data;

local blocker:
  no exact selector or subdivision certificate is found, with a restartable
  cell id, field, failed rows, open-face status, and next owner;

not allowed:
  claiming full alpha-exterior closure, full BND_(2,4), global atlas closure,
  theorem proof, counterexample, obstruction, no-common-P5 evidence, or branch
  exhaustion from this plan alone.
```

SKETCHER_DONE output=sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
