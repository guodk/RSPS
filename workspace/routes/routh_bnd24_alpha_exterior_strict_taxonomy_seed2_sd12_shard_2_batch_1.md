# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_manifest_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd11_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd10_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/computation_spr5_encoding_1.md`
- `memory.md` in `/home/gdk/guodk/RSPR/workspace` was checked and was absent.
- `/home/gdk/guodk/project/InformalProver/memory.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: rank-387 second-taxonomy-seed SD12 shard 2 stream, global lines `1000001-2000000`, declared digest `6df72b31586e2691385a4bb4ffd291382cb4c74c8e86ff7eab57371f067ea153`.
- Computation artifacts: the rank-387 manifest convention, rank-384 compact SD12 survivor ledger, rank-373 `Pxx` parent definitions, rank-376 `R` rows, and the non-persistent exact rational interval row replay summarized below.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_2_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, existing route packet, verifier/regulator/synthesis packet, or non-assigned sidecar was edited. This packet is local, non-terminal computation evidence only.

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 389
  source_manifest_rank = 387
  source_packet_rank = 384
  input_source_rank = 382
  directed_row_policy_source_rank = 353
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  alpha_interval_refinement_steps_for_interval_replay = 220
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Assigned shard:
  ```text
  shard_id: 2
  processed_line_ranges: 1000001-2000000
  input_count: 1000000
  assigned_shard_count_expected: 1000000
  assigned_shard_count_reconstructed: 1000000
  assigned_shard_digest_expected: 6df72b31586e2691385a4bb4ffd291382cb4c74c8e86ff7eab57371f067ea153
  assigned_shard_digest_reconstructed: 6df72b31586e2691385a4bb4ffd291382cb4c74c8e86ff7eab57371f067ea153
  assigned_shard_digest_confirmed: 1
  aggregate_stream_count_expected: 2134988
  aggregate_stream_count_reconstructed: 2134988
  aggregate_stream_digest_expected: 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
  aggregate_stream_digest_reconstructed: 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
  aggregate_stream_digest_confirmed: 1
  compact_sd12_survivor_ledger_rows: 13937
  compact_sd12_survivor_ledger_digest_sha256: bb90259b001443f9d035ef5642065320b8d855fab8e266a9e987a1cb7f459edc
  ```
- Family counts in the assigned shard:
  ```text
  AX_1245__StrictStrictLoStrictStrict: 744896
  AX_245__LoStrictMidStrictStrict: 255104
  ```
- Raw SD12 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  h_jNbits means q_j in [n/2^(len(bits)+1),(n+1)/2^(len(bits)+1)]
  Lo_j:       0 <= h_j <= H
  Mid_j:      H <= h_j <= G
  Hi0_j:      G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD12 internal midpoint faces are assigned to the lower new SD13 child.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  1. Before outcome counting, the rank-387 manifest convention was replayed from the rank-384 compact ledger. The assigned shard count, first line, last line, family counts, and SHA-256 digest were reconstructed. The aggregate SD12 stream count and digest were also confirmed from the same pass.
  2. Each of the `1000000` assigned SD12 lines was processed exactly once.
  3. The directed row order was `S_23`, then coordinate-5 `S_15` where applicable, then `k2,Delta4` Hurwitz emptiness.
  4. A selected-empty or Hurwitz-empty status was accepted only when an exact rational interval upper bound for the row on the closed child box was nonpositive. Floating arithmetic was used only as a candidate filter; no status was accepted from floating arithmetic.
  5. No selector, adaptive selector, all-frequency, LP, or open-face Shape C certificate was accepted.
  6. Every child not emptied by an accepted row certificate was replaced by finite canonical SD13 strict-coordinate-halving children with a digest and restart rule below.
- Symmetry or quotient reductions: NONE introduced in this packet.
- Missing cases: NONE for assigned rank-387 shard 2. This is not a global alpha-exterior closure or a proof of the original theorem.

## Evidence

### Shard Reconstruction
Digest convention: SHA-256 over each exact UTF-8 line followed by one `LF` byte, with no trailing spaces and no extra blank lines.

```text
first_input_sd12_line: AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000001_h2N000000_h4N000000_h5N000000__SD8__h1N0000010_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000100_h2N00000000_h4N00000001_h5N00000001__SD10__h1N000001001_h2N000000000_h4N000000010_h5N000000010__SD11__h1N0000010010_h2N0000000001_h4N0000000100_h5N0000000100__SD12__h1N00000100100_h2N00000000010_h4N00000001000_h5N00000001000 | h1:q=[9/1024,37/4096]; h2:q=[1/2048,3/4096]; h4:q=[1/512,9/4096]; h5:q=[1/512,9/4096]
last_input_sd12_line: AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100010__SD11__h2N0000000001_h4N0000011101_h5N0001000101__SD12__h2N00000000011_h4N00000111011_h5N00010001011 | h2:q=[3/4096,1/1024]; h4:q=[59/4096,15/1024]; h5:q=[139/4096,35/1024]
```

The full aggregate stream digest was feasible and was confirmed from the same generator pass. Therefore this packet does not rely only on the rank-387 manifest for aggregate provenance.

### Exact Row Replay
Rows tested under the directed policy:

```text
S_23 = 2 Delta3(k2)-Delta2(k2)
  exact row support: 15
  degree_vector: (2, 1, 2, 1, 1)
  floating_candidates_checked_exactly: 0
  exact_interval_upper_selected_empty: 0
  exact_candidate_rejects: 0

coordinate-5 S_15 = 2 Delta5(k1)-Delta4(k1)
  applicable_children_after_S_23_stage: 1000000
  exact row support: 61
  degree_vector: (2, 2, 2, 2, 3)
  floating_candidates_checked_exactly: 0
  exact_interval_upper_selected_empty: 0
  exact_candidate_rejects: 0

k2,Delta4
  exact row support: 36
  degree_vector: (2, 2, 2, 2, 2)
  floating_candidates_checked_exactly: 317918
  exact_interval_upper_Hurwitz_empty: 317918
  exact_candidate_rejects: 0
```

The accepted interval certificate is sufficient: all local height coordinates are nonnegative on the chart, so for each rational monomial coefficient the termwise endpoint product gives a rational upper bound on that term over the closed child box and over the refined isolating interval for `alpha`. If the sum of these termwise rational upper bounds is nonpositive, the row is nonpositive on the whole closed child box. A child not accepted by exact replay was not counted as empty; it was subdivided.

### Restartable SD13 Ledger
For every `status=subdivided` SD12 parent, the canonical SD13 children are obtained by halving every strict-coordinate q-interval in coordinate order. If the parent code has `h_jC`, its two child codes are `h_jC0` and `h_jC1`, with intervals `[a,(a+b)/2]` and `[(a+b)/2,b]`. Child order is lexicographic over the strict-coordinate bit tuple with the last strict coordinate varying fastest.

```text
first_new_sd13_line: AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000001_h2N000000_h4N000000_h5N000000__SD8__h1N0000010_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000100_h2N00000000_h4N00000001_h5N00000001__SD10__h1N000001001_h2N000000000_h4N000000010_h5N000000010__SD11__h1N0000010010_h2N0000000001_h4N0000000100_h5N0000000100__SD12__h1N00000100100_h2N00000000010_h4N00000001000_h5N00000001000__SD13__h1N000001001000_h2N000000000100_h4N000000010000_h5N000000010000 | h1:q=[9/1024,73/8192]; h2:q=[1/2048,5/8192]; h4:q=[1/512,17/8192]; h5:q=[1/512,17/8192]
last_new_sd13_line: AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100010__SD11__h2N0000000000_h4N0000011100_h5N0001000101__SD12__h2N00000000000_h4N00000111001_h5N00010001010__SD13__h2N000000000001_h4N000001110011_h5N000100010101 | h2:q=[1/8192,1/4096]; h4:q=[115/8192,29/2048]; h5:q=[277/8192,139/4096]
new_sd13_aggregate_digest_sha256: 53259185259ceb7622142af2266133ef9f4f9d101b0278328c5cfed56a076abe
compact_sd13_restart_ledger_digest_sha256: 18186769513ceaaef1d7a61c6499d97a702fd4e4446cc8b2a15f7bee3723e34c
```

Canonical status-table rows have schema

```text
<complete sd12 input line> | status=<S_23_selected_empty|S_15_selected_empty|Hurwitz_empty|subdivided> | cert=<certificate_id> | children=<0|2^k>
```

Their newline-terminated checksums are:

```text
status_table_digest_sha256: 93f0917aaab879c58d35d85028564da5a8b535853fdf54598a27a4f4b660c750
empty_status_digest_sha256: 79cc47ccf67146a4c4d928fe60fbb41b91ea48375259de744ed4c714fd801ce5
subdivided_status_digest_sha256: 1ed1abc4fde8584050acf67a871d87b4cfd32564cf779a9d3c175d7a032df29d
first_status_row: AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000001_h2N000000_h4N000000_h5N000000__SD8__h1N0000010_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000100_h2N00000000_h4N00000001_h5N00000001__SD10__h1N000001001_h2N000000000_h4N000000010_h5N000000010__SD11__h1N0000010010_h2N0000000001_h4N0000000100_h5N0000000100__SD12__h1N00000100100_h2N00000000010_h4N00000001000_h5N00000001000 | h1:q=[9/1024,37/4096]; h2:q=[1/2048,3/4096]; h4:q=[1/512,9/4096]; h5:q=[1/512,9/4096] | status=subdivided | cert=SD13_strict_coordinate_halving | children=16
last_status_row: AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100010__SD11__h2N0000000001_h4N0000011101_h5N0001000101__SD12__h2N00000000011_h4N00000111011_h5N00010001011 | h2:q=[3/4096,1/1024]; h4:q=[59/4096,15/1024]; h5:q=[139/4096,35/1024] | status=Hurwitz_empty | cert=k2_Delta4_interval_upper_nonpositive | children=0
first_empty_status_row: AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000001_h2N000000_h4N000000_h5N000000__SD8__h1N0000010_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000100_h2N00000000_h4N00000001_h5N00000001__SD10__h1N000001001_h2N000000000_h4N000000010_h5N000000010__SD11__h1N0000010010_h2N0000000001_h4N0000000101_h5N0000000100__SD12__h1N00000100101_h2N00000000011_h4N00000001011_h5N00000001000 | h1:q=[37/4096,19/2048]; h2:q=[3/4096,1/1024]; h4:q=[11/4096,3/1024]; h5:q=[1/512,9/4096] | status=Hurwitz_empty | cert=k2_Delta4_interval_upper_nonpositive | children=0
last_empty_status_row: AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100010__SD11__h2N0000000001_h4N0000011101_h5N0001000101__SD12__h2N00000000011_h4N00000111011_h5N00010001011 | h2:q=[3/4096,1/1024]; h4:q=[59/4096,15/1024]; h5:q=[139/4096,35/1024] | status=Hurwitz_empty | cert=k2_Delta4_interval_upper_nonpositive | children=0
first_subdivided_status_row: AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000001_h2N000000_h4N000000_h5N000000__SD8__h1N0000010_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000100_h2N00000000_h4N00000001_h5N00000001__SD10__h1N000001001_h2N000000000_h4N000000010_h5N000000010__SD11__h1N0000010010_h2N0000000001_h4N0000000100_h5N0000000100__SD12__h1N00000100100_h2N00000000010_h4N00000001000_h5N00000001000 | h1:q=[9/1024,37/4096]; h2:q=[1/2048,3/4096]; h4:q=[1/512,9/4096]; h5:q=[1/512,9/4096] | status=subdivided | cert=SD13_strict_coordinate_halving | children=16
last_subdivided_status_row: AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100010__SD11__h2N0000000000_h4N0000011100_h5N0001000101__SD12__h2N00000000000_h4N00000111001_h5N00010001010 | h2:q=[0,1/4096]; h4:q=[57/4096,29/2048]; h5:q=[69/2048,139/4096] | status=subdivided | cert=SD13_strict_coordinate_halving | children=8
```

Family distributions:

```text
input_family_counts:
  AX_1245__StrictStrictLoStrictStrict: 744896
  AX_245__LoStrictMidStrictStrict: 255104
empty_family_counts:
  AX_1245__StrictStrictLoStrictStrict: 291091
  AX_245__LoStrictMidStrictStrict: 26827
subdivided_family_counts:
  AX_1245__StrictStrictLoStrictStrict: 453805
  AX_245__LoStrictMidStrictStrict: 228277
new_sd13_family_counts:
  AX_1245__StrictStrictLoStrictStrict: 7260880
  AX_245__LoStrictMidStrictStrict: 1826216
```

### Machine-Readable Counts
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_2_batch_1
rank_or_sidecar: 389
source_manifest_rank: 387
source_packet_rank: 384
input_source_rank: 382
directed_row_policy_source_rank: 353
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
alpha_interval_refinement_steps_for_interval_replay: 220
base_field: Q(alpha)
extension_field: NONE
shard_id: 2
processed_line_ranges: 1000001-2000000
input_count: 1000000
assigned_shard_line_start: 1000001
assigned_shard_line_end: 2000000
assigned_shard_count_expected: 1000000
assigned_shard_count_reconstructed: 1000000
assigned_shard_digest_expected: 6df72b31586e2691385a4bb4ffd291382cb4c74c8e86ff7eab57371f067ea153
assigned_shard_digest_reconstructed: 6df72b31586e2691385a4bb4ffd291382cb4c74c8e86ff7eab57371f067ea153
assigned_shard_digest_confirmed: 1
aggregate_stream_count_expected: 2134988
aggregate_stream_count_reconstructed: 2134988
aggregate_stream_digest_expected: 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
aggregate_stream_digest_reconstructed: 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
aggregate_stream_digest_confirmed: 1
family_count_AX_1245__StrictStrictLoStrictStrict: 744896
family_count_AX_245__LoStrictMidStrictStrict: 255104
S_23_selected_empty: 0
S_23_selected_empty_children: 0
S_15_applicable: 1000000
S_15_applicable_children: 1000000
S_15_selected_empty: 0
S_15_selected_empty_children: 0
Hurwitz_empty: 317918
Hurwitz_empty_children: 317918
selector_certified: 0
selector_certified_children: 0
open_face_certified: 0
open_face_certified_children: 0
subdivided: 682082
subdivided_children: 682082
pending: 0
still_pending: 0
declared_sd12_children_still_pending: 0
new_SD13_children_expected: 9087096
new_SD13_children_pending: 9087096
new_sd13_children_expected: 9087096
new_sd13_children_pending: 9087096
new_sd13_aggregate_digest_sha256: 53259185259ceb7622142af2266133ef9f4f9d101b0278328c5cfed56a076abe
compact_sd13_restart_ledger_digest_sha256: 18186769513ceaaef1d7a61c6499d97a702fd4e4446cc8b2a15f7bee3723e34c
status_table_digest_sha256: 93f0917aaab879c58d35d85028564da5a8b535853fdf54598a27a4f4b660c750
empty_status_digest_sha256: 79cc47ccf67146a4c4d928fe60fbb41b91ea48375259de744ed4c714fd801ce5
subdivided_status_digest_sha256: 1ed1abc4fde8584050acf67a871d87b4cfd32564cf779a9d3c175d7a032df29d
selector_replay_status: no_accepted_selector_certificate
adaptive_selector_status: not_used_without_fully_replayable_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
full_expanded_sd13_child_block_materialized: 0
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
elapsed_seconds: 623.207
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK387_SD12_SHARD_2_PROCESSED = 1000000
  S_23_SELECTED_EMPTY = 0
  S_15_APPLICABLE = 1000000
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 317918
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 682082
  NEW_SD13_RESTARTABLE_CHILDREN = 9087096
  DECLARED_SD12_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported: local processing of rank-387 shard 2 only. Each assigned SD12 child is either locally empty by an exact row upper-bound certificate or has been replaced by finite canonical SD13 restartable children.
- Remaining proof obligations: all `9087096` new SD13 children remain pending for later local processing. Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the global atlas, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for rank-387 shard 2 only: every assigned SD12 child was emptied or replaced by finite restartable SD13 children, with zero still-pending children in this shard. This is local/non-terminal evidence only, not a proof of the original theorem.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_2_batch_1.md
