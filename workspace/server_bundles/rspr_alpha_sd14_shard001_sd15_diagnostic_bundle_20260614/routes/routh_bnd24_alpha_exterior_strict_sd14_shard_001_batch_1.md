# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: ABSENT
- `/home/gdk/guodk/InformalCodex/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_rep_shards_001_002_bundle_20260614/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_rep_shards_001_002_bundle_20260614/research_outputs/run_alpha_sd14_rep_shards_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_rep_shards_001_002_bundle_20260614/research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shards_001_002_batch_server.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_rep_shards_001_002_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_sd14_shard_manifest_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_rep_shards_001_002_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_sd13_subchildren_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_rep_shards_001_002_bundle_20260614/routes/routh_bnd24_alpha_exterior_strict_sd12_subchildren_batch_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: returned server packet claim for representative strict rank-385 SD14 shard `sd14_shard_001`.
- Computation artifacts: bundle README, runner, returned server packet, shard manifest, parent SD13 packet, and source SD12 packet listed above.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_sd14_shard_001_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, manifest, returned packet, runner, or non-assigned sidecar was edited. This audit is local and non-terminal.

Source hashes checked:

```text
prompt_sha256: 5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1
STATUS_sha256: ced14c2c12e6a1ffd1b595d38ac4bd4219c66b30e0232458daf4d008ce579d88
problem_sha256: 48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5
bundle_README_sha256: 78f9025724455b374a0dacf9f34cdffd8489195c2e38f0a91a26bdd6e95213ea
server_packet_sha256: a16000abb9d3fd3e94bb842762abbe64e5200593f19aa18c1d81e5072039dc6c
runner_sha256: c5f7b3855b26623b0b217674f11f634280cb0e1e5ac6f8c30c563726764dcdc6
manifest_packet_sha256: bca5ab5f7c2e516261c121dec53d963ba45f6cd858ba1a3998baa54a9a42d1ee
parent_sd13_packet_sha256: 2e715bfe2fd66b28e7c9dfc61e6abcf8a20fdcc8d230401cc8a1524f5c74d5d8
source_sd12_packet_sha256: fdc1c4fe2a232673407485a06388260f88e2eb7e95076751dd7dad06c558aeb4
```

## Finite Universe
- Parameters:
  ```text
  local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
  rank_or_sidecar: 385
  shard_id: sd14_shard_001
  line_start: 1
  line_end: 2000000
  expected_count: 2000000
  manifest_digest: 29d1386e46f7c525bee57ca085938f34beb83f4d16fe29e8faadd561f842a2c4
  source_rank_or_sidecar: 381 canonical SD14 stream
  input_source_rank: 379 SD12 status table
  parent_selected_mode: filter
  selected_mode: filter
  H: 23/1000
  G: 4817457/102400000
  alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
  ```
- Constraints:
  - The shard input stream must be exactly the manifest stream for `sd14_shard_001`, using SHA-256 over each full UTF-8 input line with one trailing newline.
  - The returned packet is accepted only if `partial_smoke=0`, the input count equals the manifest count, and the reconstructed input digest equals the manifest digest.
  - The runner reconstructs the shard from the bundled rank-379 SD12 status table, replays rank-381 SD13 parent outcomes, then applies the rank-353 directed selected/Hurwitz row policy to the SD14 rows.
  - Rows not accepted by exact selected/Hurwitz replay are replaced by canonical SD15 strict-coordinate halvings.
- Boundary cases:
  - SD internal split faces inherit the lower-child assignment convention from the parent manifest.
  - Shard processing is local finite evidence only. It is not global alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a theorem proof, not a counterexample, and not branch exhaustion.

## Exhaustiveness
- Argument:
  1. The returned packet is a full run for shards `001` and `002`: `partial_smoke=0`, `input_count=4000000`, and `expected_count=4000000`.
  2. For shard `001`, the returned packet records `input_count=2000000` and `expected_count=2000000`.
  3. The shard input digest is confirmed:
     ```text
     digest_expected:      29d1386e46f7c525bee57ca085938f34beb83f4d16fe29e8faadd561f842a2c4
     digest_reconstructed: 29d1386e46f7c525bee57ca085938f34beb83f4d16fe29e8faadd561f842a2c4
     digest_confirmed: 1
     ```
  4. The first and last input lines in the returned packet match the manifest endpoint lines for shard `001`.
  5. The reported outcome counts cover the full shard:
     ```text
     S_23_selected_empty: 0
     S_15_selected_empty: 0
     Hurwitz_empty: 0
     subdivided: 2000000
     still_pending: 0
     ```
  6. The child-count arithmetic is internally consistent for the homogeneous family `AX_1234__StrictStrictStrictStrictLo`: every subdivided row has four strict coordinates, hence `2000000 * 16 = 32000000` SD15 children.
  7. The packet records a restart-child aggregate digest:
     ```text
     aggregate_new_SD15_digest_sha256: 9a756381b1ed51144cdddaeed24885af824dca2d0c8200ff2c9b7ef2c6161012
     ```
  8. The status digests are internally consistent with all rows being subdivided and no empty rows:
     ```text
     status_table_digest_sha256:     8f5670a9155346b4f0ff778e5f24cb3fc96a24c3fdcc6ae8290ff80fc0e648d8
     subdivided_status_digest_sha256: 8f5670a9155346b4f0ff778e5f24cb3fc96a24c3fdcc6ae8290ff80fc0e648d8
     empty_status_digest_sha256:     e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
     ```
- Symmetry or quotient reductions: none introduced by this audit. The run uses the representative stream already recorded by the rank-385 manifest.
- Missing cases: NONE for local shard-001 row processing in the returned packet. The `32000000` SD15 children are restartable pending children, not closed cases.

## Evidence
- Scripts/tables:
  - Returned packet: `research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shards_001_002_batch_server.md`.
  - Runner: `research_outputs/run_alpha_sd14_rep_shards_server_parallel.py`.
  - Manifest: `routes/routh_bnd24_alpha_exterior_strict_sd14_shard_manifest_1.md`.
  - Source SD12 packet hash is confirmed by the returned packet:
    ```text
    source_file_sha256_expected: fdc1c4fe2a232673407485a06388260f88e2eb7e95076751dd7dad06c558aeb4
    source_file_sha256:          fdc1c4fe2a232673407485a06388260f88e2eb7e95076751dd7dad06c558aeb4
    ```
  - Manifest totals carried by the returned packet:
    ```text
    total_sd14_count_from_manifest: 33065306
    total_sd14_digest_from_manifest: 9239ac67fe77c879309d937b946548d8f76eddeca0bc5f0406b736f2dd97eb81
    ```
- Representative checks:
  - `shard_id=sd14_shard_001`, `line_start=1`, `line_end=2000000`.
  - Input family counts are exactly:
    ```json
    {"AX_1234__StrictStrictStrictStrictLo": 2000000}
    ```
  - Accepted row counts, exact row checks, filter candidates, and upper-bound samples are all empty for shard `001`.
  - First SD15 child is the lower child of the first SD14 input line. Last SD15 child is the upper child of the last SD14 input line. The displayed q-intervals are the expected halvings from denominator `16384` to denominator `32768`.
- Reproducibility notes:
  - `rows_jsonl` was not written, so this audit relies on the returned packet's aggregate ledgers, endpoint lines, and digest gates.
  - The digest-confirmed shard input stream is enough to map the returned counts to manifest shard `001`.
  - No selector, adaptive LP, all-frequency, open-face, or proof-level certificate is accepted here. The local result is pure selected/Hurwitz-empty-or-subdivide bookkeeping for this shard.

## Conclusion Mapping
- Computation result: `PASS_AUDIT` for local representative strict rank-385 SD14 shard `sd14_shard_001` only.
- Mathematical claim supported: the manifest shard `sd14_shard_001` was fully processed by the returned finite computation packet. No rows were certified empty by selected/Hurwitz rows; all `2000000` rows were replaced by `32000000` restartable canonical SD15 children with aggregate digest `9a756381b1ed51144cdddaeed24885af824dca2d0c8200ff2c9b7ef2c6161012`.
- Remaining proof obligations:
  - Process or otherwise discharge the `32000000` SD15 restart children.
  - Do not infer any result for shard `002` from this shard-001 pass.
  - Remaining SD14 shards, full alpha-exterior closure, global `BND_(2,4)` closure, off-chart closure, selector-atlas bridges, theorem proof, counterexample/obstruction status, final assembly, and branch exhaustion all remain open.

## Recommendation
PASS_AUDIT for the declared local/non-terminal shard-001 computation only. The Orchestrator may update shard `001` as locally processed into `32000000` restartable SD15 children, but must not record global closure or proof-level verification from this audit.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_sd14_shard_001_batch_1.md
