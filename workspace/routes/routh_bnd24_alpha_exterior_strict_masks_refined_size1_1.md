# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md`
- `routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: rank-337 local strict alpha-exterior refined children with
  `|J|=1`, from rank-333/rank-329 strict-mask refinement.
- Computation artifacts: the route packets above and the exact in-memory
  `Q(alpha)` replay ledgers recorded below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, existing route certificate,
or sidecar output was edited.

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  coefficient_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Strict masks processed exactly:
  ```text
  AX_1, AX_2, AX_3, AX_4, AX_5.
  ```
- Complement bands:
  ```text
  Lo_j:   0 <= h_j <= H
  Mid_j:  H <= h_j <= G
  Hi0_j:  G <= h_j <= alpha
  ```
- Exact child ids:
  ```text
  AX_1__StrictB2B3B4B5, B2,B3,B4,B5 in {Lo,Mid,Hi0}
  AX_2__B1StrictB3B4B5, B1,B3,B4,B5 in {Lo,Mid,Hi0}
  AX_3__B1B2StrictB4B5, B1,B2,B4,B5 in {Lo,Mid,Hi0}
  AX_4__B1B2B3StrictB5, B1,B2,B3,B5 in {Lo,Mid,Hi0}
  AX_5__B1B2B3B4Strict, B1,B2,B3,B4 in {Lo,Mid,Hi0}
  ```
  with lexicographic expansion `Lo < Mid < Hi0`. This is
  `5*3^4=405` exact child cells and no other child cells.
- Raw semialgebraic definition of each child:
  ```text
  alpha < h_m < U_m                    for the unique Strict slot m,
  h_j in the declared complement band  for j != m,
  selected BND_(2,4),
  Delta_1,...,Delta_5 > 0              for k1,k2,k3,k4.
  ```
- Selected `BND_(2,4)` predicates:
  ```text
  Delta_0=1,
  S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
  S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0,
  S_24 <= 0.
  ```
- Normalized variables on the closed certificate boxes:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha)x_j, 0<=x_j<=1
  Lo_j:     h_j = H x_j,                  0<=x_j<=1
  Mid_j:    h_j = H + (G-H)x_j,           0<=x_j<=1
  Hi0_j:    h_j = G + (alpha-G)x_j,       0<=x_j<=1
  ```
- Boundary cases:
  - Faces with `h_m=alpha` in the strict slot are auxiliary only and belong to
    the alpha-boundary layer or to smaller strict masks.
  - Faces with `h_m=U_m` are auxiliary upper Hurwitz-boundary/out-bound faces,
    not raw strict-exterior ownership.
  - Closed complement threshold faces at `H`, `G`, and `alpha` follow the
    rank-329/rank-333 overlap convention.

## Exhaustiveness
- Argument:
  - The assigned universe has exactly the five singleton strict masks and the
    four complement slots refined independently into the three bands
    `{Lo,Mid,Hi0}`.
  - All `405` children were tested in the required order:
    selected-leaf empty test, Hurwitz empty test, fixed `(s+1)^5` positive
    certificate test, then rank-114 algebraic-selector closed-box rejection
    test over exact `Q(alpha)` data.
  - The selected-leaf and Hurwitz empty tests used exact tensor-Bernstein
    coefficients on each closed child box. A child was accepted as empty only
    if a whole-box Bernstein sign certificate proved one required selected
    predicate nonpositive, proved `S_24>0`, or proved one Hurwitz determinant
    nonpositive.
  - The selector tests used the audited `F_SPR5(t)` formula, the compactifying
    substitution `u=t/(1+t)`, and exact univariate Bernstein coefficients on
    rational `u`-slabs.
- Symmetry or quotient reductions: NONE. The singleton masks were not
  quotiented by symmetry.
- Missing cases:
  - NONE in the sense of enumeration: all 405 assigned child ids were reached.
  - All 405 remain uncertified by the current closed-box certificate format.
    This is a local certificate blocker, not target evidence against the
    theorem.

## Evidence

### Exact Replay Method
The replay used `uv run python -B -` with Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

All algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo
```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```
Signs were certified by exact rational interval evaluation on
`(4817457/102400000,12043643/256000000)`, refined by bisection using
`P(alpha)=0` and monotonicity of `P` on the local positive interval. Zero was
accepted only for the exact zero representative. No floating solver, sampled
plot, SDP status, or numerical root list is used as certificate evidence.

Context checksums:
```text
alpha_exterior_plan:
  b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf
rank333_strict_mask_pilot:
  d4965d302ed17536ccd9c8663233e04f22ac620a011a6da3e0d8faeb874503aa
alpha_alllarge_faces:
  4a4ae12b8e922596f25b9b3d8cf0b68b5dbc3c0170c2348ff8eac35ee3034c86
alpha_mixed_faces_harvest:
  337fde7dcf7d1e48141ecd2acf635fcb80742e92497af223aadf36f4a4176e99
spr5_encoding:
  1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4
fixed_b_kharitonov_bridge:
  308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145
rank114_selector_packet:
  c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726
```

### Selected-Leaf And Hurwitz Empty Tests
Result:
```text
children_tested: 405
selected_leaf_empty_by_whole_box_Bernstein: 0
Hurwitz_empty_by_whole_box_Bernstein: 0
selected_or_Hurwitz_not_emptied_by_this_test: 405
```

Per singleton mask:

| strict mask | child count | selected-leaf empty | Hurwitz empty | status after emptiness tests |
|---|---:|---:|---:|---|
| `AX_1` | 81 | 0 | 0 | not emptied |
| `AX_2` | 81 | 0 | 0 | not emptied |
| `AX_3` | 81 | 0 | 0 | not emptied |
| `AX_4` | 81 | 0 | 0 | not emptied |
| `AX_5` | 81 | 0 | 0 | not emptied |

Interpretation: the simple whole-closed-box tests did not empty any child.
This does not prove every selected-Hurwitz contribution is nonempty; it only
records that the assigned empty-cell certificate forms did not close them.

### Fixed Selector `(s+1)^5`
Selector:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed selector was tested first on all 405 children using the slabs
```text
0: [0,1/4]
1: [1/4,5/16]
2: [5/16,3/8]
3: [3/8,7/16]
4: [7/16,15/32]
5: [15/32,31/64]
6: [31/64,1/2]
7: [1/2,3/4]
8: [3/4,1]
```
and exact degree-five Bernstein coefficients in `u`.

Result:
```text
fixed_selector_children_tested: 405
fixed_selector_closed_box_certified: 0
fixed_selector_closed_box_failed: 405
fixed_selector_bernstein_coefficients_examined_until_first_failure: 518565
```

First failing fixed-selector coefficient summary:

| first failing coefficient | children |
|---|---:|
| `k1`, slab `0`, Bernstein `0`, sign `=0` | 80 |
| `k1`, slab `0`, Bernstein `1`, sign `<0` | 79 |
| `k2`, slab `0`, Bernstein `5`, sign `<0` | 77 |
| `k2`, slab `3`, Bernstein `1`, sign `<0` | 73 |
| `k1`, slab `8`, Bernstein `2`, sign `<0` | 65 |
| `k2`, slab `5`, Bernstein `5`, sign `<0` | 31 |

The zero entries occur on the auxiliary closed upper face `h_5=U_5`, where
the `k1` constant coefficient has `a_5=0`. The negative entries are exact
Bernstein coefficients on closed auxiliary upper-face or high-frequency
slabs. Therefore `(s+1)^5` is not accepted as a closed-box positive
certificate for any assigned child.

### Rank-114 Algebraic Selector
Selector:
```text
b_alpha(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125,

beta =
2798692856480693/6402452008000
- 19097863311121929/8003065010000 alpha
- 67325352553869/400153250500 alpha^2
- 6355211671371/500191563125 alpha^3.
```

This selector was tested only over exact `Q(alpha)` arithmetic. Since every
child already failed the fixed selector, the rank-114 selector was rejected
by finding, for each child, a nonpositive exact Bernstein coefficient on the
closed upper strict face `h_m=U_m`. A single such coefficient blocks a
closed-box certificate.

The rank-114 check used the union of the fixed slabs and the rank-114 source
slabs. The relevant failing slab indices are:
```text
0:  [0,1/16]
3:  [11/128,3/32]
4:  [3/32,1/8]
6:  [1/4,5/16]
35: [7/8,15/16]
```

Result:
```text
rank114_selector_children_tested_by_upper_face_failure: 405
rank114_selector_closed_box_certified: 0
rank114_selector_closed_box_failed: 405
rank114_frequency_slab_count: 40
```

First failing rank-114 coefficient summary:

| first failing coefficient on `h_m=U_m` | children |
|---|---:|
| `k1`, slab `35`, Bernstein `3`, sign `<0` | 81 |
| `k1`, slab `0`, Bernstein `1`, sign `<0` | 81 |
| `k1`, slab `0`, Bernstein `0`, sign `=0` | 81 |
| `k2`, slab `6`, Bernstein `5`, sign `<0` | 56 |
| `k2`, slab `4`, Bernstein `1`, sign `<0` | 54 |
| `k2`, slab `3`, Bernstein `5`, sign `<0` | 27 |
| `k2`, slab `6`, Bernstein `4`, sign `<0` | 25 |

Representative exact `Q(alpha)` witness values:
```text
AX_1 upper-face rank114 witness:
  bits=(1,0,0,0,0), k1, slab 35=[7/8,15/16], Bernstein 3,
  -296500466818478899/80885030322176000
  +133685043177853503/101106287902720000 alpha
  +471277467877083/5055314395136000 alpha^2
  +44486481699597/6319142993920000 alpha^3 < 0.

AX_4 upper-face rank114 witness:
  bits=(0,0,0,1,0), k1, slab 0=[0,1/16], Bernstein 1,
  -8259/1600 < 0.

AX_5 upper-face rank114 witness:
  bits=(0,0,0,0,1), k1, slab 0=[0,1/16], Bernstein 0,
  0.
```

These are closed-box certificate failures. They do not prove that the
rank-114 selector fails on the raw open selected-Hurwitz contribution after
the auxiliary `h_m=U_m` face is removed.

### Per-Child Status Ledger
For every exact child id in the finite universe above, with the indicated
singleton strict mask and lexicographic expansion of the complement bands, the
status row is:
```text
selected_leaf_status: not_emptied_by_whole_box_Bernstein
selected_leaf_empty_reason: NONE
Hurwitz_status: not_emptied_by_whole_box_Bernstein
Hurwitz_empty_reason: NONE
selector_tested_fixed_s_plus_1: 1
fixed_selector_first_test_passed: 0
rank114_selector_tested: 1
rank114_selector_used: 0
selector_formula: NONE accepted
selector_field: Q(alpha) for rank114 rejection
frequency_certificate_status: blocked_closed_box_upper_face
t0_endpoint_status:
  strict for the accepted raw test not established;
  closed-box zero occurs on AX_5 upper auxiliary face
infinity_status:
  b0=1 for both selectors, but no full all-frequency certificate accepted
empty_cell_certificate_status: not_empty_by_test
subdivision_children: NONE produced in this packet
overlap_priority:
  h_m=alpha faces auxiliary to boundary/smaller masks;
  h_m=U_m faces auxiliary out-bound/Hurwitz-boundary;
  H,G,alpha complement faces follow rank-329 priority
certified_alpha_boundary_face_count_delta: 0
empty_alpha_boundary_face_count_delta: 0
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
pending_alpha_exterior_cell_count_delta: +1
global_46_leaf_full_certified_delta: 0
```

Compressed exact child ledger:

| child id family | exact children | selected | Hurwitz | fixed selector | rank-114 selector | delta |
|---|---:|---|---|---|---|---|
| `AX_1__StrictB2B3B4B5` | 81 | not emptied | not emptied | closed-box fail | closed-box fail on `h1=U1` | pending `+81` |
| `AX_2__B1StrictB3B4B5` | 81 | not emptied | not emptied | closed-box fail | closed-box fail on `h2=U2` | pending `+81` |
| `AX_3__B1B2StrictB4B5` | 81 | not emptied | not emptied | closed-box fail | closed-box fail on `h3=U3` | pending `+81` |
| `AX_4__B1B2B3StrictB5` | 81 | not emptied | not emptied | closed-box fail | closed-box fail on `h4=U4` | pending `+81` |
| `AX_5__B1B2B3B4Strict` | 81 | not emptied | not emptied | closed-box fail | closed-box zero on `h5=U5` | pending `+81` |

Machine-readable local summary:
```text
packet_id: routh_bnd24_alpha_exterior_strict_masks_refined_size1_1
rank_or_sidecar: 337
local_chart: r=1/4 selected BND_(2,4) alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
coefficient_field: Q(alpha)
cell_layer: strict_exterior
strict_alpha_masks_processed: AX_1,AX_2,AX_3,AX_4,AX_5
refined_child_cells_expected_this_packet: 405
refined_child_cells_tested_this_packet: 405
selected_empty_children: 0
Hurwitz_empty_children: 0
fixed_selector_certified_children: 0
rank114_selector_certified_children: 0
blocked_children: 405
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
pending_alpha_exterior_cell_count_delta: 405
local_alpha_exterior_status: partial
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  SIZE1_REFINED_STRICT_ALPHA_EXTERIOR_NOT_CLOSED_BY_ASSIGNED_CLOSED_BOX_TESTS
  ```
- Mathematical claim supported:
  - The assigned finite universe has been enumerated: exactly the 405
    singleton-mask refined children.
  - None of the 405 is emptied by the tested whole-box selected-leaf or
    Hurwitz Bernstein certificates.
  - Neither allowed selector gives an accepted closed-box positive certificate
    for any child under this audit.
- Remaining proof obligations:
  - The 405 raw selected-Hurwitz contributions remain pending. The failures
    above occur on closed auxiliary upper faces `h_m=U_m` or closed
    frequency slabs, so they are certificate-format blockers, not
    counterexamples and not no-common-`P^5` evidence.
  - A next computation owner should split off the `OUT_m` upper boundary more
    sharply, subdivide the strict coordinate away from `U_m`, or provide a
    semialgebraic/open-face certificate that uses the selected-Hurwitz
    constraints. If a positive route is still intended, the next owner may
    need an adaptive selector with a full exact ledger.
  - Other strict-mask batches, the full alpha-exterior chart, full
    `BND_(2,4)`, off-chart regions, the 46-leaf atlas, final assembly, theorem
    proof, counterexample, obstruction, and branch exhaustion remain open.

Precise blockers:
```text
blocker_1: all 405 size-1 refined children remain not emptied by the tested
           whole-box selected-leaf and Hurwitz Bernstein certificates.
blocker_2: fixed selector (s+1)^5 fails the closed-box all-frequency
           Bernstein certificate on all 405 children.
blocker_3: rank-114 algebraic selector fails the closed-box all-frequency
           Bernstein certificate on all 405 children, already on the auxiliary
           upper strict face h_m=U_m.
next_owner: Computation Auditor for open-upper-face/subdivision/adaptive
            selector evidence; Regulator only if the route owner needs to
            reclassify this closed-box certificate blocker.
```

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md
