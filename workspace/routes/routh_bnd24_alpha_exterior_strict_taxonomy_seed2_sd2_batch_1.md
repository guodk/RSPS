# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 42 rank-356 second-taxonomy-seed SD2 restartable
  subchildren with expected aggregate digest
  `e922a37e8fffedc965238ecf363634bf25325ed8d4f92338ec790cf8ed726514`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` directed Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route packet, or sidecar output was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
bdf2b4cb776c12412ce01b92736ab9580de9480ed88f759183d2f8a68989bd57  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
f3f18ec29d55f8329d6bac9400dd3d7daf175b10d097a6136ab52ce8efb6d299  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md
e2833b453d3cd955e477523d405e4723f9363be28ba663fb46cd46fe43085456  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 359
  input_source_rank = 356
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
- Input SD2 universe:
  ```text
  input_seed2_sd2_children_expected: 42
  input_seed2_sd2_children_observed: 42
  input_seed2_sd2_digest_expected_sha256: e922a37e8fffedc965238ecf363634bf25325ed8d4f92338ec790cf8ed726514
  input_seed2_sd2_digest_observed_sha256: e922a37e8fffedc965238ecf363634bf25325ed8d4f92338ec790cf8ed726514
  input_seed2_sd2_digest_status: matched_before_counting
  ```
- The 42 SD2 children are exactly the rank-356 restartable children under the
  six all-lower-quarter SD1 survivors:
  ```text
  AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N
  AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N
  AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N
  AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N
  AX_35__MidLoStrictLoStrict__SD1__h3N_h5N
  AX_3__LoMidStrictLoHi0__SD1__h3N
  ```
- Raw SD2 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD2 N0_j: closed q_j in [0,1/4], raw 0 < q_j <= 1/4
  SD2 N1_j: closed q_j in [1/4,1/2], raw 1/4 < q_j <= 1/2
  Lo_j:      0 <= h_j <= H
  Mid_j:     H <= h_j <= G
  Hi0_j:     G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD2 internal faces `q_j=1/4` are assigned to the lower `N0_j` child.
  - SD1 internal faces `q_j=1/2` were assigned to the `N_j` child by rank 356.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier
    closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-356 SD2 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md`.
  - The aggregate SHA-256 digest
    `e922a37e8fffedc965238ecf363634bf25325ed8d4f92338ec790cf8ed726514`
    matched before any outcome was counted.
  - Each of the 42 declared SD2 children was processed exactly once.
  - The rank-353 directed row policy was used:
    1. first test `S_23=2 Delta3(k2)-Delta2(k2)` by tensor Bernstein
       coefficients on the closed child box;
    2. if that failed and coordinate 5 was a strict coordinate, test
       `S_15=2 Delta5(k1)-Delta4(k1)`;
    3. if those failed, test `k2,Delta4` Hurwitz emptiness.
  - A selected-empty certificate was accepted only when all Bernstein
    coefficients of the selected row were nonpositive on the closed child box.
  - A Hurwitz-empty certificate was accepted only when all Bernstein
    coefficients of `k2,Delta4` were nonpositive on the closed child box.
  - No adaptive `Q(alpha)` selector certificate was accepted. No replayable
    exact cell-constant selector or active-row ledger was available for the
    six survivors in the required inputs, and no solver-backed search was used
    as certificate evidence.
  - No open-face certificate was accepted. The factor ledger rejects simple
    Shape C/factor shortcuts without exact zero-locus or weighted strictness
    data, and no survivor-specific ledger was available here.
  - Every SD2 child not emptied by the directed rows was replaced by a finite
    exact SD3 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 42 rank-356 second-taxonomy-seed SD2
  subchildren. The 42 new SD3 children are restartable pending children, not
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
status_table_digest_sha256: 3d74b77fc2007f6210741b2b41807be51a9b8cd51cb5fd42edc317583981a2d8
empty_status_digest_sha256: fafda45a886075d881ce207f55479e147ec56e8e00abf6a0177d33578ccad424
subdivided_status_digest_sha256: df45fe626e6e04bf0241fe8172aa21f53e9256eb1f3815ce78d6c7072cc4c755
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=16 | child_digest=b2899cd58a4b30eab2f1620138d77f3518a8bc1b10e4ff9b16a3f156ff805dc8
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N0_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N0_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N0_h5N0 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N0_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N0_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=8 | child_digest=a1731feadb9f32958312e101a65f168d64b9a4e273dccbc9dd936b3769558818
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N1_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N0_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N0_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=8 | child_digest=6e79be4143f75198dc11834aa0828f3e1431dfb90f4702a549fed753829703a0
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N1_h4N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N1_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N0_h4N0 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N0_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N1_h4N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N1_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=4 | child_digest=63f74f6f9aa2e3150914926386110606de41514c201052922ab097e820a311ef
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N1_h4N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N1_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=4 | child_digest=bb75a2090c0422308a02fdd1dee3092ff1248ca791653c37d74b6512f7c87d55
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=2 | child_digest=04f747cd994697824daa51754f8a80b98c473de9f707a0d51057b0a646144cb2
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD2 children | S_23 empty | S_15 empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD3 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N` | 16 | 12 | 0 | 3 | 0 | 0 | 1 | 16 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N` | 8 | 5 | 0 | 2 | 0 | 0 | 1 | 8 |
| `AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N` | 8 | 6 | 0 | 1 | 0 | 0 | 1 | 8 |
| `AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N` | 4 | 3 | 0 | 0 | 0 | 0 | 1 | 4 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N` | 4 | 2 | 0 | 1 | 0 | 0 | 1 | 4 |
| `AX_3__LoMidStrictLoHi0__SD1__h3N` | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 2 |
| total | 42 | 29 | 0 | 7 | 0 | 0 | 6 | 42 |

Representative surviving-row Bernstein counts are `negative/zero/positive`:

| survivor | `S_23` | `S_15` if tested | `k2_Delta4` |
|---|---:|---:|---:|
| `AX_1245__...__SD2__h1N0_h2N0_h4N0_h5N0` | `54/0/18` | `0/0/324` | `240/0/3` |
| `AX_245__...__SD2__h2N0_h4N0_h5N0` | `54/0/18` | `0/0/324` | `234/0/9` |
| `AX_134__...__SD2__h1N0_h3N0_h4N0` | `56/0/16` | `not_applicable` | `234/0/9` |
| `AX_24__...__SD2__h2N0_h4N0` | `54/0/18` | `not_applicable` | `216/0/27` |
| `AX_35__...__SD2__h3N0_h5N0` | `24/0/48` | `0/0/324` | `212/0/31` |
| `AX_3__...__SD2__h3N0` | `24/0/48` | `not_applicable` | `162/0/81` |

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
each survivor is replaced by a finite restartable child list below, it is not
a remaining blocker for the declared 42-input batch.

### SD3 Restart List
For each subdivided SD2 child, every strict coordinate interval
`q_j in [0,1/4]` was split once at `q_j=1/8`. The internal face
`q_j=1/8` is assigned to the lower child:

```text
N00_j: closed q_j in [0,1/8], raw 0 < q_j <= 1/8
N01_j: closed q_j in [1/8,1/4], raw 1/8 < q_j <= 1/4
```

Canonical SD3 lines are newline-terminated. Per-survivor subdivision digests:

| survivor | SD3 children | digest |
|---|---:|---|
| `AX_1245__...__SD2__h1N0_h2N0_h4N0_h5N0` | 16 | `b2899cd58a4b30eab2f1620138d77f3518a8bc1b10e4ff9b16a3f156ff805dc8` |
| `AX_245__...__SD2__h2N0_h4N0_h5N0` | 8 | `a1731feadb9f32958312e101a65f168d64b9a4e273dccbc9dd936b3769558818` |
| `AX_134__...__SD2__h1N0_h3N0_h4N0` | 8 | `6e79be4143f75198dc11834aa0828f3e1431dfb90f4702a549fed753829703a0` |
| `AX_24__...__SD2__h2N0_h4N0` | 4 | `63f74f6f9aa2e3150914926386110606de41514c201052922ab097e820a311ef` |
| `AX_35__...__SD2__h3N0_h5N0` | 4 | `bb75a2090c0422308a02fdd1dee3092ff1248ca791653c37d74b6512f7c87d55` |
| `AX_3__...__SD2__h3N0` | 2 | `04f747cd994697824daa51754f8a80b98c473de9f707a0d51057b0a646144cb2` |

Aggregate digest:

```text
new_sd3_children_expected: 42
new_sd3_aggregate_digest_sha256: 4809f057c819f993b32fae9e68366ae6ebe949a2a030d1a9cebf15db55fd5d9f
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h4:q=[0,1/8]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h4:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N01_h5N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h4:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N01_h5N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h4:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N00_h5N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h4:q=[0,1/8]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N00_h5N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h4:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N01_h5N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h4:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N01_h5N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h4:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N00_h5N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h4:q=[0,1/8]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N00_h5N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h4:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N01_h5N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h4:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N01_h5N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h4:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N00_h5N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h4:q=[0,1/8]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N00_h5N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h4:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N01_h5N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h4:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N01_h5N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h4:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00 | h2:q=[0,1/8]; h4:q=[0,1/8]; h5:q=[0,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N01 | h2:q=[0,1/8]; h4:q=[0,1/8]; h5:q=[1/8,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N01_h5N00 | h2:q=[0,1/8]; h4:q=[1/8,1/4]; h5:q=[0,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N01_h5N01 | h2:q=[0,1/8]; h4:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N00_h5N00 | h2:q=[1/8,1/4]; h4:q=[0,1/8]; h5:q=[0,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N00_h5N01 | h2:q=[1/8,1/4]; h4:q=[0,1/8]; h5:q=[1/8,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N01_h5N00 | h2:q=[1/8,1/4]; h4:q=[1/8,1/4]; h5:q=[0,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N01_h5N01 | h2:q=[1/8,1/4]; h4:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00 | h1:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N01 | h1:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N01_h4N00 | h1:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N01_h4N01 | h1:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N00_h4N00 | h1:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N00_h4N01 | h1:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N01_h4N00 | h1:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N01_h4N01 | h1:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00 | h2:q=[0,1/8]; h4:q=[0,1/8]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N01 | h2:q=[0,1/8]; h4:q=[1/8,1/4]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N01_h4N00 | h2:q=[1/8,1/4]; h4:q=[0,1/8]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N01_h4N01 | h2:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00 | h3:q=[0,1/8]; h5:q=[0,1/8]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01 | h3:q=[0,1/8]; h5:q=[1/8,1/4]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N01_h5N00 | h3:q=[1/8,1/4]; h5:q=[0,1/8]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N01_h5N01 | h3:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00 | h3:q=[0,1/8]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N01 | h3:q=[1/8,1/4]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1
task_rank: 359
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 356
directed_policy_source_rank: 353
input_seed2_sd2_children_expected: 42
input_seed2_sd2_children_processed: 42
input_seed2_sd2_digest_sha256: e922a37e8fffedc965238ecf363634bf25325ed8d4f92338ec790cf8ed726514
input_seed2_sd2_digest_status: matched_before_counting
S_23_selected_empty_children: 29
S_15_selected_empty_children: 0
Hurwitz_empty_children: 7
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 6
declared_sd2_children_still_pending: 0
new_sd3_children_expected: 42
new_sd3_children_pending: 42
new_sd3_aggregate_digest_sha256: 4809f057c819f993b32fae9e68366ae6ebe949a2a030d1a9cebf15db55fd5d9f
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
selector_stage_blocker: no accepted exact selector or active-row data in required inputs
status_table_digest_sha256: 3d74b77fc2007f6210741b2b41807be51a9b8cd51cb5fd42edc317583981a2d8
empty_status_digest_sha256: fafda45a886075d881ce207f55479e147ec56e8e00abf6a0177d33578ccad424
subdivided_status_digest_sha256: df45fe626e6e04bf0241fe8172aa21f53e9256eb1f3815ce78d6c7072cc4c755
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK356_SEED2_SD2_BATCH_PROCESSED = 42
  S_23_SELECTED_LEAF_EMPTY = 29
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 7
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 6
  NEW_SD3_RESTARTABLE_CHILDREN = 42
  DECLARED_SD2_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 42 rank-356
    second-taxonomy-seed SD2 subchildren.
  - The 29 `S_23` selected-empty SD2 children are locally empty for selected
    `BND_(2,4)` by sufficient closed-box certificates `S_23<=0`.
  - The 7 Hurwitz-empty SD2 children are locally empty for Hurwitz-open
    selected contributions by sufficient closed-box certificates
    `k2,Delta4<=0`.
  - The remaining six SD2 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD3
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 42 new SD3 children.
  - Continue the larger strict alpha-exterior lane outside this 42-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-356 42 second-taxonomy-seed SD2 subchild
batch only: every declared SD2 subchild was either selected-leaf empty,
Hurwitz empty, or replaced by a finite restartable SD3 child list with checksum
data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md
