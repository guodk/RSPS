# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard1_bundle_20260614/research_outputs/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_1_batch_server.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard1_bundle_20260614/research_outputs/run_alpha_sd13_shard_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard1_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard1_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_manifest_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard1_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard1_bundle_20260614/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_3_batch_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: returned server packet for rank-386 taxonomy-seed SD13 shard `sd13-001`.
- Computation artifacts: server report, server runner, shard manifest, source SD11 restart-list packet, factor ledger, Bernstein helper, and completed comparison packets for shards `sd13-002` and `sd13-003`.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_1_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, existing unrelated route packet, verifier/regulator/synthesis packet, or non-assigned sidecar was edited.

## Finite Universe
- Parameters:
  ```text
  workspace target = fifth-order interval-family robust SPR synthesis
  local chart = r=1/4 selected BND_(2,4) strict alpha-exterior
  assigned rank = 386 taxonomy-seed SD13 shard processing
  assigned shard manifest rank = 386
  source SD13 stream manifest rank = 383
  source materialized SD12 rank = 380
  directed row policy source rank = 353
  shard_id = sd13-001
  processed global SD13 lines = 1-2000000
  input_count = expected_count = 2000000
  selected_mode = filter
  family = AX_1235__StrictStrictStrictLoStrict
  strict coordinates = (1,2,3,5)
  Lo coordinate = 4 with 0 <= h4 <= H
  H = 23/1000
  U = (15/4,15/2,15/2,15/4,3/4)
  alpha polynomial = 256h^4+4608h^3+65696h^2+251440h-11975
  ```
- Assigned shard digest:
  ```text
  expected = 121021d8bf24b733f3cb6ece1c067479e11756a4b15a54ad29e0f1d8b9992262
  reconstructed = 121021d8bf24b733f3cb6ece1c067479e11756a4b15a54ad29e0f1d8b9992262
  confirmed = 1
  ```
- Source digest consistency:
  ```text
  server_report_source_file_sha256 = 3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17
  direct_sha256_of_bundled_source_packet = 3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17
  source_sd12_digest_from_rank380 = fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
  total_sd13_count_from_manifest = 11644348
  total_sd13_digest_from_manifest = 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, remain auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - Internal split faces are assigned to the lower child by the inherited restart convention.
  - This audit is only for shard `sd13-001`; it does not process shards `sd13-004`, `sd13-005`, `sd13-006`, or any SD14 child.

## Exhaustiveness
- Argument:
  1. The returned packet declares `partial_smoke=0`, `processed_line_range=1-2000000`, `input_count=2000000`, `expected_count=2000000`, and ends with sentinel `ALPHA_SD13_SHARD1_DONE`; no `SMOKE_DONE` terminal marker was present.
  2. The server runner constants match the assigned shard: `SHARD_ID="sd13-001"`, `SHARD_START=1`, `SHARD_END=2000000`, `SHARD_COUNT=2000000`, and the digest `121021d8bf24b733f3cb6ece1c067479e11756a4b15a54ad29e0f1d8b9992262`.
  3. The shard manifest records shard `sd13-001` with line range `1-2000000`, count `2000000`, the same digest, and family count `AX_1235__StrictStrictStrictLoStrict: 2000000`.
  4. The returned report records the same first and last SD13 lines as the manifest for shard `sd13-001`.
  5. The report's input family count is exactly `AX_1235__StrictStrictStrictLoStrict: 2000000`; no unsupported family appears in this shard.
  6. Outcome counts sum to the processed universe: `325638 Hurwitz_empty + 1674362 subdivided = 2000000`, with `S_23_selected_empty=0`, `S_15_selected_empty=0`, and `still_pending=0`.
  7. Restart arithmetic is exact: `1674362 * 16 = 26789792`, matching both `new_SD14_children_expected` and `new_SD14_children_pending`.
  8. The status digest fields are present: `status_table_digest_sha256`, `empty_status_digest_sha256`, `subdivided_status_digest_sha256`, `aggregate_new_SD14_digest_sha256`, `status_run_ledger_digest_sha256`, and `status_run_ledger_rows=47761`.
- Symmetry or quotient reductions: NONE introduced by this packet.
- Missing cases: NONE inside assigned SD13 shard `sd13-001` after replacing all non-accepted rows by SD14 children. The SD14 children remain pending and are not certified here.

## Evidence
- Scripts/tables:
  ```text
  server_runner_sha256 = c6ffa10efb39e121722717fc637e8f238bbe34e627d5a4900f2a2d5df3831b6c
  server_report_sha256 = d01e630e5614770686ffe12d8aef74d3742f57d8c4ec2c19022c21faebc02641
  bundled_source_packet_sha256 = 3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17
  workspace_rspr_bernstein_sha256 = 668f5c80a1b41d172f4082ec5b238ae13eed484fe764176d2624947ed8ba8db2
  bundled_rspr_bernstein_sha256 = 668f5c80a1b41d172f4082ec5b238ae13eed484fe764176d2624947ed8ba8db2
  helper_copies_identical = 1
  ```
- Reported outcome ledger:
  ```text
  S_23_selected_empty = 0
  S_15_selected_empty = 0
  Hurwitz_empty = 325638
  subdivided = 1674362
  still_pending = 0
  new_SD14_children_expected = 26789792
  new_SD14_children_pending = 26789792
  status_table_digest_sha256 = 7a59c6183d735b70c652e62f8ef4a833ecb960e26084b3eeb5dc85c85587eaec
  empty_status_digest_sha256 = 15a5a0d14b5f99b63fbe43401e5da7536b848e065f50be8d606797c581a11682
  subdivided_status_digest_sha256 = d8b4d0bd24980bc272d6ccbb4f72ace5e1c107211c9af0fe8da089b0d436921a
  aggregate_new_SD14_digest_sha256 = a6c8341ed2617781af053fe6714efb5153cd78f7f0f47a113a8cd7677de2b43d
  status_run_ledger_digest_sha256 = 5972fb1897a8d10866494fdf55b9952ed4ffb527a4730c979f1bfa6b5bf57ece
  rows_jsonl = not_written
  ```
- Accepted-row and exact-replay counts:
  ```text
  accepted_row_counts = { k2_Delta4: 325638 }
  exact_checks = { k2_Delta4: 325638 }
  filter_candidates_sent_to_exact_replay = { k2_Delta4: 325638 }
  ```
- Representative checks:
  - The runner imports `Fraction` arithmetic through `rspr_bernstein.py`; `substitute_box` and `bernstein_bounds` operate over exact rational coefficients.
  - In `selected_mode=filter`, the floating interval pass is only a candidate filter. Exact acceptance is made only after `row_upper` computes an exact Bernstein upper bound and checks `upper <= 0`.
  - The server report has no accepted `S_23` or `S_15` rows and no exact checks for those rows. The only exact accepted row is `k2_Delta4`, with `325638` exact checks and `325638` accepts, so this report records no exact candidate rejects.
  - A line not accepted by exact replay is not counted as empty. The runner assigns it `status=subdivided` and emits its 16 canonical SD14 strict-coordinate-halving children.
  - The first status-run rows begin with `1-159342 subdivided`, then alternating short `Hurwitz_empty` and `subdivided` runs, consistent with the report's first new SD14 child coming from global line 1.
- Reproducibility notes:
  - I did not rerun the full 2,000,000-row exact replay locally. This audit checks the returned packet against the manifest, runner constants, helper semantics, direct source/helper checksums, comparison shard packets, and internal count/digest/arithmetic consistency.
  - The server did not write a per-row JSONL sidecar (`rows_jsonl=not_written`), so independent row-by-row recomputation of `status_table_digest_sha256` and `aggregate_new_SD14_digest_sha256` would require rerunning the server computation. This is not a blocker for accepting the returned report as local finite evidence, but those digest fields should be carried forward for any future SD14 restart packet.

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK386_SD13_SHARD_SD13_001_PROCESSED = 2000000
  SELECTED_MODE = filter
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 325638
  SUBDIVIDED = 1674362
  NEW_SD14_RESTARTABLE_CHILDREN = 26789792
  DECLARED_SD13_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported: local processing of rank-386 taxonomy-seed SD13 shard `sd13-001` only. Within this assigned shard, every processed SD13 row is either locally Hurwitz-empty by exact `k2_Delta4` Bernstein upper-bound replay or replaced by finite restartable SD14 children.
- Remaining proof obligations:
  - Process the `26789792` SD14 children produced from shard `sd13-001`.
  - Process the remaining active or packet-absent SD13 shards, including `sd13-004`, `sd13-005`, and `sd13-006`.
  - Do not count filter skips as Hurwitz-empty certificates; only the exact accepted `k2_Delta4` rows above are empty evidence.
  - Full alpha-exterior closure, global `BND_(2,4)`, off-chart regions, theorem proof, counterexample or obstruction, dependency bridges, and final assembly remain open.

## Recommendation
PASS_AUDIT for the returned rank-386 taxonomy-seed SD13 shard `sd13-001` server packet, as local/non-terminal finite computation evidence only.

Restartable next action: dispatch finite processing for the `26789792` canonical SD14 children recorded by `aggregate_new_SD14_digest_sha256=a6c8341ed2617781af053fe6714efb5153cd78f7f0f47a113a8cd7677de2b43d`, or continue the queued SD13 shard processing for `sd13-004`, preserving this packet's local scope and digest ledger.

Non-terminal warnings: this is not a proof, not full alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not theorem closure, and not branch exhaustion.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_1_batch_1.md
