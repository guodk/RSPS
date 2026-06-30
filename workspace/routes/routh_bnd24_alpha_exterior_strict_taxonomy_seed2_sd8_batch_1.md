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
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd6_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 700 rank-373 second-taxonomy-seed SD8 restartable
  subchildren recorded in
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md`,
  with expected aggregate digest
  `7efb33410b458446ae0d319c6c067191ab0ae1d44639ac55db28051cf57b264a`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` directed Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md`

No subagents were spawned or resumed. No `proof.tex`, `STATUS.md`, problem
file, sketch artifact, verifier artifact, regulator artifact, synthesis
artifact, existing route packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
4210d3e50842e26003217a2e923e016fc94b59b079c95abacf14abf972647e46  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
23ae986cea71d6aa791a35083b9efb863d8b777902dd767bbed56376a7888009  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md
bcf57e74b0ed4ab7bfa331ee991d6f5f85286f67063933d84a366ba3329ec5e3  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd6_batch_1.md
0297e2da6df831bd13c46d66158578ae65f1f2c2857fe745670f4e2714ef6ea7  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 376
  input_source_rank = 373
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
- Input SD8 universe:
  ```text
  input_seed2_sd8_children_expected: 700
  input_seed2_sd8_children_reconstructed: 700
  input_seed2_sd8_digest_expected_sha256: 7efb33410b458446ae0d319c6c067191ab0ae1d44639ac55db28051cf57b264a
  input_seed2_sd8_digest_observed_sha256: 7efb33410b458446ae0d319c6c067191ab0ae1d44639ac55db28051cf57b264a
  input_seed2_sd8_digest_status: matched_before_counting
  ```
- The canonical SD8 list was reconstructed from the SD8 restart ledger in the
  rank-373 packet. The convention is:
  ```text
  h_jNbits means q_j in [n/2^(len(bits)+1),(n+1)/2^(len(bits)+1)],
  where n is the binary value of bits;
  q_j=(h_j-alpha)/(U_j-alpha) for strict coordinates.
  ```
  This convention was checked by reproducing the published SD7 per-survivor
  child digest
  `d6cf141bc21921822e98b3637961800b933a1da677e79e3fe8c580af7c6c93d9`.
- Raw SD8 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  Lo_j:     0 <= h_j <= H
  Mid_j:    H <= h_j <= G
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD8 internal midpoint faces are assigned to the lower new SD9 child.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier
    closed-face priority convention.

## Exhaustiveness
- Argument:
  - The aggregate SHA-256 digest
    `7efb33410b458446ae0d319c6c067191ab0ae1d44639ac55db28051cf57b264a`
    matched before any outcome was counted.
  - Each of the 700 declared SD8 children was processed exactly once.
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
    selector, active-row, endpoint, infinity, frequency, and margin ledger for
    the survivors was available in the required inputs.
  - No open-face certificate was accepted. The factor ledger rejects simple
    Shape C/factor shortcuts without exact zero-locus or weighted strictness
    data, and no survivor-specific ledger was available here.
  - Every SD8 child not emptied by the directed rows was replaced by a finite
    exact SD9 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 700 rank-373 second-taxonomy-seed SD8
  subchildren. The 3172 new SD9 children are restartable pending children, not
  certified leaves.

## Evidence

### Exact Method
The selected/Hurwitz computations were run as `uv run python -B -u -` using
Python standard-library `fractions.Fraction`. No persistent scratch script was
written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on a 220-step
bisection refinement of the isolating interval for `alpha`; zero was accepted
only for the exact zero representative.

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
The status table is canonical newline-terminated data. Its checksums are:

```text
status_table_digest_sha256: 207baa461546694cebcc66d54841d57740defff6a9e3fe845a5d68287dbc5868
empty_status_digest_sha256: 947059bfefb3cc4e4111ad60fa56661fdf327b18bb7796ee191f7d276c9d769b
subdivided_status_digest_sha256: 4d5ec0218f58ea2300478bc1d8cf810b83888bae46b4ea6b73eed8c896c21220
```

All 338 non-subdivided SD8 children have status `Hurwitz_empty` with
certificate `k2_Delta4_all_bernstein_nonpositive`. No SD8 child has status
`S_23_selected_empty` or `S_15_selected_empty`.

Summary by rank-373 parent index:

| P | processed | S23 | S15app | S15 | Hurwitz | subdivided | SD9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| P01 | 96 | 0 | 96 | 0 | 50 | 46 | 736 |
| P02 | 96 | 0 | 96 | 0 | 69 | 27 | 432 |
| P03 | 32 | 0 | 32 | 0 | 20 | 12 | 192 |
| P04 | 32 | 0 | 32 | 0 | 27 | 5 | 80 |
| P05 | 16 | 0 | 16 | 0 | 15 | 1 | 16 |
| P06 | 48 | 0 | 48 | 0 | 10 | 38 | 304 |
| P07 | 48 | 0 | 48 | 0 | 18 | 30 | 240 |
| P08 | 16 | 0 | 16 | 0 | 10 | 6 | 48 |
| P09 | 16 | 0 | 16 | 0 | 13 | 3 | 24 |
| P10 | 32 | 0 | 32 | 0 | 8 | 24 | 192 |
| P11 | 32 | 0 | 32 | 0 | 16 | 16 | 128 |
| P12 | 16 | 0 | 16 | 0 | 8 | 8 | 64 |
| P13 | 16 | 0 | 16 | 0 | 11 | 5 | 40 |
| P14 | 8 | 0 | 8 | 0 | 7 | 1 | 8 |
| P15 | 40 | 0 | 0 | 0 | 16 | 24 | 192 |
| P16 | 8 | 0 | 0 | 0 | 5 | 3 | 24 |
| P17 | 8 | 0 | 0 | 0 | 6 | 2 | 16 |
| P18 | 16 | 0 | 0 | 0 | 2 | 14 | 56 |
| P19 | 8 | 0 | 0 | 0 | 2 | 6 | 24 |
| P20 | 16 | 0 | 16 | 0 | 0 | 16 | 64 |
| P21 | 16 | 0 | 16 | 0 | 2 | 14 | 56 |
| P22 | 16 | 0 | 16 | 0 | 4 | 12 | 48 |
| P23 | 16 | 0 | 16 | 0 | 4 | 12 | 48 |
| P24 | 12 | 0 | 12 | 0 | 3 | 9 | 36 |
| P25 | 8 | 0 | 8 | 0 | 0 | 8 | 32 |
| P26 | 8 | 0 | 8 | 0 | 1 | 7 | 28 |
| P27 | 8 | 0 | 8 | 0 | 4 | 4 | 16 |
| P28 | 8 | 0 | 8 | 0 | 4 | 4 | 16 |
| P29 | 4 | 0 | 4 | 0 | 3 | 1 | 4 |
| P30 | 4 | 0 | 0 | 0 | 0 | 4 | 8 |
| total | 700 | 0 | 616 | 0 | 338 | 362 | 3172 |

### SD9 Restart Ledger
The `Pxx` parent definitions are exactly those in the rank-373 SD7 packet.
For a row `Rnnn`, first append `sd7_suffix` to the current strict-coordinate
tokens of `Pxx` in increasing strict-coordinate order. Then each listed
`sd8_suffix` gives a subdivided SD8 child; each such SD8 child is replaced by
one SD9 strict-coordinate halving. Canonical SD9 child lines include `q`
fields under the same digest convention.

```text
R | P | sd7_suffix | processed | S15app | Hurwitz | subdivided | SD9 | sd8_suffixes
R001 | P01 | 0000 | 16 | 16 | 2 | 14 | 224 | 0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100,1101
R002 | P01 | 0001 | 16 | 16 | 3 | 13 | 208 | 0000,0001,0010,0011,0100,0101,0110,0111,1000,1001,1010,1011,1100
R003 | P01 | 0010 | 16 | 16 | 10 | 6 | 96 | 0000,0001,0010,0011,1000,1001
R004 | P01 | 0011 | 16 | 16 | 12 | 4 | 64 | 0000,0001,0010,1000
R005 | P01 | 1000 | 16 | 16 | 10 | 6 | 96 | 0000,0001,0010,0011,1000,1001
R006 | P01 | 1001 | 16 | 16 | 13 | 3 | 48 | 0000,0001,0010
R007 | P02 | 0000 | 16 | 16 | 6 | 10 | 160 | 0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R008 | P02 | 0001 | 16 | 16 | 6 | 10 | 160 | 0000,0001,0010,0011,0100,0101,1000,1001,1010,1011
R009 | P02 | 0010 | 16 | 16 | 14 | 2 | 32 | 0000,0001
R010 | P02 | 0011 | 16 | 16 | 14 | 2 | 32 | 0000,0001
R011 | P02 | 1000 | 16 | 16 | 14 | 2 | 32 | 0000,0001
R012 | P02 | 1001 | 16 | 16 | 15 | 1 | 16 | 0000
R013 | P03 | 0000 | 16 | 16 | 10 | 6 | 96 | 0000,0001,0010,0011,1000,1001
R014 | P03 | 0001 | 16 | 16 | 10 | 6 | 96 | 0000,0001,0010,0011,1000,1001
R015 | P04 | 0000 | 16 | 16 | 13 | 3 | 48 | 0000,0001,0010
R016 | P04 | 0001 | 16 | 16 | 14 | 2 | 32 | 0000,0001
R017 | P05 | 0000 | 16 | 16 | 15 | 1 | 16 | 0000
R018 | P06 | 000 | 8 | 8 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R019 | P06 | 001 | 8 | 8 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R020 | P06 | 010 | 8 | 8 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R021 | P06 | 011 | 8 | 8 | 1 | 7 | 56 | 000,001,010,011,100,101,110
R022 | P06 | 100 | 8 | 8 | 4 | 4 | 32 | 000,001,010,011
R023 | P06 | 101 | 8 | 8 | 5 | 3 | 24 | 000,001,010
R024 | P07 | 000 | 8 | 8 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R025 | P07 | 001 | 8 | 8 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R026 | P07 | 010 | 8 | 8 | 2 | 6 | 48 | 000,001,010,011,100,101
R027 | P07 | 011 | 8 | 8 | 3 | 5 | 40 | 000,001,010,011,100
R028 | P07 | 100 | 8 | 8 | 6 | 2 | 16 | 000,001
R029 | P07 | 101 | 8 | 8 | 7 | 1 | 8 | 000
R030 | P08 | 000 | 8 | 8 | 4 | 4 | 32 | 000,001,010,011
R031 | P08 | 001 | 8 | 8 | 6 | 2 | 16 | 000,001
R032 | P09 | 000 | 8 | 8 | 6 | 2 | 16 | 000,001
R033 | P09 | 001 | 8 | 8 | 7 | 1 | 8 | 000
R034 | P10 | 000 | 8 | 8 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R035 | P10 | 001 | 8 | 8 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R036 | P10 | 010 | 8 | 8 | 4 | 4 | 32 | 000,001,010,011
R037 | P10 | 011 | 8 | 8 | 4 | 4 | 32 | 000,001,010,011
R038 | P11 | 000 | 8 | 8 | 2 | 6 | 48 | 000,001,010,011,100,101
R039 | P11 | 001 | 8 | 8 | 2 | 6 | 48 | 000,001,010,011,100,101
R040 | P11 | 010 | 8 | 8 | 6 | 2 | 16 | 000,001
R041 | P11 | 011 | 8 | 8 | 6 | 2 | 16 | 000,001
R042 | P12 | 000 | 8 | 8 | 4 | 4 | 32 | 000,001,010,011
R043 | P12 | 001 | 8 | 8 | 4 | 4 | 32 | 000,001,010,011
R044 | P13 | 000 | 8 | 8 | 5 | 3 | 24 | 000,001,010
R045 | P13 | 001 | 8 | 8 | 6 | 2 | 16 | 000,001
R046 | P14 | 000 | 8 | 8 | 7 | 1 | 8 | 000
R047 | P15 | 000 | 8 | 0 | 0 | 8 | 64 | 000,001,010,011,100,101,110,111
R048 | P15 | 001 | 8 | 0 | 1 | 7 | 56 | 000,001,010,011,100,101,110
R049 | P15 | 010 | 8 | 0 | 7 | 1 | 8 | 000
R050 | P15 | 100 | 8 | 0 | 3 | 5 | 40 | 000,001,010,100,101
R051 | P15 | 101 | 8 | 0 | 5 | 3 | 24 | 000,001,100
R052 | P16 | 000 | 8 | 0 | 5 | 3 | 24 | 000,001,100
R053 | P17 | 000 | 8 | 0 | 6 | 2 | 16 | 000,001
R054 | P18 | 00 | 4 | 0 | 0 | 4 | 16 | 00,01,10,11
R055 | P18 | 01 | 4 | 0 | 0 | 4 | 16 | 00,01,10,11
R056 | P18 | 10 | 4 | 0 | 0 | 4 | 16 | 00,01,10,11
R057 | P18 | 11 | 4 | 0 | 2 | 2 | 8 | 00,01
R058 | P19 | 00 | 4 | 0 | 0 | 4 | 16 | 00,01,10,11
R059 | P19 | 01 | 4 | 0 | 2 | 2 | 8 | 00,01
R060 | P20 | 00 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R061 | P20 | 01 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R062 | P20 | 10 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R063 | P20 | 11 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R064 | P21 | 00 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R065 | P21 | 01 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R066 | P21 | 10 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R067 | P21 | 11 | 4 | 4 | 2 | 2 | 8 | 00,01
R068 | P22 | 00 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R069 | P22 | 01 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R070 | P22 | 10 | 4 | 4 | 2 | 2 | 8 | 00,01
R071 | P22 | 11 | 4 | 4 | 2 | 2 | 8 | 00,01
R072 | P23 | 00 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R073 | P23 | 01 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R074 | P23 | 10 | 4 | 4 | 2 | 2 | 8 | 00,01
R075 | P23 | 11 | 4 | 4 | 2 | 2 | 8 | 00,01
R076 | P24 | 00 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R077 | P24 | 01 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R078 | P24 | 10 | 4 | 4 | 3 | 1 | 4 | 00
R079 | P25 | 00 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R080 | P25 | 01 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R081 | P26 | 00 | 4 | 4 | 0 | 4 | 16 | 00,01,10,11
R082 | P26 | 01 | 4 | 4 | 1 | 3 | 12 | 00,01,10
R083 | P27 | 00 | 4 | 4 | 2 | 2 | 8 | 00,01
R084 | P27 | 01 | 4 | 4 | 2 | 2 | 8 | 00,01
R085 | P28 | 00 | 4 | 4 | 2 | 2 | 8 | 00,01
R086 | P28 | 01 | 4 | 4 | 2 | 2 | 8 | 00,01
R087 | P29 | 00 | 4 | 4 | 3 | 1 | 4 | 00
R088 | P30 | 0 | 2 | 0 | 0 | 2 | 4 | 0,1
R089 | P30 | 1 | 2 | 0 | 0 | 2 | 4 | 0,1
```

Aggregate SD9 digest:

```text
new_sd9_children_expected: 3172
new_sd9_children_pending: 3172
new_sd9_aggregate_digest_sha256: 4b8a3116b69a885613bd9b5a6aa935b30283832fdb1800abd2997186d207ff41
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
it is not a remaining blocker for the declared 700-input batch.

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1
task_rank: 376
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 373
directed_policy_source_rank: 353
input_seed2_sd8_children_expected: 700
input_seed2_sd8_children_processed: 700
input_seed2_sd8_digest_sha256: 7efb33410b458446ae0d319c6c067191ab0ae1d44639ac55db28051cf57b264a
input_seed2_sd8_digest_status: matched_before_counting
S_23_selected_empty_children: 0
S_15_applicable_children: 616
S_15_selected_empty_children: 0
Hurwitz_empty_children: 338
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 362
declared_sd8_children_still_pending: 0
new_sd9_children_expected: 3172
new_sd9_children_pending: 3172
new_sd9_aggregate_digest_sha256: 4b8a3116b69a885613bd9b5a6aa935b30283832fdb1800abd2997186d207ff41
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
selector_stage_blocker: no accepted exact selector or active-row data in required inputs
status_table_digest_sha256: 207baa461546694cebcc66d54841d57740defff6a9e3fe845a5d68287dbc5868
empty_status_digest_sha256: 947059bfefb3cc4e4111ad60fa56661fdf327b18bb7796ee191f7d276c9d769b
subdivided_status_digest_sha256: 4d5ec0218f58ea2300478bc1d8cf810b83888bae46b4ea6b73eed8c896c21220
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK373_SEED2_SD8_BATCH_PROCESSED = 700
  S_23_SELECTED_LEAF_EMPTY = 0
  S_15_APPLICABLE_AFTER_S_23 = 616
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 338
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 362
  NEW_SD9_RESTARTABLE_CHILDREN = 3172
  DECLARED_SD8_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 700 rank-373
    second-taxonomy-seed SD8 subchildren.
  - The 338 Hurwitz-empty SD8 children are locally empty for Hurwitz-open
    selected contributions by sufficient closed-box certificates
    `k2,Delta4<=0`.
  - The remaining 362 SD8 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD9
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 3172 new SD9 children.
  - Continue the larger strict alpha-exterior lane outside this 700-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-373 700 second-taxonomy-seed SD8 subchild
batch only: every declared SD8 subchild was Hurwitz empty or replaced by a
finite restartable SD9 child digest ledger.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md
