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
- Claim file: rank-333 refined strict alpha-exterior size-2 children
- Computation artifacts: the route packets above and the exact in-memory `Q(alpha)` replay described below
- Output file: `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, existing route certificate,
or other sidecar output was edited.

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  coefficient_field = Q(alpha)
  ```
- Local height chart:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5)
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5)

  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5)
  ```
- Selected `BND_(2,4)` predicates:
  ```text
  Delta_0=1
  S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i)
  S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0
  S_24 <= 0
  ```
- Assigned masks:
  ```text
  AX_12, AX_13, AX_14, AX_15, AX_23,
  AX_24, AX_25, AX_34, AX_35, AX_45.
  ```
- Complement bands:
  ```text
  Lo_j:  0 <= h_j <= H
  Mid_j: H <= h_j <= G
  Hi0_j: G <= h_j <= alpha
  ```
- Normalized variables for each child:
  ```text
  Strict coordinate j:
    h_j = alpha + (U_j-alpha)x_j, 0 <= x_j <= 1

  Lo coordinate j:
    h_j = H x_j, 0 <= x_j <= 1

  Mid coordinate j:
    h_j = H + (G-H)x_j, 0 <= x_j <= 1

  Hi0 coordinate j:
    h_j = G + (alpha-G)x_j, 0 <= x_j <= 1
  ```
- Boundary cases:
  - Raw strict contribution has `alpha<h_j<U_j` for `j in J`; the closed
    faces `h_j=alpha` and `h_j=U_j` are auxiliary certificate faces.
  - The lower strict faces are assigned by the rank-329 priority rule to
    smaller strict masks or to the alpha-boundary layer.
  - The upper strict faces `h_j=U_j` are coefficient/Hurwitz boundary faces
    and need either split-off handling or an open-face strictness ledger.
  - Complement-band closed overlaps are certificate faces only; the prior
    mixed/all-large/lower-window priority owns the duplicate raw boundaries.

## Exhaustiveness
- Argument:
  - There are exactly ten masks with `|J|=2`.
  - Each mask has three complement coordinates, each with one of
    `{Lo,Mid,Hi0}`, hence exactly `3^3=27` children per mask.
  - The assigned universe is therefore `10*27=270` child cells.
  - The replay enumerated those 270 children in lexicographic mask order and
    lexicographic band order `Lo, Mid, Hi0`.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE in this assigned size-2 child universe.

Exact child-id ledger:

| mask | exact child-id family | count | child-id digest |
|---|---|---:|---|
| `AX_12` | `AX_12__StrictStrictB3B4B5`, `B3,B4,B5 in {Lo,Mid,Hi0}` | 27 | `c38ab85c108c2eeec7af05c64c77d0b0dec3f42296d0d821e446e7224e5a4cd3` |
| `AX_13` | `AX_13__StrictB2StrictB4B5`, `B2,B4,B5 in {Lo,Mid,Hi0}` | 27 | `fcfff2e6c28f9100d5ff70c979f0bf80b335251b928626da644c3c270a6b8ade` |
| `AX_14` | `AX_14__StrictB2B3StrictB5`, `B2,B3,B5 in {Lo,Mid,Hi0}` | 27 | `1487578e5c5aa174e506bc2dc6729cdc2ef164c50a9bd81aff2233ab9e9d0d8a` |
| `AX_15` | `AX_15__StrictB2B3B4Strict`, `B2,B3,B4 in {Lo,Mid,Hi0}` | 27 | `740878c21da640996c8416cf64b4d62aa3b538d84cc74e164eb3ee032122126a` |
| `AX_23` | `AX_23__B1StrictStrictB4B5`, `B1,B4,B5 in {Lo,Mid,Hi0}` | 27 | `91de6f79a887a4e7a41c6ae1eaf6ed8930c263b30288c09880834330e0835202` |
| `AX_24` | `AX_24__B1StrictB3StrictB5`, `B1,B3,B5 in {Lo,Mid,Hi0}` | 27 | `f04e0ca7e7911eea916bb76bdae4df6f234f18efa695ed46dcbc74c809af6a7b` |
| `AX_25` | `AX_25__B1StrictB3B4Strict`, `B1,B3,B4 in {Lo,Mid,Hi0}` | 27 | `18ff36ca54755bc8794c6b4b92060a8ec3cbed593ce64c57535e77713b382b0e` |
| `AX_34` | `AX_34__B1B2StrictStrictB5`, `B1,B2,B5 in {Lo,Mid,Hi0}` | 27 | `c57748286eddd9df033ee578cebd207f78fda391bdf336c528e815e6654017c2` |
| `AX_35` | `AX_35__B1B2StrictB4Strict`, `B1,B2,B4 in {Lo,Mid,Hi0}` | 27 | `c32d1e29afe7710d6de0c391ecb413c9b89273a38d4d9b8a920db4895197233e` |
| `AX_45` | `AX_45__B1B2B3StrictStrict`, `B1,B2,B3 in {Lo,Mid,Hi0}` | 27 | `a82781fc2d1b4186763ba5ace4289bd069068555d5cdd0e035ab91ba4578fa94` |

Ordered 270-child digest:

```text
6d53297bb61cf4f6a5346366fb9b0a17fed8672df9b35842616cc54c45537de4
```

## Evidence

### Exact Replay Method
The replay used `uv run python -B -` with Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

Algebraic values were represented as cubic representatives in
`Q(alpha)=Q[h]/(P(h))`, reducing by

```text
alpha^4 =
11975/256 - (251440/256)alpha
           - (65696/256)alpha^2
           - (4608/256)alpha^3.
```

Signs were certified by exact rational interval evaluation on the isolating
interval `(4817457/102400000,12043643/256000000)`, with rational bisection
when interval evaluation did not separate zero. Numerical root data, sampled
plots, and floating solver statuses were not used as certificates.

### Empty-Cell Tests
Selected-leaf emptiness was tested first in the accepted whole-box certificate
format inherited from rank 333:

```text
S_11,...,S_15,S_21,S_22,S_23 <= 0
or
S_24 > 0
```

No selected-leaf empty child was accepted in this size-2 audit. The rank-333
coarse size-2 masks had no selected-empty certificate, and this sidecar did
not produce a sharper CAD/QE or subdivided Bernstein selected-empty proof for
any of the 270 refined children.

Hurwitz emptiness was tested next. No child was accepted as Hurwitz-empty. A
fresh exact replay of the strongest visible candidate, `k2,Delta4` on each
all-`Hi0` size-2 child, gave the same whole-box Bernstein sign pattern for
all ten masks:

```text
degree vector: (2,2,2,2,2)
sign counts: 216 negative, 1 zero, 26 positive
```

Thus the simple whole-box `k2,Delta4<=0` Bernstein certificate does not empty
even those ten all-`Hi0` children. This does not prove those cells are
nonempty; it records that this audit did not close them by the permitted
empty-cell tests.

### Selector Tests
The fixed selector was tested first:

```text
b_fixed(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

When fixed failed, the rank-114 algebraic selector was tested with fresh
`Q(alpha)` arithmetic:

```text
b_alpha(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125,

beta =
2798692856480693/6402452008000
-19097863311121929/8003065010000 alpha
-67325352553869/400153250500 alpha^2
-6355211671371/500191563125 alpha^3.
```

For each fixed selector and each height corner, the compactified frequency
polynomial

```text
hat F_i(u)=(1-u)^5 F_i(u/(1-u))
```

was tested on the 40 rational slabs obtained from the rank-114 slab endpoints
together with the coarser fixed-selector endpoints. Endpoint `u=0` and
infinity `u=1` are included in the slab Bernstein checks.

Result:

```text
size2_children_processed: 270
fixed_selector_certified: 0
rank114_selector_certified: 0
selector_blocked: 270
fixed_bernstein_coefficients_tested_until_first_failure: 634275
rank114_bernstein_coefficients_tested_until_first_failure: 695218
distinct_Qalpha_signs_certified: 601955
frequency_slab_count_used: 40
```

Each child has the following per-child status:

```text
selected_leaf_status: not certified empty by this audit
hurwitz_status: not certified empty by this audit
fixed_selector_status: no closed-box strict Bernstein certificate
rank114_selector_status: no closed-box strict Bernstein certificate
frequency_status: blocked before a strict all-frequency certificate
endpoint_status: included in slabs, not certified strict for the child
infinity_status: included in slabs, not certified strict for the child
overlap_status: closed faces are auxiliary only; no raw overlap is counted
checksum_delta: blocked +1, certified 0, empty 0, global46 0
```

Representative exact failure witnesses by mask:

| mask | representative child | fixed-selector first nonpositive coefficient | rank-114 first nonpositive coefficient |
|---|---|---|---|
| `AX_12` | `AX_12__StrictStrictLoLoLo` | `k2`, bits `(0,1,0,0,0)`, slab `[3/8,7/16]`, Bernstein index `1`, sign `<0` | `k2`, bits `(0,1,0,0,0)`, slab `[1/4,5/16]`, Bernstein index `5`, sign `<0` |
| `AX_13` | `AX_13__StrictLoStrictLoLo` | `k2`, bits `(0,0,1,0,0)`, slab `[1/8,1/4]`, Bernstein index `4`, sign `<0` | `k2`, bits `(0,0,1,0,0)`, slab `[3/32,1/8]`, Bernstein index `1`, sign `<0` |
| `AX_14` | `AX_14__StrictLoLoStrictLo` | `k1`, bits `(0,0,0,1,0)`, slab `[0,1/16]`, Bernstein index `4`, sign `<0` | `k1`, bits `(0,0,0,1,0)`, slab `[0,1/16]`, Bernstein index `1`, sign `<0` |
| `AX_15` | `AX_15__StrictLoLoLoStrict` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` |
| `AX_23` | `AX_23__LoStrictStrictLoLo` | `k2`, bits `(0,0,1,0,0)`, slab `[1/8,1/4]`, Bernstein index `4`, sign `<0` | `k2`, bits `(0,0,1,0,0)`, slab `[3/32,1/8]`, Bernstein index `1`, sign `<0` |
| `AX_24` | `AX_24__LoStrictLoStrictLo` | `k1`, bits `(0,0,0,1,0)`, slab `[0,1/16]`, Bernstein index `4`, sign `<0` | `k1`, bits `(0,0,0,1,0)`, slab `[0,1/16]`, Bernstein index `1`, sign `<0` |
| `AX_25` | `AX_25__LoStrictLoLoStrict` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` |
| `AX_34` | `AX_34__LoLoStrictStrictLo` | `k1`, bits `(0,0,0,1,0)`, slab `[0,1/16]`, Bernstein index `4`, sign `<0` | `k1`, bits `(0,0,0,1,0)`, slab `[0,1/16]`, Bernstein index `1`, sign `<0` |
| `AX_35` | `AX_35__LoLoStrictLoStrict` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` |
| `AX_45` | `AX_45__LoLoLoStrictStrict` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` | `k1`, bits `(0,0,0,0,1)`, slab `[0,1/16]`, Bernstein index `0`, sign `=0` |

The zero witnesses occur on closed upper strict faces with `h_5=U_5=3/4`,
where `a5(k1)=0`. Those faces are Hurwitz-boundary faces, not raw strict
interior points. This audit did not write the additional open-face or
boundary-split ledger required to turn those zero-boundary failures into
strict raw-cell certificates.

Source artifact checksums:

```text
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
d4965d302ed17536ccd9c8663233e04f22ac620a011a6da3e0d8faeb874503aa  routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md
4a4ae12b8e922596f25b9b3d8cf0b68b5dbc3c0170c2348ff8eac35ee3034c86  routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md
337fde7dcf7d1e48141ecd2acf635fcb80742e92497af223aadf36f4a4176e99  routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726  routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
18fb977ff09f6ffbcf5f4a909ff613060ef41cae24056295bc92d734b098a2dd  STATUS.md
```

Machine-readable summary:

```text
packet_id: routh_bnd24_alpha_exterior_strict_masks_refined_size2_1
rank_or_sidecar: 336
local_chart: r=1/4 selected BND_(2,4) alpha-exterior
cell_layer: strict alpha-exterior refined children
mask_size: 2
masks_processed: AX_12,AX_13,AX_14,AX_15,AX_23,AX_24,AX_25,AX_34,AX_35,AX_45
children_expected: 270
children_processed: 270
children_selected_empty: 0
children_hurwitz_empty: 0
children_fixed_selector_certified: 0
children_rank114_selector_certified: 0
children_blocked: 270
ordered_child_id_digest: 6d53297bb61cf4f6a5346366fb9b0a17fed8672df9b35842616cc54c45537de4
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
blocked_strict_exterior_cell_count_delta: 270
certified_alpha_boundary_face_count_delta: 0
empty_alpha_boundary_face_count_delta: 0
global_46_leaf_full_certified_delta: 0
local_size2_batch_status: blocked
local_alpha_exterior_status: partial
full_top_level_BND24_status: open
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  SIZE2_REFINED_STRICT_ALPHA_EXTERIOR_BATCH_PROCESSED
  270_CHILDREN_BLOCKED_UNDER_ALLOWED_FIXED_AND_RANK114_CERTIFICATE_TESTS
  ```
- Mathematical claim supported:
  - The assigned size-2 refined child universe is exactly enumerated and
    checksum-audited.
  - No child is locally certified or emptied by this audit.
  - Fixed `(s+1)^5` and the rank-114 algebraic selector do not provide the
    closed-box strict Bernstein certificates used here for any of the 270
    children.
- Remaining proof obligations:
  - A subsequent Computation Auditor should either:
    - split off the upper `U_j` coefficient/Hurwitz boundary faces and replay
      open-face strictness, especially for masks containing coordinate `5`;
    - run a stronger selected-leaf/Hurwitz emptiness method such as CAD/QE or
      subdivided Bernstein with a restartable ledger;
    - refine the 270 children further in strict coordinates and frequency; or
    - obtain an explicitly authorized new selector/certificate format from the
      route owner.
  - All strict exterior size-2 children remain local blockers.
  - Size-1, size-3, size-4 sidecars, full alpha-exterior closure, full
    top-level `BND_(2,4)`, off-chart regions, other 46-leaf atlas leaves,
    final assembly, theorem proof, counterexample, obstruction, and branch
    exhaustion remain outside this audit.
- Next owner:
  - Computation Auditor for stronger exact subdivision/open-face
    selected-Hurwitz-selector replay on these 270 size-2 children.
  - Regulator or Synthesis only if the route policy changes beyond the fixed
    `(s+1)^5` and rank-114 selector tests allowed in this assignment.

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md
