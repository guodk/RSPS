# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_closure17_q1_shard_140_closure_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_manifest_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_1_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_3_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_4_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard5_bundle_20260614/research_outputs/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_5_batch_server.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: returned server packet for rank-386 taxonomy-seed SD13 shard `sd13-005`.
- Computation artifacts: returned shard-5 server report, rank-386 SD13 shard manifest, strict factor ledger, prior shard audit packets, and status/synthesis context.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_5_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch file, existing route packet, verifier/regulator/synthesis packet, or non-assigned sidecar was edited.

## Finite Universe
- Parameters:
  ```text
  workspace target = fifth-order interval-family robust SPR synthesis
  local chart = r=1/4 selected BND_(2,4) strict alpha-exterior
  assigned rank = 386 taxonomy-seed SD13 shard processing
  shard_id = sd13-005
  processed global SD13 lines = 8000001-10000000
  input_count = expected_count = 2000000
  selected_mode = filter
  family = AX_125__StrictStrictLoLoStrict
  strict coordinates = (1,2,5)
  Lo coordinates = (3,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Assigned shard digest:
  ```text
  expected = 8f49621ce793f03b0c6a360d546f15247a6160f024fa1eb1d4ab3f76fb2507f1
  reconstructed = 8f49621ce793f03b0c6a360d546f15247a6160f024fa1eb1d4ab3f76fb2507f1
  confirmed = 1
  ```
- Source and artifact identifiers:
  ```text
  server_report_sha256 = 0dbec739e60ecf7f4a3d244d237b1f666f0adbf2f0afe3e5217bc80e6eb83f17
  manifest_sha256 = 5521dc1b64227aed49bdd2d5d12a22213b2a6bfd967ea90f95e090131448bf85
  factor_ledger_sha256 = cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513
  prompt_sha256 = 5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1
  source_file_sha256 = 3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17
  source_sd12_digest_from_rank380 = fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
  total_sd13_count_from_manifest = 11644348
  total_sd13_digest_from_manifest = 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
  ```
- Constraints:
  - This is only local finite computation evidence for rank-386 taxonomy-seed SD13 shard `sd13-005`.
  - It is not a proof, not global alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, remain auxiliary and are assigned to smaller strict masks or alpha-boundary bookkeeping by the inherited manifest convention.
  - Internal subdivision faces are assigned to the lower child by the inherited restart convention.
  - This audit does not process any new SD14 child produced by shard `sd13-005`.

## Exhaustiveness
- Argument:
  1. The returned packet declares a full run, not smoke evidence: `partial_smoke=0`, shard `sd13-005`, processed range `8000001-10000000`, `input_count=2000000`, `expected_count=2000000`, `selected_mode=filter`, and terminal sentinel `ALPHA_SD13_SHARD5_DONE`.
  2. The assigned shard digest in the returned packet matches the manifest: expected and reconstructed digest are both `8f49621ce793f03b0c6a360d546f15247a6160f024fa1eb1d4ab3f76fb2507f1`, with `assigned_shard_digest_confirmed=1`.
  3. The returned input family count and expected family count both consist of exactly `AX_125__StrictStrictLoLoStrict=2000000`, matching the manifest for shard `sd13-005`.
  4. Outcome counts exhaust the shard: `Hurwitz_empty=94140`, `subdivided=1905860`, `still_pending=0`, and `94140+1905860=2000000`.
  5. No selected-empty row is reported: `S_23_selected_empty=0` and `S_15_selected_empty=0`.
  6. The only exact accepted row is `k2_Delta4=94140`; exact row checks and filter candidates sent to exact replay are also only `k2_Delta4=94140`.
  7. Shard `sd13-005` is entirely `AX_125`, whose strict-coordinate mask is `(1,2,5)`. Thus each subdivided row has `2^3=8` SD14 children, and the restart arithmetic is exact:
     ```text
     1905860 * 8 = 15246880
     ```
     This matches both `new_SD14_children_expected` and `new_SD14_children_pending`.
  8. The report records the required status/restart digest fields listed below.
- Symmetry or quotient reductions: NONE introduced by this packet.
- Missing cases: NONE inside assigned SD13 shard `sd13-005` after replacing every non-empty row by restartable SD14 children. The `15246880` new SD14 children remain pending and are not certified here.

## Evidence
- Scripts/tables:
  ```text
  packet_id = routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_5_batch_server
  shard_id = sd13-005
  selected_mode = filter
  workers = 120
  chunksize = 32
  rows_jsonl = not_written
  ```
- Reported outcome and digest ledger:
  ```text
  S_23_selected_empty = 0
  S_15_selected_empty = 0
  Hurwitz_empty = 94140
  subdivided = 1905860
  still_pending = 0
  new_SD14_children_expected = 15246880
  new_SD14_children_pending = 15246880
  status_table_digest_sha256 = ea59ab17db017b0ddde88b3838a22dc2aad9dad62ae358dd3239ee1afbb1c9e2
  empty_status_digest_sha256 = c5ddcfe0ba7e15b816a5c63295cf9e6c69deb8c4e148323ff424022172d4de59
  subdivided_status_digest_sha256 = 9a93d6e961c1c26839d962159700dd0e696e01c3a8d24ec34c45bca06b54c418
  aggregate_new_SD14_digest_sha256 = 4d249e07d6a826d9d1e31799b656c07cd79b0641829e722b4a0cfcaacb3ea721
  status_run_ledger_digest_sha256 = 48affcc237872246dcd01613986042ee5fc29e9f0bd59888b77b7bc405688b53
  status_run_ledger_rows = 24920
  rows_jsonl = not_written
  ```
- Accepted-row and exact-replay counts:
  ```text
  accepted_row_counts = { k2_Delta4: 94140 }
  exact_row_checks = { k2_Delta4: 94140 }
  filter_candidates_sent_to_exact_replay = { k2_Delta4: 94140 }
  ```
- Representative checks:
  - The first input SD13 line in the server report matches the manifest first line for shard `sd13-005`.
  - The last input SD13 line in the server report matches the manifest last line for shard `sd13-005`.
  - The server report records first and last new SD14 lines. These are restart data for the subdivided rows, not certification of the SD14 children.
  - Filter skips are not empty certificates. In this packet, only exact accepted `k2_Delta4` rows count as local Hurwitz-empty evidence; every row not accepted by exact replay is carried by subdivision.
- Reproducibility notes:
  - I did not rerun the full 2,000,000-row exact replay locally. This audit checks the returned markdown report against the shard manifest, prior shard packet conventions, source/status context, and internal count/digest/arithmetic consistency.
  - The server did not write a per-row JSONL sidecar (`rows_jsonl=not_written`), so independent recomputation of `status_table_digest_sha256` and `aggregate_new_SD14_digest_sha256` would require rerunning the server computation. This does not block acceptance of the returned packet as local finite evidence, but the digest fields should be carried forward for any future SD14 restart packet.

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK386_SD13_SHARD_SD13_005_PROCESSED = 2000000
  PARTIAL_SMOKE = 0
  SENTINEL = ALPHA_SD13_SHARD5_DONE
  SELECTED_MODE = filter
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 94140
  SUBDIVIDED = 1905860
  STILL_PENDING = 0
  NEW_SD14_RESTARTABLE_CHILDREN = 15246880
  DECLARED_SD13_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported: local processing of rank-386 taxonomy-seed SD13 shard `sd13-005` only. Within this assigned shard, every processed SD13 row is either locally Hurwitz-empty by exact `k2_Delta4` evidence or replaced by finite restartable SD14 children.
- Remaining proof obligations:
  - Process the `15246880` new SD14 children produced from shard `sd13-005`.
  - Process or incorporate the remaining SD13 shard work, including shard `sd13-006`, under the active route ledger.
  - Do not count filter skips as empty certificates.
  - Full alpha-exterior closure remains open.
  - Global `BND_(2,4)` closure remains open.
  - Off-chart closure remains open.
  - No theorem proof, counterexample, no-common-`P^5` obstruction, dependency bridge, final assembly, or branch exhaustion is supplied by this computation packet.

## Recommendation
PASS_AUDIT for the returned rank-386 taxonomy-seed SD13 shard `sd13-005` server packet, as local/non-terminal finite computation evidence only.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_5_batch_1.md
