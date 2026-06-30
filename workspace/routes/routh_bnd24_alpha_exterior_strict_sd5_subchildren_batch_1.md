# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 30 rank-354 SD5 subchildren with aggregate digest
  `dbeb6454b00005879855883868fe7abed11077c59319a44f435d9a2861f9a4de`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein replays described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator/synthesis artifact, existing route
packet, or sidecar output was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
01056de845af221e04b2b8d33e59598f5380137bf0bf17f49b7cf8a3c5782b10  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
b306c01a734972678e30f7808053cef781ade3dfdd2cfa7c522344468322248a  routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md
d4ac72234f309d4187fed94b70bcc12d278f4ac06c2d795d1b32ce947e0dac1d  routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md
ffcc2c63311452023f69d409391c84a7b1fd35e19a3bf2663626a2a160d77b19  routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md
744e02b49e16a1d8fb2849eb54a63c203dc107e0d67f4690ebf8485916e4c86c  routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 357
  input_source_rank = 354
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD5 subchildren:
  ```text
  input_sd5_children_expected: 30
  input_sd5_children_reconstructed: 30
  input_sd5_digest_sha256: dbeb6454b00005879855883868fe7abed11077c59319a44f435d9a2861f9a4de
  input_sd5_digest_status: matched_rank354_before_counting
  ```
- Raw SD5 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N0000_j: closed q_j in [0,1/32], raw 0 < q_j <= 1/32
  N0001_j: closed q_j in [1/32,1/16], raw 1/32 < q_j <= 1/16
  Lo_j: 0 <= h_j <= H
  Hi0_j: G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD5 internal faces `q_j=1/32` are assigned to the lower `N0000_j` child.
  - Complement band faces retain the prior closed-face priority convention.

## Exhaustiveness
- Argument:
  - The 30 SD5 child rows were read from
    `routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md`,
    and their newline-terminated SHA-256 digest matched the expected digest
    before any outcome count was made.
  - Each SD5 child was processed exactly once.
  - The directed rank-353 row policy was applied in order:
    `S_23` Bernstein selected-empty first, then coordinate-5 `S_15` where
    applicable, then `k2,Delta4` Hurwitz emptiness.
  - No coordinate-5 strict child occurs in this rank-354 SD5 universe, so
    `S_15` was not applicable to any processed child.
  - No adaptive `Q(alpha)` selector or open-face Shape C certificate is
    accepted in this packet. The six children surviving the directed
    selected/Hurwitz rows are instead replaced by finite exact SD6
    strict-coordinate subdivisions with checksums.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 30 SD5 subchildren.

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
interval for `alpha`, with bisection against `P` if an interval did not
separate the sign. Zero was accepted only for the exact zero representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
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

The `S_23` row did not empty any SD5 child. All 24 accepted empty children
below are Hurwitz-empty by `k2,Delta4` with all 243 Bernstein coefficients
strictly negative.

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are:

```text
status_table_digest_sha256: 64c88df7f6acd7e3ca609c5ff5b49d661eb2d009340fc1397f7b34946021d00f
empty_status_digest_sha256: ed9f3934fbfd863c2b09e295e65a5ffa9ed777bc8184dfb656788b57dff6fc77
subdivided_status_digest_sha256: 4409385c684698765ae66cca1b4c114559e37bbbb42a39ad53f762e2503a7b74
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=16 | child_digest=43f2284d8baf953e33f8b6b316452727d165be9bc059f798f7fa2025e69c7b71
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0001_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0001_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0000_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0000_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0001_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0001_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0000_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0000_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0001_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0001_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0000_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0000_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0001_h4N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0001_h4N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=8 | child_digest=255677558e2dcd9a0f4a7e4a712ccbaec23c520ad9f8c6210bcae68641c966bf
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0001_h3N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0001_h3N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0000_h3N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0000_h3N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0001_h3N0000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0001_h3N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=4 | child_digest=098ccd2cb41f7d512f37c9950cf7b53271ecb973e3b48ef8b6a3d884345a19f3
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=4 | child_digest=d20bf01cc36b10326aa68770486cbb2b9cf77dd6bd981dc22747c668c0818a7e
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=638381dece15f500a0d33a04ad103cd54d2cf30ebbbceda340b81a0882d7fc7e
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001 | status=subdivided | cert=SD6_strict_coordinate_halving | children=2 | child_digest=9850ea66241eefc5efb27b9d3b554af00031c8e928834dd2565501fe7018eb24
```

Summary by parent:

| parent | SD5 children | `S_23` selected-empty | `S_15` selected-empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD6 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1234__...__SD4__h1N000_h2N000_h3N000_h4N000` | 16 | 0 | 0 | 15 | 0 | 0 | 1 | 16 |
| `AX_123__...__SD4__h1N000_h2N000_h3N000` | 8 | 0 | 0 | 7 | 0 | 0 | 1 | 8 |
| `AX_12__...__SD4__h1N000_h2N000` | 4 | 0 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_1__...__SD4__h1N000` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 4 |
| total | 30 | 0 | 0 | 24 | 0 | 0 | 6 | 36 |

Surviving-row diagnostics for the six subdivided SD5 children:

```text
AX_1234...SD5__h1N0000_h2N0000_h3N0000_h4N0000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=240/0/3
AX_123...SD5__h1N0000_h2N0000_h3N0000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=234/0/9
AX_12...SD5__h1N0000_h2N0000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=163/0/80
AX_12...SD5__h1N0001_h2N0000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=233/0/10
AX_1...SD5__h1N0000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=6/0/237
AX_1...SD5__h1N0001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=163/0/80
```

These diagnostics are not nonexistence evidence for an SPR numerator. They
only explain why this packet uses finite subdivision for these six local
children.

### SD6 Restart List
For each subdivided SD5 child, every strict coordinate interval was split once
at its rational midpoint. Internal split faces are assigned to the lower child.

Canonical SD6 lines are newline-terminated. The aggregate digest is:

```text
new_sd6_children_expected: 36
new_sd6_aggregate_digest_sha256: 64581b8bf2f8135b8ba71d751ddb6e422c903f35c4caf143e185d62ec3aea006
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[0,1/64]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00001 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[0,1/64]; h4:q=[1/64,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00001_h4N00000 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00001_h4N00001 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h4:q=[1/64,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00000_h4N00000 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00000_h4N00001 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h4:q=[1/64,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00001_h4N00000 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00001_h4N00001 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h4:q=[1/64,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00000_h4N00000 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[0,1/64]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00000_h4N00001 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[0,1/64]; h4:q=[1/64,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00001_h4N00000 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00001_h4N00001 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[1/64,1/32]; h4:q=[1/64,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00000_h4N00000 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00000_h4N00001 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[0,1/64]; h4:q=[1/64,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00001_h4N00000 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h4:q=[0,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00001_h4N00001 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]; h4:q=[1/64,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[0,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00001 | h1:q=[0,1/64]; h2:q=[0,1/64]; h3:q=[1/64,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00001_h3N00000 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[0,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00001_h3N00001 | h1:q=[0,1/64]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00000_h3N00000 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[0,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00000_h3N00001 | h1:q=[1/64,1/32]; h2:q=[0,1/64]; h3:q=[1/64,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00001_h3N00000 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[0,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00001_h3N00001 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]; h3:q=[1/64,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000 | h1:q=[0,1/64]; h2:q=[0,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001 | h1:q=[0,1/64]; h2:q=[1/64,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000 | h1:q=[1/64,1/32]; h2:q=[0,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00001 | h1:q=[1/64,1/32]; h2:q=[1/64,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000 | h1:q=[1/32,3/64]; h2:q=[0,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00001 | h1:q=[1/32,3/64]; h2:q=[1/64,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00011_h2N00000 | h1:q=[3/64,1/16]; h2:q=[0,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00011_h2N00001 | h1:q=[3/64,1/16]; h2:q=[1/64,1/32]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000 | h1:q=[0,1/64]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001 | h1:q=[1/64,1/32]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010 | h1:q=[1/32,3/64]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011 | h1:q=[3/64,1/16]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1
rank_or_sidecar: 357
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 354
input_sd5_children_expected: 30
input_sd5_children_processed: 30
input_sd5_digest_sha256: dbeb6454b00005879855883868fe7abed11077c59319a44f435d9a2861f9a4de
input_digest_confirmed_before_outcome_counting: 1
S_23_selected_empty_children: 0
S_15_selected_empty_children: 0
S_15_applicable_children: 0
Hurwitz_empty_children: 24
selector_certified_children: 0
open_face_certified_children: 0
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 6
declared_sd5_children_still_pending: 0
new_sd6_children_expected: 36
new_sd6_children_pending: 36
new_sd6_aggregate_digest_sha256: 64581b8bf2f8135b8ba71d751ddb6e422c903f35c4caf143e185d62ec3aea006
selector_replay_status: no_accepted_selector_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
status_table_digest_sha256: 64c88df7f6acd7e3ca609c5ff5b49d661eb2d009340fc1397f7b34946021d00f
empty_status_digest_sha256: ed9f3934fbfd863c2b09e295e65a5ffa9ed777bc8184dfb656788b57dff6fc77
subdivided_status_digest_sha256: 4409385c684698765ae66cca1b4c114559e37bbbb42a39ad53f762e2503a7b74
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK354_SD5_BATCH_PROCESSED = 30
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 24
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 6
  NEW_SD6_RESTARTABLE_CHILDREN = 36
  DECLARED_SD5_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 30 rank-354
    SD5 subchildren.
  - The 24 Hurwitz-empty children are locally empty by `k2,Delta4<=0` on
    their closed SD5 boxes.
  - The six remaining SD5 children have no accepted selected-empty,
    selector, or open-face certificate in this packet and are replaced by
    finite restartable SD6 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 36 new SD6 children.
  - Continue the larger strict alpha-exterior lane outside this 30-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-354 30 SD5 subchild batch only: every
declared SD5 subchild was Hurwitz empty or replaced by a finite restartable
SD6 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1.md
