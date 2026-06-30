# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 42 rank-359 second-taxonomy-seed SD3 restartable
  subchildren with expected aggregate digest
  `4809f057c819f993b32fae9e68366ae6ebe949a2a030d1a9cebf15db55fd5d9f`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` directed Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route packet, or sidecar output was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
350ecfa3e1b1b2b65aa05391771a2c408959e2eba37ec719dc4585a3258af2b8  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
73df899d1d5f42451d30ad90995b0d4045d0351194cdc938242d07844c81addf  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md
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
  task_rank = 362
  input_source_rank = 359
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
- Input SD3 universe:
  ```text
  input_seed2_sd3_children_expected: 42
  input_seed2_sd3_children_observed: 42
  input_seed2_sd3_digest_expected_sha256: 4809f057c819f993b32fae9e68366ae6ebe949a2a030d1a9cebf15db55fd5d9f
  input_seed2_sd3_digest_observed_sha256: 4809f057c819f993b32fae9e68366ae6ebe949a2a030d1a9cebf15db55fd5d9f
  input_seed2_sd3_digest_status: matched_before_counting
  ```
- The 42 SD3 children are exactly the rank-359 restartable children under the
  six all-lower SD2 survivors:
  ```text
  AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0
  AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0
  AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0
  AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0
  AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0
  AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0
  ```
- Raw SD3 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD3 N00_j: closed q_j in [0,1/8], raw 0 < q_j <= 1/8
  SD3 N01_j: closed q_j in [1/8,1/4], raw 1/8 < q_j <= 1/4
  Lo_j:       0 <= h_j <= H
  Mid_j:      H <= h_j <= G
  Hi0_j:      G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD3 internal faces `q_j=1/8` are assigned to the lower `N00_j` child.
  - Earlier SD2 internal faces `q_j=1/4` remain assigned to the lower `N0_j`
    branch by rank 359.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier
    closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-359 SD3 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md`.
  - The aggregate SHA-256 digest
    `4809f057c819f993b32fae9e68366ae6ebe949a2a030d1a9cebf15db55fd5d9f`
    matched before any outcome was counted.
  - Each of the 42 declared SD3 children was processed exactly once.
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
  - No adaptive selector certificate was accepted. No fully replayable exact
    selector, active-row, endpoint, and frequency ledger for the seven
    survivors was available in the required inputs.
  - No open-face certificate was accepted. The factor ledger rejects simple
    Shape C/factor shortcuts without exact zero-locus or weighted strictness
    data, and no survivor-specific ledger was available here.
  - Every SD3 child not emptied by the directed rows was replaced by a finite
    exact SD4 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 42 rank-359 second-taxonomy-seed SD3
  subchildren. The 46 new SD4 children are restartable pending children, not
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
status_table_digest_sha256: ab78d4d9fe07b719c13600db1b153c0f975f386e8c3b95e8f308e3ebe42f7909
empty_status_digest_sha256: 015403868bcd211f9e12e888ee96c100f72d76799b5153d458fbbadce64b0670
subdivided_status_digest_sha256: 6f61f2632b4a2110f667bc52e4411ed26b00953f3f30b206d1180b53c61d1a8b
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=16 | child_digest=6cd2f2a796322515a827ed0c80e95462122b843163c62f891f27a0983b7d71e4
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N01_h5N00 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N01_h5N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N00_h5N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N00_h5N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N01_h5N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N01_h4N01_h5N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N00_h5N00 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N00_h5N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N01_h5N00 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N00_h4N01_h5N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N00_h5N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N00_h5N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N01_h5N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N01_h2N01_h4N01_h5N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=8 | child_digest=a367cea78b92fead490d82d4b54165dfc7431d9e2657cb7242cf3a55c6a65486
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N01_h5N00 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N01_h5N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N00_h5N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N00_h5N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N01_h5N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N01_h4N01_h5N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=8 | child_digest=ce8be254250b8849b0b5aabaa9f98c5f4864cc010d98d019d11edb9b8d6b758d
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N01_h4N00 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N01_h4N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N00_h4N00 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N00_h4N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N01_h4N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N01_h3N01_h4N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=4 | child_digest=5f1b0ea6d5af80d4f7eb17a00573b5fa84a35a5dd329e44d60f175723feb25e0
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N01_h4N00 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N01_h4N01 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=4 | child_digest=1b7a67f4a1ffadedf09764edf8a65927a41d184cf580f8c285f429251009f46c
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01 | status=subdivided | cert=SD4_strict_coordinate_halving | children=4 | child_digest=00934481812cf4fa4d08e93e2e68cd6bbdfce690801a98628eb7563e539bb393
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N01_h5N00 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N01_h5N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=2 | child_digest=9a57658030dcdf440ddecc896ecc7e6afa761c6aa00decba4142d5b0f84e00a9
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N01 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD3 children | S_23 empty | S_15 applicable | S_15 empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD4 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0` | 16 | 8 | 8 | 0 | 7 | 0 | 0 | 1 | 16 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0` | 8 | 4 | 4 | 0 | 3 | 0 | 0 | 1 | 8 |
| `AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0` | 8 | 4 | 0 | 0 | 3 | 0 | 0 | 1 | 8 |
| `AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0` | 4 | 2 | 0 | 0 | 1 | 0 | 0 | 1 | 4 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0` | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |
| total | 42 | 18 | 16 | 0 | 17 | 0 | 0 | 7 | 46 |

Representative surviving-row Bernstein counts are `negative/zero/positive`:

| survivor | `S_23` | `S_15` if tested | `k2_Delta4` |
|---|---:|---:|---:|
| `AX_1245__...__SD3__h1N00_h2N00_h4N00_h5N00` | `39/0/33` | `0/0/324` | `239/0/4` |
| `AX_245__...__SD3__h2N00_h4N00_h5N00` | `36/0/36` | `0/0/324` | `228/0/15` |
| `AX_134__...__SD3__h1N00_h3N00_h4N00` | `34/0/38` | `not_applicable` | `234/0/9` |
| `AX_24__...__SD3__h2N00_h4N00` | `36/0/36` | `not_applicable` | `216/0/27` |
| `AX_35__...__SD3__h3N00_h5N00` | `0/0/72` | `0/0/324` | `186/0/57` |
| `AX_35__...__SD3__h3N00_h5N01` | `0/0/72` | `0/0/324` | `239/0/4` |
| `AX_3__...__SD3__h3N00` | `0/0/72` | `not_applicable` | `162/0/81` |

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

### SD4 Restart List
For each subdivided SD3 child, every strict coordinate interval was split once
at its midpoint. In particular, intervals of width `1/8` were split into
width `1/16` children. The internal midpoint face is assigned to the lower
child.

Canonical SD4 lines are newline-terminated. Per-survivor subdivision digests:

| survivor | SD4 children | digest |
|---|---:|---|
| `AX_1245__...__SD3__h1N00_h2N00_h4N00_h5N00` | 16 | `6cd2f2a796322515a827ed0c80e95462122b843163c62f891f27a0983b7d71e4` |
| `AX_245__...__SD3__h2N00_h4N00_h5N00` | 8 | `a367cea78b92fead490d82d4b54165dfc7431d9e2657cb7242cf3a55c6a65486` |
| `AX_134__...__SD3__h1N00_h3N00_h4N00` | 8 | `ce8be254250b8849b0b5aabaa9f98c5f4864cc010d98d019d11edb9b8d6b758d` |
| `AX_24__...__SD3__h2N00_h4N00` | 4 | `5f1b0ea6d5af80d4f7eb17a00573b5fa84a35a5dd329e44d60f175723feb25e0` |
| `AX_35__...__SD3__h3N00_h5N00` | 4 | `1b7a67f4a1ffadedf09764edf8a65927a41d184cf580f8c285f429251009f46c` |
| `AX_35__...__SD3__h3N00_h5N01` | 4 | `00934481812cf4fa4d08e93e2e68cd6bbdfce690801a98628eb7563e539bb393` |
| `AX_3__...__SD3__h3N00` | 2 | `9a57658030dcdf440ddecc896ecc7e6afa761c6aa00decba4142d5b0f84e00a9` |

Aggregate digest:

```text
new_sd4_children_expected: 46
new_sd4_aggregate_digest_sha256: a177d0a310b2cb84b8d4193cc7c3774c612ea9ad22451b145ecff2a240ae423d
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h4:q=[0,1/16]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h4:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N001_h5N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h4:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N001_h5N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h4:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N000_h5N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h4:q=[0,1/16]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N000_h5N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h4:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N001_h5N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h4:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N001_h5N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h4:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N000_h5N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h4:q=[0,1/16]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N000_h5N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h4:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N001_h5N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h4:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N001_h5N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h4:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N000_h5N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h4:q=[0,1/16]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N000_h5N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h4:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N001_h5N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h4:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N001_h5N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h4:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000 | h2:q=[0,1/16]; h4:q=[0,1/16]; h5:q=[0,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001 | h2:q=[0,1/16]; h4:q=[0,1/16]; h5:q=[1/16,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N001_h5N000 | h2:q=[0,1/16]; h4:q=[1/16,1/8]; h5:q=[0,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N001_h5N001 | h2:q=[0,1/16]; h4:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N000_h5N000 | h2:q=[1/16,1/8]; h4:q=[0,1/16]; h5:q=[0,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N000_h5N001 | h2:q=[1/16,1/8]; h4:q=[0,1/16]; h5:q=[1/16,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N001_h5N000 | h2:q=[1/16,1/8]; h4:q=[1/16,1/8]; h5:q=[0,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N001_h5N001 | h2:q=[1/16,1/8]; h4:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000 | h1:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N001 | h1:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N001_h4N000 | h1:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N001_h4N001 | h1:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N000_h4N000 | h1:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N000_h4N001 | h1:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N001_h4N000 | h1:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N001_h4N001 | h1:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000 | h2:q=[0,1/16]; h4:q=[0,1/16]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N001 | h2:q=[0,1/16]; h4:q=[1/16,1/8]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N001_h4N000 | h2:q=[1/16,1/8]; h4:q=[0,1/16]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N001_h4N001 | h2:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000 | h3:q=[0,1/16]; h5:q=[0,1/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001 | h3:q=[0,1/16]; h5:q=[1/16,1/8]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N001_h5N000 | h3:q=[1/16,1/8]; h5:q=[0,1/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N001_h5N001 | h3:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010 | h3:q=[0,1/16]; h5:q=[1/8,3/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N011 | h3:q=[0,1/16]; h5:q=[3/16,1/4]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N001_h5N010 | h3:q=[1/16,1/8]; h5:q=[1/8,3/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N001_h5N011 | h3:q=[1/16,1/8]; h5:q=[3/16,1/4]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000 | h3:q=[0,1/16]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N001 | h3:q=[1/16,1/8]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1
task_rank: 362
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 359
directed_policy_source_rank: 353
input_seed2_sd3_children_expected: 42
input_seed2_sd3_children_processed: 42
input_seed2_sd3_digest_sha256: 4809f057c819f993b32fae9e68366ae6ebe949a2a030d1a9cebf15db55fd5d9f
input_seed2_sd3_digest_status: matched_before_counting
S_23_selected_empty_children: 18
S_15_applicable_children: 16
S_15_selected_empty_children: 0
Hurwitz_empty_children: 17
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 7
declared_sd3_children_still_pending: 0
new_sd4_children_expected: 46
new_sd4_children_pending: 46
new_sd4_aggregate_digest_sha256: a177d0a310b2cb84b8d4193cc7c3774c612ea9ad22451b145ecff2a240ae423d
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
selector_stage_blocker: no accepted exact selector or active-row data in required inputs
status_table_digest_sha256: ab78d4d9fe07b719c13600db1b153c0f975f386e8c3b95e8f308e3ebe42f7909
empty_status_digest_sha256: 015403868bcd211f9e12e888ee96c100f72d76799b5153d458fbbadce64b0670
subdivided_status_digest_sha256: 6f61f2632b4a2110f667bc52e4411ed26b00953f3f30b206d1180b53c61d1a8b
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK359_SEED2_SD3_BATCH_PROCESSED = 42
  S_23_SELECTED_LEAF_EMPTY = 18
  S_15_APPLICABLE_AFTER_S_23 = 16
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 17
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 7
  NEW_SD4_RESTARTABLE_CHILDREN = 46
  DECLARED_SD3_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 42 rank-359
    second-taxonomy-seed SD3 subchildren.
  - The 18 `S_23` selected-empty SD3 children are locally empty for selected
    `BND_(2,4)` by sufficient closed-box certificates `S_23<=0`.
  - The 17 Hurwitz-empty SD3 children are locally empty for Hurwitz-open
    selected contributions by sufficient closed-box certificates
    `k2,Delta4<=0`.
  - The remaining seven SD3 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD4
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 46 new SD4 children.
  - Continue the larger strict alpha-exterior lane outside this 42-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-359 42 second-taxonomy-seed SD3 subchild
batch only: every declared SD3 subchild was selected-leaf empty, Hurwitz empty,
or replaced by a finite restartable SD4 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md
