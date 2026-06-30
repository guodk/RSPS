# Alpha SD14 Endpoint LP Diagnostic

classification: exploratory-diagnostic-not-proof-evidence

This local diagnostic converts active Bernstein endpoint failures into linear inequalities in a normalized selector `p=(1,p1,p2,p3,p4,p5)`. It searches bounded LP vertices for a single selector maximizing the minimum endpoint slack `t`. This is a strategy diagnostic only.

## Parameters

```text
limit: 8
lower: 1/1000000
max_main_coeff: 20000
max_p5: 10
max_t: 1000
max_combos: 0
force_active_bound: ['p2_upper', 'p4_lower', 'p5_lower']
extra_cut_rows: ['research_outputs/smoke2_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl', 'research_outputs/smoke3_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl', 'research_outputs/smoke4_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl', 'research_outputs/lp8_alpha_sd14_endpoint_selector_replay_depth20.rows.jsonl', 'research_outputs/lp8_iter2_forced_p2upper_p5lower_replay_depth20.rows.jsonl']
```

## Cut Universe

```text
cuts: 48
inequalities including bounds: 60
float vertex combos attempted: 29176
float feasible vertices: 0
```

Cut sources:

```text
initial_probe: 8
smoke2_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl: 8
smoke3_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl: 8
smoke4_alpha_sd14_shard001_active_endpoint_synthesis.rows.jsonl: 8
lp8_alpha_sd14_endpoint_selector_replay_depth20.rows.jsonl: 8
lp8_iter2_forced_p2upper_p5lower_replay_depth20.rows.jsonl: 8
```

Cut shapes:

```text
k1 (0, 0, 1, 0, 0, 1, 5): 32
k2 (1, 1, 1, 1, 1, 1, 5): 8
k2 (1, 1, 0, 1, 1, 0, 5): 8
```

## LP Result

No feasible LP vertex was found by the configured enumeration.
