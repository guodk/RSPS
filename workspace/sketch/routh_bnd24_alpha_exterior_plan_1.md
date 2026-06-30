# Alpha-Exterior Plan For Local BND_(2,4)

## Scope

Classification: `restartable-computation-plan`.

This Sketcher artifact is a local computation plan only. It is not a proof,
not a counterexample, not an obstruction, not a global `BND_(2,4)` cover, not a
46-leaf atlas cover, and not branch exhaustion. No subagents were spawned.

Assigned local target:

```text
r=1/4,
selected leaf BND_(2,4),
some h_j >= alpha.
```

This plan is separate from the below-alpha work already handled through rank
327. Ranks 95-327 own only raw points with `h_j<alpha` for every `j`, even
though many closed certificate boxes used `h_j=alpha` as auxiliary face
evidence. Alpha faces are assigned here for bookkeeping and require an
alpha-exterior packet before they count in this lane.

The excluded all-high high-corner boundary is the point

```text
h_1=h_2=h_3=h_4=h_5=alpha,
```

where the accepted `k2` vertex has `Delta4=0`. This point is not Hurwitz-open
and must be recorded as an excluded local Hurwitz-boundary cell, not as
coverage beyond `alpha` and not as target obstruction evidence.

## Constants And Local Chart

Use

```text
H = 23/1000,
G = 4817457/102400000,
P(h)=256h^4+4608h^3+65696h^2+251440h-11975,
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000).
```

The local height chart is

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Selected `BND_(2,4)` means

```text
Delta_0=1,
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0,
S_24 <= 0.
```

The exact coefficient field for alpha-exterior packets is at least

```text
Q(alpha) = Q[h]/(P(h)).
```

Any selector outside `Q` or `Q(alpha)` must come with its defining polynomial,
branch rule, isolating intervals, denominator sign ledgers, and checksum
fields. Do not use numerical root data as a certificate.

## Finite Bounding Cells

Before the alpha-exterior cells are certified or emptied, Computation Auditor
should record the following finite bounding ledger.

For a Hurwitz quintic all coefficients are positive. Therefore any local
Hurwitz-open selected cell must lie inside

```text
0 <= h1 < U1 = 15/4,
0 <= h2 < U2 = 15/2,
0 <= h3 < U3 = 15/2,
0 <= h4 < U4 = 15/4,
0 <= h5 < U5 = 3/4.
```

The complementary cells

```text
OUT_m: h_m >= U_m
```

are empty-cell candidates by coefficient positivity of the relevant accepted
Kharitonov vertices:

```text
h1>=15/4 forces a1(k1) or a1(k4) <=0,
h2>=15/2 forces a2(k2) or a2(k4) <=0,
h3>=15/2 forces a3(k2) or a3(k3) <=0,
h4>=15/4 forces a4(k1) or a4(k3) <=0,
h5>=3/4 forces a5(k1) or a5(k4) <=0.
```

This is a local Hurwitz-empty certificate candidate only. It does not say
anything about the original target outside this chart.

## Alpha-Boundary Layer

The boundary layer is

```text
B_alpha: max_j h_j = alpha, 0 <= h_j <= alpha for every j.
```

It is owned by alpha-exterior bookkeeping because prior below-alpha packets
assign all `h_j=alpha` faces here.

### All-High Boundary Point

Cell id:

```text
AF_ALL_HIGH_POINT
```

Definition:

```text
h1=h2=h3=h4=h5=alpha.
```

Required packet action:

- record `k2,Delta4=0` using the rank-114 boundary polynomial;
- mark the cell `hurwitz_empty_boundary`, not certified;
- do not use this point as a counterexample, obstruction, or coverage beyond
  `alpha`.

### All-Large Proper Alpha Faces

For every nonempty proper subset `E` of `{1,2,3,4,5}`, define

```text
AF_ALG_E:
  h_j = alpha        for j in E,
  H <= h_j <= alpha  for j notin E.
```

Raw ownership excludes the all-high point by requiring `E` proper. Closed-face
overlaps with `h_j=H` are assigned to lower-window or mixed-cell priority in
prior ranks, but this alpha face still needs an alpha-exterior packet before it
counts here.

Candidate certificate route:

1. Reuse only as restart data the rank-114 all-large algebraic ledgers and the
   selector

   ```text
   b_alpha(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125,
   beta in Q(alpha),
   ```

   from `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`.
2. Freshly replay the selected-leaf, Hurwitz, and all-frequency ledgers on each
   declared face `AF_ALG_E`, or explicitly cite exact face restrictions of the
   prior algebraic ledgers with checksums.
3. If the high-corner zero appears in a face replay, split off
   `AF_ALL_HIGH_POINT`; strict certificates must not include it.

### Mixed Alpha Faces

Use the deterministic algebraic mixed-collar labels from ranks 307-327:

```text
N12,N13,N14,N15,N21,N23,N24,N25,N31,N32,
N34,N35,N41,N42,N43,N45,N51,N52,N53,N54.
```

For each label `Npq`, define

```text
AF_Npq:
  the closed rank-307--326 algebraic mixed-collar cell Npq
  with H=23/1000, G=4817457/102400000, upper endpoint alpha,
  intersected with {max_j h_j = alpha}.
```

The raw mixed alpha-face ownership is the portion of `AF_Npq` with the same
first-high/first-low convention as the corresponding sidecar:

```text
first index p with h_p > G,
first index q with h_q < H.
```

Closed faces with `h_q=H` belong to all-large or lower-window priority; closed
faces with additional `h_j=alpha` remain alpha-exterior faces and should be
counted exactly once by the `AF_Npq` checksum.

Candidate certificate route:

- First harvest or replay the existing rank-307--326 closed-cell certificates.
  Every one of those packets records `alpha_faces_priority:
  alpha-exterior bookkeeping`.
- If harvested, the alpha-exterior packet must list each source sidecar,
  checksum, restricted face, selector `(s+1)^5`, and confirmation that the
  face inherits strict Hurwitz and strict `F_SPR5` ledgers.
- If any inherited face is not strict after restriction, subdivide that face
  rather than weakening `>` to `>=`.

## Strict Alpha-Exterior Layer

The strict exterior is

```text
X_alpha: max_j h_j > alpha.
```

For every nonempty subset `J` of `{1,2,3,4,5}`, define the raw strict-alpha
mask cell

```text
AX_J^raw:
  alpha < h_j < U_j     for j in J,
  0 <= h_j <= alpha     for j notin J,
  selected BND_(2,4),
  four accepted vertices Hurwitz.
```

The closed certificate box is

```text
AX_J:
  alpha <= h_j <= U_j   for j in J,
  0 <= h_j <= alpha     for j notin J.
```

Normalize high and low slots by

```text
h_j = alpha + (U_j-alpha)x_j, 0<=x_j<=1,  for j in J,
h_j = alpha x_j,               0<=x_j<=1,  for j notin J.
```

Closed lower faces `h_j=alpha` for `j in J` are auxiliary only. They are
assigned to `AX_{J\{j}}` if another strict-alpha coordinate remains, and to
the alpha-boundary layer if no strict-alpha coordinate remains. The raw
interior of `AX_J` is exactly `alpha<h_j<U_j` for `j in J`.

Recommended processing order:

```text
|J|=5 first, then |J|=4, ..., then |J|=1,
lexicographic order within the same size.
```

Rationale: cells with more strict-alpha coordinates are the most likely
Hurwitz-empty through `k2,Delta4` or through coefficient/determinant signs.
This is a priority rule only, not evidence.

If a coarse `AX_J` is too large for exact signs, refine it by the below-alpha
bands on the complement:

```text
Lo_j:  0 <= h_j <= H,
Mid_j: H <= h_j <= G,
Hi0_j: G <= h_j <= alpha,
```

with the same closed-face overlap convention as ranks 307-327. The refined
cell id should be

```text
AX_J__B1...B5
```

where `Bj` is `Strict` for `j in J` and one of `Lo,Mid,Hi0` for `j notin J`.

## Empty-Cell Candidates

For each `AF_*` or `AX_*` cell, test emptiness before searching for a selector.
A valid empty-cell certificate can use any one of the following exact forms.

1. Selected-leaf empty:

   ```text
   one of S_11,...,S_15,S_21,S_22,S_23 is <=0 on the whole cell,
   or S_24 > 0 on the whole cell.
   ```

   If the sign is only true after intersecting with previous priority
   inequalities, record the semialgebraic system and provide CAD/QE,
   Bernstein-with-subdivision, or another exact certificate.

2. Hurwitz empty:

   ```text
   some accepted vertex has Delta_m <= 0
   ```

   on the selected contribution of the cell. The first determinant to test
   should be `k2,Delta4`, especially on `AX_J` cells near the all-high corner.
   The all-high diagonal boundary alone does not empty any larger cell.

3. Coefficient-bound empty:

   use the `OUT_m` bounds above when a subcell reaches or exceeds `U_m`.

4. Mixed overlap empty:

   if a proposed alpha face is already assigned to an earlier or lower-priority
   alpha-face cell, mark it duplicate-by-priority rather than empty-by-math.

Empty selected-leaf cells are coverage bookkeeping only. They are not target
obstructions and do not support no-common-`P^5` language.

## Possible Certificate Cells

If a cell is selected and Hurwitz-open, certify one fixed exact-order-five
numerator for all four accepted vertices.

Selector order:

1. Test

   ```text
   b(s)=(s+1)^5.
   ```

   This is the selector used in the rank-307--326 mixed alpha-face sidecars.

2. For all-large proper alpha faces, test the rank-114 algebraic selector
   `b_alpha(s)` over `Q(alpha)` only after recording that it is being replayed
   on a face not covered by the rank-114 open residual.

3. If both fail with exact failing data, search for an adaptive selector

   ```text
   b_C(s)=s^5+B1_Cs^4+B2_Cs^3+B3_Cs^2+B4_Cs+B5_C.
   ```

   Keep `b0=1` unless an unnormalized chart is explicitly used with
   `b0>0` and a positive-scaling bridge. WSPR, lower-order, monic-only,
   sampled-frequency, floating SDP, or pairwise segment evidence is not a
   certificate.

Required positive-cell ledgers:

```text
selected-leaf priority signs for S_11,...,S_23 and S_24;
endpoint-ordering and coefficient-bound ledger;
Hurwitz determinants Delta1,...,Delta5 for k1,k2,k3,k4;
selector formula and exact field;
F_SPR5(t)>0 for t>=0 on all four accepted vertices;
t=0 strictness a_i5*B5_C>0;
compactified infinity strictness b0>0;
fixed-b Kharitonov bridge source packet checksum;
overlap faces assigned to prior ranks, boundary layer, or smaller AX masks.
```

Use the audited formula from `routes/computation_spr5_encoding_1.md`:

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5.
```

## Overlap Priority

Use this order for local alpha-exterior bookkeeping:

1. Prior ranks 81-327 own only raw points with `max_j h_j < alpha`.
2. `AF_ALL_HIGH_POINT` records the excluded all-high Hurwitz boundary
   `k2,Delta4=0`.
3. Alpha-boundary cells own `max_j h_j=alpha`, excluding duplicated closed
   faces assigned by the all-large/mixed boundary convention.
4. Strict alpha-exterior cells `AX_J^raw` own points with strict-alpha mask
   `J={j:h_j>alpha}`.
5. Closed certificate faces with a strict slot lowered to `h_j=alpha` are
   auxiliary and are assigned to the smaller strict mask or boundary layer.
6. The `OUT_m` cells are Hurwitz-empty bookkeeping and do not overlap a
   Hurwitz-open certificate cell.

The alpha-exterior packet must explicitly state that ranks 307-326 used
`h_j=alpha` faces as auxiliary closed evidence only. Those faces are not
counted as rank-307--326 raw ownership unless the new alpha-exterior summary
harvests or replays them.

## Checksum Fields

Every alpha-exterior packet should include the following machine-readable
fields.

```text
packet_id:
rank_or_sidecar:
local_chart: r=1/4 selected BND_(2,4) alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
coefficient_field: Q | Q(alpha) | declared extension
cell_layer: boundary | strict_exterior | out_bound
cell_id:
cell_definition:
raw_ownership:
closed_certificate_box:
strict_alpha_mask_J:
boundary_alpha_equal_mask_E:
below_alpha_band_refinement:
overlap_priority:
prior_rank_face_sources:
selected_leaf_status: certified | empty | subdivided | blocked | not_tested
selected_leaf_empty_reason:
hurwitz_status: certified | empty | subdivided | blocked | not_tested
hurwitz_empty_reason:
excluded_high_corner_status:
selector_tested_fixed_s_plus_1: 0 | 1
fixed_selector_first_test_passed: 0 | 1
rank114_selector_tested: 0 | 1
rank114_selector_used: 0 | 1
selector_formula:
selector_field:
adaptive_selector_count:
frequency_certificate_status:
frequency_slab_count:
t0_endpoint_status:
infinity_status:
empty_cell_certificate_status:
subdivision_children:
boundary_face_harvested_from_prior_rank: 0 | 1
source_artifact_checksums:
certified_alpha_boundary_face_count_delta:
empty_alpha_boundary_face_count_delta:
certified_strict_exterior_cell_count_delta:
empty_strict_exterior_cell_count_delta:
pending_alpha_exterior_cell_count:
local_alpha_exterior_status: open | partial | checksum_closed | blocked
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings:
```

A final alpha-exterior checksum summary should additionally list:

```text
boundary_cells_expected:
boundary_cells_certified:
boundary_cells_empty:
boundary_cells_pending:
strict_masks_expected: 31
strict_masks_certified:
strict_masks_empty:
strict_masks_subdivided:
strict_masks_pending:
duplicate_or_overlap_faces:
excluded_boundary_cells:
```

## Next-Owner Instructions

Next owner:

```text
Computation Auditor
```

Target file:

```text
routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md
```

Required context:

```text
STATUS.md
problem_5th_interval_family.md
sketch/target_contract.md
sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md
routes/computation_spr5_encoding_1.md
routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md
routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N*_certificate_1.md
this sketch file
```

Work order:

1. Establish the finite `U_m` Hurwitz-empty bound ledger.
2. Record `AF_ALL_HIGH_POINT` as excluded Hurwitz boundary.
3. Process `AF_Npq` mixed alpha faces by harvesting or replaying ranks
   307-326.
4. Process proper all-large alpha faces `AF_ALG_E`.
5. Process strict exterior masks `AX_J`, first attempting empty-cell
   certificates, then positive certificates only if a selected Hurwitz-open
   piece remains.
6. Return a local/non-terminal alpha-exterior checksum summary or a precise
   blocker naming the failed cell, field, selector status, certificate
   condition, and next owner.

Acceptance condition:

- A `PASS_AUDIT` local alpha-exterior checksum may close only the declared
  local alpha-exterior chart at `r=1/4`.
- A `BLOCKED` or `NEEDS_MORE_EVIDENCE` packet must leave a restartable cell id,
  exact semialgebraic definition, current field, tested selector, failed
  certificate condition, and proposed next owner.

Do not claim a theorem, global cover, counterexample, obstruction, no-common
`P^5` evidence, or branch exhaustion from this lane.

SKETCHER_DONE output=sketch/routh_bnd24_alpha_exterior_plan_1.md
