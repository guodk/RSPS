# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: local alpha-boundary all-large sidecar requested by rank 332
- Computation artifacts: the route packets above and the exact in-memory `Q(alpha)` replay ledgers recorded below
- Output file: `routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md`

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
  ```
- Rank-114 selector replayed:
  ```text
  b_alpha(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125,

  beta =
  2798692856480693/6402452008000
  - 19097863311121929/8003065010000 alpha
  - 67325352553869/400153250500 alpha^2
  - 6355211671371/500191563125 alpha^3.
  ```
- Local height chart and accepted vertices are those of the rank-329 plan:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5)
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5)

  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5).
  ```
- Selected `BND_(2,4)` constraints:
  ```text
  S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),  Delta_0=1
  S_11,...,S_15,S_21,S_22,S_23 > 0
  S_24 <= 0.
  ```
- Boundary cases:
  - `AF_ALL_HIGH_POINT`: `h1=h2=h3=h4=h5=alpha`.
  - Proper all-large alpha faces `AF_ALG_E`, for every nonempty proper
    subset `E` of `{1,2,3,4,5}`:
    ```text
    h_j = alpha        for j in E,
    H <= h_j <= alpha  for j notin E.
    ```
  - The all-high point is split off from every proper face closure and is
    recorded only as an excluded Hurwitz boundary point.

## Exhaustiveness
- Argument:
  - There are exactly `2^5-2=30` nonempty proper masks `E`. All 30 were
    enumerated directly.
  - A stronger replay was performed on the full closed all-large cube
    `H<=h_j<=alpha`, then restricted to the 30 faces. For selected-leaf and
    Hurwitz ledgers, exact tensor-Bernstein coefficients were computed after
    the substitution `h_j=H+(alpha-H)x_j`, `0<=x_j<=1`.
  - For the all-frequency ledger, `F_SPR5(t)` from
    `routes/computation_spr5_encoding_1.md` was compactified by
    `u=t/(1+t)`. Since `F_SPR5` is affine in each height coordinate for fixed
    `b_alpha`, the height part is certified by the 32 height corners
    `h_j in {H,alpha}`. The frequency part was replayed by exact univariate
    Bernstein coefficients on the rank-114 slabs.
  - The single all-high `k2` corner is not Hurwitz-open. Its frequency
    polynomial was not used as a strict corner certificate; instead the
    rank-114 factorization records it as nonnegative with the only zero at the
    excluded boundary frequency.
- Symmetry or quotient reductions:
  - NONE. The 30 masks were listed without quotienting. The only analytic
    reductions used are `omega -> t=omega^2` and `u=t/(1+t)`.
- Missing cases:
  - NONE within the declared all-large alpha-boundary layer.
  - Mixed alpha faces, strict alpha-exterior masks, off-chart `BND_(2,4)`,
    other atlas leaves, global assembly, theorem proof, counterexample,
    obstruction, and branch exhaustion remain outside this audit.

## Evidence

### Algebraic Sign And Denominator Method
All algebraic values were represented as cubic representatives in `Q(alpha)`
modulo
```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```
Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`, refined by bisection using the monotonic polynomial
`P`. No numerical root, sampled plot, or floating solver status is used as a
certificate.

The Hurwitz determinant ledger below supplies the denominator precondition:
away from `AF_ALL_HIGH_POINT`, the four accepted Kharitonov vertices are
Hurwitz, hence `|a_i(j omega)|^2>0` for all real frequencies. At the excluded
point, `k2,Delta4=0`, so it is not a denominator admissible point.

### Excluded High Corner
At
```text
AF_ALL_HIGH_POINT: h1=h2=h3=h4=h5=alpha,
```
the rank-114 boundary ledger gives
```text
k2, Delta4 = -P(alpha)/256 = 0.
```
This point is therefore recorded as:
```text
cell_id: AF_ALL_HIGH_POINT
cell_layer: boundary
excluded_high_corner_status: hurwitz_empty_boundary
selected_leaf_status: not_counted
hurwitz_status: empty
rank114_selector_used: 0
frequency_certificate_status: not_applicable_denominator_boundary
empty_alpha_boundary_face_count_delta: 1
```
It is not a certificate cell, not coverage beyond `alpha`, not a
counterexample, and not target obstruction evidence.

### Selected-Leaf Ledger
The selected-leaf replay over `H<=h_j<=alpha` gave the following
tensor-Bernstein sign counts. The displayed lower bounds are exact rational
lower bounds after algebraic sign isolation.

| test | degree | coefficient signs | least certified bound |
|---|---:|---:|---:|
| `k1 S1` | `(1,0,0,0,0)` | `2 >0` | `819956357/128000000` |
| `k1 S2` | `(1,1,1,0,0)` | `8 >0` | `8185235637211/128000000000` |
| `k1 S3` | `(2,1,2,1,1)` | `72 >0` | `23492466028580990246577/32768000000000000000` |
| `k1 S4` | `(2,2,2,2,2)` | `243 >0` | `9717065840115552127563518229/5368709120000000000000000` |
| `k1 S5` | `(2,2,2,2,3)` | `324 >0` | `600613937706224528930965313/1342177280000000000000000` |
| `k2 S1` | `(1,0,0,0,0)` | `2 >0` | `5773/500` |
| `k2 S2` | `(1,1,1,0,0)` | `8 >0` | `9251554227461/128000000000` |
| `k2 S3` | `(2,1,2,1,1)` | `72 >0` | `537623763609515857/8192000000000000` |
| `k2 S4` | `(2,2,2,2,2)` | `243 <0` | max coefficient `-3913700160841/500000000000` |

Thus every proper `AF_ALG_E` lies in the selected `BND_(2,4)` leaf under the
declared overlap convention.

### Hurwitz Ledger
The Hurwitz replay over `H<=h_j<=alpha` gave strict positivity for all listed
determinants except the isolated all-high `k2,Delta4` coefficient.

| determinant | coefficient signs | least certified positive bound |
|---|---:|---:|
| `k1 Delta1` | `2 >0` | `947956357/256000000` |
| `k1 Delta2` | `8 >0` | `8659213815711/256000000000` |
| `k1 Delta3` | `72 >0` | `24601633319295998246577/65536000000000000000` |
| `k1 Delta4` | `243 >0` | `5867339889194566494496916597/5368709120000000000000000` |
| `k2 Delta1` | `2 >0` | `6273/1000` |
| `k2 Delta2` | `8 >0` | `10054498227461/256000000000` |
| `k2 Delta3` | `72 >0` | `6888262197907415407/131072000000000000` |
| `k2 Delta4` | `242 >0`, `1 =0` | `74007656050653849099650351739/33554432000000000000000000000` |
| `k3 Delta1` | `2 >0` | `6273/1000` |
| `k3 Delta2` | `8 >0` | `71079779/1000000` |
| `k3 Delta3` | `72 >0` | `25641594220358290919/65536000000000000` |
| `k3 Delta4` | `243 >0` | `2729538932616028720239619051/8388608000000000000000000` |
| `k4 Delta1` | `2 >0` | `947956357/256000000` |
| `k4 Delta2` | `8 >0` | `157820189580266849/10485760000000000` |
| `k4 Delta3` | `72 >0` | `1762318112451906620957431293/16777216000000000000000000` |
| `k4 Delta4` | `243 >0` | `640203041115491435075010355911/1073741824000000000000000000` |

The unique zero is the `k2,Delta4` Bernstein coefficient at multi-index
`(2,2,2,2,2)`, equal to `-P(alpha)/256`. On every proper face with the
all-high point removed, at least one positive Bernstein weight with a
strictly positive coefficient is active, so `k2,Delta4>0`.

### Frequency Ledger
The audited formula used is
```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5.
```
With `u=t/(1+t)`, the compactified polynomial
`hat F_i(u)=(1-u)^5 F_i(u/(1-u))` was replayed for the 32 height corners
`h_j in {H,alpha}`. The all-high `k2` corner was separated as the excluded
Hurwitz boundary; all other corner/slab Bernstein coefficients are strictly
positive.

| vertex | frequency slabs | positive Bernstein coefficients |
|---|---:|---:|
| `k1` | `5` | `960` |
| `k2` | `28` | `5208` |
| `k3` | `8` | `1536` |
| `k4` | `8` | `1536` |
| total |  | `9240` |

The least certified lower bound among these coefficients is
```text
216418527419642316618705466521642002836942911/
90106501492144637109862400000000000000000000000 > 0,
```
from the `k4` slab `[31/32,125/128]`, Bernstein index `2`, at the all-high
height corner.

For the excluded all-high `k2` corner, rank 114 records
```text
u0 =
67881/136172
- 20549/170215 alpha
- 436/34043 alpha^2
- 176/170215 alpha^3
```
and
```text
hat F_{k2,high}(u)=(u-u0)^2 Q(u),
```
with `Q` having strictly positive Bernstein coefficients on `[0,1]`. Hence
the high-corner frequency polynomial is nonnegative, with its only zero at
the excluded Hurwitz-boundary frequency. For every proper all-large alpha
face away from the all-high point, multilinear interpolation has a positive
contribution from at least one non-high corner, so the `k2` frequency
inequality is strict.

Endpoint and infinity checks are included in the slab replay:
- `u=0` gives `a5*b5>0` on every non-excluded face, since `b5=963/125>0`
  and the Hurwitz ledger gives `a5>0`.
- `u=1` is the compactified infinity endpoint; `b0=1`, so the infinity value
  is strictly positive.
- At the excluded high-corner factorization, both `u=0` and `u=1` are positive
  because `u0` is interior and `Q>0`.

### Face Status Ledger
Every nonempty proper subset `E` of `{1,2,3,4,5}` is certified by the same
fresh replay, with `AF_ALL_HIGH_POINT` excluded from its closure.

| face | status |
|---|---|
| `AF_ALG_{1}` | certified with `b_alpha` |
| `AF_ALG_{2}` | certified with `b_alpha` |
| `AF_ALG_{3}` | certified with `b_alpha` |
| `AF_ALG_{4}` | certified with `b_alpha` |
| `AF_ALG_{5}` | certified with `b_alpha` |
| `AF_ALG_{1,2}` | certified with `b_alpha` |
| `AF_ALG_{1,3}` | certified with `b_alpha` |
| `AF_ALG_{1,4}` | certified with `b_alpha` |
| `AF_ALG_{1,5}` | certified with `b_alpha` |
| `AF_ALG_{2,3}` | certified with `b_alpha` |
| `AF_ALG_{2,4}` | certified with `b_alpha` |
| `AF_ALG_{2,5}` | certified with `b_alpha` |
| `AF_ALG_{3,4}` | certified with `b_alpha` |
| `AF_ALG_{3,5}` | certified with `b_alpha` |
| `AF_ALG_{4,5}` | certified with `b_alpha` |
| `AF_ALG_{1,2,3}` | certified with `b_alpha` |
| `AF_ALG_{1,2,4}` | certified with `b_alpha` |
| `AF_ALG_{1,2,5}` | certified with `b_alpha` |
| `AF_ALG_{1,3,4}` | certified with `b_alpha` |
| `AF_ALG_{1,3,5}` | certified with `b_alpha` |
| `AF_ALG_{1,4,5}` | certified with `b_alpha` |
| `AF_ALG_{2,3,4}` | certified with `b_alpha` |
| `AF_ALG_{2,3,5}` | certified with `b_alpha` |
| `AF_ALG_{2,4,5}` | certified with `b_alpha` |
| `AF_ALG_{3,4,5}` | certified with `b_alpha` |
| `AF_ALG_{1,2,3,4}` | certified with `b_alpha` |
| `AF_ALG_{1,2,3,5}` | certified with `b_alpha` |
| `AF_ALG_{1,2,4,5}` | certified with `b_alpha` |
| `AF_ALG_{1,3,4,5}` | certified with `b_alpha` |
| `AF_ALG_{2,3,4,5}` | certified with `b_alpha` |

Ordered face-status digest:
```text
1ea6162afdb67c0907991a1be8714fb02fbf5d70831105e4b4a08aa3aa34d367
```

Source artifact checksums:
```text
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726  routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
b633b3bf81f22f1027d8f81bceef4b659663ba0d7d296841867ecb5f581380bc  routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md
0bf82415138d5aa16318a7b504b92b18def81bb76a5df7a057a4e61ab151e3bb  routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
ea095ccc1302dd3aa9ff54c404d30e1e5006666380eaaf738ddc36dfd68c43a9  routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md
07e482ef5ace2da00248538f6bdb0255d3fc5779220a6d69219e6af420139b6f  routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md
```

Machine-readable checksum fields:
```text
packet_id: routh_bnd24_alpha_exterior_alllarge_faces_1
rank_or_sidecar: 332
local_chart: r=1/4 selected BND_(2,4) alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
coefficient_field: Q(alpha)
cell_layer: boundary
cell_id: AF_ALL_HIGH_POINT plus AF_ALG_E for all nonempty proper E
strict_alpha_mask_J: NONE
boundary_alpha_equal_mask_E: all nonempty proper masks E
below_alpha_band_refinement: all-large H<=h_j<=alpha
overlap_priority: prior ranks own max h_j<alpha; this packet owns proper all-large alpha boundary faces; all-high point excluded
selected_leaf_status: certified
hurwitz_status: certified on proper faces; AF_ALL_HIGH_POINT empty boundary
excluded_high_corner_status: hurwitz_empty_boundary
selector_tested_fixed_s_plus_1: 0
rank114_selector_tested: 1
rank114_selector_used: 1
selector_field: Q(alpha)
frequency_certificate_status: certified
frequency_slab_count: k1:5,k2:28,k3:8,k4:8
t0_endpoint_status: certified
infinity_status: certified
certified_alpha_boundary_face_count_delta: 30
empty_alpha_boundary_face_count_delta: 1
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
pending_alpha_exterior_cell_count: 0 within this all-large boundary layer
local_alpha_exterior_status: partial
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  AF_ALL_HIGH_POINT_EXCLUDED_HURWITZ_BOUNDARY
  AF_ALG_PROPER_ALPHA_FACES_RANK114_SELECTOR_CERTIFIED
  ```
- Mathematical claim supported:
  - The all-high point `h1=...=h5=alpha` is an excluded local Hurwitz boundary
    because `k2,Delta4=0`.
  - For each of the 30 proper all-large alpha faces `AF_ALG_E`, the selected
    leaf is `BND_(2,4)`, all four accepted vertices are Hurwitz away from the
    excluded all-high point, and the rank-114 exact selector `b_alpha` gives
    strict `SPR5` all-frequency positivity on all four accepted vertices.
  - The fixed-`b` Kharitonov source packet is available for this supplied
    numerator in this local certificate lane.
- Remaining proof obligations:
  - Mixed alpha-face sidecar harvesting/replay.
  - Strict alpha-exterior mask cells `AX_J`.
  - Off-chart and full top-level `BND_(2,4)` work.
  - Other 46-leaf atlas leaves, final atlas assembly, original theorem proof,
    counterexample, obstruction, and branch exhaustion.

## Recommendation
PASS_AUDIT for the declared local all-large alpha-boundary layer only:
```text
AF_ALL_HIGH_POINT excluded as Hurwitz boundary,
AF_ALG_E certified for every nonempty proper E subset {1,2,3,4,5}.
```

This is local and non-terminal. It does not claim full alpha-exterior closure,
full top-level `BND_(2,4)`, global 46-leaf atlas coverage, a theorem,
counterexample, obstruction, or branch exhaustion.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md
