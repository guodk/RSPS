# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_manifest_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd12_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/computation_spr5_encoding_1.md`
- `memory.md` in `/home/gdk/guodk/RSPR/workspace` was checked and was absent.
- `/home/gdk/guodk/project/InformalProver/memory.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: rank-386 taxonomy-seed SD13 shard `sd13-003`, global lines `4000001-6000000`, declared digest `fabed0911f77ebe810a74dcef7a12e46a95f4f844bfebca97f6f14bc554613ad`.
- Computation artifacts: the route packets above and the non-persistent exact rational interval row replay described here.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_3_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, existing route packet, verifier/regulator/synthesis packet, or non-assigned sidecar was edited. This packet is local, non-terminal computation evidence only.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
f006afbc9d57d599a917da1c5b7ef281cee70d027703179b1df2568221aea5f9  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
5521dc1b64227aed49bdd2d5d12a22213b2a6bfd967ea90f95e090131448bf85  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_manifest_1.md
b31e4748bda7612c5db031af6c91ad3e8b860cf1c38a1ea810ebcb85e8bf6644  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd12_batch_1.md
3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
ABSENT  memory.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 393
  assigned_manifest_rank = 386
  source_manifest_rank = 383
  directed_row_policy_source_rank = 353
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  refined_alpha_interval_for_interval_replay = (36913657988392450700556103962923703961214855501257929747520817/784637716923335095479473677900958302012794430558004314112000000,18456828994196225350278051981461851980607427750628964873760409/392318858461667547739736838950479151006397215279002157056000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Assigned shard:
  ```text
  shard_id: sd13-003
  processed_line_ranges: 4000001-6000000
  input_count: 2000000
  assigned_shard_digest_expected: fabed0911f77ebe810a74dcef7a12e46a95f4f844bfebca97f6f14bc554613ad
  assigned_shard_digest_reconstructed: fabed0911f77ebe810a74dcef7a12e46a95f4f844bfebca97f6f14bc554613ad
  assigned_shard_digest_confirmed: 1
  aggregate_stream_count_from_rank386_manifest: 11644348
  aggregate_stream_digest_from_rank386_manifest: 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
  aggregate_stream_digest_independently_confirmed_in_this_packet: 0
  aggregate_stream_digest_limitation: rank-386 manifest was the aggregate source; this packet independently streamed only the assigned shard before row counting.
  family_count_expected: AX_1235__StrictStrictStrictLoStrict: 2000000
  family_count_reconstructed: AX_1235__StrictStrictStrictLoStrict: 2000000
  ```
- Raw SD13 semantics:
  ```text
  family = AX_1235__StrictStrictStrictLoStrict
  strict coordinates = (1,2,3,5)
  Lo coordinate = 4, with 0 <= h4 <= H
  q_j=(h_j-alpha)/(U_j-alpha) for j in (1,2,3,5)
  each SD13 h_jN-code gives a closed dyadic q_j interval with denominator 8192
  SD split faces are assigned to the lower child by the inherited restart convention
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - Internal split faces are assigned to the lower child by the inherited restart convention.
  - Complement `Lo` faces retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  1. Before any mathematical row counting, shard `sd13-003` was reconstructed from the rank-386 manifest convention and the rank-380 SD12 restart-list source. The assigned line range, count, first line, last line, family count, and shard digest all matched the rank-386 manifest.
  2. The aggregate rank-383 SD13 digest was not independently re-streamed in this packet; the rank-386 manifest is the aggregate source for `total_count=11644348` and digest `5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1`.
  3. Each of the `2000000` assigned SD13 lines was processed exactly once.
  4. The directed row order was `S_23`, then coordinate-5 `S_15`, then `k2,Delta4` Hurwitz emptiness.
  5. Selected-empty and Hurwitz-empty statuses were accepted only when an exact rational interval upper bound for the corresponding row on the closed child box was nonpositive. Floating arithmetic was used only as a candidate filter.
  6. No selector, adaptive selector, all-frequency, LP, or open-face Shape C certificate was accepted.
  7. Every child not emptied by an accepted row certificate was replaced by the finite canonical SD14 strict-coordinate-halving children recorded by the restart rule and digest below.
- Symmetry or quotient reductions: NONE introduced in this packet.
- Missing cases: NONE for assigned shard `sd13-003`. This is not a global alpha-exterior closure or a proof of the original theorem.

## Evidence

### Shard Reconstruction
Digest convention: SHA-256 over each exact UTF-8 line followed by one `LF` byte, with no trailing spaces and no extra blank lines.

```text
first_input_sd13_line: AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000001__SD8__h1N0000000_h2N0000000_h3N0000001_h5N0000010__SD9__h1N00000000_h2N00000000_h3N00000010_h5N00000101__SD10__h1N000000000_h2N000000000_h3N000000100_h5N000001010__SD11__h1N0000000001_h2N0000000000_h3N0000001000_h5N0000010101__SD12__h1N00000000010_h2N00000000000_h3N00000010000_h5N00000101010__SD13__h1N000000000100_h2N000000000000_h3N000000100000_h5N000001010100 | h1:q=[1/2048,5/8192]; h2:q=[0,1/8192]; h3:q=[1/256,33/8192]; h5:q=[21/2048,85/8192]
last_input_sd13_line: AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000011__SD8__h1N0000000_h2N0000000_h3N0000000_h5N0000110__SD9__h1N00000000_h2N00000001_h3N00000000_h5N00001100__SD10__h1N000000001_h2N000000010_h3N000000000_h5N000011000__SD11__h1N0000000011_h2N0000000101_h3N0000000000_h5N0000110001__SD12__h1N00000000110_h2N00000001011_h3N00000000001_h5N00001100011__SD13__h1N000000001101_h2N000000010111_h3N000000000011_h5N000011000111 | h1:q=[13/8192,7/4096]; h2:q=[23/8192,3/1024]; h3:q=[3/8192,1/2048]; h5:q=[199/8192,25/1024]
```

The assigned shard was reconstructed independently. The aggregate stream digest was not independently confirmed; the aggregate source is the rank-386 manifest.

### Exact Row Replay
Rows tested under the rank-353 directed policy:

```text
S_23 = 2 Delta3(k2)-Delta2(k2)
  exact row support: 15
  degree_vector: (2, 1, 2, 1, 1)
  floating candidates checked exactly: 0
  exact interval-upper selected-empty: 0
  exact candidate rejects: 0

coordinate-5 S_15 = 2 Delta5(k1)-Delta4(k1)
  applicable children: 2000000
  exact row support: 61
  degree_vector: (2, 2, 2, 2, 3)
  floating candidates checked exactly: 0
  exact interval-upper selected-empty: 0
  exact candidate rejects: 0

k2,Delta4
  exact row support: 36
  degree_vector: (2, 2, 2, 2, 2)
  floating candidates checked exactly: 604444
  exact interval-upper Hurwitz-empty: 604444
  exact candidate rejects: 0
```

For strict coordinates the rational interval replay used

```text
h_j in [q_lo U_j+(1-q_lo) alpha_lo,
        q_hi U_j+(1-q_hi) alpha_hi]
```

with the refined rational isolating interval for `alpha` recorded above, and `h4 in [0,H]` for the `Lo` coordinate. Since all height coordinates are nonnegative on the local chart, termwise rational interval upper bounds give a valid sufficient certificate for a row to be nonpositive on the closed child box. A line not accepted by exact replay was not counted as empty; it was subdivided.

### Restartable SD14 Ledger
For every `status=subdivided` SD13 parent, the canonical SD14 children are obtained by halving every strict-coordinate q-interval in coordinate order `(1,2,3,5)`. If the parent code has `h_jC`, its two child codes are `h_jC0` and `h_jC1`, with intervals `[a,(a+b)/2]` and `[(a+b)/2,b]`. Child order is lexicographic over `(h1,h2,h3,h5)` bits with `h5` varying fastest.

```text
first_new_sd14_line: AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000001__SD8__h1N0000000_h2N0000000_h3N0000001_h5N0000010__SD9__h1N00000000_h2N00000000_h3N00000010_h5N00000101__SD10__h1N000000000_h2N000000000_h3N000000100_h5N000001010__SD11__h1N0000000001_h2N0000000000_h3N0000001000_h5N0000010101__SD12__h1N00000000010_h2N00000000000_h3N00000010000_h5N00000101010__SD13__h1N000000000100_h2N000000000000_h3N000000100000_h5N000001010100__SD14__h1N0000000001000_h2N0000000000000_h3N0000001000000_h5N0000010101000 | h1:q=[1/2048,9/16384]; h2:q=[0,1/16384]; h3:q=[1/256,65/16384]; h5:q=[21/2048,169/16384]
last_new_sd14_line: AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000011__SD8__h1N0000000_h2N0000000_h3N0000000_h5N0000110__SD9__h1N00000000_h2N00000001_h3N00000000_h5N00001100__SD10__h1N000000001_h2N000000010_h3N000000000_h5N000011000__SD11__h1N0000000011_h2N0000000101_h3N0000000000_h5N0000110001__SD12__h1N00000000110_h2N00000001011_h3N00000000001_h5N00001100011__SD13__h1N000000001100_h2N000000010110_h3N000000000010_h5N000011000111__SD14__h1N0000000011001_h2N0000000101101_h3N0000000000101_h5N0000110001111 | h1:q=[25/16384,13/8192]; h2:q=[45/16384,23/8192]; h3:q=[5/16384,3/8192]; h5:q=[399/16384,25/1024]
aggregate_new_SD14_digest_sha256: a1d7927a096a1c0a1456320be14132c6fa74d248184dacf14a7167fdaaca8677
```

Canonical status-table rows have schema

```text
<sd13_parent_id> | status=<S_23_selected_empty|S_15_selected_empty|Hurwitz_empty|subdivided> | cert=<certificate_id> | children=<0 or 16>
```

Their newline-terminated checksums are:

```text
status_table_digest_sha256: 8173e0977479ea6d6d4cd239dbe11fa8a4185c6b7b9e94e27ae7233cf3d8d386
empty_status_digest_sha256: a5eb8409a9a77ed449b911b3e697a11056816ba7751843e11cf293aeda0c43fb
subdivided_status_digest_sha256: 7195b3142150f2b4a95f87651d0b9e062eb006330ec8c6cc206529d5fce5a002
```

Family distributions:

```text
input_family_counts:
  AX_1235__StrictStrictStrictLoStrict: 2000000
empty_family_counts:
  AX_1235__StrictStrictStrictLoStrict: 604444
subdivided_family_counts:
  AX_1235__StrictStrictStrictLoStrict: 1395556
new_sd14_family_counts:
  AX_1235__StrictStrictStrictLoStrict: 22328896
```

### Machine-Readable Counts
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_3_batch_1
rank_or_sidecar: 393
assigned_manifest_rank: 386
source_manifest_rank: 383
directed_row_policy_source_rank: 353
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
refined_alpha_interval_for_interval_replay: (36913657988392450700556103962923703961214855501257929747520817/784637716923335095479473677900958302012794430558004314112000000,18456828994196225350278051981461851980607427750628964873760409/392318858461667547739736838950479151006397215279002157056000000)
base_field: Q(alpha)
extension_field: NONE
shard_id: sd13-003
processed_line_ranges: 4000001-6000000
input_count: 2000000
assigned_shard_line_start: 4000001
assigned_shard_line_end: 6000000
assigned_shard_count_expected: 2000000
assigned_shard_count_reconstructed: 2000000
assigned_shard_digest_expected: fabed0911f77ebe810a74dcef7a12e46a95f4f844bfebca97f6f14bc554613ad
assigned_shard_digest_reconstructed: fabed0911f77ebe810a74dcef7a12e46a95f4f844bfebca97f6f14bc554613ad
assigned_shard_digest_confirmed: 1
aggregate_stream_count_from_rank386_manifest: 11644348
aggregate_stream_digest_from_rank386_manifest: 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
aggregate_stream_digest_independently_confirmed: 0
aggregate_stream_digest_limitation: rank-386 manifest was the aggregate source; this packet independently streamed only assigned shard sd13-003
input_family_AX_1235__StrictStrictStrictLoStrict: 2000000
selected_empty_by_row_S_23: 0
selected_empty_by_row_S_15: 0
S_23_selected_empty: 0
S_23_selected_empty_children: 0
S_15_applicable: 2000000
S_15_applicable_children: 2000000
S_15_selected_empty: 0
S_15_selected_empty_children: 0
Hurwitz_empty: 604444
Hurwitz_empty_children: 604444
selector_certified: 0
selector_certified_children: 0
open_face_certified: 0
open_face_certified_children: 0
selector_open_face_certified: 0
selector_open_face_certified_children: 0
subdivided: 1395556
subdivided_children: 1395556
pending: 0
pending_count: 0
still_pending: 0
declared_sd13_children_still_pending: 0
new_SD14_children_expected: 22328896
new_SD14_children_pending: 22328896
new_sd14_child_count: 22328896
new_sd14_children_expected: 22328896
new_sd14_children_pending: 22328896
aggregate_new_SD14_digest_sha256: a1d7927a096a1c0a1456320be14132c6fa74d248184dacf14a7167fdaaca8677
new_sd14_aggregate_digest_sha256: a1d7927a096a1c0a1456320be14132c6fa74d248184dacf14a7167fdaaca8677
status_table_digest_sha256: 8173e0977479ea6d6d4cd239dbe11fa8a4185c6b7b9e94e27ae7233cf3d8d386
empty_status_digest_sha256: a5eb8409a9a77ed449b911b3e697a11056816ba7751843e11cf293aeda0c43fb
subdivided_status_digest_sha256: 7195b3142150f2b4a95f87651d0b9e062eb006330ec8c6cc206529d5fce5a002
selector_replay_status: no_accepted_selector_certificate
adaptive_selector_status: not_used_without_fully_replayable_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
full_expanded_sd14_child_block_materialized: 0
stage1_reconstruction_elapsed_seconds: 9.478
stage2_processing_elapsed_seconds: 659.844
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK386_SD13_SHARD_SD13_003_PROCESSED = 2000000
  S_23_SELECTED_EMPTY = 0
  S_15_APPLICABLE = 2000000
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 604444
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 1395556
  NEW_SD14_RESTARTABLE_CHILDREN = 22328896
  DECLARED_SD13_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported: local processing of rank-386 shard `sd13-003` only. Each assigned SD13 child is either locally empty by an exact row upper-bound certificate or has been replaced by finite canonical SD14 restartable children.
- Remaining proof obligations: all `22328896` new SD14 children remain pending for later local processing. Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the global atlas, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for rank-386 shard `sd13-003` only: every assigned SD13 child was emptied or replaced by finite restartable SD14 children, with zero still-pending children in this shard. This is local/non-terminal evidence only, not a proof of the original theorem.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_3_batch_1.md
