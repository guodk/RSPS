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
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. The user requested stopping search expansion; this response returns the restartable artifact text for mechanical placement.

## Finite Universe
Certified residual shell:

```text
r = 1/4,
3/80 <= h_j <= 9/200,  j=1,...,5.
```

Normalized replay coordinates:

```text
h_j = 3/80 + (3/400) x_j,  0 <= x_j <= 1.
```

Endpoints:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Accepted vertices:

```text
k1=(l1,u2,u3,l4,l5),  k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),  k4=(l1,l2,u3,u4,l5).
```

Fixed exact `P^5` selector:

```text
b(s)=(s+1)^5.
```

## Exhaustiveness
This certifies one next all-large `BND_(2,4)` shell beyond the previous `3/80` endpoint. It does not certify the full `BND_(2,4)` leaf, the 46-leaf manifest, or the original target.

Shell attempts beyond `3/80`:
- Certified and superseded: `19/500`, `1/25`, `43/1000`, `11/250`.
- Certified chosen shell: `9/200`.
- Diagnostic only: `23/500` produced a negative Bernstein control coefficient for `k2` on `[15/32,1/2]`, namely `-579/1024000`.
- Broader diagnostic only: `47/1000`, `19/400`, `1/20` were not converted into exact failures.

Negative Bernstein controls are certificate-format blockers only; no exact fixed-selector failure or target obstruction is claimed.

## Evidence

### Selected Leaf
Let `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`, `Delta_0=1`.

Earlier priority lower bounds:

```text
k1 S1,...,S5:
641/100, 512863/8000, 2303292591/3200000,
11706016706137/6400000000, 72554573446149/160000000000

k2 S1,S2,S3:
463/40, 580273/8000, 1327837/20000
```

Selected slot:

```text
S_24(k2) range:
[-39092045961/800000000, -713148561/20480000].
```

Thus the shell is selected as `BND_(2,4)`.

### Hurwitz
Exact Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `741/200, 542503/16000, 2411817191/6400000, 14118670634337/12800000000, 249516947705049/320000000000` |
| `k2` | `503/80, 630573/16000, 4234643/80000, 3292154039/1600000000, 852667896101/320000000000` |
| `k3` | `503/80, 456749/6400, 1007173889/2560000, 525216412839/1600000000, 136031050925301/320000000000` |
| `k4` | `741/200, 603031/40000, 1684911407/16000000, 191651865589/320000000, 270456782109873/640000000000` |

All are positive.

### All-Frequency `SPR5`
Using `u=t/(1+t)` and `hat F_i(u)=(1-u)^5 F_i(u/(1-u))`, exact Bernstein lower bounds on slabs

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,1/2], [1/2,3/4], [3/4,1]
```

are:

| vertex | lower bounds by slab |
|---|---:|
| `k1` | `1901/4000, 31669/25600, 8102847/5242880, 58875/32768, 10238573/5242880, 333511569/167772160, 14223/12800, 3807/8000` |
| `k2` | `9689/12800, 5887669/13107200, 16249/81920, 551831/13107200, 3016403/419430400, 61/819200, 1/320, 22679/25600` |
| `k3` | `9883/64000, 1991/12800, 2927569/13107200, 6629/16384, 8704283/13107200, 340009103/419430400, 769/800, 1` |
| `k4` | `141/200, 9286887/5242880, 260583/163840, 34887961/26214400, 198714489/167772160, 3309/3200, 141/512, 17553/64000` |

Global strict lower bound:

```text
61/819200 > 0.
```

Endpoint ledgers:

```text
t=0:       F_i(0)=a_i5 >= 141/200 > 0.
infinity: b0=1, so hat F_i(1)=1.
```

## Coverage Ledger
New certified shell:

```text
3/80 <= h_j <= 9/200.
```

Inherited all-large shell:

```text
23/1000 <= h_j <= 3/80.
```

Combined all-large local coverage:

```text
23/1000 <= h_j <= 9/200.
```

This remains local to the `r=1/4` all-large `BND_(2,4)` chart. No full top-level leaf and no 46-leaf cover is certified.

## Recommendation
PASS_AUDIT for the declared shell `3/80<=h_j<=9/200` only.

NEEDS_MORE_EVIDENCE remains for the full `BND_(2,4)` leaf, the 46-leaf manifest, and the original fifth-order target.

Next action: Computation Auditor may continue beyond `9/200` using finer frequency/height subdivision or another exact positivity format; do not route to Generator or Verifier for the original target from this local packet alone.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_residual_outside_height_window_certificate_1.md
