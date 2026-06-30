PASS_AUDIT local/non-terminal only for rank-386 taxonomy-seed SD13 shard `sd13-004`.

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_closure17_q1_shard_140_closure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_1_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/research_outputs/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_4_batch_server.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/research_outputs/run_alpha_sd13_shard_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_manifest_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/run_default.sh`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard4_bundle_20260614/run_smoke.sh`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: returned server packet for rank-386 taxonomy-seed SD13 shard `sd13-004`.
- Computation artifacts: shard-4 server report, runner, bundle README, run scripts, source SD11 restart-list packet, bundled Bernstein helper, shard manifest, status and synthesis context, and prior shard-1 audit for scope comparison only.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_4_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, existing unrelated route packet, verifier/regulator/synthesis packet, or non-assigned sidecar was edited.

## Finite Universe
- Parameters:
  ```text
  workspace target = fifth-order interval-family robust SPR synthesis
  local chart = r=1/4 selected BND_(2,4) strict alpha-exterior
  assigned rank = 386 taxonomy-seed SD13 shard processing
  shard_id = sd13-004
  processed global SD13 lines = 6000001-8000000
  input_count = expected_count = 2000000
  selected_mode = filter
  family counts =
    AX_1235__StrictStrictStrictLoStrict: 904320
    AX_125__StrictStrictLoLoStrict: 1095680
  source_sd12_digest_from_rank380 = fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
  total_sd13_count_from_manifest = 11644348
  total_sd13_digest_from_manifest = 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
  ```
- Assigned shard digest:
  ```text
  expected = 188d0d01dd0f5d68093911a5c1b4a7baf425b19f5381e157c1d8679b84997c8e
  reconstructed = 188d0d01dd0f5d68093911a5c1b4a7baf425b19f5381e157c1d8679b84997c8e
  confirmed = 1
  ```
- Source and artifact identifiers:
  ```text
  server_report_sha256 = f27e0af641a708987939d39591bc8f4eb3c0ffd38c8a8c6d597ee851883b80d3
  server_runner_sha256 = d72b8d78cfe275a72b6550a40238a74d28a640aab936eabeaacce851c2f44296
  bundled_manifest_sha256 = 5521dc1b64227aed49bdd2d5d12a22213b2a6bfd967ea90f95e090131448bf85
  bundled_source_packet_sha256 = 3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17
  bundled_rspr_bernstein_sha256 = 668f5c80a1b41d172f4082ec5b238ae13eed484fe764176d2624947ed8ba8db2
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, remain auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping by the inherited manifest convention.
  - Internal subdivision faces are assigned to the lower child by the inherited restart convention.
  - This audit is only for shard `sd13-004`; it does not process shards `sd13-005`, `sd13-006`, already-audited shard `sd13-001`, or any SD14 child.

## Exhaustiveness
- Argument:
  1. The returned packet declares a full run, not smoke evidence: `partial_smoke=0`, processed range `6000001-8000000`, `input_count=2000000`, `expected_count=2000000`, and terminal sentinel `ALPHA_SD13_SHARD4_DONE`.
  2. The runner constants match the assigned shard: `SHARD_ID="sd13-004"`, `SHARD_START=6000001`, `SHARD_END=8000000`, `SHARD_COUNT=2000000`, and digest `188d0d01dd0f5d68093911a5c1b4a7baf425b19f5381e157c1d8679b84997c8e`.
  3. The bundle README, shard manifest, runner constants, and returned report all identify shard `sd13-004` with the same line range, count, and digest.
  4. The returned input family counts exactly match the manifest expected counts: `AX_1235__StrictStrictStrictLoStrict=904320` and `AX_125__StrictStrictLoLoStrict=1095680`.
  5. Outcome counts exhaust the processed input: `Hurwitz_empty=386157`, `subdivided=1613843`, `still_pending=0`, with `386157+1613843=2000000`.
  6. No selected-empty row is reported: `S_23_selected_empty=0` and `S_15_selected_empty=0`.
  7. The restart ledger is internally consistent with mixed strict-coordinate arities. `AX_1235` rows have 4 strict coordinates and hence 16 SD14 children; `AX_125` rows have 3 strict coordinates and hence 8 SD14 children. The reported total `new_SD14_children_expected=new_SD14_children_pending=17238456` implies `AX_1235` subdivided rows `540964` and `AX_125` subdivided rows `1072879`, because
     ```text
     540964 + 1072879 = 1613843
     540964*16 + 1072879*8 = 17238456
     ```
     These implied subdivision counts are within their input family counts, and the implied Hurwitz-empty split `363356 + 22801 = 386157` matches the total empty count. This is the correct mixed-arity check; `subdivided*16` would be wrong for shard 4.
  8. The report records status and restart digests: `status_table_digest_sha256`, `empty_status_digest_sha256`, `subdivided_status_digest_sha256`, `aggregate_new_SD14_digest_sha256`, `status_run_ledger_digest_sha256`, and `status_run_ledger_rows=53882`.
- Symmetry or quotient reductions: NONE introduced by this packet.
- Missing cases: NONE inside assigned SD13 shard `sd13-004` after replacing all non-empty rows by restartable SD14 children. The new SD14 children remain pending and are not certified by this packet.

## Evidence
- Scripts/tables:
  ```text
  packet_id = routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_4_batch_server
  selected_mode = filter
  workers = 120
  chunksize = 32
  rows_jsonl = not_written
  status_table_digest_sha256 = a70864cb17b5388685f92f2665dbb2e401f74b17a3a9e7c6487ca421db69b27c
  empty_status_digest_sha256 = b5a6f80e78413e45247dd15f5fc79e44fc6b56540e4c1201d40f491fa97b80b8
  subdivided_status_digest_sha256 = 04d4647dc54846ed326d5511c269b44d67b1669835f09c81b3e6a24dc47401d8
  aggregate_new_SD14_digest_sha256 = 8425a2c3a31bab41f13ae32931773222118ecf9a7a42dbe194816ba94b348a62
  status_run_ledger_digest_sha256 = dc56ba55367b0a67be92357e368646383e3f0d31d2ebddb8ce44ca0b7d5e7f5a
  status_run_ledger_rows = 53882
  ```
- Accepted-row and exact-replay counts:
  ```text
  accepted_row_counts = { k2_Delta4: 386157 }
  exact_checks = { k2_Delta4: 386157 }
  filter_candidates_sent_to_exact_replay = { k2_Delta4: 386157 }
  ```
- Representative checks:
  - The runner constructs exact rows `S_23`, `S_15`, and `k2_Delta4` from `Fraction` arithmetic through the bundled `rspr_bernstein.py`.
  - In `selected_mode=filter`, floating interval checks only decide whether a row is sent to exact replay. Exact acceptance requires `row_upper` followed by Bernstein upper-bound check `upper <= 0`.
  - The only exact accepted row in this server packet is `k2_Delta4`. The report has no accepted `S_23` or `S_15` rows and no exact checks for those rows.
  - Filter skips are not empty certificates. A row not accepted by exact replay is assigned `status=subdivided` and emits canonical SD14 children by strict-coordinate halving.
  - The runner's `split_child_lines` uses `strict_coords_from_family`, so `AX_1235` produces 16 SD14 children and `AX_125` produces 8 SD14 children. This matches the mixed-arity arithmetic above.
  - The first and last input SD13 lines in the returned report match the manifest entries for shard `sd13-004`; the first and last new SD14 lines are consistent with the runner's stage `SD14` child construction.
- Reproducibility notes:
  - I did not rerun the full 2,000,000-row exact replay locally. This audit checks the returned packet against the bundle README, runner constants and semantics, manifest shard entry, direct file checksums, and internal count/digest/arithmetic consistency.
  - The server did not write a per-row JSONL sidecar (`rows_jsonl=not_written`), so independent recomputation of `status_table_digest_sha256` and `aggregate_new_SD14_digest_sha256` would require rerunning the server computation. This does not block accepting the returned markdown packet as local finite evidence, but these digest fields should be carried forward for any future SD14 restart packet.

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK386_SD13_SHARD_SD13_004_PROCESSED = 2000000
  PARTIAL_SMOKE = 0
  SENTINEL = ALPHA_SD13_SHARD4_DONE
  SELECTED_MODE = filter
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 386157
  SUBDIVIDED = 1613843
  STILL_PENDING = 0
  NEW_SD14_RESTARTABLE_CHILDREN = 17238456
  DECLARED_SD13_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported: local processing of rank-386 taxonomy-seed SD13 shard `sd13-004` only. Within this assigned shard, every processed SD13 row is either locally Hurwitz-empty by exact `k2_Delta4` Bernstein upper-bound replay or replaced by finite restartable SD14 children.
- Remaining proof obligations:
  - Process the `17238456` new SD14 children produced from shard `sd13-004`.
  - Process or incorporate the other SD13 shards according to the active route ledger, including shards `sd13-005` and `sd13-006`, and respecting the already separate status of shard `sd13-001`.
  - Do not count filter skips as Hurwitz-empty certificates; only exact accepted `k2_Delta4` rows above are empty evidence.
  - Full alpha-exterior closure remains open.
  - Global `BND_(2,4)` closure remains open.
  - Off-chart closure remains open.
  - No theorem proof, counterexample, no-common-`P^5` obstruction, dependency bridge, final assembly, or branch exhaustion is supplied by this computation packet.

## Recommendation
PASS_AUDIT for the returned rank-386 taxonomy-seed SD13 shard `sd13-004` server packet, as local/non-terminal finite computation evidence only.

Restartable next action: dispatch finite processing for the `17238456` canonical SD14 children recorded by `aggregate_new_SD14_digest_sha256=8425a2c3a31bab41f13ae32931773222118ecf9a7a42dbe194816ba94b348a62`, or continue the queued SD13 shard processing for `sd13-005`/`sd13-006`, preserving this packet's local scope and digest ledger.

Non-terminal warnings: this packet is not processing the new SD14 children, not processing shard `sd13-005` or `sd13-006`, not full alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a proof, not a counterexample, and not branch exhaustion.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_4_batch_1.md
