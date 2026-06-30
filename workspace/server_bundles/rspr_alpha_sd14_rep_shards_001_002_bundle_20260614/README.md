# Alpha Representative SD14 Shards 001-002 Server Bundle

This standalone bundle processes representative strict rank-385 SD14 shards
`sd14_shard_001` and `sd14_shard_002` for the local alpha-exterior strict
`BND_(2,4)` lane.

Run a quick check first:

```bash
bash run_smoke.sh
```

Run the full two-shard batch on the 128-core server:

```bash
bash run_default.sh
```

Useful environment variables:

```bash
WORKERS=120                 # worker processes
CHUNKSIZE=32                # multiprocessing chunk size
PROGRESS_EVERY=10000        # stderr progress interval
SELECTED_MODE=filter        # current SD14 row policy
PARENT_SELECTED_MODE=filter # fixed rank-381 parent reconstruction policy
WRITE_ROWS=0                # set to 1 only if a very large per-row JSONL sidecar is needed
```

The default output is:

```text
research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shards_001_002_batch_server.md
```

The runner reconstructs the canonical SD14 stream from the bundled rank-379
SD12 status table, checks each selected SD14 shard digest against the rank-385
manifest, then applies selected/Hurwitz emptiness tests to the SD14 rows and
subdivides every survivor into canonical SD15 children.

Scope warning: the output is local finite computation evidence for SD14 shards
`001` and `002` only. It is not a proof, not full alpha-exterior closure, not
global `BND_(2,4)` closure, not off-chart closure, and not branch exhaustion.
Bring the returned `.md` report back for a fresh Computation Auditor audit
before using it as accepted evidence.
