# Computation Packet

Classification: `local-finite-computation-packet`.

This packet processes representative strict rank-385 SD14 shards `001` and `002` only. It is not a proof, not global alpha-exterior closure, not global `BND_(2,4)` closure, not off-chart closure, not a counterexample, and not branch exhaustion.

## Scope

```text
packet_id: routh_bnd24_alpha_exterior_strict_sd14_shards_001_002_batch_server
partial_smoke: 1
selected_shards: ['001', '002']
processed_line_range: 1-100
input_count: 100
expected_count: 4000000
parent_selected_mode: filter
selected_mode: filter
workers: 4
chunksize: 8
elapsed_seconds: 0.07
```

## Source And Manifest Reconstruction

```text
source_file_sha256_expected: fdc1c4fe2a232673407485a06388260f88e2eb7e95076751dd7dad06c558aeb4
source_file_sha256: not_computed
source_file_hash_elapsed_seconds: 0.0
source_sd12_status_digest_from_rank379: 9202fc15c7d69bd4d1452866c58a2cc1c5855998f4df8bf4d888081d848976b7
rank381_sd13_count_from_packet: 2323742
rank381_sd13_digest_from_packet: 9ebf6b7fe7fa12190e87953baa44843a0038ba2158b1d3caa9943c2d2733c495
total_sd14_count_from_manifest: 33065306
total_sd14_digest_from_manifest: 9239ac67fe77c879309d937b946548d8f76eddeca0bc5f0406b736f2dd97eb81
```

Parent reconstruction counters:

```json
{
  "sd12_status_rows_scanned": 1,
  "sd12_status_subdivided": 1,
  "sd12_subdivided_rows_used": 1,
  "sd13_parent_replay_count": 7,
  "sd13_parent_subdivided": 7
}
```

## Combined Outcomes

```text
S_23_selected_empty: 0
S_15_selected_empty: 0
Hurwitz_empty: 0
subdivided: 100
still_pending: 0
combined_new_SD15_children_expected: 1600
combined_new_SD15_children_pending: 1600
status_run_ledger_digest_sha256: fd45b70eaeef07ba96226a6050c8a303a3d4359b3efa732f5c7d3f7b5bfcb2f5
status_run_ledger_rows: 1
rows_jsonl: not_written
```

Combined input family counts:

```json
{
  "AX_1234__StrictStrictStrictStrictLo": 100
}
```

Combined accepted row counts:

```json
{}
```

Status run ledger first rows:

```text
1-100 subdivided
```

## Per-Shard Outcomes

### SD14 Shard 001

```text
shard_id: sd14_shard_001
line_start: 1
line_end: 2000000
input_count: 100
expected_count: 2000000
digest_expected: 29d1386e46f7c525bee57ca085938f34beb83f4d16fe29e8faadd561f842a2c4
digest_reconstructed: 8bff3340a74f17d58f2b2fcaab8ad1d8fedd20dc8c5adb72183c402f1d75f436
digest_confirmed: 0
S_23_selected_empty: 0
S_15_selected_empty: 0
Hurwitz_empty: 0
subdivided: 100
still_pending: 0
new_SD15_children_expected: 1600
new_SD15_children_pending: 1600
aggregate_new_SD15_digest_sha256: 8c00cb7ffa31e25042f2493e970e458f4717949c70c8ad53ddca992f401567d2
status_table_digest_sha256: 55e975144cd95c9f6ab72964a2f4a2c7de19a65f650de3513631c96f1bbe9082
empty_status_digest_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
subdivided_status_digest_sha256: 55e975144cd95c9f6ab72964a2f4a2c7de19a65f650de3513631c96f1bbe9082
```

Input family counts:

```json
{
  "AX_1234__StrictStrictStrictStrictLo": 100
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

Upper-bound samples:

```json
{}
```

First input SD14 line:

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h4N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h4N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h4N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h4N00000000000__SD13__h1N000000000000_h2N000000000000_h3N000000000000_h4N000000000000__SD14__h1N0000000000000_h2N0000000000000_h3N0000000000000_h4N0000000000000 | h1:q=[0,1/16384]; h2:q=[0,1/16384]; h3:q=[0,1/16384]; h4:q=[0,1/16384]
```

Last input SD14 line:

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h4N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h4N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h4N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h4N00000000000__SD13__h1N000000000000_h2N000000000001_h3N000000000001_h4N000000000000__SD14__h1N0000000000000_h2N0000000000010_h3N0000000000011_h4N0000000000001 | h1:q=[0,1/16384]; h2:q=[1/8192,3/16384]; h3:q=[3/16384,1/4096]; h4:q=[1/16384,1/8192]
```

First new SD15 line:

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h4N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h4N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h4N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h4N00000000000__SD13__h1N000000000000_h2N000000000000_h3N000000000000_h4N000000000000__SD14__h1N0000000000000_h2N0000000000000_h3N0000000000000_h4N0000000000000__SD15__h1N00000000000000_h2N00000000000000_h3N00000000000000_h4N00000000000000 | h1:q=[0,1/32768]; h2:q=[0,1/32768]; h3:q=[0,1/32768]; h4:q=[0,1/32768]
```

Last new SD15 line:

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h4N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h4N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h4N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h4N00000000000__SD13__h1N000000000000_h2N000000000001_h3N000000000001_h4N000000000000__SD14__h1N0000000000000_h2N0000000000010_h3N0000000000011_h4N0000000000001__SD15__h1N00000000000001_h2N00000000000101_h3N00000000000111_h4N00000000000011 | h1:q=[1/32768,1/16384]; h2:q=[5/32768,3/16384]; h3:q=[7/32768,1/4096]; h4:q=[3/32768,1/8192]
```

### SD14 Shard 002

```text
shard_id: sd14_shard_002
line_start: 2000001
line_end: 4000000
input_count: 0
expected_count: 2000000
digest_expected: f1e72097e1160949893e7f0c30b6405815544666cca3c614667442c48b7dd24c
digest_reconstructed: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
digest_confirmed: 0
S_23_selected_empty: 0
S_15_selected_empty: 0
Hurwitz_empty: 0
subdivided: 0
still_pending: 0
new_SD15_children_expected: 0
new_SD15_children_pending: 0
aggregate_new_SD15_digest_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
status_table_digest_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
empty_status_digest_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
subdivided_status_digest_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Input family counts:

```json
{}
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

Upper-bound samples:

```json
{}
```

First input SD14 line:

```text
None
```

Last input SD14 line:

```text
None
```

First new SD15 line:

```text
None
```

Last new SD15 line:

```text
None
```

## Conclusion Mapping

```text
REPRESENTATIVE_STRICT_SD14_SHARDS_PROCESSED=['001', '002']
DECLARED_SD14_ROWS_PROCESSED=100
S_23_SELECTED_EMPTY=0
S_15_SELECTED_EMPTY=0
HURWITZ_EMPTY=0
SUBDIVIDED=100
NEW_SD15_RESTARTABLE_CHILDREN=1600
DECLARED_SD14_PENDING_AFTER_REPLACEMENT=0
```

SMOKE_DONE partial packet only; do not use as computation evidence.
