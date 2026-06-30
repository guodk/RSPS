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
- Claim file: `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`, restricted to the rank-333 refined strict-alpha children with `|J|=4`
- Computation artifacts: the route packets above and the exact non-persistent `Q(alpha)` replay described below
- Output file: `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`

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
  coefficient_field = Q(alpha)=Q[h]/(P(h))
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
- Strict upper bounds:
  ```text
  U=(15/4, 15/2, 15/2, 15/4, 3/4).
  ```
- Assigned rank-333 children:
  ```text
  AX_1234__StrictStrictStrictStrictB5, B5 in {Lo,Mid,Hi0}
  AX_1235__StrictStrictStrictB4Strict, B4 in {Lo,Mid,Hi0}
  AX_1245__StrictStrictB3StrictStrict, B3 in {Lo,Mid,Hi0}
  AX_1345__StrictB2StrictStrictStrict, B2 in {Lo,Mid,Hi0}
  AX_2345__B1StrictStrictStrictStrict, B1 in {Lo,Mid,Hi0}
  ```
- Raw semialgebraic child definition:
  ```text
  alpha < h_j < U_j       for j in J,
  h_m in B_m              for the unique m notin J,
  selected BND_(2,4),
  Delta_1,...,Delta_5 > 0 for k1,k2,k3,k4.
  ```
  Here `B_m=Lo` means `0<=h_m<=H`, `B_m=Mid` means `H<=h_m<=G`,
  and `B_m=Hi0` means `G<=h_m<=alpha`.
- Closed certificate boxes and normalized variables:
  ```text
  strict slot j: h_j = alpha + (U_j-alpha)x_j,  0<=x_j<=1
                 raw ownership uses 0<x_j<1

  Lo complement m:  h_m = H y_m,                  0<=y_m<=1
  Mid complement m: h_m = H + (G-H)y_m,           0<=y_m<=1
  Hi0 complement m: h_m = G + (alpha-G)y_m,       0<=y_m<=1
  ```
- Tested selectors, in required order:
  ```text
  b_fixed(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1

  b_alpha(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125,

  beta =
  2798692856480693/6402452008000
  - 19097863311121929/8003065010000 alpha
  - 67325352553869/400153250500 alpha^2
  - 6355211671371/500191563125 alpha^3.
  ```
- Boundary cases:
  - Lower strict faces `h_j=alpha` are auxiliary only and are assigned to
    smaller strict masks or the alpha-boundary layer by the rank-329 priority.
  - Upper strict faces `h_j=U_j` are local coefficient/Hurwitz boundary faces
    in the `OUT_j` ledger, not raw strict-exterior points.
  - Closed `Lo/Mid/Hi0` band overlaps are certificate aids only. This packet
    claims no duplicate boundary ownership and no credit for lower-priority
    faces.

## Exhaustiveness
- Argument:
  - The rank-333 size-4 universe has five masks and three complement bands
    each, hence exactly `5*3=15` children. All 15 were processed.
  - For each child, the replay tested in order:
    selected-leaf emptiness, Hurwitz emptiness, then positive certificate
    feasibility for `b_fixed` and `b_alpha`.
  - Selected and Hurwitz tests formed the exact normalized `Q(alpha)` power
    polynomials and converted them to tensor Bernstein coefficients on the
    closed child box.
  - Frequency tests used the audited `F_SPR5(t)` formula, compactified by
    `u=t/(1+t)`. Since `F_SPR5` is affine in the height variables for a fixed
    selector, the replay checked the 32 height corners and the rank-114
    rational frequency slabs.
- Symmetry or quotient reductions: NONE. No child was skipped or identified by
  symmetry.
- Missing cases:
  - NONE within the assigned size-4 refined batch as a processed finite list.
  - All 15 children remain uncertified/unemptied by the tested certificate
    format and therefore remain pending local computation obligations.

## Evidence

### Exact Replay Method
The replay used `uv run python -B -` with only Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

All algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo
```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```
Signs were certified by exact rational interval evaluation on the isolating
interval `(4817457/102400000,12043643/256000000)`, with rational bisection
when needed. No floating root, sampled plot, SDP status, or numerical solver
status was used as certificate evidence.

The frequency replay used the exact formula from
`routes/computation_spr5_encoding_1.md`:
```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5.
```

### Child Definitions And Emptiness Status
The sign triples are `negative / zero / positive` Bernstein coefficient
counts on the closed normalized child box.

For every child below, the selected-leaf empty test found no whole-box empty
certificate: `S_24` has sign count `243/0/0`, so the required inequality
`S_24<=0` is compatible with the box, while at least one of the required
positive predicates `S_11,...,S_15,S_21,S_22,S_23` has mixed signs. Thus no
child is selected-leaf-empty by this replay.

For every child below, the Hurwitz-empty test found no whole-box determinant
with all coefficients nonpositive. The most relevant determinant is
`k2,Delta4`; its signs are recorded in the table.

| child id | raw semialgebraic definition | normalized complement | selected-leaf status | Hurwitz status |
|---|---|---|---|---|
| `AX_1234__StrictStrictStrictStrictLo` | `alpha<h1<U1, alpha<h2<U2, alpha<h3<U3, alpha<h4<U4, 0<=h5<=H`, plus selected/Hurwitz predicates | `h5=H y5` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1234__StrictStrictStrictStrictMid` | `alpha<h1<U1, alpha<h2<U2, alpha<h3<U3, alpha<h4<U4, H<=h5<=G`, plus selected/Hurwitz predicates | `h5=H+(G-H)y5` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1234__StrictStrictStrictStrictHi0` | `alpha<h1<U1, alpha<h2<U2, alpha<h3<U3, alpha<h4<U4, G<=h5<=alpha`, plus selected/Hurwitz predicates | `h5=G+(alpha-G)y5` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/1/2` |
| `AX_1235__StrictStrictStrictLoStrict` | `alpha<h1<U1, alpha<h2<U2, alpha<h3<U3, 0<=h4<=H, alpha<h5<U5`, plus selected/Hurwitz predicates | `h4=H y4` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1235__StrictStrictStrictMidStrict` | `alpha<h1<U1, alpha<h2<U2, alpha<h3<U3, H<=h4<=G, alpha<h5<U5`, plus selected/Hurwitz predicates | `h4=H+(G-H)y4` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1235__StrictStrictStrictHi0Strict` | `alpha<h1<U1, alpha<h2<U2, alpha<h3<U3, G<=h4<=alpha, alpha<h5<U5`, plus selected/Hurwitz predicates | `h4=G+(alpha-G)y4` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/1/2` |
| `AX_1245__StrictStrictLoStrictStrict` | `alpha<h1<U1, alpha<h2<U2, 0<=h3<=H, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h3=H y3` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1245__StrictStrictMidStrictStrict` | `alpha<h1<U1, alpha<h2<U2, H<=h3<=G, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h3=H+(G-H)y3` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1245__StrictStrictHi0StrictStrict` | `alpha<h1<U1, alpha<h2<U2, G<=h3<=alpha, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h3=G+(alpha-G)y3` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/1/2` |
| `AX_1345__StrictLoStrictStrictStrict` | `alpha<h1<U1, 0<=h2<=H, alpha<h3<U3, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h2=H y2` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1345__StrictMidStrictStrictStrict` | `alpha<h1<U1, H<=h2<=G, alpha<h3<U3, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h2=H+(G-H)y2` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_1345__StrictHi0StrictStrictStrict` | `alpha<h1<U1, G<=h2<=alpha, alpha<h3<U3, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h2=G+(alpha-G)y2` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/1/2` |
| `AX_2345__LoStrictStrictStrictStrict` | `0<=h1<=H, alpha<h2<U2, alpha<h3<U3, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h1=H y1` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_2345__MidStrictStrictStrictStrict` | `H<=h1<=G, alpha<h2<U2, alpha<h3<U3, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h1=H+(G-H)y1` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/0/3` |
| `AX_2345__Hi0StrictStrictStrictStrict` | `G<=h1<=alpha, alpha<h2<U2, alpha<h3<U3, alpha<h4<U4, alpha<h5<U5`, plus selected/Hurwitz predicates | `h1=G+(alpha-G)y1` | not selected-empty; `S24=243/0/0`; required `S` mixed | not Hurwitz-empty; `k2 Delta4=240/1/2` |

### Selector Feasibility Replay
For both selectors, the exact full-box frequency replay found a negative
algebraic Bernstein coefficient before a positive certificate was obtained.
The entries below are certificate-format blockers, not no-common-`P^5`
evidence and not refutations of a selector on the smaller selected/Hurwitz
semialgebraic subset.

Location format: `bits` records the height corner in coordinates
`(h1,...,h5)`, with `0=lower endpoint` and `1=upper endpoint` of the closed
child box. `B_i` is the univariate Bernstein coefficient index on the listed
frequency slab.

Algebraic coefficients are written as
`c0 + c1 alpha + c2 alpha^2 + c3 alpha^3`.

| child id | fixed `(s+1)^5` first negative coefficient | rank-114 `b_alpha` first negative coefficient |
|---|---|---|
| `AX_1234__StrictStrictStrictStrictLo` | `bits=00010, k1, slab [0,1/2], B_1: -13/8 - (1/10)alpha` | `bits=00010, k1, slab [0,1/2], B_1: -81741/1000 - (963/1250)alpha` |
| `AX_1234__StrictStrictStrictStrictMid` | `bits=00001, k2, slab [15/32,31/64], B_5: 160505832351361/6871947673600000 - (260865/524288)alpha` | `bits=00010, k1, slab [0,1/2], B_1: -19882399/250000 - (963/1250)alpha` |
| `AX_1234__StrictStrictStrictStrictHi0` | `bits=00000, k2, slab [15/32,31/64], B_5: 160505832351361/6871947673600000 - (260865/524288)alpha` | `bits=00001, k2, slab [32295/65536,4037/8192], B_1: -128770937784628415178831490018479241677/3870044770657364172886469670600704000 + (3408496253529953781552530300276300536769/4837555963321705216108087088250880000)alpha + (343016591460740739794575868670327861789/6046944954152131520135108860313600000)alpha^2 + (5934511968611250555568811173867535679/1511736238538032880033777215078400000)alpha^3` |
| `AX_1235__StrictStrictStrictLoStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -1/1024 - (645/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: 557523359154817787/16390277140480000 - (17309179719447976231/20487846425600000)alpha - (301933688538223407/5121961606400000)alpha^2 - (5800513153641861/1280490401600000)alpha^3` |
| `AX_1235__StrictStrictStrictMidStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -149/81920 - (645/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: 552858031278100201/16006130020000000 - (67984601188975117087/80030650100000000)alpha - (237192226793485557/4001532505000000)alpha^2 - (22781585332911063/5001915631250000)alpha^3` |
| `AX_1235__StrictStrictStrictHi0Strict` | `bits=00000, k2, slab [15/32,31/64], B_5: 168553519523743/6871947673600000 - (17530623/33554432)alpha` | `bits=00001, k2, slab [0,1/4], B_3: 7361548228648501339585927/209795547398144000000000 - (224041585061850698654092931/262244434247680000000000)alpha - (781707341413180732380591/13112221712384000000000)alpha^2 - (75073199258339474735769/16390277140480000000000)alpha^3` |
| `AX_1245__StrictStrictLoStrictStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -1/1024 - (345/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -264396166303593643/16390277140480000 + (4997403331147427479/20487846425600000)alpha + (75884645284256031/5121961606400000)alpha^2 + (730704635103957/1280490401600000)alpha^3` |
| `AX_1245__StrictStrictMidStrictStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -85/16384 - (345/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -33662768871806303903/2048784642560000000 + (4997403331147427479/20487846425600000)alpha + (75884645284256031/5121961606400000)alpha^2 + (730704635103957/1280490401600000)alpha^3` |
| `AX_1245__StrictStrictHi0StrictStrict` | `bits=00000, k2, slab [15/32,31/64], B_5: 163349278536127/6871947673600000 - (16990479/33554432)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -109772456024581433155711/6556110856192000000000 + (4997403331147427479/20487846425600000)alpha + (75884645284256031/5121961606400000)alpha^2 + (730704635103957/1280490401600000)alpha^3` |
| `AX_1345__StrictLoStrictStrictStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -1/1024 - (675/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -3747340550799757/482066974720000 + (30630804706099041/602583718400000)alpha + (379850675897337/150645929600000)alpha^2 - (10524460677069/37661482400000)alpha^3` |
| `AX_1345__StrictMidStrictStrictStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -607/409600 - (675/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -31420321656690431049/4097569285120000000 + (256408582296439609197/5121961606400000000)alpha + (631809801046822017/256098080320000000)alpha^2 - (90773444571060297/320122600400000000)alpha^3` |
| `AX_1345__StrictHi0StrictStrictStrict` | `bits=00000, k2, slab [15/32,31/64], B_5: 170909227092001/6871947673600000 - (1110945/2097152)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -3171185510228485960080691/419591094796288000000000 + (25833024198549737653969023/524488868495360000000000)alpha + (63205372741765488139803/26224443424768000000000)alpha^2 - (9436034203895408911923/32780554280960000000000)alpha^3` |
| `AX_2345__LoStrictStrictStrictStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -1/1024 - (495/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -264396166303593643/16390277140480000 + (4760566387448294679/20487846425600000)alpha + (75884645284256031/5121961606400000)alpha^2 + (730704635103957/1280490401600000)alpha^3` |
| `AX_2345__MidStrictStrictStrictStrict` | `bits=00001, k2, slab [1/4,3/8], B_5: -287/81920 - (495/2048)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -33118043901298298463/2048784642560000000 + (4760566387448294679/20487846425600000)alpha + (75884645284256031/5121961606400000)alpha^2 + (730704635103957/1280490401600000)alpha^3` |
| `AX_2345__Hi0StrictStrictStrictStrict` | `bits=00000, k2, slab [15/32,31/64], B_5: 166020394649089/6871947673600000 - (16863/32768)alpha` | `bits=00001, k2, slab [0,1/4], B_3: -106206981673700204401681/6556110856192000000000 + (4760566387448294679/20487846425600000)alpha + (75884645284256031/5121961606400000)alpha^2 + (730704635103957/1280490401600000)alpha^3` |

Endpoint and infinity ledger:
- For `AX_1234` children, the complement coordinate is `h5<=alpha<U5`, so
  `t=0` has no `h5=U5` zero on the closed box.
- For the other twelve children, the closed certificate box includes the
  auxiliary upper face `h5=U5`, where `a5(k1)=a5(k4)=0`; this explains the
  first zero coefficient encountered before some negative frequency
  coefficients. That upper face is `OUT_5` Hurwitz-boundary bookkeeping and is
  not a raw strict-exterior point.
- On raw points with `h5<U5`, `t=0` is not resolved by this packet because the
  frequency certificate already fails in the full-box Bernstein format.
- For both selectors, `b0=1`, so the compactified infinity endpoint is
  positive where the frequency replay is otherwise certificate-ready.

### Source Artifact Checksums
```text
18fb977ff09f6ffbcf5f4a909ff613060ef41cae24056295bc92d734b098a2dd  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
d4965d302ed17536ccd9c8663233e04f22ac620a011a6da3e0d8faeb874503aa  routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md
4a4ae12b8e922596f25b9b3d8cf0b68b5dbc3c0170c2348ff8eac35ee3034c86  routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md
337fde7dcf7d1e48141ecd2acf635fcb80742e92497af223aadf36f4a4176e99  routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726  routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
```

### Machine-Readable Checksum Fields
```text
packet_id: routh_bnd24_alpha_exterior_strict_masks_refined_size4_1
rank_or_sidecar: 334
local_chart: r=1/4 selected BND_(2,4) alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
coefficient_field: Q(alpha)
cell_layer: strict_exterior
strict_alpha_mask_size: 4
strict_alpha_masks_processed: AX_1234,AX_1235,AX_1245,AX_1345,AX_2345
below_alpha_band_refinement: complement bands Lo,Mid,Hi0
refined_child_cells_expected: 15
refined_child_cells_processed: 15
selected_leaf_empty_child_count_delta: 0
hurwitz_empty_child_count_delta: 0
fixed_selector_certificate_count_delta: 0
rank114_selector_certificate_count_delta: 0
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
pending_alpha_exterior_cell_count_delta: 15
boundary_face_harvested_from_prior_rank: 0
adaptive_selector_count: 0
rank114_selector_tested: 1
rank114_selector_used: 0
selector_tested_fixed_s_plus_1: 1
fixed_selector_first_test_passed: 0
local_alpha_exterior_status: partial
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  SIZE4_REFINED_CHILDREN_PROCESSED_15
  NO_SELECTED_LEAF_EMPTY_CHILD_CERTIFICATE_FOUND
  NO_HURWITZ_EMPTY_CHILD_CERTIFICATE_FOUND
  FIXED_SELECTOR_FULL_BOX_CERTIFICATE_FAILED
  RANK114_SELECTOR_FULL_BOX_CERTIFICATE_FAILED
  SIZE4_REFINED_CHILDREN_PENDING_15
  ```
- Mathematical claim supported:
  - This packet gives exact local replay data for the 15 rank-333 size-4
    refined strict-alpha children.
  - The tested whole-box selected-leaf and Hurwitz-empty certificates do not
    empty any of the 15 children.
  - The two permitted selectors do not give a full-box frequency positivity
    certificate in the rank-114 slab/tensor-corner replay format.
- Remaining proof obligations:
  - Produce a stronger exact semialgebraic emptiness certificate on the
    selected/Hurwitz contribution of each child, for example CAD/QE or a
    further subdivision whose selected and Hurwitz signs are certificate-ready.
  - Alternatively, if a positive certificate is pursued, certify
    `F_SPR5(t)>0` on the selected/Hurwitz semialgebraic subset rather than on
    the larger closed box, or route to a new owner if the selector policy must
    change.
  - The remaining rank-333 size-3, size-2, and size-1 refined strict masks,
    full alpha-exterior closure, full top-level `BND_(2,4)`, off-chart
    regions, global 46-leaf atlas coverage, theorem proof, counterexample,
    obstruction, and branch exhaustion remain outside this local audit.
- Precise blockers and next owners:
  - Blocker for all 15 children: no accepted selected-empty, Hurwitz-empty, or
    permitted-selector positive certificate under the tested full-box replay.
  - Next owner: Computation Auditor for further exact subdivision or exact
    CAD/QE emptiness over the selected/Hurwitz semialgebraic systems.
  - If those exact systems remain nonempty and the two permitted selectors
    remain insufficient, next route owner should be Regulator/Synthesis to
    decide whether an adaptive selector search is allowed.

## Recommendation
NEEDS_MORE_EVIDENCE

This is local and non-terminal. It does not claim full alpha-exterior closure,
top-level `BND_(2,4)`, global 46-leaf atlas coverage, a theorem,
counterexample, obstruction, no-common-`P^5` evidence, or branch exhaustion.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md
