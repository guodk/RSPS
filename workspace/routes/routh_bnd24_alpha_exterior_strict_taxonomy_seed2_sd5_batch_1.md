# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md` (the assigned workspace has no `memory.md`)
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 74 rank-366 second-taxonomy-seed SD5 restartable
  subchildren with expected aggregate digest
  `f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` directed Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md`

No subagents were spawned or resumed. No `proof.tex`, `STATUS.md`, problem
file, sketch artifact, verifier artifact, regulator artifact, synthesis
artifact, existing route packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
2f3411589fc573331427b9945c2a75ac67dac8e0872c8ee392a176c3a4ddbce5  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
45d066069da99014029d6215dbb19280dd257f511778b63cf781030e2796c2ac  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md
ca366f0f16f4c8e17b4abc6217c48d3c9770da275fdace6764735a66b99e2013  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md
73df899d1d5f42451d30ad90995b0d4045d0351194cdc938242d07844c81addf  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 369
  input_source_rank = 366
  directed_policy_source_rank = 353
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD5 universe:
  ```text
  input_seed2_sd5_children_expected: 74
  input_seed2_sd5_children_observed: 74
  input_seed2_sd5_digest_expected_sha256: f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f
  input_seed2_sd5_digest_observed_sha256: f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f
  input_seed2_sd5_digest_status: matched_before_counting
  ```
- The 74 SD5 children are exactly the rank-366 restartable children under the
  ten SD4 survivors recorded in
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md`.
- Raw SD5 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD5 strict q intervals have width 1/32 in the near-alpha branches, with
  inherited wider h5 ranges where earlier descendants already lay above
  [0,1/16].
  Lo_j:       0 <= h_j <= H
  Mid_j:      H <= h_j <= G
  Hi0_j:      G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD5 internal midpoint faces are assigned to the lower new SD6 child.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier
    closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-366 SD5 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md`.
  - The aggregate SHA-256 digest
    `f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f`
    matched before any outcome was counted.
  - The replay code was sanity-checked by reprocessing the prior rank-366 SD4
    input list; it reproduced `2 S_23`, `34 Hurwitz`, `10 subdivided`, and the
    published SD5 digest `f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f`.
  - Each of the 74 declared SD5 children was processed exactly once.
  - The rank-353 directed row policy was applied before any selector or
    open-face attempt:
    1. first test `S_23=2 Delta3(k2)-Delta2(k2)` by tensor Bernstein
       coefficients on the closed child box;
    2. if that failed and coordinate 5 was a strict coordinate, test
       `S_15=2 Delta5(k1)-Delta4(k1)`;
    3. if those failed, test `k2,Delta4` Hurwitz emptiness.
  - A selected-empty certificate was accepted only when every Bernstein
    coefficient of the selected row was nonpositive on the closed child box.
  - A Hurwitz-empty certificate was accepted only when every Bernstein
    coefficient of `k2,Delta4` was nonpositive on the closed child box.
  - No adaptive selector certificate was accepted. No fully replayable exact
    selector, active-row, endpoint, and frequency ledger for the survivors was
    available in the required inputs.
  - No open-face certificate was accepted. The factor ledger rejects simple
    Shape C/factor shortcuts without exact zero-locus or weighted strictness
    data, and no survivor-specific ledger was available here.
  - Every SD5 child not emptied by the directed rows was replaced by a finite
    exact SD6 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 74 rank-366 second-taxonomy-seed SD5
  subchildren. The 114 new SD6 children are restartable pending children, not
  certified leaves.

## Evidence

### Exact Method
The selected/Hurwitz computations were run as `uv run python -B -` using
Python standard-library `fractions.Fraction`. No persistent scratch script was
written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`, with bisection against `P` when needed. Zero was
accepted only for the exact zero representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Directed rows used the degree vectors recorded in the rank-353 factor ledger:

```text
S_23 degree vector:        (2,1,2,1,1)
S_15 degree vector:        (2,2,2,2,3)
k2_Delta4 degree vector:   (2,2,2,2,2)
```

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: f8ac4259fd50b81ef45cbafd4c764151ef03feb4121715cc8618e54d025eb427
empty_status_digest_sha256: c20433a482e1592ace80adc7cf1404ba937f00be8d19a078c96b236720b6cbd6
subdivided_status_digest_sha256: 388f1cc3d27604db1e66f550150f13be45f5f7d61861eeb7be84a1c63dfa0b28
```

```text
See the SD6 subdivision digest ledger below for every subdivided SD5 child.
All 59 non-subdivided SD5 children have status=Hurwitz_empty with
cert=k2_Delta4_all_bernstein_nonpositive.
No SD5 child has status=S_23_selected_empty.
No SD5 child has status=S_15_selected_empty.
```

Summary by SD4 parent:

| parent | SD5 children | S_23 empty | S_15 applicable | S_15 empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD6 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000` | 16 | 0 | 16 | 0 | 14 | 0 | 0 | 2 | 32 |
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001` | 16 | 0 | 16 | 0 | 15 | 0 | 0 | 1 | 16 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000` | 8 | 0 | 8 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001` | 8 | 0 | 8 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000` | 8 | 0 | 0 | 0 | 7 | 0 | 0 | 1 | 8 |
| `AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000` | 4 | 0 | 0 | 0 | 3 | 0 | 0 | 1 | 4 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010` | 4 | 0 | 4 | 0 | 3 | 0 | 0 | 1 | 4 |
| `AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000` | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |
| total | 74 | 0 | 60 | 0 | 59 | 0 | 0 | 15 | 114 |

### SD6 Subdivision Digest Ledger
For each subdivided SD5 child, every strict coordinate interval is split once
at its midpoint. The internal midpoint face is assigned to the lower child.
The child id is obtained by appending `__SD6__` and appending one new bit to
each strict-coordinate `hN...` token in increasing coordinate order.
Canonical child lines are newline-terminated.

Aggregate digest:

```text
new_sd6_children_expected: 114
new_sd6_aggregate_digest_sha256: a9c057b1c01b00df2d8b3b6a4efc06f0fd3e7b2c2b0b25bb8a1a0f923d16d895
```

Per-survivor subdivision rows record representative directed-row Bernstein
sign counts as `negative/zero/positive`.

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000 | children=16 | child_digest=97174ab28c3636be06ce145c9e6d80d10bb8c4769fd29a1aa304ebc953f5cc35 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:234/0/9
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0001 | children=16 | child_digest=27f4975b5ec70ba5d74df5e99d325535df0a6a527136f51b2c05ac8a079c3496 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:237/0/6
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0000_h4N0000_h5N0010 | children=16 | child_digest=13725dc8601ac23251382751de3b3a07b1df72a1bdeac81a49a4c51ccad31559 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:242/0/1
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0000 | children=8 | child_digest=9e0c7d0910125e49c5852f79f12ac850b718aaf04865a50b5c2a22a5bcb91087 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:212/0/31
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001 | children=8 | child_digest=502e995f7d071a11cc5ac2cc1498aef617964a5db5f1fa0a01eb3c1e52e2cf2a | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:220/0/23
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0010 | children=8 | child_digest=61febdb87bff4231c105630bc69b77fbfb30d48dd6787aba25668e0f1a6a0556 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:233/0/10
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0011 | children=8 | child_digest=caa1f959576307147be21e461e14d93452aeaba5d00009d3845ef304e5af2d18 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:242/0/1
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0000_h4N0000 | children=8 | child_digest=a8120f294e7a5a67f30b70d778fec1b814f5d8b8487da210e9a05748bed1cde9 | rows=S_23:0/0/72;k2_Delta4:228/0/15
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0000_h4N0000 | children=4 | child_digest=7ef753445f3810fd7956050fcca3cb8e44e4c561a5c6d56866d79b2d08a11039 | rows=S_23:0/0/72;k2_Delta4:192/0/51
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0000 | children=4 | child_digest=111a0af7451200c8e5068611c861c84b41c58169d34567c012577abe083b04ce | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:162/0/81
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0001 | children=4 | child_digest=5b4283badc403c83756b19cc29d05f11009f3fb3c0bfc601ed7029f6355844e0 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:163/0/80
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0010 | children=4 | child_digest=67e9205f0d29b2796a35fa0e4004aad2b7c45863a8a94546d59677f033b97584 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:177/0/66
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0011 | children=4 | child_digest=a36a4d1ccceb3bfad54c62ab69b058c372ae9c644d6a8ed6a8c85b9b0c4eb957 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:212/0/31
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0000_h5N0100 | children=4 | child_digest=e0ee63927bcdd8f79cf19239811fb55a17388845993eb0e07484e77e3eaf1793 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:238/0/5
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000__SD5__h3N0000 | children=2 | child_digest=ef093855d96da5af00bcfef2374cbc453ed222987d3a03fd2583a6c3279bbcff | rows=S_23:0/0/72;k2_Delta4:162/0/81
```

### Selector And Open-Face Stage
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: none_accepted_after_directed_rows
normalization_b0: 1 required for any future accepted cell-constant replay
c5_positive_requirement: required for any accepted adaptive replay
exact_active_row_status: no accepted active-row data available from required inputs
adaptive_selector_certificates_accepted: 0
open_face_shape_C_certificates_accepted: 0
```

This is a local certificate-format limitation only. It is not no-common-`P^5`
evidence, not an obstruction, and not an infeasibility certificate. Because
each survivor is replaced by a finite restartable child digest ledger above,
it is not a remaining blocker for the declared 74-input batch.

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1
task_rank: 369
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 366
directed_policy_source_rank: 353
input_seed2_sd5_children_expected: 74
input_seed2_sd5_children_processed: 74
input_seed2_sd5_digest_sha256: f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f
input_seed2_sd5_digest_status: matched_before_counting
S_23_selected_empty_children: 0
S_15_applicable_children: 60
S_15_selected_empty_children: 0
Hurwitz_empty_children: 59
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 15
declared_sd5_children_still_pending: 0
new_sd6_children_expected: 114
new_sd6_children_pending: 114
new_sd6_aggregate_digest_sha256: a9c057b1c01b00df2d8b3b6a4efc06f0fd3e7b2c2b0b25bb8a1a0f923d16d895
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
selector_stage_blocker: no accepted exact selector or active-row data in required inputs
status_table_digest_sha256: f8ac4259fd50b81ef45cbafd4c764151ef03feb4121715cc8618e54d025eb427
empty_status_digest_sha256: c20433a482e1592ace80adc7cf1404ba937f00be8d19a078c96b236720b6cbd6
subdivided_status_digest_sha256: 388f1cc3d27604db1e66f550150f13be45f5f7d61861eeb7be84a1c63dfa0b28
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK366_SEED2_SD5_BATCH_PROCESSED = 74
  S_23_SELECTED_LEAF_EMPTY = 0
  S_15_APPLICABLE_AFTER_S_23 = 60
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 59
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 15
  NEW_SD6_RESTARTABLE_CHILDREN = 114
  DECLARED_SD5_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 74 rank-366
    second-taxonomy-seed SD5 subchildren.
  - The 59 Hurwitz-empty SD5 children are locally empty for Hurwitz-open
    selected contributions by sufficient closed-box certificates
    `k2,Delta4<=0`.
  - The remaining 15 SD5 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD6
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 114 new SD6 children.
  - Continue the larger strict alpha-exterior lane outside this 74-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-366 74 second-taxonomy-seed SD5 subchild
batch only: every declared SD5 subchild was Hurwitz empty or replaced by a
finite restartable SD6 child digest ledger.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md
