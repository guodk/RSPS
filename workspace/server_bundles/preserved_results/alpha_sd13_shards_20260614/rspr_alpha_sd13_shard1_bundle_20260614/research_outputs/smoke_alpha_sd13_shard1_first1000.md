# Computation Packet

Classification: `local-finite-computation-packet`.

This packet processes rank-386 taxonomy-seed SD13 shard `sd13-001` only. It is not a proof, not global alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a counterexample, and not branch exhaustion.

## Scope

```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_1_batch_server
shard_id: sd13-001
partial_smoke: 1
processed_line_range: 1-1000
input_count: 1000
expected_count: 2000000
selected_mode: filter
workers: 4
chunksize: 8
elapsed_seconds: 0.317
```

## Shard Reconstruction

```text
source_file_sha256: not_computed
source_file_hash_elapsed_seconds: 0.0
source_sd12_digest_from_rank380: fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
total_sd13_count_from_manifest: 11644348
total_sd13_digest_from_manifest: 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
assigned_shard_digest_expected: 121021d8bf24b733f3cb6ece1c067479e11756a4b15a54ad29e0f1d8b9992262
assigned_shard_digest_reconstructed: 6fa9929ec894cd44a27e7fc177e596a5c1ead01d30d8a3cf22c94a2c269652cb
assigned_shard_digest_confirmed: 0
```

## Outcomes

```text
S_23_selected_empty: 0
S_15_selected_empty: 0
Hurwitz_empty: 0
subdivided: 1000
still_pending: 0
new_SD14_children_expected: 16000
new_SD14_children_pending: 16000
status_table_digest_sha256: 8cc9d88764ce0eeaf22cec2c4b1c60b801288ad03cfe439d9b7687db5107e7c7
empty_status_digest_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
subdivided_status_digest_sha256: 8cc9d88764ce0eeaf22cec2c4b1c60b801288ad03cfe439d9b7687db5107e7c7
aggregate_new_SD14_digest_sha256: be6190e7a6152d8fb56d73ce3cff30cb952cc5bab1d225fc2d32b5fdaea2b84b
status_run_ledger_digest_sha256: 0dbab41f57e1adace171971b2f53950caf4dda75bfcf5fbee7e8d7c1a80fc932
status_run_ledger_rows: 1
rows_jsonl: not_written
```

Input family counts:

```json
{
  "AX_1235__StrictStrictStrictLoStrict": 1000
}
```

Accepted row counts:

```json
{}
```

Exact row checks:

```json
{}
```

Filter candidates sent to exact replay:

```json
{}
```

Status run ledger first rows:

```text
1-1000 subdivided
```

Upper-bound samples:

```json
{}
```

First input SD13 line:

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h5N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h5N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h5N00000000000__SD13__h1N000000000000_h2N000000000000_h3N000000000000_h5N000000000000 | h1:q=[0,1/8192]; h2:q=[0,1/8192]; h3:q=[0,1/8192]; h5:q=[0,1/8192]
```

Last input SD13 line:

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h5N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000001_h5N0000000001__SD12__h1N00000000001_h2N00000000001_h3N00000000011_h5N00000000010__SD13__h1N000000000010_h2N000000000011_h3N000000000111_h5N000000000101 | h1:q=[1/4096,3/8192]; h2:q=[3/8192,1/2048]; h3:q=[7/8192,1/1024]; h5:q=[5/8192,3/4096]
```

First new SD14 line:

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h5N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h5N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h5N00000000000__SD13__h1N000000000000_h2N000000000000_h3N000000000000_h5N000000000000__SD14__h1N0000000000000_h2N0000000000000_h3N0000000000000_h5N0000000000000 | h1:q=[0,1/16384]; h2:q=[0,1/16384]; h3:q=[0,1/16384]; h5:q=[0,1/16384]
```

Last new SD14 line:

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h5N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h5N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h5N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000001_h5N0000000001__SD12__h1N00000000001_h2N00000000001_h3N00000000011_h5N00000000010__SD13__h1N000000000010_h2N000000000011_h3N000000000111_h5N000000000101__SD14__h1N0000000000101_h2N0000000000111_h3N0000000001111_h5N0000000001011 | h1:q=[5/16384,3/8192]; h2:q=[7/16384,1/2048]; h3:q=[15/16384,1/1024]; h5:q=[11/16384,3/4096]
```

## Conclusion Mapping

```text
DECLARED_RANK386_SD13_SHARD_SD13_001_PROCESSED=1000
S_23_SELECTED_EMPTY=0
S_15_SELECTED_EMPTY=0
HURWITZ_EMPTY=0
SUBDIVIDED=1000
NEW_SD14_RESTARTABLE_CHILDREN=16000
DECLARED_SD13_PENDING_AFTER_REPLACEMENT=0
```

SMOKE_DONE partial packet only; do not use as computation evidence.
