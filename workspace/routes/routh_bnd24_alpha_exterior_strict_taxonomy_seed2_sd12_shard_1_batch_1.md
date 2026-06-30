# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `memory.md` was checked in `/home/gdk/guodk/RSPR/workspace` and was absent.
- `/home/gdk/guodk/project/InformalProver/memory.md`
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

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: rank-387 shard 1 of the rank-384/rank-387 second-taxonomy-seed SD12 stream, global lines `1-1000000`.
- Computation artifacts: the rank-387 shard manifest, the rank-384 compact SD12 survivor ledger, the rank-373 `Pxx` parent definitions, the rank-376 `R` rows, and the non-persistent exact streaming replays summarized below.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_1_batch_1.md`

No subagents were spawned or resumed. No `proof.tex`, `STATUS.md`, problem file, sketch file, existing route packet, verifier packet, regulator packet, synthesis packet, or other project artifact was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
d1b6c6d23c9558b481092ae84a388bb63d2af5b9330afae0d0090a3c6bacb4ac  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
be2ed73b04e21fabbdde3f208848986f8567d9047db2a182938155e3cbc447a0  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_manifest_1.md
bbd3a7d9a32f3f8601b691f9923b5df6b36907f4d5bd61bd93860621c7b0405b  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd11_batch_1.md
366e439d1beadc5cfcec9ccf6d09008c81fde2bd9de0e337f7cd7bdd116eec81  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd10_batch_1.md
9231f71d1261c5f69f1a27dc0681ff638e4cc716a1bf980c3f86d12c99dbea44  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md
23ae986cea71d6aa791a35083b9efb863d8b777902dd767bbed56376a7888009  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 388
  assigned_source_rank = 387
  source_packet_rank = 384
  input_source_rank = 382
  local_chart = r=1/4 selected BND_(2,4) strict alpha-exterior
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Assigned shard:
  ```text
  shard_id: 1
  processed_line_ranges: 1-1000000
  input_count: 1000000
  shard_family_count:
    AX_1245__StrictStrictLoStrictStrict: 1000000
  ```
- Reconstructed input stream checks:
  ```text
  compact_sd12_survivor_ledger_rows: 13937
  compact_sd12_survivor_ledger_digest_sha256: bb90259b001443f9d035ef5642065320b8d855fab8e266a9e987a1cb7f459edc
  aggregate_sd12_count_reconstructed: 2134988
  aggregate_sd12_digest_expected_sha256: 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
  aggregate_sd12_digest_observed_sha256: 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
  aggregate_sd12_digest_status: matched_by_full_stream_replay
  shard_1_digest_expected_sha256: a5c119cf27b1a567315b2b04f0e8aaeceeb5b3d54d503eaf16d3d44c58f1c706
  shard_1_digest_observed_sha256: a5c119cf27b1a567315b2b04f0e8aaeceeb5b3d54d503eaf16d3d44c58f1c706
  shard_1_digest_status: matched_before_counting
  ```
- Boundary cases:
  - Strict-coordinate variables use `q_j=(h_j-alpha)/(U_j-alpha)`.
  - For the assigned family, `h1,h2,h4,h5` are strict and subdivided; `h3` is the closed `Lo` band `0 <= h3 <= H`.
  - Internal subdivision faces follow the inherited convention that split faces are assigned to the lower new child.
  - Lower strict faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary boundary faces and do not change the local raw strict-exterior ownership.

## Exhaustiveness
- Argument:
  - The rank-384 compact SD12 survivor ledger was parsed in file order after confirming its digest.
  - The canonical SD12 stream was reconstructed from the rank-387 manifest convention: rank-373 `Pxx` parents, rank-376 `R` rows, compact `sd8`, `sd9`, `sd10`, `sd11_suffixes`, and all one-bit SD12 strict-coordinate suffixes in increasing strict-coordinate order.
  - The reconstructed full stream had count `2134988` and matched the aggregate digest `5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424`.
  - The assigned shard was exactly global lines `1-1000000`, with count `1000000`, first and last lines shown below, and digest `a5c119cf27b1a567315b2b04f0e8aaeceeb5b3d54d503eaf16d3d44c58f1c706`.
  - Every assigned SD12 child was processed once. The rank-353 directed row order was applied: `S_23`, then coordinate-5 `S_15`, then `k2,Delta4`.
  - A row-empty certificate was accepted only after an exact rational interval upper bound was `<=0`. Floating interval values were used only as a prefilter; no certificate was accepted from floating arithmetic.
  - No adaptive selector or open-face certificate was used. Every child not emptied by an exact row certificate was replaced by its finite canonical SD13 strict-coordinate halving children.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for assigned shard 1. The new SD13 children are pending restart children, not certified leaves.

## Evidence

### Assigned Shard Lines
First assigned SD12 line:

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000000_h2N000000_h4N000000_h5N000000__SD8__h1N0000000_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h4N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h4N000000000_h5N000000000__SD11__h1N0000000000_h2N0000000000_h4N0000000000_h5N0000000000__SD12__h1N00000000000_h2N00000000000_h4N00000000000_h5N00000000000 | h1:q=[0,1/4096]; h2:q=[0,1/4096]; h4:q=[0,1/4096]; h5:q=[0,1/4096]
```

Last assigned SD12 line:

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000001_h2N000000_h4N000000_h5N000000__SD8__h1N0000010_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000100_h2N00000000_h4N00000001_h5N00000001__SD10__h1N000001001_h2N000000000_h4N000000010_h5N000000010__SD11__h1N0000010010_h2N0000000000_h4N0000000101_h5N0000000101__SD12__h1N00000100101_h2N00000000001_h4N00000001011_h5N00000001011 | h1:q=[37/4096,19/2048]; h2:q=[1/4096,1/2048]; h4:q=[11/4096,3/1024]; h5:q=[11/4096,3/1024]
```

### Exact Row Method
Rows tested under the directed policy:

```text
S_23 = 2 Delta3(k2)-Delta2(k2)
  support: 15
  degree_vector: (2,1,2,1,1)
  accepted_selected_empty: 0

coordinate-5 S_15 = 2 Delta5(k1)-Delta4(k1)
  support: 61
  degree_vector: (2,2,2,2,3)
  applicable_children_after_S_23: 1000000
  accepted_selected_empty: 0

k2,Delta4
  support: 36
  degree_vector: (2,2,2,2,2)
  accepted_Hurwitz_empty: 244870
```

For a row polynomial `R(h1,...,h5)`, the replay converted each child to exact rational outer intervals using the alpha isolating interval. Since all local height variables are nonnegative, each monomial's interval upper contribution is obtained by using upper endpoints for positive coefficients and lower endpoints for negative coefficients. The row certificate was accepted only when the exact sum of those rational upper contributions was `<=0`.

Representative accepted empty row:

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000000_h2N000000_h4N000000_h5N000000__SD8__h1N0000000_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000001_h2N00000001_h4N00000001_h5N00000000__SD10__h1N000000011_h2N000000011_h4N000000011_h5N000000000__SD11__h1N0000000110_h2N0000000111_h4N0000000111_h5N0000000000__SD12__h1N00000001101_h2N00000001111_h4N00000001111_h5N00000000000 | h1:q=[13/4096,7/2048]; h2:q=[15/4096,1/256]; h4:q=[15/4096,1/256]; h5:q=[0,1/4096] | status=Hurwitz_empty | cert=k2_Delta4_exact_interval_upper_nonpositive | children=0
```

Representative subdivided row:

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000000_h2N000000_h4N000000_h5N000000__SD8__h1N0000000_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h4N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h4N000000000_h5N000000000__SD11__h1N0000000000_h2N0000000000_h4N0000000000_h5N0000000000__SD12__h1N00000000000_h2N00000000000_h4N00000000000_h5N00000000000 | h1:q=[0,1/4096]; h2:q=[0,1/4096]; h4:q=[0,1/4096]; h5:q=[0,1/4096] | status=subdivided | cert=SD13_strict_coordinate_halving | children=16 | child_digest=cb1bef3a0576b290e17c2752556b115e892da993b7504f396e3ea8ab1bdd0a0b
```

### Restart Data
Canonical status rows are newline-terminated and use:

```text
<SD12 child line> | status=Hurwitz_empty | cert=k2_Delta4_exact_interval_upper_nonpositive | children=0
<SD12 child line> | status=subdivided | cert=SD13_strict_coordinate_halving | children=16 | child_digest=<sha256 of the 16 newline-terminated SD13 child lines>
```

Canonical SD13 child digest order: for each subdivided SD12 child in assigned shard order, append all one-bit SD13 strict-coordinate suffixes in increasing strict-coordinate order.

```text
status_table_digest_sha256: 86271d105f963659a2fbfab22f610f92e9c2a1887d891a7a4bebcae43660458e
empty_status_digest_sha256: 88291b20586bbaf85ecb8480ffb143115d5beec8ee11b686e14a0b80d926fb5b
subdivided_status_digest_sha256: c3e348007edb3229b8f2e86daeabd6992b767209e36a65d446107f88ee4b0389
status_run_ledger_rows: 30377
status_run_ledger_digest_sha256: 005497818c2740ba5a84d51bf0162bb4f1ad78281bd30792cbffcfcd6009441b
status_run_ledger_first_rows:
  1-61038 subdivided
  61039-61040 Hurwitz_empty
  61041-61054 subdivided
  61055-61056 Hurwitz_empty
  61057-61134 subdivided
new_sd13_children_expected: 12082080
new_sd13_children_pending: 12082080
new_sd13_aggregate_digest_sha256: 856aea3dffa0ea1536753c9140a22c9ed65045b7015b79b6d58e2dfd3548dd39
```

First SD13 restart child:

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000000_h2N000000_h4N000000_h5N000000__SD8__h1N0000000_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h4N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h4N000000000_h5N000000000__SD11__h1N0000000000_h2N0000000000_h4N0000000000_h5N0000000000__SD12__h1N00000000000_h2N00000000000_h4N00000000000_h5N00000000000__SD13__h1N000000000000_h2N000000000000_h4N000000000000_h5N000000000000 | h1:q=[0,1/8192]; h2:q=[0,1/8192]; h4:q=[0,1/8192]; h5:q=[0,1/8192]
```

Last SD13 restart child:

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000__SD6__h1N00000_h2N00000_h4N00000_h5N00000__SD7__h1N000001_h2N000000_h4N000000_h5N000000__SD8__h1N0000010_h2N0000000_h4N0000000_h5N0000000__SD9__h1N00000100_h2N00000000_h4N00000001_h5N00000001__SD10__h1N000001001_h2N000000000_h4N000000010_h5N000000010__SD11__h1N0000010010_h2N0000000000_h4N0000000101_h5N0000000101__SD12__h1N00000100101_h2N00000000001_h4N00000001011_h5N00000001011__SD13__h1N000001001011_h2N000000000011_h4N000000010111_h5N000000010111 | h1:q=[75/8192,19/2048]; h2:q=[3/8192,1/2048]; h4:q=[23/8192,3/1024]; h5:q=[23/8192,3/1024]
```

### Machine-Readable Counts
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_1_batch_1
task_rank: 388
assigned_source_rank: 387
source_packet_rank: 384
directed_policy_source_rank: 353
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
processed_line_ranges: 1-1000000
input_count: 1000000
input_digest_sha256: a5c119cf27b1a567315b2b04f0e8aaeceeb5b3d54d503eaf16d3d44c58f1c706
input_digest_status: matched_before_counting
aggregate_stream_digest_sha256: 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
aggregate_stream_digest_status: matched_by_full_stream_replay
family_AX_1245__StrictStrictLoStrictStrict: 1000000
processed: 1000000
S_23_selected_empty: 0
S_23_selected_empty_children: 0
S_15_applicable: 1000000
S_15_applicable_children: 1000000
S_15_selected_empty: 0
S_15_selected_empty_children: 0
Hurwitz_empty: 244870
Hurwitz_empty_children: 244870
Hurwitz_empty_certificate: k2_Delta4_exact_interval_upper_nonpositive
selector_certified: 0
selector_certified_children: 0
open_face_certified: 0
open_face_certified_children: 0
subdivided: 755130
subdivided_children: 755130
still_pending: 0
declared_sd12_children_still_pending: 0
new_SD13_children_expected: 12082080
new_SD13_children_pending: 12082080
new_sd13_children_expected: 12082080
new_sd13_children_pending: 12082080
new_sd13_aggregate_digest_sha256: 856aea3dffa0ea1536753c9140a22c9ed65045b7015b79b6d58e2dfd3548dd39
status_table_digest_sha256: 86271d105f963659a2fbfab22f610f92e9c2a1887d891a7a4bebcae43660458e
empty_status_digest_sha256: 88291b20586bbaf85ecb8480ffb143115d5beec8ee11b686e14a0b80d926fb5b
subdivided_status_digest_sha256: c3e348007edb3229b8f2e86daeabd6992b767209e36a65d446107f88ee4b0389
status_run_ledger_rows: 30377
status_run_ledger_digest_sha256: 005497818c2740ba5a84d51bf0162bb4f1ad78281bd30792cbffcfcd6009441b
adaptive_selector_certificates_accepted: 0
open_face_shape_C_certificates_accepted: 0
pending_count: 0
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: local shard evidence only; SD13 restart children pending; no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  RANK_387_SHARD_1_SD12_INPUT_PROCESSED = 1000000
  S_23_SELECTED_EMPTY = 0
  S_15_APPLICABLE = 1000000
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 244870
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 755130
  NEW_SD13_RESTARTABLE_CHILDREN = 12082080
  DECLARED_SD12_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This is local/non-terminal computation evidence for only rank-387 shard 1 of the second-taxonomy-seed SD12 stream.
  - The 244870 Hurwitz-empty SD12 children are locally empty for Hurwitz-open selected contributions by the sufficient exact certificate `k2,Delta4<=0` on their closed child boxes.
  - The 755130 remaining SD12 children are not certified or emptied here; they are replaced by finite restartable SD13 children with the aggregate digest above.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 12082080 new SD13 children.
  - Process the other rank-387 SD12 shards independently.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the global atlas, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for this assigned shard only. Every assigned SD12 child was either certified Hurwitz-empty by an exact `k2,Delta4` interval-upper certificate or replaced by finite restartable SD13 children, with zero still-pending SD12 children in shard 1.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_1_batch_1.md
