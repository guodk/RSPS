# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 36 rank-357 SD6 subchildren with aggregate digest
  `64581b8bf2f8135b8ba71d751ddb6e422c903f35c4caf143e185d62ec3aea006`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein replay described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_sd6_subchildren_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator/synthesis artifact, existing route
packet, or sidecar output was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
5175df18b89fe2b74eb0fd8bd29c5a54d7be4dfc7e0151eb10dfd8ba79443e1c  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
c2a829914dfc16e3a63ecf1a3f857536574b471fb2a0a5780efa0e79c4e7dab1  routes/routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1.md
b306c01a734972678e30f7808053cef781ade3dfdd2cfa7c522344468322248a  routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md
d4ac72234f309d4187fed94b70bcc12d278f4ac06c2d795d1b32ce947e0dac1d  routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 360
  input_source_rank = 357
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD6 subchildren:
  ```text
  input_sd6_children_expected: 36
  input_sd6_children_reconstructed: 36
  input_sd6_digest_sha256: 64581b8bf2f8135b8ba71d751ddb6e422c903f35c4caf143e185d62ec3aea006
  input_sd6_digest_status: matched_rank357_before_counting
  ```
- Raw SD6 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N00000_j: closed q_j in [0,1/64], raw 0 < q_j <= 1/64
  N00001_j: closed q_j in [1/64,1/32], raw 1/64 < q_j <= 1/32
  N00010_j: closed q_j in [1/32,3/64], raw 1/32 < q_j <= 3/64
  N00011_j: closed q_j in [3/64,1/16], raw 3/64 < q_j <= 1/16
  Lo_j: 0 <= h_j <= H
  Hi0_j: G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD6 internal split faces are assigned to the lower child.
  - Complement band faces retain the prior closed-face priority convention.

## Exhaustiveness
- Argument:
  - The 36 SD6 child rows were read from
    `routes/routh_bnd24_alpha_exterior_strict_sd5_subchildren_batch_1.md`,
    and their newline-terminated SHA-256 digest matched the expected digest
    before any outcome count was made.
  - Each SD6 child was processed exactly once.
  - The directed rank-353 row policy was applied in order:
    `S_23` Bernstein selected-empty first, then coordinate-5 `S_15` where
    applicable, then `k2,Delta4` Hurwitz emptiness.
  - No coordinate-5 strict child occurs in this rank-357 SD6 universe, so
    `S_15` was not applicable to any processed child.
  - No adaptive `Q(alpha)` selector or open-face Shape C certificate is
    accepted in this packet. The ten children surviving the directed
    selected/Hurwitz rows are replaced by finite exact SD7 strict-coordinate
    subdivisions with checksums.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 36 SD6 subchildren.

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

The `S_23` row did not empty any SD6 child. All 26 accepted empty children
below are Hurwitz-empty by `k2,Delta4` with all 243 Bernstein coefficients
strictly negative.

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are:

```text
status_table_digest_sha256: dbd630c81eceb883b32c0918cb69d054b672897b698c8476555e3fbcd22582ea
empty_status_digest_sha256: 683cabc4f434e91160dfcfd2b874384fbaa2674e8984cb150691449f1b5cf87b
subdivided_status_digest_sha256: ab61aba893e0d4a5fddc721af79cd47467ec29c307d19eae603548e1fdc46fcd
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000 | status=subdivided | cert=SD7_strict_coordinate_halving | children=16 | child_digest=d3e0a8bee0843dc0195e8e2ef6d0834619d7cfbe3f2da98271458cbbeaf50a0b
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00001_h4N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00001_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00000_h4N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00000_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00001_h4N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00001_h3N00001_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00000_h4N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00000_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00001_h4N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00000_h3N00001_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00000_h4N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00000_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00001_h4N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00001_h2N00001_h3N00001_h4N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000 | status=subdivided | cert=SD7_strict_coordinate_halving | children=8 | child_digest=f62cfd1502118c4b6c808ad56598f9436682b4aa2c029ceab7c4af69cbed9520
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00001_h3N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00001_h3N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00000_h3N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00000_h3N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00001_h3N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00001_h2N00001_h3N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000 | status=subdivided | cert=SD7_strict_coordinate_halving | children=4 | child_digest=4172a3abd63ecf4940b038b51ee5280d672ecdf4022c3e53c7aef3b6ba37741a
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001 | status=subdivided | cert=SD7_strict_coordinate_halving | children=4 | child_digest=6a5f1f1510ec8c09bb92e5329ddc4c51191e51c359bc3b56bf60faf4a81f785c
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000 | status=subdivided | cert=SD7_strict_coordinate_halving | children=4 | child_digest=e3d7441a1dbe4c47c25333abe5935c1fdeb09bf125ace0d78d85a11368300d7c
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000 | status=subdivided | cert=SD7_strict_coordinate_halving | children=4 | child_digest=9197ba5485e987011215d4eb94f4280545dc5632659545f318fe317ad70d65b4
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00011_h2N00000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00011_h2N00001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000 | status=subdivided | cert=SD7_strict_coordinate_halving | children=2 | child_digest=ff4e9fbedab886ebf6ab2b0cc509c36ede03793754fc0c5df7bd72e64670b0a3
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001 | status=subdivided | cert=SD7_strict_coordinate_halving | children=2 | child_digest=7c10243aede0d4e54d23ab2a5b59dcab8ad5806d4a5ccfdceafe12c5a60e01b2
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010 | status=subdivided | cert=SD7_strict_coordinate_halving | children=2 | child_digest=f1cc3f1bfa937f5d44e47696c065afdc0b3aa042dd3389a7a48e7928fed6c043
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011 | status=subdivided | cert=SD7_strict_coordinate_halving | children=2 | child_digest=8a0dd6be5baa6cccd43ff8c9c462440f9b00ea1849788bb30f67de169f57af21
```

Summary by parent:

| parent | SD6 children | `S_23` selected-empty | `S_15` selected-empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD7 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1234__...__SD5__h1N0000_h2N0000_h3N0000_h4N0000` | 16 | 0 | 0 | 15 | 0 | 0 | 1 | 16 |
| `AX_123__...__SD5__h1N0000_h2N0000_h3N0000` | 8 | 0 | 0 | 7 | 0 | 0 | 1 | 8 |
| `AX_12__...__SD5 branch survivors` | 8 | 0 | 0 | 4 | 0 | 0 | 4 | 16 |
| `AX_1__...__SD5 branch survivors` | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 8 |
| total | 36 | 0 | 0 | 26 | 0 | 0 | 10 | 48 |

Surviving-row diagnostics for the ten subdivided SD6 children:

```text
h1N00000_h2N00000_h3N00000_h4N00000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=236/0/7
h1N00000_h2N00000_h3N00000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=228/0/15
h1N00000_h2N00000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=83/0/160
h1N00000_h2N00001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=227/0/16
h1N00001_h2N00000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=172/0/71
h1N00010_h2N00000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=233/0/10
h1N00000: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=0/0/243
h1N00001: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=6/0/237
h1N00010: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=132/0/111
h1N00011: S_23 neg/zero/pos=0/0/72; k2_Delta4 neg/zero/pos=238/0/5
```

These diagnostics are not nonexistence evidence for an SPR numerator. They
only explain why this packet uses finite subdivision for these ten local
children.

### SD7 Restart List
For each subdivided SD6 child, every strict coordinate interval was split once
at its rational midpoint. Internal split faces are assigned to the lower child.

Canonical SD7 lines are newline-terminated. The aggregate digest is:

```text
new_sd7_children_expected: 48
new_sd7_aggregate_digest_sha256: 4ff0916d046e7e356d65e85bfb69b10445d885ed5418c4252c771e5049ec7837
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000 | h1:q=[0,1/128]; h2:q=[0,1/128]; h3:q=[0,1/128]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000001 | h1:q=[0,1/128]; h2:q=[0,1/128]; h3:q=[0,1/128]; h4:q=[1/128,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000001_h4N000000 | h1:q=[0,1/128]; h2:q=[0,1/128]; h3:q=[1/128,1/64]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000001_h4N000001 | h1:q=[0,1/128]; h2:q=[0,1/128]; h3:q=[1/128,1/64]; h4:q=[1/128,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000000_h4N000000 | h1:q=[0,1/128]; h2:q=[1/128,1/64]; h3:q=[0,1/128]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000000_h4N000001 | h1:q=[0,1/128]; h2:q=[1/128,1/64]; h3:q=[0,1/128]; h4:q=[1/128,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000001_h4N000000 | h1:q=[0,1/128]; h2:q=[1/128,1/64]; h3:q=[1/128,1/64]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000001_h3N000001_h4N000001 | h1:q=[0,1/128]; h2:q=[1/128,1/64]; h3:q=[1/128,1/64]; h4:q=[1/128,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000000 | h1:q=[1/128,1/64]; h2:q=[0,1/128]; h3:q=[0,1/128]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000000_h4N000001 | h1:q=[1/128,1/64]; h2:q=[0,1/128]; h3:q=[0,1/128]; h4:q=[1/128,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000001_h4N000000 | h1:q=[1/128,1/64]; h2:q=[0,1/128]; h3:q=[1/128,1/64]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000000_h3N000001_h4N000001 | h1:q=[1/128,1/64]; h2:q=[0,1/128]; h3:q=[1/128,1/64]; h4:q=[1/128,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000000_h4N000000 | h1:q=[1/128,1/64]; h2:q=[1/128,1/64]; h3:q=[0,1/128]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000000_h4N000001 | h1:q=[1/128,1/64]; h2:q=[1/128,1/64]; h3:q=[0,1/128]; h4:q=[1/128,1/64]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000001_h4N000000 | h1:q=[1/128,1/64]; h2:q=[1/128,1/64]; h3:q=[1/128,1/64]; h4:q=[0,1/128]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000001_h2N000001_h3N000001_h4N000001 | h1:q=[1/128,1/64]; h2:q=[1/128,1/64]; h3:q=[1/128,1/64]; h4:q=[1/128,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000000 | h1:q=[0,1/128]; h2:q=[0,1/128]; h3:q=[0,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000000_h3N000001 | h1:q=[0,1/128]; h2:q=[0,1/128]; h3:q=[1/128,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000001_h3N000000 | h1:q=[0,1/128]; h2:q=[1/128,1/64]; h3:q=[0,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000000_h2N000001_h3N000001 | h1:q=[0,1/128]; h2:q=[1/128,1/64]; h3:q=[1/128,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000000 | h1:q=[1/128,1/64]; h2:q=[0,1/128]; h3:q=[0,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000000_h3N000001 | h1:q=[1/128,1/64]; h2:q=[0,1/128]; h3:q=[1/128,1/64]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000001_h3N000000 | h1:q=[1/128,1/64]; h2:q=[1/128,1/64]; h3:q=[0,1/128]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000__SD6__h1N00000_h2N00000_h3N00000__SD7__h1N000001_h2N000001_h3N000001 | h1:q=[1/128,1/64]; h2:q=[1/128,1/64]; h3:q=[1/128,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000000 | h1:q=[0,1/128]; h2:q=[0,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000000_h2N000001 | h1:q=[0,1/128]; h2:q=[1/128,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000000 | h1:q=[1/128,1/64]; h2:q=[0,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00000__SD7__h1N000001_h2N000001 | h1:q=[1/128,1/64]; h2:q=[1/128,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000010 | h1:q=[0,1/128]; h2:q=[1/64,3/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000000_h2N000011 | h1:q=[0,1/128]; h2:q=[3/128,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000010 | h1:q=[1/128,1/64]; h2:q=[1/64,3/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00000_h2N00001__SD7__h1N000001_h2N000011 | h1:q=[1/128,1/64]; h2:q=[3/128,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000000 | h1:q=[1/64,3/128]; h2:q=[0,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000010_h2N000001 | h1:q=[1/64,3/128]; h2:q=[1/128,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000000 | h1:q=[3/128,1/32]; h2:q=[0,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000__SD6__h1N00001_h2N00000__SD7__h1N000011_h2N000001 | h1:q=[3/128,1/32]; h2:q=[1/128,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000000 | h1:q=[1/32,5/128]; h2:q=[0,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000100_h2N000001 | h1:q=[1/32,5/128]; h2:q=[1/128,1/64]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000101_h2N000000 | h1:q=[5/128,3/64]; h2:q=[0,1/128]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000__SD6__h1N00010_h2N00000__SD7__h1N000101_h2N000001 | h1:q=[5/128,3/64]; h2:q=[1/128,1/64]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000000 | h1:q=[0,1/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00000__SD7__h1N000001 | h1:q=[1/128,1/64]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000010 | h1:q=[1/64,3/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000__SD6__h1N00001__SD7__h1N000011 | h1:q=[3/128,1/32]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000100 | h1:q=[1/32,5/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00010__SD7__h1N000101 | h1:q=[5/128,3/64]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000110 | h1:q=[3/64,7/128]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000111 | h1:q=[7/128,1/16]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd6_subchildren_batch_1
rank_or_sidecar: 360
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 357
input_sd6_children_expected: 36
input_sd6_children_processed: 36
input_sd6_digest_sha256: 64581b8bf2f8135b8ba71d751ddb6e422c903f35c4caf143e185d62ec3aea006
input_digest_confirmed_before_outcome_counting: 1
S_23_selected_empty_children: 0
S_15_selected_empty_children: 0
S_15_applicable_children: 0
Hurwitz_empty_children: 26
selector_certified_children: 0
open_face_certified_children: 0
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 10
declared_sd6_children_still_pending: 0
new_sd7_children_expected: 48
new_sd7_children_pending: 48
new_sd7_aggregate_digest_sha256: 4ff0916d046e7e356d65e85bfb69b10445d885ed5418c4252c771e5049ec7837
selector_replay_status: no_accepted_selector_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
status_table_digest_sha256: dbd630c81eceb883b32c0918cb69d054b672897b698c8476555e3fbcd22582ea
empty_status_digest_sha256: 683cabc4f434e91160dfcfd2b874384fbaa2674e8984cb150691449f1b5cf87b
subdivided_status_digest_sha256: ab61aba893e0d4a5fddc721af79cd47467ec29c307d19eae603548e1fdc46fcd
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK357_SD6_BATCH_PROCESSED = 36
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 26
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 10
  NEW_SD7_RESTARTABLE_CHILDREN = 48
  DECLARED_SD6_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 36 rank-357
    SD6 subchildren.
  - The 26 Hurwitz-empty children are locally empty by `k2,Delta4<=0` on
    their closed SD6 boxes.
  - The ten remaining SD6 children have no accepted selected-empty, selector,
    or open-face certificate in this packet and are replaced by finite
    restartable SD7 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 48 new SD7 children.
  - Continue the larger strict alpha-exterior lane outside this 36-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-357 36 SD6 subchild batch only: every
declared SD6 subchild was Hurwitz empty or replaced by a finite restartable
SD7 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd6_subchildren_batch_1.md
