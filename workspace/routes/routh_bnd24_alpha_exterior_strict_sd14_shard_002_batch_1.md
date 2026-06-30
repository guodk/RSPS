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
- Claim file: returned server packet claim for representative strict rank-385 SD14 shard `sd14_shard_002`.
- Computation artifacts: bundle README, runner, returned server packet, shard manifest, parent SD13 packet, and source SD12 packet listed above.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_sd14_shard_002_batch_1.md`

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
  shard_id: sd14_shard_002
  line_start: 2000001
  line_end: 4000000
  expected_count: 2000000
  manifest_digest: f1e72097e1160949893e7f0c30b6405815544666cca3c614667442c48b7dd24c
  source_rank_or_sidecar: 381 canonical SD14 stream
  input_source_rank: 379 SD12 status table
  parent_selected_mode: filter
  selected_mode: filter
  H: 23/1000
  G: 4817457/102400000
  alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
  ```
- Constraints:
  - The shard input stream must be exactly the manifest stream for `sd14_shard_002`, using SHA-256 over each full UTF-8 input line with one trailing newline.
  - The returned packet can support shard `002` only if `partial_smoke=0`, the input count equals the manifest count, and the reconstructed input digest equals the manifest digest.
  - The digest gate is load-bearing because all selected/Hurwitz counts are meaningful only for the manifest shard stream.
- Boundary cases:
  - SD internal split faces inherit the lower-child assignment convention from the parent manifest.
  - This audit does not decide whether the runner, manifest, or parent replay convention should be repaired. It records that the returned shard-002 stream is not digest-confirmed as the manifest shard.

## Exhaustiveness
- Argument:
  1. The returned packet is a full two-shard run, not a smoke run: `partial_smoke=0`, `input_count=4000000`, and `expected_count=4000000`.
  2. For shard `002`, the returned packet reports the expected row count:
     ```text
     input_count: 2000000
     expected_count: 2000000
     ```
  3. The shard digest gate fails:
     ```text
     digest_expected:      f1e72097e1160949893e7f0c30b6405815544666cca3c614667442c48b7dd24c
     digest_reconstructed: 814c50cca6e05a140fa19385060219111787e3d53f4c79c352be1b5488fc507a
     digest_confirmed: 0
     ```
  4. The first input line in the returned packet matches the manifest first line for shard `002`.
  5. The last input line in the returned packet does not match the manifest last line for shard `002`.
     - Manifest last-line distinguishing suffix:
       ```text
       SD11__h1N0000000010_h2N0000000011_h3N0000000101_h4N0000000111__SD12__h1N00000000100_h2N00000000111_h3N00000001010_h4N00000001110__SD13__h1N000000001001_h2N000000001110_h3N000000010100_h4N000000011100__SD14__h1N0000000010011_h2N0000000011101_h3N0000000101001_h4N0000000111001 | h1:q=[19/16384,5/4096]; h2:q=[29/16384,15/8192]; h3:q=[41/16384,21/8192]; h4:q=[57/16384,29/8192]
       ```
     - Returned packet last-line distinguishing suffix:
       ```text
       SD11__h1N0000000010_h2N0000000011_h3N0000000100_h4N0000000110__SD12__h1N00000000100_h2N00000000110_h3N00000001001_h4N00000001100__SD13__h1N000000001000_h2N000000001101_h3N000000010010_h4N000000011001__SD14__h1N0000000010001_h2N0000000011011_h3N0000000100101_h4N0000000110011 | h1:q=[17/16384,9/8192]; h2:q=[27/16384,7/4096]; h3:q=[37/16384,19/8192]; h4:q=[51/16384,13/4096]
       ```
  6. A separate text search found the manifest first-line and manifest last-line suffixes in the manifest packet, while the returned packet's last-line suffix occurs in the returned packet and not as shard `002`'s manifest last line.
  7. Therefore the returned shard-002 outcome counts cannot be mapped to the declared manifest shard `sd14_shard_002` without a repaired rerun or a fresh audited reconciliation of the manifest/reconstruction convention.
- Symmetry or quotient reductions: none introduced by this audit. The attempted computation is over the representative stream, but the shard-002 provenance gate fails.
- Missing cases: the declared manifest shard `sd14_shard_002` is not accepted as processed. The returned packet may describe a full 2,000,000-row stream, but it is not digest-confirmed as the manifest shard.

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
  - The returned packet records these shard-002 outcome counts on the non-confirmed stream:
    ```text
    S_23_selected_empty: 0
    S_15_selected_empty: 0
    Hurwitz_empty: 5099
    subdivided: 1994901
    still_pending: 0
    new_SD15_children_expected: 31918416
    new_SD15_children_pending: 31918416
    aggregate_new_SD15_digest_sha256: 43a562ce5b287fc02da9462e59355111d9f18a93a1ddef8c513175e5b5c4afe5
    status_table_digest_sha256: 764ee67299cdc49edf6780cd5bf57551912fb83e9dd9372155cdb82f4c64b8b8
    empty_status_digest_sha256: 40e767f3cb9fa85986ca71558632690021e0fde90b792d21864cf63359094fb5
    subdivided_status_digest_sha256: 4024cf300f06028ccf0200925a5ba24419db5963b98ec94bc2706240fb1ea788
    ```
  - The arithmetic `5099 + 1994901 = 2000000` and `1994901 * 16 = 31918416` is internally consistent for the reported homogeneous `AX_1234__StrictStrictStrictStrictLo` stream.
  - These counts are not accepted as shard-002 evidence because the stream digest and endpoint line disagree with the manifest.
- Reproducibility notes:
  - `rows_jsonl` was not written, so there is no per-row sidecar for a local row-by-row repair of the mismatch.
  - A retry should either rerun shard `002` from the manifest-confirmed stream and obtain digest `f1e72097e1160949893e7f0c30b6405815544666cca3c614667442c48b7dd24c`, or produce a fresh specialist-owned manifest/reconstruction repair packet that is itself audited before shard-002 counts are used.
  - The currently returned `ALPHA_SD14_REP_SHARDS_001_002_DONE` sentinel is not sufficient to override `digest_confirmed=0` for shard `002`.

## Conclusion Mapping
- Computation result: `ROUTE_REPAIR_NEEDED` for representative strict rank-385 SD14 shard `sd14_shard_002`.
- Mathematical claim supported: no accepted shard-002 processing claim. The packet's shard-002 selected/Hurwitz/subdivision counts are not mapped to the manifest shard because the digest mismatch remains unresolved.
- Remaining proof obligations:
  - Rerun or repair shard `002` with a manifest-confirmed input digest.
  - Do not credit the reported `5099` Hurwitz-empty rows or `31918416` SD15 restart children to manifest shard `002` unless a fresh audit accepts the repaired evidence.
  - Full alpha-exterior closure, global `BND_(2,4)` closure, off-chart closure, selector-atlas bridges, theorem proof, counterexample/obstruction status, final assembly, and branch exhaustion remain open.

## Recommendation
ROUTE_REPAIR_NEEDED. Keep shard `002` active or retry-needed in the route queue. The conclusion is non-terminal and local-only; it is not a proof, not a counterexample, not global closure, and not branch exhaustion.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_sd14_shard_002_batch_1.md
