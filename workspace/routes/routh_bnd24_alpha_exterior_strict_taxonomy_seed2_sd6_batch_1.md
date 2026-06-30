# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md` (the assigned workspace root has no `memory.md`)
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 114 rank-369 second-taxonomy-seed SD6 restartable
  subchildren with expected aggregate digest
  `a9c057b1c01b00df2d8b3b6a4efc06f0fd3e7b2c2b0b25bb8a1a0f923d16d895`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` directed Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd6_batch_1.md`

No subagents were spawned or resumed. No `proof.tex`, `STATUS.md`, problem
file, sketch artifact, verifier artifact, regulator artifact, synthesis
artifact, existing route packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
8961b33257f6cb564fc85f88a3c841ae156303ac302fac4b47bb79d9f9ced7cd  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
0297e2da6df831bd13c46d66158578ae65f1f2c2857fe745670f4e2714ef6ea7  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md
45d066069da99014029d6215dbb19280dd257f511778b63cf781030e2796c2ac  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md
ca366f0f16f4c8e17b4abc6217c48d3c9770da275fdace6764735a66b99e2013  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 372
  input_source_rank = 369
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
- Input SD6 universe:
  ```text
  input_seed2_sd6_children_expected: 114
  input_seed2_sd6_children_observed: 114
  input_seed2_sd6_digest_expected_sha256: a9c057b1c01b00df2d8b3b6a4efc06f0fd3e7b2c2b0b25bb8a1a0f923d16d895
  input_seed2_sd6_digest_observed_sha256: a9c057b1c01b00df2d8b3b6a4efc06f0fd3e7b2c2b0b25bb8a1a0f923d16d895
  input_seed2_sd6_digest_status: matched_before_counting
  ```
- The 114 SD6 children are exactly the rank-369 restartable children under the
  15 SD5 survivors recorded in
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md`.
- Raw SD6 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD6 strict q intervals have width 1/64 in the near-alpha branches, with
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
  - SD6 internal midpoint faces are assigned to the lower new SD7 child.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier
    closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-369 SD6 list was reconstructed from the SD6 subdivision
    digest ledger in
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd5_batch_1.md`.
  - The aggregate SHA-256 digest
    `a9c057b1c01b00df2d8b3b6a4efc06f0fd3e7b2c2b0b25bb8a1a0f923d16d895`
    matched before any outcome was counted.
  - The replay code was sanity-checked against the prior restart-list digest
    convention by using the last current-depth `h_jN...` token for each
    strict coordinate; this reproduces the parent packet per-survivor child
    digests before processing this batch.
  - Each of the 114 declared SD6 children was processed exactly once.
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
  - Every SD6 child not emptied by the directed rows was replaced by a finite
    exact SD7 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 114 rank-369 second-taxonomy-seed SD6
  subchildren. The 226 new SD7 children are restartable pending children, not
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

The replay row supports and degree vectors were:

```text
S_23 support/degree:        15 / (2,1,2,1,1)
S_15 support/degree:        61 / (2,2,2,2,3)
k2_Delta4 support/degree:   36 / (2,2,2,2,2)
```

### Local Outcomes
The status table is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: e46bdcd7f24e995e9243c065d78ecfbd2ef34023a20ac9bbab12750cfe73d5fd
empty_status_digest_sha256: 085465bde4e452d80f30ac7d4ba1666f0a36d9d5ffd8f556269642efe052945e
subdivided_status_digest_sha256: dd3e8e6a0005535f1198e768166341a5c5fd19bf8717f69abe3a83248a0940bd
```

```text
All 84 non-subdivided SD6 children have status=Hurwitz_empty with
cert=k2_Delta4_all_bernstein_nonpositive.
No SD6 child has status=S_23_selected_empty.
No SD6 child has status=S_15_selected_empty.
```

Summary by SD5 parent:

| parent | SD6 children | S_23 empty | S_15 applicable | S_15 empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD7 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000` | 16 | 0 | 16 | 0 | 14 | 0 | 0 | 2 | 32 |
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0001` | 16 | 0 | 16 | 0 | 14 | 0 | 0 | 2 | 32 |
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0000_h4N0000_h5N0010` | 16 | 0 | 16 | 0 | 15 | 0 | 0 | 1 | 16 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0000` | 8 | 0 | 8 | 0 | 4 | 0 | 0 | 4 | 32 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001` | 8 | 0 | 8 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0010` | 8 | 0 | 8 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0011` | 8 | 0 | 8 | 0 | 7 | 0 | 0 | 1 | 8 |
| `AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0000_h4N0000` | 8 | 0 | 0 | 0 | 5 | 0 | 0 | 3 | 24 |
| `AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0000_h4N0000` | 4 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0000` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0001` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0010` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0011` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0000_h5N0100` | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 2 | 8 |
| `AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000__SD5__h3N0000` | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |
| total | 114 | 0 | 100 | 0 | 84 | 0 | 0 | 30 | 226 |

### SD7 Subdivision Digest Ledger
For each subdivided SD6 child, every strict coordinate interval is split once
at its midpoint. The internal midpoint face is assigned to the lower child.
The child id is obtained by appending `__SD7__` and appending one new bit to
each strict-coordinate `hN...` token in increasing coordinate order.
Canonical child lines are newline-terminated.

Aggregate digest:

```text
new_sd7_children_expected: 226
new_sd7_aggregate_digest_sha256: be0e3bd53a46e0156e13c48348eaee6a11c45a21c91ba6c8c9cf8b5eb45cab2a
```

Per-survivor subdivision rows record directed-row Bernstein sign counts as
`negative/zero/positive`.

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000 | children=16 | child_digest=d6cf141bc21921822e98b3637961800b933a1da677e79e3fe8c580af7c6c93d9 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:224/0/19
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00001 | children=16 | child_digest=2d33e05e43c05b742663934e6fbc8a92b0f4965f8e0920a0e37054cc1055a7b6 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:230/0/13
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0001__SD6__h1N00000_h2N00000_h4N00000_h5N00010 | children=16 | child_digest=84fdf772d46a9819044906115dfa43809d8f1a5d5b5e17ee76bf6677efd678e3 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:236/0/7
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0001__SD6__h1N00000_h2N00000_h4N00000_h5N00011 | children=16 | child_digest=0fcc01b929dcf2e0bd75a7b2e264ff939e8769ad743af13610152f612c6a6882 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:239/0/4
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0000_h4N0000_h5N0010__SD6__h1N00000_h2N00000_h4N00000_h5N00100 | children=16 | child_digest=c76188f9db377705e8b25588330fa185b429c432b2a064a8ddffb4a5d6a58aba | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:242/0/1
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0000__SD6__h2N00000_h4N00000_h5N00000 | children=8 | child_digest=7714afe3b027877a19f9967def1ef505837868b39393b57658b67096505c64f7 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:180/0/63
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0000__SD6__h2N00000_h4N00000_h5N00001 | children=8 | child_digest=6215eac20ef8adb3d8c99296fc3aa1d6285b79486e743a9139476dfa3583416d | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:197/0/46
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0000__SD6__h2N00000_h4N00001_h5N00000 | children=8 | child_digest=4c6a609e7ebb88cfa9fc5f4a0855ad4fa1c7dce453db364d531e3a97e57e125f | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:236/0/7
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0000__SD6__h2N00000_h4N00001_h5N00001 | children=8 | child_digest=94bf650291002f038863b10779c4d6f59bf713571cf3240813d5b235c3cec9e6 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:241/0/2
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010 | children=8 | child_digest=e6eca8996a2cbfaa031e999227ab71803d2f03ad37491977af60a0d991c6b8e5 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:211/0/32
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00011 | children=8 | child_digest=8c12bd45ba1456cbb92f7cc45631aac7f0b5cdba9b8e844874a3668f7af21b5e | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:221/0/22
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0010__SD6__h2N00000_h4N00000_h5N00100 | children=8 | child_digest=1d821949477fe050118c0ae371f4b7f0a8b23b23ae74a5c622902d96f6dc261e | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:231/0/12
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0010__SD6__h2N00000_h4N00000_h5N00101 | children=8 | child_digest=c3e12a9a0bc4edc965d1f6f1643c399ffb4f9aa4c5a339e42c5a26bb13017a0b | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:238/0/5
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0011__SD6__h2N00000_h4N00000_h5N00110 | children=8 | child_digest=34efb0875030bbc808616731e226cfabe16fe83fef33b6b69bd7fc3a5cea8f5a | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:242/0/1
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0000_h4N0000__SD6__h1N00000_h3N00000_h4N00000 | children=8 | child_digest=33ad36017c2591b9d875997ff786b6cfc4a05e43a51cbba164e98606f58b1f5b | rows=S_23:0/0/72;S_15:not_applicable;k2_Delta4:207/0/36
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0000_h4N0000__SD6__h1N00000_h3N00000_h4N00001 | children=8 | child_digest=83a9167c0ab3a0021d9a1f3001b70cd99ba2176a6a9f7df537d76f424d7e546b | rows=S_23:0/0/72;S_15:not_applicable;k2_Delta4:240/0/3
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0000_h4N0000__SD6__h1N00001_h3N00000_h4N00000 | children=8 | child_digest=447f997ed63f6320d9b7e0af826a385121512250418dbf7d9b110e218f2fd948 | rows=S_23:0/0/72;S_15:not_applicable;k2_Delta4:240/0/3
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0000_h4N0000__SD6__h2N00000_h4N00000 | children=4 | child_digest=d82da3ccace0d206199be0621c9c619ae758ae5127323f3025ebed9daf68b0f6 | rows=S_23:0/0/72;S_15:not_applicable;k2_Delta4:132/0/111
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0000_h4N0000__SD6__h2N00000_h4N00001 | children=4 | child_digest=c385755adfa02bc8a34fa845879cc7d107e4ca067f4e74193e93681d604ceae3 | rows=S_23:0/0/72;S_15:not_applicable;k2_Delta4:210/0/33
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0000__SD6__h3N00000_h5N00000 | children=4 | child_digest=3f0cadd8de0d2b89e96125571eeb13abce31698f5c36be01bafc703628eed578 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:104/0/139
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0000__SD6__h3N00000_h5N00001 | children=4 | child_digest=3fccbcfffdbd83e710e7c73d32803dc11bd27e4b8d1fe30418617a774aca1a68 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:124/0/119
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0001__SD6__h3N00000_h5N00010 | children=4 | child_digest=a36b8f470912b836f15690e7bd2a51c79c6e18ff14d66d7a7c7c9fb5d5208bca | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:144/0/99
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0001__SD6__h3N00000_h5N00011 | children=4 | child_digest=49fac3531cc1082c425957ecb780b841268f0f87a33d6b09aebaf9526aa59e3d | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:157/0/86
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0010__SD6__h3N00000_h5N00100 | children=4 | child_digest=ad7df45d8a4844c48badbc179e55285a19e2638cdb7c84781dabdbfa24cae1a7 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:167/0/76
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0010__SD6__h3N00000_h5N00101 | children=4 | child_digest=440e6e564e159eb7ba86f02dd176e8791dc88846146bc92b53a0477fa5aa0903 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:183/0/60
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0011__SD6__h3N00000_h5N00110 | children=4 | child_digest=11a13e75d584ab125739b42fd9ac3e2da43cf1034293bc0868af5fcf7032591d | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:204/0/39
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0011__SD6__h3N00000_h5N00111 | children=4 | child_digest=0109946c3e47d17c0227df582cd46b70c2c3925e57b6acf020829b37108f0ded | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:225/0/18
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0000_h5N0100__SD6__h3N00000_h5N01000 | children=4 | child_digest=b54ae9f0908f2c5eb4941864e7e25044d50c72ac2714340f6b9cde04d6eb0092 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:237/0/6
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0000_h5N0100__SD6__h3N00000_h5N01001 | children=4 | child_digest=805b8e75a3a4c7154a68864e5930426b8b7aa43df7fd60c684a8c254513be8c3 | rows=S_23:0/0/72;S_15:0/0/324;k2_Delta4:242/0/1
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000__SD5__h3N0000__SD6__h3N00000 | children=2 | child_digest=cdf6bfdc7dd0a02c88c09cecdbd97d6688cbeebaf49defc85e11f32d1dd815c6 | rows=S_23:0/0/72;S_15:not_applicable;k2_Delta4:93/0/150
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
it is not a remaining blocker for the declared 114-input batch.

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd6_batch_1
task_rank: 372
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 369
directed_policy_source_rank: 353
input_seed2_sd6_children_expected: 114
input_seed2_sd6_children_processed: 114
input_seed2_sd6_digest_sha256: a9c057b1c01b00df2d8b3b6a4efc06f0fd3e7b2c2b0b25bb8a1a0f923d16d895
input_seed2_sd6_digest_status: matched_before_counting
S_23_selected_empty_children: 0
S_15_applicable_children: 100
S_15_selected_empty_children: 0
Hurwitz_empty_children: 84
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 30
declared_sd6_children_still_pending: 0
new_sd7_children_expected: 226
new_sd7_children_pending: 226
new_sd7_aggregate_digest_sha256: be0e3bd53a46e0156e13c48348eaee6a11c45a21c91ba6c8c9cf8b5eb45cab2a
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
selector_stage_blocker: no accepted exact selector or active-row data in required inputs
status_table_digest_sha256: e46bdcd7f24e995e9243c065d78ecfbd2ef34023a20ac9bbab12750cfe73d5fd
empty_status_digest_sha256: 085465bde4e452d80f30ac7d4ba1666f0a36d9d5ffd8f556269642efe052945e
subdivided_status_digest_sha256: dd3e8e6a0005535f1198e768166341a5c5fd19bf8717f69abe3a83248a0940bd
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK369_SEED2_SD6_BATCH_PROCESSED = 114
  S_23_SELECTED_LEAF_EMPTY = 0
  S_15_APPLICABLE_AFTER_S_23 = 100
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 84
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 30
  NEW_SD7_RESTARTABLE_CHILDREN = 226
  DECLARED_SD6_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 114 rank-369
    second-taxonomy-seed SD6 subchildren.
  - The 84 Hurwitz-empty SD6 children are locally empty for Hurwitz-open
    selected contributions by sufficient closed-box certificates
    `k2,Delta4<=0`.
  - The remaining 30 SD6 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD7
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 226 new SD7 children.
  - Continue the larger strict alpha-exterior lane outside this 114-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-369 114 second-taxonomy-seed SD6 subchild
batch only: every declared SD6 subchild was Hurwitz empty or replaced by a
finite restartable SD7 child digest ledger.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd6_batch_1.md
