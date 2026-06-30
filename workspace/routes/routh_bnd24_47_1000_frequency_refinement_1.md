# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_bnd24_next_shell_after_23_500_certificate_1.md`
- `routes/routh_bnd24_next_shell_after_9_200_certificate_1.md`
- `routes/routh_bnd24_residual_outside_height_window_certificate_1.md`
- `routes/routh_boundary_sector_leaf_certification_batch_2.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No workspace route or log file was written in the active sandbox.

## Finite Universe
Attempted shell:
```text
r = 1/4,
23/500 <= h_j <= 47/1000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 23/500 + x_j/1000 = (46+x_j)/1000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Accepted vertices:
```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Fixed selector:
```text
b(s)=(s+1)^5.
```

## Exhaustiveness
The two blocked frequency slabs for the full shell `23/500<=h_j<=47/1000` were **not repaired** in this stopped packet.

No smaller endpoint strictly between `23/500` and `47/1000` was certified before the stop request. Inherited certified all-large local `BND_(2,4)` coverage remains:
```text
23/1000 <= h_j <= 23/500.
```

## Evidence
The previous packet already established selected-leaf placement and Hurwitz positivity on the attempted shell. Replay checksum reproduced the same ledgers:

Selected leaf:
```text
k1 S1,...,S5 lower bounds:
3203/500, 16029669/250000, 90078796853/125000000,
918090538526271/500000000000,
224748250687178757/500000000000000

k2 S1,S2,S3 lower bounds:
1449/125, 4540261/62500, 13186099/200000

S_24(k2) Bernstein range:
[-26309634568681/500000000000, -99104829201/1953125000]
```

Hurwitz lower bounds are all positive as recorded in `routes/routh_bnd24_next_shell_after_23_500_certificate_1.md`.

Remaining exact certificate-format blockers for `k2`:
```text
[15/32,31/64] lower bound: -1481159/67108864000
[31/64,1/2]   lower bound: -45579/104857600
```

Strict endpoint ledgers remain:
```text
t=0:       F_i(0)=a_i5 >= 703/1000 > 0.
infinity: b0=1.
```

These negative Bernstein controls are certificate-format blockers only. No exact fixed-selector failure and no target obstruction is claimed.

## Conclusion Mapping
Computation result:
```text
NO_REPAIR_CERTIFIED_FOR_47_1000_SHELL
```

Supported local claim remains only:
```text
23/1000 <= h_j <= 23/500
```
in the `r=1/4` all-large local `BND_(2,4)` chart.

## Recommendation
`ROUTE_REPAIR_NEEDED`.

Next owner/action: Computation Auditor should resume this exact target, first splitting only `[15/32,31/64]` and `[31/64,1/2]`. A faster replay route is available: for fixed `b=(s+1)^5`, `hat F_i` is affine in the five height variables, so tensor Bernstein in height reduces to the 32 shell corners plus exact univariate Bernstein coefficients in the frequency-slab coordinate. If that still blocks, then try a rational height endpoint below `47/1000` and above `23/500`.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_47_1000_frequency_refinement_1.md
