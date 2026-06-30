# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `memory.md` was checked in `/home/gdk/guodk/RSPR/workspace` and was absent.
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd6_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 3172 rank-376 second-taxonomy-seed SD9 restartable children recorded in `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md`, with expected aggregate digest `4b8a3116b69a885613bd9b5a6aa935b30283832fdb1800abd2997186d207ff41`.
- Computation artifacts: the route packets above and the non-persistent exact `Q(alpha)` directed Bernstein replay summarized below.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd9_batch_1.md`

No subagents were spawned or resumed. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, verifier artifact, regulator artifact, synthesis artifact, existing route packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
81904fb32d03396fde8e0b9efab9c87276371aecc6b25938f42ceae197c8421c  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
9231f71d1261c5f69f1a27dc0681ff638e4cc716a1bf980c3f86d12c99dbea44  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md
23ae986cea71d6aa791a35083b9efb863d8b777902dd767bbed56376a7888009  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md
bcf57e74b0ed4ab7bfa331ee991d6f5f85286f67063933d84a366ba3329ec5e3  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd6_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 378
  input_source_rank = 376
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
- Input SD9 universe:
  ```text
  input_seed2_sd9_children_expected: 3172
  input_seed2_sd9_children_reconstructed: 3172
  input_seed2_sd9_digest_expected_sha256: 4b8a3116b69a885613bd9b5a6aa935b30283832fdb1800abd2997186d207ff41
  input_seed2_sd9_digest_observed_sha256: 4b8a3116b69a885613bd9b5a6aa935b30283832fdb1800abd2997186d207ff41
  input_seed2_sd9_digest_status: matched_before_counting
  ```
- Digest convention check:
  ```text
  reconstructed_rank376_input_sd8_children: 700
  reconstructed_rank376_input_sd8_digest_sha256: 7efb33410b458446ae0d319c6c067191ab0ae1d44639ac55db28051cf57b264a
  replayed_rank376_sd8_counts: processed=700 S_23=0 S_15_applicable=616 S_15=0 Hurwitz=338 subdivided=362 new_SD9=3172
  ```
- Raw SD9 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD9 strict q intervals have width 1/512 in the near-alpha descendants
  unless inherited wider branches are encoded by the current h_jN... token.
  Lo_j:       0 <= h_j <= H
  Mid_j:      H <= h_j <= G
  Hi0_j:      G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD9 internal midpoint faces are assigned to the lower new SD10 child.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-376 SD9 list was reconstructed from the compressed SD9 restart ledger in `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md`.
  - The aggregate SHA-256 digest `4b8a3116b69a885613bd9b5a6aa935b30283832fdb1800abd2997186d207ff41` matched before any outcome was counted.
  - Each of the 3172 declared SD9 children was processed exactly once.
  - The rank-353 directed row policy was applied before any selector or open-face attempt: first `S_23`, then coordinate-5 `S_15` when applicable, then `k2,Delta4` Hurwitz emptiness.
  - A selected-empty certificate was accepted only when every Bernstein coefficient of the selected row was nonpositive on the closed child box.
  - A Hurwitz-empty certificate was accepted only when every Bernstein coefficient of `k2,Delta4` was nonpositive on the closed child box.
  - No adaptive selector certificate was accepted. No fully replayable exact selector, active-row, endpoint, infinity, frequency, and margin ledger for the survivors was available in the required inputs.
  - No open-face certificate was accepted. The factor ledger rejects simple Shape C/factor shortcuts without exact zero-locus or weighted strictness data, and no survivor-specific ledger was available here.
  - Every SD9 child not emptied by the directed rows was replaced by a finite exact SD10 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 3172 rank-376 second-taxonomy-seed SD9 subchildren. The 19328 new SD10 children are restartable pending children, not certified leaves.

## Evidence

### Exact Method
The selected/Hurwitz computations were run as `uv run python -B -u -` using Python standard-library `fractions.Fraction`. No persistent scratch script was written.

Algebraic coefficients were represented as cubic representatives in `Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating interval for `alpha`; zero was accepted only for the exact zero representative. The initial isolating interval separated every sign used in this replay:

```text
sign_oracle_refinements: 0
sign_oracle_max_refinements_per_sign: 0
sign_cache_entries: 188181
```

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Directed rows used the degree vectors recorded in the rank-353 factor ledger:

```text
S_23 support/degree:        15 / (2,1,2,1,1)
S_15 support/degree:        61 / (2,2,2,2,3)
k2_Delta4 support/degree:   36 / (2,2,2,2,2)
```

### Local Outcomes
The status table is canonical newline-terminated data. It is represented here by checksums and by the restart ledger below.

```text
status_table_digest_sha256: 13df0d914de0ede86c3924fc5d54bcf0ab020f01512fd8258a0210191cdac26c
empty_status_digest_sha256: 5a570069477436d475d2e87d9b6c160827f3daef027a1be88b191f658b28cc64
subdivided_status_digest_sha256: e30c1d671b8f70714d840b65f9016de505732bcee519e00ea245d4231f8796eb
```

All 1243 non-subdivided SD9 children have status `Hurwitz_empty` with certificate `k2_Delta4_all_bernstein_nonpositive`. No SD9 child has status `S_23_selected_empty` or `S_15_selected_empty`.

Summary by rank-376 source row:

| R | P | sd7_suffix | processed | S23 | S15app | S15 | Hurwitz | subdivided | SD10 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R001 | P01 | 0000 | 224 | 0 | 224 | 0 | 68 | 156 | 2496 |
| R002 | P01 | 0001 | 208 | 0 | 208 | 0 | 80 | 128 | 2048 |
| R003 | P01 | 0010 | 96 | 0 | 96 | 0 | 61 | 35 | 560 |
| R004 | P01 | 0011 | 64 | 0 | 64 | 0 | 45 | 19 | 304 |
| R005 | P01 | 1000 | 96 | 0 | 96 | 0 | 68 | 28 | 448 |
| R006 | P01 | 1001 | 48 | 0 | 48 | 0 | 34 | 14 | 224 |
| R007 | P02 | 0000 | 160 | 0 | 160 | 0 | 60 | 100 | 1600 |
| R008 | P02 | 0001 | 160 | 0 | 160 | 0 | 86 | 74 | 1184 |
| R009 | P02 | 0010 | 32 | 0 | 32 | 0 | 22 | 10 | 160 |
| R010 | P02 | 0011 | 32 | 0 | 32 | 0 | 28 | 4 | 64 |
| R011 | P02 | 1000 | 32 | 0 | 32 | 0 | 26 | 6 | 96 |
| R012 | P02 | 1001 | 16 | 0 | 16 | 0 | 14 | 2 | 32 |
| R013 | P03 | 0000 | 96 | 0 | 96 | 0 | 46 | 50 | 800 |
| R014 | P03 | 0001 | 96 | 0 | 96 | 0 | 68 | 28 | 448 |
| R015 | P04 | 0000 | 48 | 0 | 48 | 0 | 34 | 14 | 224 |
| R016 | P04 | 0001 | 32 | 0 | 32 | 0 | 26 | 6 | 96 |
| R017 | P05 | 0000 | 16 | 0 | 16 | 0 | 14 | 2 | 32 |
| R018 | P06 | 000 | 64 | 0 | 64 | 0 | 0 | 64 | 512 |
| R019 | P06 | 001 | 64 | 0 | 64 | 0 | 0 | 64 | 512 |
| R020 | P06 | 010 | 64 | 0 | 64 | 0 | 16 | 48 | 384 |
| R021 | P06 | 011 | 56 | 0 | 56 | 0 | 14 | 42 | 336 |
| R022 | P06 | 100 | 32 | 0 | 32 | 0 | 16 | 16 | 128 |
| R023 | P06 | 101 | 24 | 0 | 24 | 0 | 14 | 10 | 80 |
| R024 | P07 | 000 | 64 | 0 | 64 | 0 | 3 | 61 | 488 |
| R025 | P07 | 001 | 64 | 0 | 64 | 0 | 6 | 58 | 464 |
| R026 | P07 | 010 | 48 | 0 | 48 | 0 | 14 | 34 | 272 |
| R027 | P07 | 011 | 40 | 0 | 40 | 0 | 12 | 28 | 224 |
| R028 | P07 | 100 | 16 | 0 | 16 | 0 | 11 | 5 | 40 |
| R029 | P07 | 101 | 8 | 0 | 8 | 0 | 6 | 2 | 16 |
| R030 | P08 | 000 | 32 | 0 | 32 | 0 | 16 | 16 | 128 |
| R031 | P08 | 001 | 16 | 0 | 16 | 0 | 8 | 8 | 64 |
| R032 | P09 | 000 | 16 | 0 | 16 | 0 | 11 | 5 | 40 |
| R033 | P09 | 001 | 8 | 0 | 8 | 0 | 6 | 2 | 16 |
| R034 | P10 | 000 | 64 | 0 | 64 | 0 | 11 | 53 | 424 |
| R035 | P10 | 001 | 64 | 0 | 64 | 0 | 18 | 46 | 368 |
| R036 | P10 | 010 | 32 | 0 | 32 | 0 | 12 | 20 | 160 |
| R037 | P10 | 011 | 32 | 0 | 32 | 0 | 18 | 14 | 112 |
| R038 | P11 | 000 | 48 | 0 | 48 | 0 | 9 | 39 | 312 |
| R039 | P11 | 001 | 48 | 0 | 48 | 0 | 16 | 32 | 256 |
| R040 | P11 | 010 | 16 | 0 | 16 | 0 | 9 | 7 | 56 |
| R041 | P11 | 011 | 16 | 0 | 16 | 0 | 12 | 4 | 32 |
| R042 | P12 | 000 | 32 | 0 | 32 | 0 | 8 | 24 | 192 |
| R043 | P12 | 001 | 32 | 0 | 32 | 0 | 15 | 17 | 136 |
| R044 | P13 | 000 | 24 | 0 | 24 | 0 | 14 | 10 | 80 |
| R045 | P13 | 001 | 16 | 0 | 16 | 0 | 11 | 5 | 40 |
| R046 | P14 | 000 | 8 | 0 | 8 | 0 | 6 | 2 | 16 |
| R047 | P15 | 000 | 64 | 0 | 0 | 0 | 7 | 57 | 456 |
| R048 | P15 | 001 | 56 | 0 | 0 | 0 | 21 | 35 | 280 |
| R049 | P15 | 010 | 8 | 0 | 0 | 0 | 5 | 3 | 24 |
| R050 | P15 | 100 | 40 | 0 | 0 | 0 | 10 | 30 | 240 |
| R051 | P15 | 101 | 24 | 0 | 0 | 0 | 17 | 7 | 56 |
| R052 | P16 | 000 | 24 | 0 | 0 | 0 | 17 | 7 | 56 |
| R053 | P17 | 000 | 16 | 0 | 0 | 0 | 12 | 4 | 32 |
| R054 | P18 | 00 | 16 | 0 | 0 | 0 | 0 | 16 | 64 |
| R055 | P18 | 01 | 16 | 0 | 0 | 0 | 0 | 16 | 64 |
| R056 | P18 | 10 | 16 | 0 | 0 | 0 | 4 | 12 | 48 |
| R057 | P18 | 11 | 8 | 0 | 0 | 0 | 4 | 4 | 16 |
| R058 | P19 | 00 | 16 | 0 | 0 | 0 | 4 | 12 | 48 |
| R059 | P19 | 01 | 8 | 0 | 0 | 0 | 4 | 4 | 16 |
| R060 | P20 | 00 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R061 | P20 | 01 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R062 | P20 | 10 | 16 | 0 | 16 | 0 | 2 | 14 | 56 |
| R063 | P20 | 11 | 16 | 0 | 16 | 0 | 4 | 12 | 48 |
| R064 | P21 | 00 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R065 | P21 | 01 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R066 | P21 | 10 | 16 | 0 | 16 | 0 | 4 | 12 | 48 |
| R067 | P21 | 11 | 8 | 0 | 8 | 0 | 0 | 8 | 32 |
| R068 | P22 | 00 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R069 | P22 | 01 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R070 | P22 | 10 | 8 | 0 | 8 | 0 | 0 | 8 | 32 |
| R071 | P22 | 11 | 8 | 0 | 8 | 0 | 1 | 7 | 28 |
| R072 | P23 | 00 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R073 | P23 | 01 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R074 | P23 | 10 | 8 | 0 | 8 | 0 | 4 | 4 | 16 |
| R075 | P23 | 11 | 8 | 0 | 8 | 0 | 4 | 4 | 16 |
| R076 | P24 | 00 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R077 | P24 | 01 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| R078 | P24 | 10 | 4 | 0 | 4 | 0 | 3 | 1 | 4 |
| R079 | P25 | 00 | 16 | 0 | 16 | 0 | 1 | 15 | 60 |
| R080 | P25 | 01 | 16 | 0 | 16 | 0 | 4 | 12 | 48 |
| R081 | P26 | 00 | 16 | 0 | 16 | 0 | 4 | 12 | 48 |
| R082 | P26 | 01 | 12 | 0 | 12 | 0 | 3 | 9 | 36 |
| R083 | P27 | 00 | 8 | 0 | 8 | 0 | 0 | 8 | 32 |
| R084 | P27 | 01 | 8 | 0 | 8 | 0 | 1 | 7 | 28 |
| R085 | P28 | 00 | 8 | 0 | 8 | 0 | 4 | 4 | 16 |
| R086 | P28 | 01 | 8 | 0 | 8 | 0 | 4 | 4 | 16 |
| R087 | P29 | 00 | 4 | 0 | 4 | 0 | 3 | 1 | 4 |
| R088 | P30 | 0 | 4 | 0 | 0 | 0 | 0 | 4 | 8 |
| R089 | P30 | 1 | 4 | 0 | 0 | 0 | 0 | 4 | 8 |
| total | - | - | 3172 | 0 | 2852 | 0 | 1243 | 1929 | 19328 |

### SD10 Restart Ledger
The `Pxx` parent definitions are exactly those in the rank-373 SD7 packet. The `R` rows are exactly those in the rank-376 SD8 packet. To reconstruct the SD10 list, append `sd7_suffix` from the `R` row to the `Pxx` strict tokens, then append the `sd8` value below, then append each listed `sd9_suffix`, and finally append all one-bit SD10 strict-coordinate suffixes in increasing strict-coordinate order. Canonical SD10 child lines include `q` fields under the same digest convention as ranks 373 and 376.

```text
new_sd10_children_expected: 19328
new_sd10_children_pending: 19328
new_sd10_aggregate_digest_sha256: 7e28ac3014973ab703cb88aca9652eaf5d7bcedd6e6e77d1463b0c24755d4b61
first_sd10_child: AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000000_h2N000000_h4N000000_h5N000000__SD8__h1N0000000_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h4N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h4N000000000_h5N000000000 | h1:q=[0,1/1024]; h2:q=[0,1/1024]; h4:q=[0,1/1024]; h5:q=[0,1/1024]
last_sd10_child: AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000__SD5__h3N0000__SD6__h3N00000__SD7__h3N000001__SD8__h3N0000011__SD9__h3N00000111__SD10__h3N000001111 | h3:q=[15/1024,1/64]
```

Compact survivor suffix ledger:

```text
R001 sd8=0000 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R001 sd8=0001 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R001 sd8=0010 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R001 sd8=0011 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R001 sd8=0100 survivors=14 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R001 sd8=0101 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R001 sd8=0110 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R001 sd8=0111 survivors=2 sd9_suffixes=0000,0001
R001 sd8=1000 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R001 sd8=1001 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R001 sd8=1010 survivors=12 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,1000,1001,1010,1011,1100
R001 sd8=1011 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R001 sd8=1100 survivors=4 sd9_suffixes=0000,0001,0010,1000
R001 sd8=1101 survivors=2 sd9_suffixes=0000,0001
R002 sd8=0000 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R002 sd8=0001 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R002 sd8=0010 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R002 sd8=0011 survivors=14 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R002 sd8=0100 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R002 sd8=0101 survivors=7 sd9_suffixes=0000,0001,0010,0011,0100,1000,1001
R002 sd8=0110 survivors=2 sd9_suffixes=0000,0001
R002 sd8=0111 survivors=1 sd9_suffixes=0000
R002 sd8=1000 survivors=15 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110
R002 sd8=1001 survivors=14 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R002 sd8=1010 survivors=9 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010
R002 sd8=1011 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R002 sd8=1100 survivors=2 sd9_suffixes=0000,0001
R003 sd8=0000 survivors=13 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100
R003 sd8=0001 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R003 sd8=0010 survivors=5 sd9_suffixes=0000,0001,0010,0011,1000
R003 sd8=0011 survivors=2 sd9_suffixes=0000,0001
R003 sd8=1000 survivors=3 sd9_suffixes=0000,0001,0010
R003 sd8=1001 survivors=2 sd9_suffixes=0000,0001
R004 sd8=0000 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R004 sd8=0001 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R004 sd8=0010 survivors=2 sd9_suffixes=0000,0001
R004 sd8=1000 survivors=1 sd9_suffixes=0000
R005 sd8=0000 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R005 sd8=0001 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R005 sd8=0010 survivors=2 sd9_suffixes=0000,0001
R005 sd8=0011 survivors=2 sd9_suffixes=0000,0001
R005 sd8=1000 survivors=2 sd9_suffixes=0000,0001
R005 sd8=1001 survivors=2 sd9_suffixes=0000,0001
R006 sd8=0000 survivors=7 sd9_suffixes=0000,0001,0010,0011,0100,1000,1001
R006 sd8=0001 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R006 sd8=0010 survivors=1 sd9_suffixes=0000
R007 sd8=0000 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R007 sd8=0001 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R007 sd8=0010 survivors=14 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R007 sd8=0011 survivors=12 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,1000,1001,1010,1011,1100
R007 sd8=0100 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R007 sd8=0101 survivors=4 sd9_suffixes=0000,0001,0010,1000
R007 sd8=1000 survivors=14 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R007 sd8=1001 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R007 sd8=1010 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R007 sd8=1011 survivors=2 sd9_suffixes=0000,0001
R008 sd8=0000 survivors=16 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110,1111
R008 sd8=0001 survivors=15 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101,1110
R008 sd8=0010 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R008 sd8=0011 survivors=9 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010
R008 sd8=0100 survivors=2 sd9_suffixes=0000,0001
R008 sd8=0101 survivors=2 sd9_suffixes=0000,0001
R008 sd8=1000 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R008 sd8=1001 survivors=7 sd9_suffixes=0000,0001,0010,0011,0100,1000,1001
R008 sd8=1010 survivors=2 sd9_suffixes=0000,0001
R008 sd8=1011 survivors=1 sd9_suffixes=0000
R009 sd8=0000 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R009 sd8=0001 survivors=4 sd9_suffixes=0000,0001,0010,1000
R010 sd8=0000 survivors=2 sd9_suffixes=0000,0001
R010 sd8=0001 survivors=2 sd9_suffixes=0000,0001
R011 sd8=0000 survivors=4 sd9_suffixes=0000,0001,0010,1000
R011 sd8=0001 survivors=2 sd9_suffixes=0000,0001
R012 sd8=0000 survivors=2 sd9_suffixes=0000,0001
R013 sd8=0000 survivors=14 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R013 sd8=0001 survivors=14 sd9_suffixes=0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R013 sd8=0010 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R013 sd8=0011 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R013 sd8=1000 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R013 sd8=1001 survivors=4 sd9_suffixes=0000,0001,0010,1000
R014 sd8=0000 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R014 sd8=0001 survivors=10 sd9_suffixes=0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R014 sd8=0010 survivors=2 sd9_suffixes=0000,0001
R014 sd8=0011 survivors=2 sd9_suffixes=0000,0001
R014 sd8=1000 survivors=2 sd9_suffixes=0000,0001
R014 sd8=1001 survivors=2 sd9_suffixes=0000,0001
R015 sd8=0000 survivors=7 sd9_suffixes=0000,0001,0010,0011,0100,1000,1001
R015 sd8=0001 survivors=6 sd9_suffixes=0000,0001,0010,0011,1000,1001
R015 sd8=0010 survivors=1 sd9_suffixes=0000
R016 sd8=0000 survivors=4 sd9_suffixes=0000,0001,0010,1000
R016 sd8=0001 survivors=2 sd9_suffixes=0000,0001
R017 sd8=0000 survivors=2 sd9_suffixes=0000,0001
R018 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R018 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R018 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R018 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R018 sd8=100 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R018 sd8=101 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R018 sd8=110 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R018 sd8=111 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=100 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=101 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=110 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R019 sd8=111 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R020 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R020 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R020 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R020 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R020 sd8=100 survivors=6 sd9_suffixes=000,001,010,011,100,101
R020 sd8=101 survivors=6 sd9_suffixes=000,001,010,011,100,101
R020 sd8=110 survivors=2 sd9_suffixes=000,001
R020 sd8=111 survivors=2 sd9_suffixes=000,001
R021 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R021 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R021 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R021 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R021 sd8=100 survivors=5 sd9_suffixes=000,001,010,011,100
R021 sd8=101 survivors=4 sd9_suffixes=000,001,010,011
R021 sd8=110 survivors=1 sd9_suffixes=000
R022 sd8=000 survivors=6 sd9_suffixes=000,001,010,011,100,101
R022 sd8=001 survivors=6 sd9_suffixes=000,001,010,011,100,101
R022 sd8=010 survivors=2 sd9_suffixes=000,001
R022 sd8=011 survivors=2 sd9_suffixes=000,001
R023 sd8=000 survivors=5 sd9_suffixes=000,001,010,011,100
R023 sd8=001 survivors=4 sd9_suffixes=000,001,010,011
R023 sd8=010 survivors=1 sd9_suffixes=000
R024 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R024 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R024 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R024 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R024 sd8=100 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R024 sd8=101 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R024 sd8=110 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R024 sd8=111 survivors=6 sd9_suffixes=000,001,010,011,100,101
R025 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R025 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R025 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R025 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R025 sd8=100 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R025 sd8=101 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R025 sd8=110 survivors=6 sd9_suffixes=000,001,010,011,100,101
R025 sd8=111 survivors=4 sd9_suffixes=000,001,010,011
R026 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R026 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R026 sd8=010 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R026 sd8=011 survivors=6 sd9_suffixes=000,001,010,011,100,101
R026 sd8=100 survivors=3 sd9_suffixes=000,001,010
R026 sd8=101 survivors=2 sd9_suffixes=000,001
R027 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R027 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R027 sd8=010 survivors=6 sd9_suffixes=000,001,010,011,100,101
R027 sd8=011 survivors=4 sd9_suffixes=000,001,010,011
R027 sd8=100 survivors=2 sd9_suffixes=000,001
R028 sd8=000 survivors=3 sd9_suffixes=000,001,010
R028 sd8=001 survivors=2 sd9_suffixes=000,001
R029 sd8=000 survivors=2 sd9_suffixes=000,001
R030 sd8=000 survivors=6 sd9_suffixes=000,001,010,011,100,101
R030 sd8=001 survivors=6 sd9_suffixes=000,001,010,011,100,101
R030 sd8=010 survivors=2 sd9_suffixes=000,001
R030 sd8=011 survivors=2 sd9_suffixes=000,001
R031 sd8=000 survivors=4 sd9_suffixes=000,001,010,011
R031 sd8=001 survivors=4 sd9_suffixes=000,001,010,011
R032 sd8=000 survivors=3 sd9_suffixes=000,001,010
R032 sd8=001 survivors=2 sd9_suffixes=000,001
R033 sd8=000 survivors=2 sd9_suffixes=000,001
R034 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R034 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R034 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R034 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R034 sd8=100 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R034 sd8=101 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R034 sd8=110 survivors=4 sd9_suffixes=000,001,010,011
R034 sd8=111 survivors=2 sd9_suffixes=000,001
R035 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R035 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R035 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R035 sd8=011 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R035 sd8=100 survivors=6 sd9_suffixes=000,001,010,011,100,101
R035 sd8=101 survivors=5 sd9_suffixes=000,001,010,011,100
R035 sd8=110 survivors=2 sd9_suffixes=000,001
R035 sd8=111 survivors=1 sd9_suffixes=000
R036 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R036 sd8=001 survivors=6 sd9_suffixes=000,001,010,011,100,101
R036 sd8=010 survivors=4 sd9_suffixes=000,001,010,011
R036 sd8=011 survivors=2 sd9_suffixes=000,001
R037 sd8=000 survivors=6 sd9_suffixes=000,001,010,011,100,101
R037 sd8=001 survivors=5 sd9_suffixes=000,001,010,011,100
R037 sd8=010 survivors=2 sd9_suffixes=000,001
R037 sd8=011 survivors=1 sd9_suffixes=000
R038 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R038 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R038 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R038 sd8=011 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R038 sd8=100 survivors=4 sd9_suffixes=000,001,010,011
R038 sd8=101 survivors=4 sd9_suffixes=000,001,010,011
R039 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R039 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R039 sd8=010 survivors=6 sd9_suffixes=000,001,010,011,100,101
R039 sd8=011 survivors=6 sd9_suffixes=000,001,010,011,100,101
R039 sd8=100 survivors=2 sd9_suffixes=000,001
R039 sd8=101 survivors=2 sd9_suffixes=000,001
R040 sd8=000 survivors=4 sd9_suffixes=000,001,010,011
R040 sd8=001 survivors=3 sd9_suffixes=000,001,010
R041 sd8=000 survivors=2 sd9_suffixes=000,001
R041 sd8=001 survivors=2 sd9_suffixes=000,001
R042 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R042 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R042 sd8=010 survivors=4 sd9_suffixes=000,001,010,011
R042 sd8=011 survivors=4 sd9_suffixes=000,001,010,011
R043 sd8=000 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R043 sd8=001 survivors=6 sd9_suffixes=000,001,010,011,100,101
R043 sd8=010 survivors=2 sd9_suffixes=000,001
R043 sd8=011 survivors=2 sd9_suffixes=000,001
R044 sd8=000 survivors=5 sd9_suffixes=000,001,010,011,100
R044 sd8=001 survivors=4 sd9_suffixes=000,001,010,011
R044 sd8=010 survivors=1 sd9_suffixes=000
R045 sd8=000 survivors=3 sd9_suffixes=000,001,010
R045 sd8=001 survivors=2 sd9_suffixes=000,001
R046 sd8=000 survivors=2 sd9_suffixes=000,001
R047 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R047 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R047 sd8=010 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R047 sd8=011 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R047 sd8=100 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R047 sd8=101 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R047 sd8=110 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R047 sd8=111 survivors=3 sd9_suffixes=000,001,100
R048 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R048 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R048 sd8=010 survivors=4 sd9_suffixes=000,001,100,101
R048 sd8=011 survivors=1 sd9_suffixes=000
R048 sd8=100 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R048 sd8=101 survivors=5 sd9_suffixes=000,001,010,100,101
R048 sd8=110 survivors=1 sd9_suffixes=000
R049 sd8=000 survivors=3 sd9_suffixes=000,001,100
R050 sd8=000 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R050 sd8=001 survivors=8 sd9_suffixes=000,001,010,011,100,101,110,111
R050 sd8=010 survivors=3 sd9_suffixes=000,001,100
R050 sd8=100 survivors=7 sd9_suffixes=000,001,010,011,100,101,110
R050 sd8=101 survivors=4 sd9_suffixes=000,001,100,101
R051 sd8=000 survivors=5 sd9_suffixes=000,001,010,100,101
R051 sd8=001 survivors=1 sd9_suffixes=000
R051 sd8=100 survivors=1 sd9_suffixes=000
R052 sd8=000 survivors=5 sd9_suffixes=000,001,010,100,101
R052 sd8=001 survivors=1 sd9_suffixes=000
R052 sd8=100 survivors=1 sd9_suffixes=000
R053 sd8=000 survivors=3 sd9_suffixes=000,001,100
R053 sd8=001 survivors=1 sd9_suffixes=000
R054 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R054 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R054 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R054 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R055 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R055 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R055 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R055 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R056 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R056 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R056 sd8=10 survivors=3 sd9_suffixes=00,01,10
R056 sd8=11 survivors=1 sd9_suffixes=00
R057 sd8=00 survivors=3 sd9_suffixes=00,01,10
R057 sd8=01 survivors=1 sd9_suffixes=00
R058 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R058 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R058 sd8=10 survivors=3 sd9_suffixes=00,01,10
R058 sd8=11 survivors=1 sd9_suffixes=00
R059 sd8=00 survivors=3 sd9_suffixes=00,01,10
R059 sd8=01 survivors=1 sd9_suffixes=00
R060 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R060 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R060 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R060 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R061 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R061 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R061 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R061 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R062 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R062 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R062 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R062 sd8=11 survivors=2 sd9_suffixes=00,01
R063 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R063 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R063 sd8=10 survivors=2 sd9_suffixes=00,01
R063 sd8=11 survivors=2 sd9_suffixes=00,01
R064 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R064 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R064 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R064 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R065 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R065 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R065 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R065 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R066 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R066 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R066 sd8=10 survivors=2 sd9_suffixes=00,01
R066 sd8=11 survivors=2 sd9_suffixes=00,01
R067 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R067 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R068 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R068 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R068 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R068 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R069 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R069 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R069 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R069 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R070 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R070 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R071 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R071 sd8=01 survivors=3 sd9_suffixes=00,01,10
R072 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R072 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R072 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R072 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R073 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R073 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R073 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R073 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R074 sd8=00 survivors=2 sd9_suffixes=00,01
R074 sd8=01 survivors=2 sd9_suffixes=00,01
R075 sd8=00 survivors=2 sd9_suffixes=00,01
R075 sd8=01 survivors=2 sd9_suffixes=00,01
R076 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R076 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R076 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R076 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R077 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R077 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R077 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R077 sd8=11 survivors=4 sd9_suffixes=00,01,10,11
R078 sd8=00 survivors=1 sd9_suffixes=00
R079 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R079 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R079 sd8=10 survivors=4 sd9_suffixes=00,01,10,11
R079 sd8=11 survivors=3 sd9_suffixes=00,01,10
R080 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R080 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R080 sd8=10 survivors=2 sd9_suffixes=00,01
R080 sd8=11 survivors=2 sd9_suffixes=00,01
R081 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R081 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R081 sd8=10 survivors=2 sd9_suffixes=00,01
R081 sd8=11 survivors=2 sd9_suffixes=00,01
R082 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R082 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R082 sd8=10 survivors=1 sd9_suffixes=00
R083 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R083 sd8=01 survivors=4 sd9_suffixes=00,01,10,11
R084 sd8=00 survivors=4 sd9_suffixes=00,01,10,11
R084 sd8=01 survivors=3 sd9_suffixes=00,01,10
R085 sd8=00 survivors=2 sd9_suffixes=00,01
R085 sd8=01 survivors=2 sd9_suffixes=00,01
R086 sd8=00 survivors=2 sd9_suffixes=00,01
R086 sd8=01 survivors=2 sd9_suffixes=00,01
R087 sd8=00 survivors=1 sd9_suffixes=00
R088 sd8=0 survivors=2 sd9_suffixes=0,1
R088 sd8=1 survivors=2 sd9_suffixes=0,1
R089 sd8=0 survivors=2 sd9_suffixes=0,1
R089 sd8=1 survivors=2 sd9_suffixes=0,1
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

This is a local certificate-format limitation only. It is not no-common-`P^5` evidence, not an obstruction, and not an infeasibility certificate. Because each survivor is replaced by a finite restartable child digest ledger above, it is not a remaining blocker for the declared 3172-input batch.

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd9_batch_1
task_rank: 378
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 376
directed_policy_source_rank: 353
input_seed2_sd9_children_expected: 3172
input_seed2_sd9_children_processed: 3172
input_seed2_sd9_digest_sha256: 4b8a3116b69a885613bd9b5a6aa935b30283832fdb1800abd2997186d207ff41
input_seed2_sd9_digest_status: matched_before_counting
S_23_selected_empty_children: 0
S_15_applicable_children: 2852
S_15_selected_empty_children: 0
Hurwitz_empty_children: 1243
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 1929
still_pending: 0
declared_sd9_children_still_pending: 0
new_sd10_children_expected: 19328
new_sd10_children_pending: 19328
new_sd10_aggregate_digest_sha256: 7e28ac3014973ab703cb88aca9652eaf5d7bcedd6e6e77d1463b0c24755d4b61
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
selector_stage_blocker: no accepted exact selector or active-row data in required inputs
status_table_digest_sha256: 13df0d914de0ede86c3924fc5d54bcf0ab020f01512fd8258a0210191cdac26c
empty_status_digest_sha256: 5a570069477436d475d2e87d9b6c160827f3daef027a1be88b191f658b28cc64
subdivided_status_digest_sha256: e30c1d671b8f70714d840b65f9016de505732bcee519e00ea245d4231f8796eb
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK376_SEED2_SD9_BATCH_PROCESSED = 3172
  S_23_SELECTED_LEAF_EMPTY = 0
  S_15_APPLICABLE_AFTER_S_23 = 2852
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 1243
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 1929
  NEW_SD10_RESTARTABLE_CHILDREN = 19328
  DECLARED_SD9_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 3172 rank-376 second-taxonomy-seed SD9 subchildren.
  - The 1243 Hurwitz-empty SD9 children are locally empty for Hurwitz-open selected contributions by sufficient closed-box certificates `k2,Delta4<=0`.
  - The remaining 1929 SD9 children have no accepted selector or open-face certificate in this packet and are replaced by finite restartable SD10 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 19328 new SD10 children.
  - Continue the larger strict alpha-exterior lane outside this 3172-subchild batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the global atlas, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-376 3172 second-taxonomy-seed SD9 subchild batch only: every declared SD9 subchild was Hurwitz empty or replaced by a finite restartable SD10 child digest ledger.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd9_batch_1.md
