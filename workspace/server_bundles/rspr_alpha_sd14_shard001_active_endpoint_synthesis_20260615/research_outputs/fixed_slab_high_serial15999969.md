# Alpha SD14 Fixed-Slab Cutting Plane Diagnostic

classification: exploratory-diagnostic-not-proof-evidence

This local diagnostic freezes one frequency slab and asks whether a selector can make the exact Bernstein frequency test positive on that fixed slab. It is not a closure certificate until audited.

## Parameters

```text
serial: 15999969
window: w2
source_slab_file: research_outputs/lp8_iter2_forced_p2upper_p5lower_replay_depth20.rows.jsonl
focus_slab: [949021/1048576,474511/524288]
max_cycles: 20
max_combos: 0
force_active_bound: []
lower: 1/1000000
max_main_coeff: 20000
max_p5: 10
```

## Cycle Log

```text
cycle 1: cuts=1 attempted=792 feasible_float=42 status=fixed_slab_positive value=1000 selector=(1,5993310982920743348383056305795063953601182406829119521369669456494340173264969449307020747999618349035843206227391580581377061367617122321890338871836285177581958093/912213100506187487045828100359782135354083510829334901521016859181648142824642452253931697614718869118499050141105189565385672061902766063926780525655249909080000,1/1000000,1/1000000,1/1000000,1/1000000)
```

## Final Cut Ledger

```text
cut1: source=initial_fixed_slab vertex=k1 index=(1, 1, 1, 1, 1, 1, 0) slab=[949021/1048576,474511/524288]
```
