# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/routh_manifest_local_positive_embedding_1.md`
- `routes/routh_centered_ray_full_range_thickening_1.md`
- `routes/routh_centered_ray_height_frontier_1.md`
- `routes/regulator_after_routh_local_cover_1.md`
- `routes/routh_s4k2_adjacent_leaf_certificate_1.md`
- `routes/routh_boundary_sector_leaf_certification_batch_1.md`
- `sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`
- `routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`
- `routes/routh_s4k2_transition_collar_certificate_1.md`
- `routes/regulator_after_routh_s4k2_residual_batch_1.md`
- `routes/routh_boundary_sector_leaf_certification_batch_2.md`
- `routes/routh_bnd24_residual_outside_height_window_certificate_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No proof, status, sketch, or route file was edited. The workspace path was not writable in the active sandbox, so this artifact is returned for mechanical placement.

## Finite Universe

Certified next all-large shell:
```text
r = 1/4,
9/200 <= h_j <= 23/500,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 9/200 + x_j/1000 = (45+x_j)/1000,
0 <= x_j <= 1.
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

Fixed exact selector:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

Boundary cases included: all shell faces, the shared lower boundary `h_j=9/200`, upper boundary `h_j=23/500`, `t=0`, and compactified infinity.

## Exhaustiveness

This certifies exactly the shell above. It supersedes smaller trial shells between `9/200` and `23/500`.

The previous coarse diagnostic at `H=23/500` was reproduced:
```text
k2, slab [15/32,1/2]: Bernstein lower coefficient = -579/1024000.
```

That was only a certificate-format blocker. Splitting the slab into
```text
[15/32,31/64], [31/64,1/2]
```
repairs it with strict positive bounds listed below. No height subdivision was needed. No exact fixed-selector failure was found.

Missing cases: all `BND_(2,4)` regions beyond `23/500`, outside this `r=1/4` all-large chart, all other top-level manifest leaves, and the global 46-leaf cover.

## Evidence

### Selected Leaf

Let `Delta_0=1` and
```text
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i).
```

Earlier priority lower bounds:
```text
k1 S1,...,S5:
801/125, 801717/12500, 4504538429/6250000,
57385373795559/31250000000, 441164410265373/976562500000

k2 S1,S2,S3:
1159/100, 3632043/50000, 2068817/31250
```

Selected slot:
```text
S_24(k2) Bernstein range:
[-99104829201/1953125000, -39092045961/800000000].
```

Thus the whole shell is selected as `BND_(2,4)`.

### Hurwitz

Exact Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `463/125, 848017/25000, 4716548929/12500000, 69177290606059/62500000000, 95153108096453/122070312500` |
| `k2` | `1259/200, 3946793/100000, 1651227/31250, 2054577587/1953125000, 166420784547/122070312500` |
| `k3` | `1259/200, 2860631/40000, 15776797529/40000000, 79798767339/244140625, 12927400308918/30517578125` |
| `k4` | `463/125, 235369/15625, 13151815173/125000000, 14980267914297/25000000000, 824006952806873/1953125000000` |

All are positive.

### All-Frequency `SPR5`

Use
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

Frequency slabs:
```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

Exact compactified Bernstein lower bounds:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `4747/10000, 79453/64000, 20319251/13107200, 147591/81920, 25662569/13107200, 835844397/419430400, 639/320, 8899/8000, 38041/80000` |
| `k2` | `3031/4000, 3678667/8192000, 5061/25600, 339383/8192000, 1713129/262144000, 5206061/8388608000, 2641/13107200, 1/400, 56783/64000` |
| `k3` | `96/625, 619/4000, 3647859/16384000, 8283/20480, 10892893/16384000, 425620833/524288000, 14883409129/16777216000, 3851/4000, 1` |
| `k4` | `88/125, 23286831/13107200, 653271/409600, 87456337/65536000, 498088737/419430400, 74640961837/67108864000, 8293/8000, 11/40, 5477/20000` |

Global strict lower bound:
```text
2641/13107200 > 0.
```

Endpoint ledgers:
```text
t=0:       F_i(0)=a_i5 >= 88/125 > 0.
infinity: b0=1, so hat F_i(1)=1.
```

## Conclusion Mapping

Computation result:
```text
BND_2_4_NEXT_SHELL_AFTER_9_200_CERT_FOUND
```

The shell
```text
9/200 <= h_j <= 23/500
```
is certified with fixed selector `(s+1)^5` after finer frequency slabs. The earlier `23/500` negative Bernstein coefficient was a repaired format blocker, not an exact failure.

Combined all-large local coverage is now:
```text
23/1000 <= h_j <= 23/500
```
in the `r=1/4` all-large `BND_(2,4)` chart.

This remains local and non-terminal. It is not a full `BND_(2,4)` top-level leaf certificate, not a 46-leaf cover, not a proof, and not an obstruction.

## Recommendation

PASS_AUDIT for the declared shell `9/200<=h_j<=23/500` only.

NEEDS_MORE_EVIDENCE remains for coverage beyond `23/500`, the full top-level `BND_(2,4)` leaf, the full boundary-sector manifest, and the original target.

Next owner/action: Computation Auditor may continue from `23/500` using the nine-slab split above or finer slabs, with no Counterexample Hunter or Generator dispatch from this packet alone.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_next_shell_after_9_200_certificate_1.md
