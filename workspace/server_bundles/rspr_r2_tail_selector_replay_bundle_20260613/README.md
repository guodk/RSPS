# RSPR R2 Tail Selector Replay Bundle

This standalone bundle replays candidate selectors on the latest R2 `q2`
side-1 frequency-tail endpoint-witness universe.

It uses the complete 4096-row extraction sidecar:

- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json`

Default run:

```bash
bash run_default.sh
```

The default tests the two exact `p5` midpoint candidate selectors from the
endpoint sidecar at max frequency depth `42`, recomputing Hurwitz `Delta4`.
On a 128-core server, the default uses `WORKERS=120`.

Optional runs:

```bash
bash run_smoke.sh
bash run_aggressive.sh
SELECTOR_SET=all bash run_default.sh
MAX_DEPTH=46 bash run_default.sh
```

Returned reports are computation evidence only. They need fresh Computation
Auditor review before proof use. They are not a proof, counterexample,
no-common-`P^5` obstruction, full R2 closure, or branch exhaustion.
