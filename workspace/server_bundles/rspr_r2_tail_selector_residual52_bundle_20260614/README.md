# RSPR R2 Tail Selector Residual52 Bundle

This standalone bundle targets only the 52 rows left open by the audited
midpoint selector replay:

```text
row4045..row4096
source_base_family=tail04:frequency056
q1leaf16332..16383_of_16384
```

It is a non-bisection active-row selector synthesis/replay packet. It parses
the midpoint replay failures, extracts the new `k2/hatF` top-endpoint active
linear constraints, synthesizes exact rational selector candidates, and replays
full exact `frequency_positive` on the 52 parent boxes.

It is local computation evidence only. Returned reports still need fresh
Computation Auditor review before proof use.

## Files

- `research_outputs/run_r2_tail_selector_residual52_synthesis_server_parallel.py`
- `tools/rspr_bernstein.py`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42_audit_1.md`

## Run

Smoke test:

```bash
bash run_smoke.sh
```

Default focused run:

```bash
bash run_default.sh
```

Aggressive wider candidate run:

```bash
bash run_aggressive.sh
```

Environment overrides:

```bash
WORKERS=120 MAX_DEPTH=48 CANDIDATE_MODE=wide bash run_default.sh
```

Expected default output:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_residual52_synthesis_focused_depth46.md
```

Please copy back the output Markdown file and its sibling `.rows.jsonl` sidecar.
