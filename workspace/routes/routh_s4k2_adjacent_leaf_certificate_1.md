# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_routh_local_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_height_frontier_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_full_range_thickening_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_manifest_local_positive_embedding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_routh_local_cover_1.md`, active adjacent-leaf dispatch
- Computation artifacts: the listed Routh manifest, centered-ray frontier, SPR5 encoding, and fixed-`b` Kharitonov bridge packets
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_adjacent_leaf_certificate_1.md`

No subagents were spawned. The sandbox did not permit writing under `/home/gdk/guodk/RSPR/workspace`, so no route file or workspace log was written by this run.

## Finite Universe
Certified adjacent subcell:
```text
r=1/4,
h1=h2=h3=h4=h5=h,
1/50 <= h <= 11/500.
```

Endpoints:
```text
l=(15/4-h, 15/2-h, 15/2-h, 15/4-h, 3/4-h),
u=(25/4+h, 25/2+h, 25/2+h, 25/4+h, 5/4+h).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Explicitly:
```text
k1=(15/4-h, 25/2+h, 25/2+h, 15/4-h, 3/4-h),
k2=(25/4+h, 15/2-h, 15/2-h, 25/4+h, 5/4+h),
k3=(25/4+h, 25/2+h, 15/2-h, 15/4-h, 5/4+h),
k4=(15/4-h, 15/2-h, 25/2+h, 25/4+h, 3/4-h).
```

At `h=1/50`, this includes the stated witness
```text
k2=(627/100,187/25,187/25,627/100,127/100).
```

Fixed exact `P^5` selector:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

Boundary cases included: both height endpoints, `t=0`, and compactified infinity.

## Exhaustiveness
This audit covers exactly the one-parameter closed subcell above and all frequencies `t>=0`.

For exact interval replay, set
```text
x=500h-10,  0<=x<=1.
```

For frequency positivity, use the audited compactification
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

On each slab
```text
u=q/4+v/4,  0<=v<=1,  q=0,1,2,3,
```
the exact tensor Bernstein coefficients in `(x,v)` were checked. A positive minimum Bernstein control coefficient proves strict positivity on that slab.

Symmetry or quotient reductions: only `omega -> t=omega^2`, compactification `t -> u`, and the already recorded fixed-`b` Kharitonov bridge are used.

Missing cases: all endpoint families outside this one-parameter adjacent subcell remain uncertified. This is not a full `BND_(2,4)` leaf certificate, not a full manifest cover, and not a global proof of the original fifth-order target.

## Evidence

### Endpoint Ordering
For every coefficient slot,
```text
u_j-l_j = c_j/2+2h > 0
```
on the certified subcell. Thus no endpoint-order violation occurs.

### Manifest Placement
The boundary-sector priority rule scans ratio slots for `LOW` first. For a ratio slot `(i,m)`,
```text
LOW(i,m) <=> y_im <= 1/3
           <=> rho_im <= 1/2
           <=> S_im:=2 Delta_m(k_i)-Delta_{m-1}(k_i) <= 0.
```

All slots before `(2,4)` in lexicographic priority order are not `LOW`. Exact Bernstein lower bounds:

| slot group | lower bounds |
|---|---:|
| `k1`, `S1,...,S5` | `807/125, 2018501/31250, 90393503/125000, 7191247441373/3906250000, 247105394149443/488281250000` |
| `k2`, `S1,S2,S3` | `577/50, 181423/2500, 9087733/125000` |

For the selected crossing slot,
```text
S_24(h)=2Delta4(k2)-Delta3(k2)
      =-(256h^4+4608h^3+62176h^2+234520h-4425)/128.
```

Its exact Bernstein upper bound on `1/50<=h<=11/500` is
```text
-113401291/50000000 < 0.
```

Endpoint values:
```text
S_24(1/50)   = -113401291/50000000,
S_24(11/500) = -23333200377/3906250000.
```

Therefore the first `LOW` slot is exactly `(2,4)`, so the actual selected manifest leaf after leaving `INF_(1,1)` is
```text
BND_(2,4).
```

### Hurwitz Certificates
Exact Bernstein lower bounds for `Delta1,...,Delta5` on the certified height interval:

| vertex | lower bounds |
|---|---:|
| `k1` | `466/125, 2135001/62500, 18932701/50000, 4335182353499/3906250000, 394501594168409/488281250000` |
| `k2` | `627/100, 98549/2500, 2803147/50000, 97831329499/3906250000, 15555181390341/488281250000` |
| `k3` | `627/100, 177551/2500, 3140467/8000, 1407476567499/3906250000, 223788774232341/488281250000` |
| `k4` | `466/125, 959749/62500, 5391673/50000, 2379788490499/3906250000, 216560752635409/488281250000` |

All entries are positive, so all four accepted Kharitonov vertices are Hurwitz on the full subcell.

### All-Frequency `SPR5` Positivity
For `b=(s+1)^5`, the compactified polynomial `hat F_i(u)` was checked on the four slabs in `u`. Exact tensor Bernstein lower bounds:

| vertex | `[0,1/4]` | `[1/4,1/2]` | `[1/2,3/4]` | `[3/4,1]` |
|---|---:|---:|---:|---:|
| `k1` | `4879/10000` | `7879/6400` | `17807/16000` | `38737/80000` |
| `k2` | `12289/16000` | `1/2000` | `7/400` | `5677/6400` |
| `k3` | `6933/40000` | `1391/8000` | `483/500` | `1` |
| `k4` | `91/125` | `827/800` | `91/320` | `11353/40000` |

Global strict lower bound:
```text
1/2000 > 0.
```

Thus `hat F_i(u)>0` for every `u in [0,1]`, every `h in [1/50,11/500]`, and every vertex `i=1,...,4`. Hence `F_i(t)>0` for every `t>=0`.

Strict endpoint ledgers:
```text
t=0:       F_i(0)=a5_i*b5=a5_i >= 91/125 > 0.
infinity: leading coefficient b0=1 > 0, so hat F_i(1)=1.
```

The numerator has exact order five because `b0=1`.

## Conclusion Mapping
- Computation result:
  ```text
  ADJACENT_BND_2_4_LOCAL_CERT_FOUND
  ```
- Mathematical claim supported:
  - On the exact subcell
    ```text
    r=1/4, h1=...=h5=h, 1/50<=h<=11/500,
    ```
    the accepted Kharitonov vertices are Hurwitz.
  - The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency `SPR5` positivity for all four accepted vertices.
  - Under the boundary-sector priority rule, the subcell is placed in the adjacent/new selected leaf `BND_(2,4)`, not `INF_(1,1)`.
  - With the already recorded fixed-`b` Kharitonov bridge, this is a local interval-family certificate for this subcell.
- Remaining proof obligations:
  - This certifies only a one-parameter local subcell beyond the `S4(k2)=0` selected-leaf crossing.
  - It is not a certificate for the full `BND_(2,4)` leaf.
  - It is not a full boundary-sector manifest cover.
  - It does not prove the original universal fifth-order interval-family target.

## Recommendation
PASS_AUDIT for this declared local adjacent-leaf certificate only.

NEEDS_MORE_EVIDENCE remains for the full `BND_(2,4)` leaf, the residual manifest, the global boundary-sector cover, and the original universal fifth-order target.

COMPUTATION_AUDITOR_DONE output=routes/routh_s4k2_adjacent_leaf_certificate_1.md
