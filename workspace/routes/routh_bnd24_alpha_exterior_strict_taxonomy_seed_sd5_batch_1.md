# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 54 rank-358 taxonomy-seed SD5 restartable
  subchildren with aggregate digest
  `b98c0b2d488607aed52fc5c34ea0fa63887a346d8bf33e004617e0947a1ab721`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein replays described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd5_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator/synthesis artifact, existing route
packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
350ecfa3e1b1b2b65aa05391771a2c408959e2eba37ec719dc4585a3258af2b8  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
a5bc5564198d7a5b53ace2e1325a2db483e8c0649484483487caf06dfeae12dd  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md
2bc1fe0d97a461ed7027e23e2fecd073ed0a11b12b702c81ec9428d511608cce  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md
9e76e82cacbecd2b32d7944448c921e1292716536ad2b6ed1308af01d3a20087  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 361
  input_source_rank = 358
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
  input_taxonomy_seed_sd5_children_expected: 54
  input_taxonomy_seed_sd5_children_reconstructed: 54
  input_taxonomy_seed_sd5_digest_sha256: b98c0b2d488607aed52fc5c34ea0fa63887a346d8bf33e004617e0947a1ab721
  input_taxonomy_seed_sd5_digest_status: matched_rank358_before_counting
  ```
- Raw SD5 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N0000_j: closed q_j in [0,1/32], raw 0 < q_j <= 1/32
  N0001_j: closed q_j in [1/32,1/16], raw 1/32 < q_j <= 1/16
  N0010_j: closed q_j in [1/16,3/32], raw 1/16 < q_j <= 3/32
  N0011_j: closed q_j in [3/32,1/8], raw 3/32 < q_j <= 1/8
  N0100_j: closed q_j in [1/8,5/32], raw 1/8 < q_j <= 5/32
  N0101_j: closed q_j in [5/32,3/16], raw 5/32 < q_j <= 3/16
  N0110_j: closed q_j in [3/16,7/32], raw 3/16 < q_j <= 7/32
  N0111_j: closed q_j in [7/32,1/4], raw 7/32 < q_j <= 1/4
  Lo_j: 0 <= h_j <= H
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD5 internal faces are assigned to the lower child.
  - Complement `Lo` faces retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The 54 SD5 child rows were read from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md`.
  - The aggregate SHA-256 digest `b98c0b2d488607aed52fc5c34ea0fa63887a346d8bf33e004617e0947a1ab721` matched the expected
    rank-358 digest before any outcome count was made.
  - Each SD5 child was processed exactly once.
  - The rank-353 directed row policy was applied in order: first `S_23`, then
    coordinate-5 `S_15` where coordinate 5 is strict, then `k2,Delta4`.
  - Selected-empty certificates were accepted only when all Bernstein
    coefficients of the selected row were nonpositive on the closed SD5 box.
  - Hurwitz-empty certificates were accepted only when all Bernstein
    coefficients of `k2,Delta4` were nonpositive on the closed SD5 box.
  - No adaptive `Q(alpha)` selector or open-face Shape C certificate is
    accepted in this packet. No computation-ready replayable active-row,
    selector, zero-locus, or weighted-strictness ledger for these survivors
    is present in the required inputs.
  - Every SD5 child not emptied by the directed rows is replaced below by a
    finite exact SD6 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 54 rank-358 taxonomy-seed SD5
  subchildren. The 98 new SD6 children are restartable pending children, not
  certified leaves.

## Evidence

### Exact Method
The replay was run as `uv run python -B -` using Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`. Zero was accepted only for the exact zero representative.
The initial isolating interval separated every sign in this run:

```text
sign_oracle_refinements: 0
sign_oracle_max_refinements_per_sign: 0
```

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Rows tested:

```text
S_23 = 2 Delta3(k2)-Delta2(k2)
  Bernstein degree: (2,1,2,1,1)
  coefficient count: 72
S_15 = 2 Delta5(k1)-Delta4(k1)
  Bernstein degree: (2,2,2,2,3)
  coefficient count: 324
  applicable children: 40
k2,Delta4
  Bernstein degree: (2,2,2,2,2)
  coefficient count: 243
```

Replay validation: the same exact code reproduced the rank-358 input SD4
counts from `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md`:

```text
validation_sd4_processed: 42
validation_sd4_S23_selected_empty: 4
validation_sd4_S15_selected_empty: 0
validation_sd4_Hurwitz_empty: 28
validation_sd4_subdivided: 10
validation_sd4_new_sd5_children: 54
```

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are:

```text
status_table_digest_sha256: 39d2c92ed2c7132795678bce87c6870ddf03af2e9dc2500b9ff021f5f19cfb72
empty_status_digest_sha256: 1af2d59f3aa7a948e88db6c7de14afa5e29fe253567bc66b451c6b4b995ac376
subdivided_status_digest_sha256: 9c1a494bba9ec3821cbc6dde0301aee4ccefab182ee324ac2cd78c8e9f041dbd
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=16 | child_digest=eb160cf4201cc2244926586c4a6f082a45ea1b57fb6912291406a9489554c8ca
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001 | status=subdivided | cert=SD6_strict_coordinate_halving | children=16 | child_digest=37c5a8f305aab5235ad3094b8f5147c29f53619b5c10d20abc22037e355eb40a
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0001_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0001_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0000_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0000_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0001_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0001_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0000_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0000_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0001_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0001_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0000_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0000_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0001_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0001_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=8 | child_digest=3777a5fb84eac867fcf16e240848e8ed59e247b2f71deb955c0c4521b3e93a81
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001 | status=subdivided | cert=SD6_strict_coordinate_halving | children=8 | child_digest=f3153b35825024eebbdd3e2ee026b8ddb1a6303999a3ed66d9527099b377ff16
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0001_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0001_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0000_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0000_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0001_h5N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0001_h5N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010 | status=subdivided | cert=SD6_strict_coordinate_halving | children=8 | child_digest=00e8173a17de54f7ee79966dbda2be7d423cf7b0066633a85bd171c251c9cbf3
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011 | status=subdivided | cert=SD6_strict_coordinate_halving | children=8 | child_digest=b55e98cbc424ef371c74bf862cc4bcccb40e672c50fa574abdbe73d1a805077b
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0001_h5N0010 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0001_h5N0011 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0000_h5N0010 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0000_h5N0011 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0001_h5N0010 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0001_h5N0011 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=4 | child_digest=4b54d24e14d0e99940e9ec62efd5536b5f37d5b4273dbbee8ee3225aa026c512
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=4 | child_digest=5bd7628b16b09531a672269ff9f7d89d74b7dcf7f893795590d594cb3cff3144
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=8 | child_digest=f6d645b3b85b184d8645bfd12679ec09efecefbf817d974ab6e84db9954fb384
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0001_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0001_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0000_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0000_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0001_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0001_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=59f28aed1215c651db8da372a26e955e6f8f32c720d12de506088556cd7f5848
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0001 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=156b1563c63c3ed987ae67b21c17820c7950afebdd362d274e75f83cdf941e91
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0010 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=2921dfa3c17767593fdbaecf901d8387768abd77419162947aedaf1bf0cb54c0
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0011 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=3e082f3035c8804b37819d0736d2270c02e8a48d8a67fc11de54b969fd14d8ba
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0100 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=8421f6428d4fb3a2fab1de2b61af64b10c23c64cae28fd1346d24f03e1374260
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0101 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=451b95f0d38cff3819f16ee8a113844c77ff9db06329baa6e327e6fda4b6c74e
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0110 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=80cd0c8f2bcc6872f3592218773d3f4f7b306f9bc305474e89cda36c0b9c2226
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0111 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=288373a7e05f735f42220aa6fa93956cd6716e472ef4a255729dcc3eb9d13f5e
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000__SD5__h2N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=e27059db05bfa2a38e79086cb45650f376fafceac4594f8634d080b8506cb46c
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000__SD5__h2N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD5 children | `S_23` selected-empty | `S_15` selected-empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD6 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000` | 16 | 0 | 0 | 14 | 0 | 0 | 2 | 32 |
| `AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000` | 8 | 0 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001` | 8 | 0 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000` | 4 | 0 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000` | 8 | 0 | 0 | 7 | 0 | 0 | 1 | 8 |
| `AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000` | 2 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |
| total | 54 | 0 | 0 | 36 | 0 | 0 | 18 | 98 |

Surviving-row Bernstein diagnostics for the 18 subdivided SD5 children:

```text
AX_1235__...__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=235/0/8
AX_1235__...__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=240/0/3
AX_125__...__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=201/0/42
AX_125__...__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=214/0/29
AX_125__...__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=223/0/20
AX_125__...__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=238/0/5
AX_13__...__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0000: S_23 neg/zero/pos=0/0/72; S_15=not_applicable; k2_Delta4=180/0/63
AX_13__...__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0000: S_23 neg/zero/pos=0/0/72; S_15=not_applicable; k2_Delta4=238/0/5
AX_234__...__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000: S_23 neg/zero/pos=0/0/72; S_15=not_applicable; k2_Delta4=226/0/17
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0000: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=0/0/243
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0001: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=0/0/243
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0010: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=0/0/243
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0011: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=1/0/242
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0100: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=21/0/222
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0101: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=96/0/147
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0110: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=192/0/51
AX_5__...__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0111: S_23 neg/zero/pos=0/0/72; S_15=0/0/324; k2_Delta4=237/0/6
AX_2__...__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000__SD5__h2N0000: S_23 neg/zero/pos=0/0/72; S_15=not_applicable; k2_Delta4=82/0/161
```

These diagnostics are local certificate diagnostics only. They are not
nonexistence evidence for an SPR numerator.

### Selector And Open-Face Stage
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: none_accepted_after_directed_rows
normalization_b0: 1 required for any future accepted cell-constant replay
exact_active_row_status: no completed accepted replay in required inputs
adaptive_selector_certificates_accepted: 0
open_face_shape_C_certificates_accepted: 0
```

This is a local certificate-format limitation only. Since every survivor is
replaced by a finite restartable child list below, it is not a blocker for the
declared 54-input batch.

### SD6 Restart List
For each subdivided SD5 child, every strict coordinate interval was split once
at its rational midpoint. Internal split faces are assigned to the lower child.

Canonical SD6 lines are newline-terminated. The aggregate digest is:

```text
new_sd6_children_expected: 98
new_sd6_aggregate_digest_sha256: b2f69fbf4770a30b7a9362473e17fa69c405a3047135feb478ec3a46189490a2
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00000_h3N00000_h5N00000 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00000_h3N00000_h5N00001 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00000_h3N00001_h5N00000 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00000_h3N00001_h5N00001 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00001_h3N00000_h5N00000 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00001_h3N00000_h5N00001 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00001_h3N00001_h5N00000 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00000_h2N00001_h3N00001_h5N00001 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00000_h3N00000_h5N00000 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00000_h3N00000_h5N00001 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00000_h3N00001_h5N00000 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00000_h3N00001_h5N00001 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00001_h3N00000_h5N00000 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00001_h3N00000_h5N00001 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00001_h3N00001_h5N00000 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[0,1/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N00001_h2N00001_h3N00001_h5N00001 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[1/64,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00000_h3N00000_h5N00010 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00000_h3N00000_h5N00011 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[3/64,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00000_h3N00001_h5N00010 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00000_h3N00001_h5N00011 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[3/64,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00001_h3N00000_h5N00010 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00001_h3N00000_h5N00011 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[3/64,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00001_h3N00001_h5N00010 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00000_h2N00001_h3N00001_h5N00011 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[3/64,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00000_h3N00000_h5N00010 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00000_h3N00000_h5N00011 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[0,1/64]; h5:q=[3/64,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00000_h3N00001_h5N00010 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00000_h3N00001_h5N00011 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h5:q=[3/64,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00001_h3N00000_h5N00010 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00001_h3N00000_h5N00011 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h5:q=[3/64,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00001_h3N00001_h5N00010 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[1/32,3/64]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001__SD6__h1N00001_h2N00001_h3N00001_h5N00011 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h5:q=[3/64,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00000_h2N00000_h5N00000 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[0,1/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00000_h2N00000_h5N00001 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[1/64,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00000_h2N00001_h5N00000 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[0,1/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00000_h2N00001_h5N00001 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[1/64,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00001_h2N00000_h5N00000 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[0,1/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00001_h2N00000_h5N00001 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[1/64,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00001_h2N00001_h5N00000 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[0,1/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000__SD6__h1N00001_h2N00001_h5N00001 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[1/64,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00000_h2N00000_h5N00010 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[1/32,3/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00000_h2N00000_h5N00011 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[3/64,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00000_h2N00001_h5N00010 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[1/32,3/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00000_h2N00001_h5N00011 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[3/64,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00001_h2N00000_h5N00010 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[1/32,3/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00001_h2N00000_h5N00011 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[3/64,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00001_h2N00001_h5N00010 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[1/32,3/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001__SD6__h1N00001_h2N00001_h5N00011 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[3/64,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00000_h2N00000_h5N00100 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[1/16,5/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00000_h2N00000_h5N00101 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[5/64,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00000_h2N00001_h5N00100 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[1/16,5/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00000_h2N00001_h5N00101 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[5/64,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00001_h2N00000_h5N00100 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[1/16,5/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00001_h2N00000_h5N00101 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[5/64,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00001_h2N00001_h5N00100 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[1/16,5/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010__SD6__h1N00001_h2N00001_h5N00101 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[5/64,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00000_h2N00000_h5N00110 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[3/32,7/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00000_h2N00000_h5N00111 | h1:q=[0,1/64]; h2:q=[0,1/64]; h5:q=[7/64,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00000_h2N00001_h5N00110 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[3/32,7/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00000_h2N00001_h5N00111 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h5:q=[7/64,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00001_h2N00000_h5N00110 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[3/32,7/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00001_h2N00000_h5N00111 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h5:q=[7/64,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00001_h2N00001_h5N00110 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[3/32,7/64]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011__SD6__h1N00001_h2N00001_h5N00111 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h5:q=[7/64,1/8]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0000__SD6__h1N00000_h3N00000 | h1:q=[0,1/64]; h3:q=[0,1/64]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0000__SD6__h1N00000_h3N00001 | h1:q=[0,1/64]; h3:q=[1/64,1/32]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0000__SD6__h1N00001_h3N00000 | h1:q=[1/64,1/32]; h3:q=[0,1/64]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0000__SD6__h1N00001_h3N00001 | h1:q=[1/64,1/32]; h3:q=[1/64,1/32]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0000__SD6__h1N00010_h3N00000 | h1:q=[1/32,3/64]; h3:q=[0,1/64]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0000__SD6__h1N00010_h3N00001 | h1:q=[1/32,3/64]; h3:q=[1/64,1/32]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0000__SD6__h1N00011_h3N00000 | h1:q=[3/64,1/16]; h3:q=[0,1/64]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0000__SD6__h1N00011_h3N00001 | h1:q=[3/64,1/16]; h3:q=[1/64,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00000_h3N00000_h4N00000 | h2:q=[0,1/64]; h3:q=[0,1/64]; h4:q=[0,1/64]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00000_h3N00000_h4N00001 | h2:q=[0,1/64]; h3:q=[0,1/64]; h4:q=[1/64,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00000_h3N00001_h4N00000 | h2:q=[0,1/64]; h3:q=[1/64,1/32]; h4:q=[0,1/64]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00000_h3N00001_h4N00001 | h2:q=[0,1/64]; h3:q=[1/64,1/32]; h4:q=[1/64,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00001_h3N00000_h4N00000 | h2:q=[1/64,1/32]; h3:q=[0,1/64]; h4:q=[0,1/64]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00001_h3N00000_h4N00001 | h2:q=[1/64,1/32]; h3:q=[0,1/64]; h4:q=[1/64,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00001_h3N00001_h4N00000 | h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h4:q=[0,1/64]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000__SD6__h2N00001_h3N00001_h4N00001 | h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h4:q=[1/64,1/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0000__SD6__h5N00000 | h5:q=[0,1/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0000__SD6__h5N00001 | h5:q=[1/64,1/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0001__SD6__h5N00010 | h5:q=[1/32,3/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0001__SD6__h5N00011 | h5:q=[3/64,1/16]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0010__SD6__h5N00100 | h5:q=[1/16,5/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0010__SD6__h5N00101 | h5:q=[5/64,3/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0011__SD6__h5N00110 | h5:q=[3/32,7/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0011__SD6__h5N00111 | h5:q=[7/64,1/8]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0100__SD6__h5N01000 | h5:q=[1/8,9/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0100__SD6__h5N01001 | h5:q=[9/64,5/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0101__SD6__h5N01010 | h5:q=[5/32,11/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0101__SD6__h5N01011 | h5:q=[11/64,3/16]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0110__SD6__h5N01100 | h5:q=[3/16,13/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0110__SD6__h5N01101 | h5:q=[13/64,7/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0111__SD6__h5N01110 | h5:q=[7/32,15/64]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0111__SD6__h5N01111 | h5:q=[15/64,1/4]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000__SD5__h2N0000__SD6__h2N00000 | h2:q=[0,1/64]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000__SD5__h2N0000__SD6__h2N00001 | h2:q=[1/64,1/32]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd5_batch_1
task_rank: 361
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 358
input_taxonomy_seed_sd5_children_expected: 54
input_taxonomy_seed_sd5_children_processed: 54
input_taxonomy_seed_sd5_digest_sha256: b98c0b2d488607aed52fc5c34ea0fa63887a346d8bf33e004617e0947a1ab721
input_digest_confirmed_before_outcome_counting: 1
S_23_selected_empty_children: 0
S_15_selected_empty_children: 0
S_15_applicable_children: 40
selected_leaf_empty_children: 0
Hurwitz_empty_children: 36
selector_certified_children: 0
open_face_certified_children: 0
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 18
declared_sd5_children_still_pending: 0
new_sd6_children_expected: 98
new_sd6_children_pending: 98
new_sd6_aggregate_digest_sha256: b2f69fbf4770a30b7a9362473e17fa69c405a3047135feb478ec3a46189490a2
selector_replay_status: no_accepted_selector_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
status_table_digest_sha256: 39d2c92ed2c7132795678bce87c6870ddf03af2e9dc2500b9ff021f5f19cfb72
empty_status_digest_sha256: 1af2d59f3aa7a948e88db6c7de14afa5e29fe253567bc66b451c6b4b995ac376
subdivided_status_digest_sha256: 9c1a494bba9ec3821cbc6dde0301aee4ccefab182ee324ac2cd78c8e9f041dbd
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK358_TAXONOMY_SEED_SD5_BATCH_PROCESSED = 54
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 36
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 18
  NEW_SD6_RESTARTABLE_CHILDREN = 98
  DECLARED_SD5_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 54 rank-358
    taxonomy-seed SD5 subchildren.
  - The 36 Hurwitz-empty children are locally empty by the sufficient
    closed-box certificate `k2,Delta4<=0`.
  - The 18 remaining SD5 children have no accepted selected-empty, selector,
    or open-face certificate in this packet and are replaced by finite
    restartable SD6 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 98 new SD6 children.
  - Continue the larger strict alpha-exterior lane outside this 54-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-358 54 taxonomy-seed SD5 subchild batch only:
every declared SD5 subchild was Hurwitz empty or replaced by a finite
restartable SD6 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd5_batch_1.md
