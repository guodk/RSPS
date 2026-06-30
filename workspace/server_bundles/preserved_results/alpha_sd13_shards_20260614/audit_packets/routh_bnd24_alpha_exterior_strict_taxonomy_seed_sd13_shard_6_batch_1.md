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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_5_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd13_shard6_bundle_20260614/research_outputs/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_6_batch_server.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: returned server packet for rank-386 taxonomy-seed SD13 shard `sd13-006`.
- Computation artifacts: returned shard-6 server report, rank-386 SD13 shard manifest, strict factor ledger, prior shard audit packets, and status/synthesis context.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_6_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch file, existing route packet, verifier/regulator/synthesis packet, or non-assigned sidecar was edited.

## Finite Universe
- Parameters:
  ```text
  workspace target = fifth-order interval-family robust SPR synthesis
  local chart = r=1/4 selected BND_(2,4) strict alpha-exterior
  assigned rank = 386 taxonomy-seed SD13 shard processing
  shard_id = sd13-006
  processed global SD13 lines = 10000001-11644348
  input_count = expected_count = 1644348
  selected_mode = filter
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Assigned shard digest:
  ```text
  expected = 5b66a0ae60196fc2d9cdfbaeacd2b3203fe3e8b7e9fb791b4d15eb6f55a85f94
  reconstructed = 5b66a0ae60196fc2d9cdfbaeacd2b3203fe3e8b7e9fb791b4d15eb6f55a85f94
  confirmed = 1
  ```
- Input family counts:
  ```text
  AX_125__StrictStrictLoLoStrict = 1089344
  AX_13__StrictLoStrictLoLo = 22672
  AX_234__LoStrictStrictStrictLo = 530176
  AX_2__LoStrictLoLoLo = 224
  AX_5__LoLoLoLoStrict = 1932
  input_family_sum = 1644348
  ```
- Constraints:
  - This is local finite computation evidence only for rank-386 taxonomy-seed SD13 shard `sd13-006`.
  - It is not a proof, not global alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, remain auxiliary and are assigned to smaller strict masks or alpha-boundary bookkeeping by the inherited manifest convention.
  - Internal subdivision faces are assigned to the lower child by the inherited restart convention.
  - This audit does not process any new SD14 child produced by shard `sd13-006`.

## Exhaustiveness
- Argument:
  1. The returned packet declares a full run, not smoke evidence: `partial_smoke=0`, shard `sd13-006`, processed range `10000001-11644348`, `input_count=1644348`, `expected_count=1644348`, `selected_mode=filter`, and terminal sentinel `ALPHA_SD13_SHARD6_DONE`.
  2. The assigned shard digest in the returned packet matches the manifest: expected and reconstructed digest are both `5b66a0ae60196fc2d9cdfbaeacd2b3203fe3e8b7e9fb791b4d15eb6f55a85f94`, with `assigned_shard_digest_confirmed=1`.
  3. The returned input family counts match the manifest exactly:
     `AX_125__StrictStrictLoLoStrict=1089344`,
     `AX_13__StrictLoStrictLoLo=22672`,
     `AX_234__LoStrictStrictStrictLo=530176`,
     `AX_2__LoStrictLoLoLo=224`, and
     `AX_5__LoLoLoLoStrict=1932`.
  4. Outcome counts exhaust the shard: `Hurwitz_empty=108251`, `subdivided=1536097`, `still_pending=0`, and `108251+1536097=1644348`.
  5. No selected-empty row is reported: `S_23_selected_empty=0` and `S_15_selected_empty=0`.
  6. The only exact accepted row is `k2_Delta4=108251`; exact row checks and filter candidates sent to exact replay are also only `k2_Delta4=108251`.
  7. Filter skips are not empty certificates. In this packet, only exact accepted `k2_Delta4` rows count as local Hurwitz-empty evidence; every row not accepted by exact replay is carried by subdivision.
  8. Shard `sd13-006` has mixed SD14 child arities by family: `AX_125` and `AX_234` have child arity `8`, `AX_13` has child arity `4`, and `AX_2` and `AX_5` have child arity `2`. Therefore I do not infer `12185536` from `subdivided` times a single fixed arity, and I do not infer per-family empty or subdivided counts from the aggregate report. As a check on the declared universe, the total possible child count before empties from the manifest arities is `13051160`; the returned runner reports the post-empty mixed-arity SD14 restart ledger as `new_SD14_children_expected=new_SD14_children_pending=12185536` and records `aggregate_new_SD14_digest_sha256`.
  9. The first and last input SD13 lines in the server report match the manifest entries for shard `sd13-006`. The server report also records first and last new SD14 lines; these are restart data for the subdivided rows, not certification of those SD14 children.
- Symmetry or quotient reductions: NONE introduced by this packet.
- Missing cases: NONE inside assigned SD13 shard `sd13-006` after replacing every non-empty row by restartable SD14 children. The `12185536` new SD14 children remain pending and are not certified here.

## Evidence
- Scripts/tables:
  ```text
  packet_id = routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_6_batch_server
  server_report_sha256 = 147912edc7eff886b459957aea412d93299f19a1612f4ddba141d49be97564c5
  manifest_sha256 = 5521dc1b64227aed49bdd2d5d12a22213b2a6bfd967ea90f95e090131448bf85
  factor_ledger_sha256 = cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513
  source_file_sha256 = 3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17
  source_sd12_digest_from_rank380 = fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
  total_sd13_count_from_manifest = 11644348
  total_sd13_digest_from_manifest = 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
  rows_jsonl:not_written
  ```
- Reported outcome and digest ledger:
  ```text
  S_23_selected_empty = 0
  S_15_selected_empty = 0
  Hurwitz_empty = 108251
  subdivided = 1536097
  still_pending = 0
  new_SD14_children_expected = 12185536
  new_SD14_children_pending = 12185536
  status_table_digest_sha256 = 7aab82af925b20ae3b7858001113b35dfcbd07b6a84f32249b13ed89391165e0
  empty_status_digest_sha256 = e56312be6249a2fe5431a07c173dc12cd11db1f74381078755ee06ef2d6c4464
  subdivided_status_digest_sha256 = 86bfd7c5d8b0a9b393b355a9b56d9938ef47c0928da78ab2def264927d1a5f4c
  aggregate_new_SD14_digest_sha256 = d1d2187825c22e8d2ab86ac416a4c40b7ef3ed0c306c772e1ed7c1e5efec030d
  status_run_ledger_digest_sha256 = 4e6dba507b145df5b951c685882a324c101e6bd15f063363cbadb9427d61a892
  status_run_ledger_rows = 31015
  rows_jsonl = not_written
  ```
- Accepted-row and exact-replay counts:
  ```text
  accepted_row_counts = { k2_Delta4: 108251 }
  exact_row_checks = { k2_Delta4: 108251 }
  filter_candidates_sent_to_exact_replay = { k2_Delta4: 108251 }
  ```
- Representative checks:
  - `partial_smoke=0`, `selected_mode=filter`, and sentinel `ALPHA_SD13_SHARD6_DONE` were all present in the returned report.
  - The manifest records shard `sd13-006` with line range `10000001-11644348`, count `1644348`, digest `5b66a0ae60196fc2d9cdfbaeacd2b3203fe3e8b7e9fb791b4d15eb6f55a85f94`, and the same five family counts.
  - Mechanical string comparison gave `first_input_matches_manifest=1` and `last_input_matches_manifest=1`.
  - The status-run ledger begins with alternating `subdivided` and `Hurwitz_empty` runs, consistent with the reported nonempty mix and the first new SD14 line coming from the first subdivided input row.
  - The server report records first and last new SD14 lines and the aggregate new-SD14 digest `d1d2187825c22e8d2ab86ac416a4c40b7ef3ed0c306c772e1ed7c1e5efec030d`; these fields should be carried forward for future SD14 restart processing.
- Reproducibility notes:
  - I did not rerun the full `1644348`-row exact replay locally. This audit checks the returned markdown report against the shard manifest, prior shard packet conventions, source/status context, and internal count/digest/arithmetic consistency.
  - The server did not write a per-row JSONL sidecar (`rows_jsonl=not_written`), so independent recomputation of `status_table_digest_sha256`, `empty_status_digest_sha256`, `subdivided_status_digest_sha256`, and `aggregate_new_SD14_digest_sha256` would require rerunning the server computation. This does not block acceptance of the returned packet as local finite evidence, but the digest fields should be preserved for restart and later audit work.

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK386_SD13_SHARD_SD13_006_PROCESSED = 1644348
  PARTIAL_SMOKE = 0
  SENTINEL = ALPHA_SD13_SHARD6_DONE
  SELECTED_MODE = filter
  S_23_SELECTED_EMPTY = 0
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 108251
  SUBDIVIDED = 1536097
  STILL_PENDING = 0
  NEW_SD14_RESTARTABLE_CHILDREN = 12185536
  DECLARED_SD13_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported: local processing of rank-386 taxonomy-seed SD13 shard `sd13-006` only. Within this assigned shard, every processed SD13 row is either locally Hurwitz-empty by exact `k2_Delta4` evidence or replaced by finite restartable SD14 children.
- Remaining proof obligations:
  - Process the `12185536` new SD14 children produced from shard `sd13-006`.
  - The six rank-386 taxonomy-seed SD13 shards `sd13-001` through `sd13-006` now have local audit packets available and are locally processed, conditional on this packet's `PASS_AUDIT`. Their SD14 restart children remain pending.
  - Do not count filter skips as empty certificates.
  - Full alpha-exterior closure remains open.
  - Global `BND_(2,4)` closure remains open.
  - Off-chart closure remains open.
  - No theorem proof, counterexample, no-common-`P^5` obstruction, dependency bridge, final assembly, or branch exhaustion is supplied by this computation packet.

## Recommendation
PASS_AUDIT for the returned rank-386 taxonomy-seed SD13 shard `sd13-006` server packet, as local/non-terminal finite computation evidence only.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_6_batch_1.md
