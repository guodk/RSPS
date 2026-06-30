# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 42 rank-355 taxonomy-seed SD4 restartable
  subchildren with aggregate digest
  `164440ff80cc11434fedc82ee834b13c25248472755bbc6e0a3fc33c85c5ee75`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` selected/Hurwitz Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md`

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
2bc1fe0d97a461ed7027e23e2fecd073ed0a11b12b702c81ec9428d511608cce  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md
9e76e82cacbecd2b32d7944448c921e1292716536ad2b6ed1308af01d3a20087  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md
256606bb8c6cffe351f7d117b242aff70b7388a01323c81b2e6006635294cef9  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
0d5b43d4a04088d0feeffad862a35868121dd7283a04265bfbfe32d822850586  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 358
  input_source_rank = 355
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
- Input SD4 universe:
  ```text
  input_taxonomy_seed_sd4_children_expected: 42
  input_taxonomy_seed_sd4_aggregate_digest_sha256: 164440ff80cc11434fedc82ee834b13c25248472755bbc6e0a3fc33c85c5ee75
  input_taxonomy_seed_sd4_aggregate_digest_status: matched_rank355_before_counting
  ```
- The 42 SD4 children are exactly the rank-355 restartable children under
  the seven SD3 survivors recorded in
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md`.
- Raw SD4 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N000_j: closed q_j in [0,1/16], raw 0 < q_j <= 1/16
  N001_j: closed q_j in [1/16,1/8], raw 1/16 < q_j <= 1/8
  N010_j: closed q_j in [1/8,3/16], raw 1/8 < q_j <= 3/16
  N011_j: closed q_j in [3/16,1/4], raw 3/16 < q_j <= 1/4
  Lo_j: 0 <= h_j <= H
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD4 internal faces are assigned to the lower child.
  - Complement `Lo` faces retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-355 SD4 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md`.
  - The aggregate SHA-256 digest
    `164440ff80cc11434fedc82ee834b13c25248472755bbc6e0a3fc33c85c5ee75`
    matched before any outcome was counted.
  - Each of the 42 declared SD4 children was processed once.
  - The rank-353 directed row policy was followed:
    first `S_23`, then coordinate-5 `S_15` where applicable, then
    `k2,Delta4`.
  - Selected-empty certificates used the exact selected `BND_(2,4)` predicate
    row `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`.
  - Hurwitz-empty certificates used the fifth-order determinant formulas from
    `routes/computation_spr5_encoding_1.md`; every Hurwitz-empty child in
    this packet used `k2,Delta4<=0`.
  - Ten SD4 children survived the directed selected/Hurwitz tests. No accepted
    adaptive `Q(alpha)` selector/open-face certificate was available from the
    required inputs, so each survivor was replaced by a finite restartable SD5
    strict-coordinate subdivision list with checksums.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 42 rank-355 taxonomy-seed SD4
  subchildren. The 54 new SD5 children are restartable pending children, not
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
interval for `alpha`, with bisection against `P` when the initial interval did
not separate the sign. Zero was accepted only for the exact zero
representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Selected-empty certificates below use all Bernstein coefficients nonpositive
on the closed SD4 box. Hurwitz-empty certificates use all Bernstein
coefficients of `k2,Delta4` nonpositive on the closed SD4 box.

Replay validation: the same code reproduced the prior rank-355 SD3 input
counts from `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md`:

```text
validation_sd3_S23_selected_empty: 21
validation_sd3_S15_selected_empty: 0
validation_sd3_Hurwitz_empty: 12
validation_sd3_subdivided: 7
```

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: 92f8cf7ba1292b62c2fec2cfea88cba6aefa9165fd5a401019d174fbe8d88e17
empty_status_digest_sha256: 112fd174bb3de8b8391ede98a7fb5cb8b5a834d4a59c0ead3be3e86c5d2e8975
subdivided_status_digest_sha256: 6eb92caf3d5ac4ca7f764dedd76d323616a83a4e7bb38fbf1dab4748ada86b3f
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=16 | child_digest=091de5b5538574631d69c10a20a3ac80484816adf97b5f71f3bee1b558cf54c4
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N001_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N001_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N000_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N000_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N001_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N001_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N000_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N000_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N001_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N001_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N000_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N000_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N001_h5N000 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N001_h5N001 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=8 | child_digest=c8dc5eac2acf053fccb05ea230eda67a61bd7a27ec196dfce3ff33c49f56e354
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001 | status=subdivided | cert=SD5_strict_coordinate_halving | children=8 | child_digest=5e674ade8be4c40da0afe49720f9405295a6450ba143c6b7541d586f6d186567
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N001_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N001_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N000_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N000_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N001_h5N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N001_h5N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=4 | child_digest=ef6fde8aa311a687394a7eabc9dadc2a5ca10b79c6122cd5b062edb99049d190
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N001_h3N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N001_h3N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=8 | child_digest=85a076cc51a21fb4c75a821a92b076f0a2f706182f6dce45f3f88cd1379df3c7
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N001_h4N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N001_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N000_h4N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N000_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N001_h4N000 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N001_h4N001 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=2 | child_digest=026a2907d12a287b8eac6e77e91433046b76a89c58282854de5f07b2d6929762
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001 | status=subdivided | cert=SD5_strict_coordinate_halving | children=2 | child_digest=7bd7061897845a3061418e9c798d76dd192dcab24fd59d7cb6d1053392f9f3ba
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010 | status=subdivided | cert=SD5_strict_coordinate_halving | children=2 | child_digest=b55270de22976162aa06c92a27ecf058d73af31070ad18fab68a030cca8e1760
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011 | status=subdivided | cert=SD5_strict_coordinate_halving | children=2 | child_digest=7ead82090ce59c66af2e1168e3e6379753714e2e2809a1782901d8506dec13b9
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=2 | child_digest=e7f1e8fa0430e7eb7229a135caa7000d2db96e544ddc69321c19ba77fa3c8c15
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD4 children | `S_23` selected-empty | `S_15` selected-empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD5 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1235__...__SD3__h1N00_h2N00_h3N00_h5N00` | 16 | 2 | 0 | 13 | 0 | 0 | 1 | 16 |
| `AX_125__...__SD3__h1N00_h2N00_h5N00` | 8 | 0 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_13__...__SD3__h1N00_h3N00` | 4 | 0 | 0 | 3 | 0 | 0 | 1 | 4 |
| `AX_234__...__SD3__h2N00_h3N00_h4N00` | 8 | 2 | 0 | 5 | 0 | 0 | 1 | 8 |
| `AX_5__...__SD3__h5N00` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `AX_5__...__SD3__h5N01` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| `AX_2__...__SD3__h2N00` | 2 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |
| total | 42 | 4 | 0 | 28 | 0 | 0 | 10 | 54 |

### Selector And Open-Face Stage
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: not accepted; no computation-ready active-row replay in required inputs
adaptive_Qalpha_selector_certificates: 0
open_face_shape_C_certificates: 0
accepted_selector_certificates: 0
accepted_open_face_certificates: 0
```

This is a local certificate-format limitation only. It is not no-common-`P^5`
evidence, not an obstruction, and not an infeasibility certificate. Because
each survivor is replaced by a finite restartable child list below, it is not
a remaining blocker for the declared 42-input batch.

### SD5 Restart List
For each subdivided SD4 child, every strict coordinate interval was split once
at its midpoint. The internal face is assigned to the lower child.

Canonical SD5 lines are newline-terminated. The aggregate digest is:

```text
new_sd5_children_expected: 54
new_sd5_aggregate_digest_sha256: b98c0b2d488607aed52fc5c34ea0fa63887a346d8bf33e004617e0947a1ab721
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[0,1/32]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0001_h5N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0001_h5N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0000_h5N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0000_h5N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0001_h5N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0001_h3N0001_h5N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0000_h5N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[0,1/32]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0000_h5N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0001_h5N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0000_h3N0001_h5N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0000_h5N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0000_h5N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0001_h5N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0001_h2N0001_h3N0001_h5N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h5:q=[0,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0000_h5N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h5:q=[1/32,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0001_h5N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h5:q=[0,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0000_h2N0001_h5N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0000_h5N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h5:q=[0,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0000_h5N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h5:q=[1/32,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0001_h5N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h5:q=[0,1/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000__SD5__h1N0001_h2N0001_h5N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0010 | h1:q=[0,1/32]; h2:q=[0,1/32]; h5:q=[1/16,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0000_h5N0011 | h1:q=[0,1/32]; h2:q=[0,1/32]; h5:q=[3/32,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0001_h5N0010 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0000_h2N0001_h5N0011 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0000_h5N0010 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h5:q=[1/16,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0000_h5N0011 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h5:q=[3/32,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0001_h5N0010 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001__SD5__h1N0001_h2N0001_h5N0011 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0000 | h1:q=[0,1/32]; h3:q=[0,1/32]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0000_h3N0001 | h1:q=[0,1/32]; h3:q=[1/32,1/16]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0000 | h1:q=[1/32,1/16]; h3:q=[0,1/32]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000__SD5__h1N0001_h3N0001 | h1:q=[1/32,1/16]; h3:q=[1/32,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0000 | h2:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0000_h4N0001 | h2:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0001_h4N0000 | h2:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0000_h3N0001_h4N0001 | h2:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0000_h4N0000 | h2:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0000_h4N0001 | h2:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0001_h4N0000 | h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000__SD5__h2N0001_h3N0001_h4N0001 | h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0000 | h5:q=[0,1/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000__SD5__h5N0001 | h5:q=[1/32,1/16]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0010 | h5:q=[1/16,3/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001__SD5__h5N0011 | h5:q=[3/32,1/8]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0100 | h5:q=[1/8,5/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010__SD5__h5N0101 | h5:q=[5/32,3/16]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0110 | h5:q=[3/16,7/32]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011__SD5__h5N0111 | h5:q=[7/32,1/4]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000__SD5__h2N0000 | h2:q=[0,1/32]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000__SD5__h2N0001 | h2:q=[1/32,1/16]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1
task_rank: 358
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 355
input_taxonomy_seed_sd4_children_expected: 42
input_taxonomy_seed_sd4_children_processed: 42
input_taxonomy_seed_sd4_digest_sha256: 164440ff80cc11434fedc82ee834b13c25248472755bbc6e0a3fc33c85c5ee75
input_taxonomy_seed_sd4_digest_status: matched_before_counting
S_23_selected_empty_children: 4
S_15_selected_empty_children: 0
selected_leaf_empty_children: 4
Hurwitz_empty_children: 28
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 10
declared_sd4_children_still_pending: 0
new_sd5_children_expected: 54
new_sd5_children_pending: 54
new_sd5_aggregate_digest_sha256: b98c0b2d488607aed52fc5c34ea0fa63887a346d8bf33e004617e0947a1ab721
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
status_table_digest_sha256: 92f8cf7ba1292b62c2fec2cfea88cba6aefa9165fd5a401019d174fbe8d88e17
empty_status_digest_sha256: 112fd174bb3de8b8391ede98a7fb5cb8b5a834d4a59c0ead3be3e86c5d2e8975
subdivided_status_digest_sha256: 6eb92caf3d5ac4ca7f764dedd76d323616a83a4e7bb38fbf1dab4748ada86b3f
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK355_TAXONOMY_SEED_SD4_BATCH_PROCESSED = 42
  S_23_SELECTED_LEAF_EMPTY = 4
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 28
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 10
  NEW_SD5_RESTARTABLE_CHILDREN = 54
  DECLARED_SD4_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 42 rank-355
    taxonomy-seed SD4 subchildren.
  - The 4 selected-empty SD4 children are locally empty for selected
    `BND_(2,4)` by the sufficient closed-box certificate `S_23<=0`.
  - The 28 Hurwitz-empty SD4 children are locally empty for Hurwitz-open
    selected contributions by the sufficient closed-box certificate
    `k2,Delta4<=0`.
  - The remaining 10 SD4 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD5
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 54 new SD5 children.
  - Continue the larger strict alpha-exterior lane outside this 42-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-355 42 taxonomy-seed SD4 subchild batch only:
every declared SD4 subchild was selected-leaf empty, Hurwitz empty, or replaced
by a finite restartable SD5 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md
