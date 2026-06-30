# Alpha SD14 Transition-Band Affine Active Replay

classification: exploratory-diagnostic-not-proof-evidence

This local diagnostic replays affine active-LP cycle candidates with recursive exact Bernstein frequency subdivision.  It tests whether a candidate rejected by max-depth-zero coefficients might still certify positivity after frequency subdivision.  It is not audited proof evidence.

## Parameters

```text
rows: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614/research_outputs/selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl
limit: 2
serial_filter: []
transition_slab: [4041/8192,4043/8192]
max_depth: 6
full_affine_cuts: 3584
left_edge_selector: -
right_edge_selector: -
```

## Cycle Replay Summary

| Cycle | LP status | Active cuts | t | global min | Replay positive | Replay residual | Failure faces |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | active_lp_failed | 6 | - | - | 0 | 0 | - |
