# Computation Status

Classification: `stopped-r2-mixed-closure-16`.

This `closure_16` attempt was stopped before producing a verified closure
ledger.  The run was not completed and should not be treated as a closed
computation packet.

## Stop Reason

The attempted `run_r2_monotone_boundary_closure_16.py` path became too heavy:

```text
direction_probe/classify work was too expensive for a bounded diagnostic run.
The restarted script also used a process pool and created multiple same-name
child processes, creating a risk of repeated or concurrent execution around the
same report target.
```

The abnormal process group was stopped by the human operator.  No further
`closure_16` computation should be launched automatically from this packet.

## Partial Observations Before Stop

The interrupted q5/q2 pass had reached the following console-level summary
before the later direction probe was stopped:

```text
65 closure-14 k2,Delta4 mixed residual parents.
260 q5/q2 children.
Hurwitz-positive children: 120
Hurwitz-empty children:    0
Hurwitz-mixed children:    140

selector-positive children: 115
frequency residual children: 5
Hurwitz-empty children:      0
k2,Delta4 mixed children:    140
```

These observations are diagnostic only because the run was interrupted before a
complete, safely written ledger was produced.

## Restart Policy

Do not restart `closure_16` automatically.  A future retry should first remove
the repeated-process risk and replace the expensive `direction_probe/classify`
path with a bounded, single-writer diagnostic plan.

R2_MONOTONE_BOUNDARY_CLOSURE_16_STOPPED output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_16.md
