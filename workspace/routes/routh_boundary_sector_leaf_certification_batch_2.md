# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_manifest_local_positive_embedding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_full_range_thickening_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_height_frontier_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_routh_local_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_adjacent_leaf_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_leaf_certification_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_transition_collar_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_routh_s4k2_residual_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No proof file, status file, or workspace route file was edited.

## Finite Universe
Selected residual region:
```text
BND_(2,4) all-large residual shell outside the closed local height window.

r = 1/4,
23/1000 <= h_j <= 3/80,  j=1,...,5.
```

This is outside the already closed local height window except for the shared boundary point `h_1=...=h_5=23/1000`, which is assigned first to the prior local-window packet by overlap priority.

Normalized replay coordinates:
```text
h_j = (46 + 29 x_j)/2000,  0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Fixed exact `P^5` selector:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

Endpoint ordering is strict:
```text
u1-l1 >= 1273/500, u2-l2 >= 2546/500,
u3-l3 >= 2546/500, u4-l4 >= 1273/500,
u5-l5 >= 546/1000.
```

## Exhaustiveness
This audit certifies exactly the residual shell above. It does not certify the full top-level `BND_(2,4)` leaf, the full `INF_(1,1)` leaf, or any other top-level leaf.

Overlap priority:
1. Prior certified `INF_(1,1)` local box `[0,3/200]^5`.
2. Prior certified local `BND_(2,4)` window through `0<=h_j<=23/1000`.
3. This new all-large residual shell `23/1000<=h_j<=3/80`.
4. Later residual subdivisions.

Missing cases:
- all `BND_(2,4)` regions outside this `r=1/4` all-large shell and outside the prior local height window;
- all residual `INF_(1,1)` outside its local certified box;
- all other 44 top-level manifest leaves;
- any full 46-leaf atlas.

No symmetry or quotient reduction was introduced. Only the accepted `omega -> t=omega^2` and `u=t/(1+t)` compactification are used.

## Evidence

### Selected-Leaf Certificate
Let `Delta_0=1` and
```text
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i).
```

`LOW(i,m)` is equivalent to `S_im<=0`. Exact tensor-Bernstein bounds on `[0,1]^5` give:

```text
k1 S1,...,S5 lower bounds:
257/40, 2567831/40000, 57549140011/80000000,
583097200793387/320000000000,
96208685482227/204800000000

k2 S1,S2,S3 lower bounds:
5773/500, 2895901/40000, 5466963/80000
```

For the selected slot:
```text
S_24(k2) range:
[-713148561/20480000, -3913700160841/500000000000].
```

Thus the first LOW slot is exactly `(2,4)`, and the whole certified shell is selected leaf `BND_(2,4)`.

### Hurwitz Certificates
Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `297/80, 2716331/80000, 60266631011/160000000, 703711640340387/640000000000, 322582063087467/409600000000` |
| `k2` | `6273/1000, 3146821/80000, 17247201/320000, 392539439/40960000, 40431562217/3276800000` |
| `k3` | `6273/1000, 71079779/1000000, 783734328909/2000000000, 13875821199/40960000, 1429209583497/3276800000` |
| `k4` | `297/80, 97069/6400, 6790721339/64000000, 38478523926737/64000000000, 4393761944587443/10240000000000` |

All are positive, so all four accepted vertices are Hurwitz on the certified shell.

### All-Frequency `SPR5` Positivity
Use
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

Frequency slabs:
```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,1/2], [1/2,3/4], [3/4,1].
```

Exact compactified Bernstein lower bounds:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `767/1600, 78697/64000, 100709457/65536000, 732037/409600, 127342843/65536000, 142077/128000, 3063/6400` |
| `k2` | `97127/128000, 2375169/5242880, 6661/32768, 247187/5242880, 17/5120, 1/128, 56599/64000` |
| `k3` | `4111/25600, 827/5120, 1198873/5242880, 334429/819200, 87216323/131072000, 15367/16000, 1` |
| `k4` | `57/80, 115413157/65536000, 129617/81920, 86824519/65536000, 2061/2000, 285/1024, 7101/25600` |

Global lower bound: `17/5120>0`.

Strict endpoint ledgers:
```text
t=0:       F_i(0)=a_{i5} b5=a_{i5} >= 57/80 > 0.
infinity: b0=1, so hat F_i(1)=1.
```

A coarser five-slab frequency certificate for the upper endpoint `3/80` had a negative control coefficient `-3/2560` on `k2` over `[3/8,1/2]`; the seven-slab split above repairs that format blocker. No exact fixed-selector failure or target obstruction is claimed.

## Conclusion Mapping
Computation result:
```text
BND_2_4_RESIDUAL_ALL_LARGE_SHELL_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `23/1000<=h_j<=3/80`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz.
- The fixed exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5` positivity on all four vertices.
- With the already recorded fixed-`b` Kharitonov bridge, this is a local interval-family certificate for this residual shell.

46-leaf coverage checksum update:
```text
top-level manifest leaves declared: 46
certified full top-level leaves: 0
empty full top-level leaves: 0
top-level leaves with certified local subleaves: 2
  INF_(1,1), BND_(2,4)
certified local subleaf groups:
  INF_(1,1): centered/thickened box 0<=r<=1/4, 0<=h_j<=3/200
  BND_(2,4): closed local height window through 0<=h_j<=23/1000
  BND_(2,4): new all-large residual shell 23/1000<=h_j<=3/80
new empty regions in this packet: 0
inherited empty selected regions: 18 transition-cell selected-BND contributions
subdivided/partially certified top-level regions: 2
pending full top-level regions: 46
uncovered global remainder: not NONE; no full 46-leaf cover exists
```

Pending-region ledger:
- residual `BND_(2,4)` outside the local chart and outside the new shell, including `r != 1/4`;
- possible next all-large shell beyond `h_j=3/80`;
- residual `INF_(1,1)` outside the local thickened window;
- all top-level leaves other than `INF_(1,1)` and `BND_(2,4)`;
- final global overlap/selection atlas.

Exact blocker:
- The batch was stopped by request before expanding further.
- No exact blocker against `(s+1)^5` was found on the certified shell.
- The current exact blocker to broader certification is absent coverage data: no selected-leaf, Hurwitz, and all-frequency certificate has yet been produced for the residual beyond `3/80` or for the remaining top-level leaves.
- Preliminary wider probes are non-terminal certificate diagnostics only; negative Bernstein control coefficients are not target obstruction evidence.

## Recommendation
PASS_AUDIT for the declared residual `BND_(2,4)` all-large shell only.

NEEDS_MORE_EVIDENCE remains for the full `BND_(2,4)` leaf, the 46-leaf boundary-sector manifest, and the original fifth-order interval-family target.

Recommended next owner/action:
- Computation Auditor should continue a focused residual `BND_(2,4)` outside-height-window packet, starting with the next all-large shell beyond `3/80` and using the repaired seven-slab or finer frequency split.
- If the Orchestrator wants canonical ordering across all 46 leaves before more computation, dispatch Sketcher for the queued full-manifest assembly/residual-priority plan.
- Do not dispatch Generator or Verifier for the original target from this packet alone.

COMPUTATION_AUDITOR_DONE output=routes/routh_boundary_sector_leaf_certification_batch_2.md
