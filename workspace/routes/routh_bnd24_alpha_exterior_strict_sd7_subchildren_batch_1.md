# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `memory.md` in the RSPR workspace was checked and was absent; `/home/gdk/guodk/project/InformalProver/memory.md` was read.
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd6_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 48 rank-360 representative strict SD7 restartable subchildren with aggregate digest `4ff0916d046e7e356d65e85bfb69b10445d885ed5418c4252c771e5049ec7837`.
- Computation artifacts: the route packets above and the non-persistent exact `Q(alpha)` Bernstein replay described here.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_sd7_subchildren_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, verifier/regulator/synthesis artifact, existing route packet, or sidecar output was edited.

Source checksums read in this run:

```text
350ecfa3e1b1b2b65aa05391771a2c408959e2eba37ec719dc4585a3258af2b8  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
44b619624ac9cbefd7a2b672db3936fc224194cdd1b436fe0ae204b35f5e7023  routes/routh_bnd24_alpha_exterior_strict_sd6_subchildren_batch_1.md
c2a829914dfc16e3a63ecf1a3f857536574b471fb2a0a5780efa0e79c4e7dab1  routes/routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1.md
b306c01a734972678e30f7808053cef781ade3dfdd2cfa7c522344468322248a  routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 363
  input_source_rank = 360
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD7 subchildren:
  ```text
  input_sd7_children_expected: 48
  input_sd7_children_reconstructed: 48
  input_sd7_digest_sha256: 4ff0916d046e7e356d65e85bfb69b10445d885ed5418c4252c771e5049ec7837
  input_sd7_digest_status: matched_rank360_before_counting
  ```
- Raw SD7 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N000000_j: closed q_j in [0,1/128], raw 0 < q_j <= 1/128
  N000001_j: closed q_j in [1/128,1/64], raw 1/128 < q_j <= 1/64
  N000010_j: closed q_j in [1/64,3/128], raw 1/64 < q_j <= 3/128
  N000011_j: closed q_j in [3/128,1/32], raw 3/128 < q_j <= 1/32
  N000100_j: closed q_j in [1/32,5/128], raw 1/32 < q_j <= 5/128
  N000101_j: closed q_j in [5/128,3/64], raw 5/128 < q_j <= 3/64
  N000110_j: closed q_j in [3/64,7/128], raw 3/64 < q_j <= 7/128
  N000111_j: closed q_j in [7/128,1/16], raw 7/128 < q_j <= 1/16
  Lo_j: 0 <= h_j <= H
  Hi0_j: G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD7 internal split faces are assigned to the lower child.
  - Complement band faces retain the prior closed-face priority convention.

## Exhaustiveness
- Argument:
  - The 48 SD7 child rows were read from `routes/routh_bnd24_alpha_exterior_strict_sd6_subchildren_batch_1.md`, and their newline-terminated SHA-256 digest matched the expected digest before any outcome count was made.
  - Each SD7 child was processed exactly once.
  - The directed rank-353 row policy was applied in order: `S_23` Bernstein selected-empty first, then coordinate-5 `S_15` where applicable, then `k2,Delta4` Hurwitz emptiness.
  - No coordinate-5 strict child occurs in this rank-360 SD7 universe, so `S_15` was not applicable to any processed child.
  - No adaptive selector or open-face Shape C certificate is accepted in this packet. The 23 children surviving the directed selected/Hurwitz rows are replaced by finite exact SD8 strict-coordinate subdivisions with checksums.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 48 SD7 subchildren.

## Evidence

### Exact Method
The replay was run as `uv run python -B -` using Python standard-library `fractions.Fraction`. No persistent scratch script was written.

Algebraic coefficients were represented as cubic representatives in `Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating interval for `alpha`, with bisection against `P` if an interval did not separate the sign. Zero was accepted only for the exact zero representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_(beta >= a) prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_(beta,d)(x).
```

Rows tested:

```text
S_23 = 2 Delta3(k2)-Delta2(k2)
  Bernstein degree: (2,1,2,1,1)
  coefficient count: 72

k2,Delta4
  Bernstein degree: (2,2,2,2,2)
  coefficient count: 243
```

The `S_23` row did not empty any SD7 child. All 25 accepted empty children below are Hurwitz-empty by `k2,Delta4` with all 243 Bernstein coefficients strictly negative.

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are:

```text
status_table_digest_sha256: e8a9725a9c8178702706fe1b1b089a473a68cf79b7c58453ecc928b78e7c37c0
empty_status_digest_sha256: 3c711f0d0ac5d49c0a86ef00be5fe13b70781994ebfa6616b88fdfed39fb8eb6
subdivided_status_digest_sha256: 6ed38af8ec810f0ac434846ba54e6d7b57b1f675278a96ad591f1d2a912726b6
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=16 | child_digest=95912a7b0c83fbe6f8fa838fe29ea4984abbc7410c5e5b1175c0cd095061468e
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001 | status=subdivided | cert=SD8_strict_coordinate_halving | children=16 | child_digest=a7b5f8ebadc8cb9d6886a0d582fbf240b71a708d5180ab4c9498eb9b474491a1
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000001_h4N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000001_h4N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000000_h4N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000000_h4N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000001_h4N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000001_h4N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=16 | child_digest=fe7ea81159a5e11bdcc8a03c65f38b2e9740c8083035f129ae838bd402d3e489
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000001_h4N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000001_h4N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000000_h4N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000000_h4N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000001_h4N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000001_h4N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=8 | child_digest=50c9d3300c4be8f7802499de24216b7f44707ff3eab0b4892a6c3323c64d5f75
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000001_h3N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000001_h3N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=8 | child_digest=5ddca2eddec10d50212c8a061cc00aeb09e376ca6e03aae4dc9ae82c6352a25c
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000001_h3N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000001_h3N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=0fc999b93fa525983e70325f33e5d1ed45039a8a89e5d3aaeda86a9636ec2a51
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000001 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=2238ccf1f9cfea2423129dd91463f8e945a301cc2a836363cee7268c0fbd4ec1
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=1b0fee782daf87cfa12e189daf2353f0fe589b6007433c9638160e4c3f7d8dee
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000001 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=5c48195981bcbe6386ce23379aac4b7055dd540f863a131ce597b4d2fae19db7
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000010 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=6bd986486422757bec5084ab16e3783349a3597c2d3e26d1ff679f38f612adc9
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000011 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000010 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=bdea3c455dd9583f36aea0cebbc699df065bdb76168441eeb412159861cc1773
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000011 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=f4af2895637b26c16d6697be3ec3c824ead0931d1e1bb3df10c942a71c9a6f20
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000001 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=bc51162a322f7b2e19ff8cda3671b8cfc9f92565926f927b3bcf6ee3e5545947
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=f9a08479dc6d2784a6754a5059f98bb430ba686cef2392635800d0c8c18bda98
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000001 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=e86f787a8cb6b72beec30934baf166c2a3b0616c9ed4b55190ddfa556c319f70
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=4 | child_digest=212359b727a43a4fcafeb125c5eaad686a4877328921f8062f4fcd90581615f5
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000101_h2N000000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000101_h2N000001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000000 | status=subdivided | cert=SD8_strict_coordinate_halving | children=2 | child_digest=161e852399e5d3d381fd10f75707d6967ce9d810c95e17b43bcfc83f7cebef13
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000001 | status=subdivided | cert=SD8_strict_coordinate_halving | children=2 | child_digest=2c44d2d058016915a38aee090ca6b9d6a814bbd21d49120dae81b832598b5621
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000010 | status=subdivided | cert=SD8_strict_coordinate_halving | children=2 | child_digest=ff536fa4d38896dd672c4fd8291b64c2c87037ffd736918f3c87e1efc578f0f5
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000011 | status=subdivided | cert=SD8_strict_coordinate_halving | children=2 | child_digest=803650154af75cb69951264261e18368bf16c65454879854a6414b2feb2db5fd
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000100 | status=subdivided | cert=SD8_strict_coordinate_halving | children=2 | child_digest=dd1591c142c1ca2b1368538a1f8de90808b3e79eaae8ebef8f0c17176db3062d
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000101 | status=subdivided | cert=SD8_strict_coordinate_halving | children=2 | child_digest=b3d2e9f79d8102714237dea8da3a147a68af455876a9893f7d79b4950f060af4
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000110 | status=subdivided | cert=SD8_strict_coordinate_halving | children=2 | child_digest=2b59b4c3c2ce9ec43ba9ec776c8fbf1820b6498fcfa6418ad5ee53e0fe5243ae
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000111 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD7 children | `S_23` selected-empty | `S_15` selected-empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD8 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1234__StrictStrictStrictStrictLo...` | 16 | 0 | 0 | 13 | 0 | 0 | 3 | 48 |
| `AX_123__StrictStrictStrictLoHi0...` | 8 | 0 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_12__StrictStrictLoLoLo...` | 16 | 0 | 0 | 5 | 0 | 0 | 11 | 44 |
| `AX_1__StrictLoLoLoLo...` | 8 | 0 | 0 | 1 | 0 | 0 | 7 | 14 |
| total | 48 | 0 | 0 | 25 | 0 | 0 | 23 | 122 |

Surviving-row diagnostics for the 23 subdivided SD7 children:

```text
h1N000000_h2N000000_h3N000000_h4N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=218/0/25
h1N000000_h2N000000_h3N000000_h4N000001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=239/0/4
h1N000001_h2N000000_h3N000000_h4N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=239/0/4
h1N000000_h2N000000_h3N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=204/0/39
h1N000001_h2N000000_h3N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=234/0/9
h1N000000_h2N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=1/0/242
h1N000000_h2N000001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=84/0/159
h1N000001_h2N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=28/0/215
h1N000001_h2N000001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=172/0/71
h1N000000_h2N000010: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=222/0/21
h1N000001_h2N000010: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=242/0/1
h1N000010_h2N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=99/0/144
h1N000010_h2N000001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=227/0/16
h1N000011_h2N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=177/0/66
h1N000011_h2N000001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=242/0/1
h1N000100_h2N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=228/0/15
h1N000000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=0/0/243
h1N000001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=0/0/243
h1N000010: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=0/0/243
h1N000011: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=7/0/236
h1N000100: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=84/0/159
h1N000101: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=192/0/51
h1N000110: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=238/0/5
```

These diagnostics are not nonexistence evidence for an SPR numerator. They only explain why this packet uses finite subdivision for these 23 local children.

### SD8 Restart List
For each subdivided SD7 child, every strict coordinate interval was split once at its rational midpoint. Internal split faces are assigned to the lower child.

Canonical SD8 lines are newline-terminated. The aggregate digest is:

```text
new_sd8_children_expected: 122
new_sd8_aggregate_digest_sha256: 22046422651f3396eb1c44a91f4854b0218ad34f41b264e7a6cac95eca33e3b5
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000000 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000001 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000001_h4N0000000 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000001_h4N0000001 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000001_h3N0000000_h4N0000000 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000001_h3N0000000_h4N0000001 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000001_h3N0000001_h4N0000000 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000001_h3N0000001_h4N0000001 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000000_h3N0000000_h4N0000000 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000000_h3N0000000_h4N0000001 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000000_h3N0000001_h4N0000000 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000000_h3N0000001_h4N0000001 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000001_h3N0000000_h4N0000000 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000001_h3N0000000_h4N0000001 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000001_h3N0000001_h4N0000000 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000001_h2N0000001_h3N0000001_h4N0000001 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000010 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000011 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000000_h3N0000001_h4N0000010 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000000_h3N0000001_h4N0000011 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000001_h3N0000000_h4N0000010 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000001_h3N0000000_h4N0000011 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000001_h3N0000001_h4N0000010 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000000_h2N0000001_h3N0000001_h4N0000011 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000000_h3N0000000_h4N0000010 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000000_h3N0000000_h4N0000011 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000000_h3N0000001_h4N0000010 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000000_h3N0000001_h4N0000011 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000001_h3N0000000_h4N0000010 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000001_h3N0000000_h4N0000011 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000001_h3N0000001_h4N0000010 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[1/128,3/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001__SD8__h1N0000001_h2N0000001_h3N0000001_h4N0000011 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[3/256,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000000_h3N0000000_h4N0000000 | h1:q=[1/128,3/256]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000000_h3N0000000_h4N0000001 | h1:q=[1/128,3/256]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000000_h3N0000001_h4N0000000 | h1:q=[1/128,3/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000000_h3N0000001_h4N0000001 | h1:q=[1/128,3/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000001_h3N0000000_h4N0000000 | h1:q=[1/128,3/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000001_h3N0000000_h4N0000001 | h1:q=[1/128,3/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000001_h3N0000001_h4N0000000 | h1:q=[1/128,3/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000010_h2N0000001_h3N0000001_h4N0000001 | h1:q=[1/128,3/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000000_h3N0000000_h4N0000000 | h1:q=[3/256,1/64]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000000_h3N0000000_h4N0000001 | h1:q=[3/256,1/64]; h2:q=[0,1/256]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000000_h3N0000001_h4N0000000 | h1:q=[3/256,1/64]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000000_h3N0000001_h4N0000001 | h1:q=[3/256,1/64]; h2:q=[0,1/256]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000001_h3N0000000_h4N0000000 | h1:q=[3/256,1/64]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000001_h3N0000000_h4N0000001 | h1:q=[3/256,1/64]; h2:q=[1/256,1/128]; h3:q=[0,1/256]; h4:q=[1/256,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000001_h3N0000001_h4N0000000 | h1:q=[3/256,1/64]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[0,1/256]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000__SD8__h1N0000011_h2N0000001_h3N0000001_h4N0000001 | h1:q=[3/256,1/64]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]; h4:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000000_h2N0000000_h3N0000000 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000000_h2N0000000_h3N0000001 | h1:q=[0,1/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000000_h2N0000001_h3N0000000 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000000_h2N0000001_h3N0000001 | h1:q=[0,1/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000001_h2N0000000_h3N0000000 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000001_h2N0000000_h3N0000001 | h1:q=[1/256,1/128]; h2:q=[0,1/256]; h3:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000001_h2N0000001_h3N0000000 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000__SD8__h1N0000001_h2N0000001_h3N0000001 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000010_h2N0000000_h3N0000000 | h1:q=[1/128,3/256]; h2:q=[0,1/256]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000010_h2N0000000_h3N0000001 | h1:q=[1/128,3/256]; h2:q=[0,1/256]; h3:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000010_h2N0000001_h3N0000000 | h1:q=[1/128,3/256]; h2:q=[1/256,1/128]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000010_h2N0000001_h3N0000001 | h1:q=[1/128,3/256]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000011_h2N0000000_h3N0000000 | h1:q=[3/256,1/64]; h2:q=[0,1/256]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000011_h2N0000000_h3N0000001 | h1:q=[3/256,1/64]; h2:q=[0,1/256]; h3:q=[1/256,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000011_h2N0000001_h3N0000000 | h1:q=[3/256,1/64]; h2:q=[1/256,1/128]; h3:q=[0,1/256]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000__SD8__h1N0000011_h2N0000001_h3N0000001 | h1:q=[3/256,1/64]; h2:q=[1/256,1/128]; h3:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000000__SD8__h1N0000000_h2N0000000 | h1:q=[0,1/256]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000000__SD8__h1N0000000_h2N0000001 | h1:q=[0,1/256]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000000__SD8__h1N0000001_h2N0000000 | h1:q=[1/256,1/128]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000000__SD8__h1N0000001_h2N0000001 | h1:q=[1/256,1/128]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000001__SD8__h1N0000000_h2N0000010 | h1:q=[0,1/256]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000001__SD8__h1N0000000_h2N0000011 | h1:q=[0,1/256]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000001__SD8__h1N0000001_h2N0000010 | h1:q=[1/256,1/128]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000001__SD8__h1N0000001_h2N0000011 | h1:q=[1/256,1/128]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000000__SD8__h1N0000010_h2N0000000 | h1:q=[1/128,3/256]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000000__SD8__h1N0000010_h2N0000001 | h1:q=[1/128,3/256]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000000__SD8__h1N0000011_h2N0000000 | h1:q=[3/256,1/64]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000000__SD8__h1N0000011_h2N0000001 | h1:q=[3/256,1/64]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000001__SD8__h1N0000010_h2N0000010 | h1:q=[1/128,3/256]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000001__SD8__h1N0000010_h2N0000011 | h1:q=[1/128,3/256]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000001__SD8__h1N0000011_h2N0000010 | h1:q=[3/256,1/64]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000001__SD8__h1N0000011_h2N0000011 | h1:q=[3/256,1/64]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000010__SD8__h1N0000000_h2N0000100 | h1:q=[0,1/256]; h2:q=[1/64,5/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000010__SD8__h1N0000000_h2N0000101 | h1:q=[0,1/256]; h2:q=[5/256,3/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000010__SD8__h1N0000001_h2N0000100 | h1:q=[1/256,1/128]; h2:q=[1/64,5/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000010__SD8__h1N0000001_h2N0000101 | h1:q=[1/256,1/128]; h2:q=[5/256,3/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000010__SD8__h1N0000010_h2N0000100 | h1:q=[1/128,3/256]; h2:q=[1/64,5/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000010__SD8__h1N0000010_h2N0000101 | h1:q=[1/128,3/256]; h2:q=[5/256,3/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000010__SD8__h1N0000011_h2N0000100 | h1:q=[3/256,1/64]; h2:q=[1/64,5/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000010__SD8__h1N0000011_h2N0000101 | h1:q=[3/256,1/64]; h2:q=[5/256,3/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000000__SD8__h1N0000100_h2N0000000 | h1:q=[1/64,5/256]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000000__SD8__h1N0000100_h2N0000001 | h1:q=[1/64,5/256]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000000__SD8__h1N0000101_h2N0000000 | h1:q=[5/256,3/128]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000000__SD8__h1N0000101_h2N0000001 | h1:q=[5/256,3/128]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000001__SD8__h1N0000100_h2N0000010 | h1:q=[1/64,5/256]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000001__SD8__h1N0000100_h2N0000011 | h1:q=[1/64,5/256]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000001__SD8__h1N0000101_h2N0000010 | h1:q=[5/256,3/128]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000001__SD8__h1N0000101_h2N0000011 | h1:q=[5/256,3/128]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000000__SD8__h1N0000110_h2N0000000 | h1:q=[3/128,7/256]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000000__SD8__h1N0000110_h2N0000001 | h1:q=[3/128,7/256]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000000__SD8__h1N0000111_h2N0000000 | h1:q=[7/256,1/32]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000000__SD8__h1N0000111_h2N0000001 | h1:q=[7/256,1/32]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000001__SD8__h1N0000110_h2N0000010 | h1:q=[3/128,7/256]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000001__SD8__h1N0000110_h2N0000011 | h1:q=[3/128,7/256]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000001__SD8__h1N0000111_h2N0000010 | h1:q=[7/256,1/32]; h2:q=[1/128,3/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000001__SD8__h1N0000111_h2N0000011 | h1:q=[7/256,1/32]; h2:q=[3/256,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000000__SD8__h1N0001000_h2N0000000 | h1:q=[1/32,9/256]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000000__SD8__h1N0001000_h2N0000001 | h1:q=[1/32,9/256]; h2:q=[1/256,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000000__SD8__h1N0001001_h2N0000000 | h1:q=[9/256,5/128]; h2:q=[0,1/256]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000000__SD8__h1N0001001_h2N0000001 | h1:q=[9/256,5/128]; h2:q=[1/256,1/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000000__SD8__h1N0000000 | h1:q=[0,1/256]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000000__SD8__h1N0000001 | h1:q=[1/256,1/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000001__SD8__h1N0000010 | h1:q=[1/128,3/256]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000001__SD8__h1N0000011 | h1:q=[3/256,1/64]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000010__SD8__h1N0000100 | h1:q=[1/64,5/256]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000010__SD8__h1N0000101 | h1:q=[5/256,3/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000011__SD8__h1N0000110 | h1:q=[3/128,7/256]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000011__SD8__h1N0000111 | h1:q=[7/256,1/32]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000100__SD8__h1N0001000 | h1:q=[1/32,9/256]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000100__SD8__h1N0001001 | h1:q=[9/256,5/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000101__SD8__h1N0001010 | h1:q=[5/128,11/256]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000101__SD8__h1N0001011 | h1:q=[11/256,3/64]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000110__SD8__h1N0001100 | h1:q=[3/64,13/256]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000110__SD8__h1N0001101 | h1:q=[13/256,7/128]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd7_subchildren_batch_1
rank_or_sidecar: 363
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 360
input_sd7_children_expected: 48
input_sd7_children_processed: 48
input_sd7_digest_sha256: 4ff0916d046e7e356d65e85bfb69b10445d885ed5418c4252c771e5049ec7837
input_digest_confirmed_before_outcome_counting: 1
S_23_selected_empty_children: 0
S_15_selected_empty_children: 0
S_15_applicable_children: 0
Hurwitz_empty_children: 25
selector_certified_children: 0
open_face_certified_children: 0
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 23
declared_sd7_children_still_pending: 0
new_sd8_children_expected: 122
new_sd8_children_pending: 122
new_sd8_aggregate_digest_sha256: 22046422651f3396eb1c44a91f4854b0218ad34f41b264e7a6cac95eca33e3b5
selector_replay_status: no_accepted_selector_certificate
adaptive_selector_status: not_used_without_fully_replayable_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
status_table_digest_sha256: e8a9725a9c8178702706fe1b1b089a473a68cf79b7c58453ecc928b78e7c37c0
empty_status_digest_sha256: 3c711f0d0ac5d49c0a86ef00be5fe13b70781994ebfa6616b88fdfed39fb8eb6
subdivided_status_digest_sha256: 6ed38af8ec810f0ac434846ba54e6d7b57b1f675278a96ad591f1d2a912726b6
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK360_SD7_BATCH_PROCESSED = 48
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  S_15_APPLICABLE = 0
  HURWITZ_EMPTY = 25
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 23
  NEW_SD8_RESTARTABLE_CHILDREN = 122
  DECLARED_SD7_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 48 rank-360 SD7 subchildren.
  - The 25 Hurwitz-empty children are locally empty by `k2,Delta4<=0` on their closed SD7 boxes.
  - The 23 remaining SD7 children have no accepted selected-empty, selector, or open-face certificate in this packet and are replaced by finite restartable SD8 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 122 new SD8 children.
  - Continue the larger strict alpha-exterior lane outside this 48-subchild batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the global atlas, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-360 48 SD7 subchild batch only: every declared SD7 subchild was Hurwitz empty or replaced by a finite restartable SD8 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd7_subchildren_batch_1.md
