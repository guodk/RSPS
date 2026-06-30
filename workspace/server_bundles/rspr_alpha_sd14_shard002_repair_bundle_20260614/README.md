# Alpha SD14 Shard 002 Repair Server Bundle

This standalone bundle retries representative strict rank-385 SD14 shard
`sd14_shard_002` for the local alpha-exterior strict `BND_(2,4)` lane.

The previous two-shard run accepted `sd14_shard_001`, but `sd14_shard_002`
failed its manifest digest gate. This repair runner changes only the parent
stream reconstruction defaults:

```text
SHARDS=002
PARENT_SELECTED_MODE=skip   # exact k2,Delta4 parent replay; no floating parent filter
SELECTED_MODE=filter        # current SD14 row policy
alpha interval = [4817457/102400000, 12043643/256000000]
```

Run a quick syntax/smoke check first:

```bash
bash run_smoke.sh
```

Run the full shard-002 repair on the 128-core server:

```bash
bash run_default.sh
```

Useful environment variables:

```bash
WORKERS=120
CHUNKSIZE=32
PROGRESS_EVERY=10000
SELECTED_MODE=filter
PARENT_SELECTED_MODE=skip
WRITE_ROWS=0
```

The default output is:

```text
research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shard_002_repair_batch_server.md
```

For the result to be usable, the report must show the manifest digest
`f1e72097e1160949893e7f0c30b6405815544666cca3c614667442c48b7dd24c` with
`digest_confirmed: 1` for shard `002`. Bring the returned `.md` report back for
a fresh Computation Auditor audit before using it as accepted evidence.
