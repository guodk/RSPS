# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_routh_local_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_manifest_local_positive_embedding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_height_frontier_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_adjacent_leaf_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_full_range_thickening_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_adjacent_leaf_certificate_1.md`, with active batch target from `STATUS.md`
- Computation artifacts: the listed boundary-sector manifest, local-positive embedding, centered-ray frontier, adjacent-leaf certificate, full-range thickening packet, exact `SPR5` encoding, and fixed-`b` Kharitonov bridge
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_leaf_certification_batch_1.md`

No subagents were spawned. The active sandbox does not include `/home/gdk/guodk/RSPR/workspace` as a writable root, so this response returns the complete artifact text for mechanical placement. No workspace log was written.

## Finite Universe
Certified selected-leaf subcell:
```text
r=1/4,
1/50 <= h_j <= 9/400,  j=1,...,5.
```

Replay coordinates:
```text
x_j=400 h_j - 8,  0 <= x_j <= 1,
h_j=(8+x_j)/400.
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

Endpoint ordering is strict on the whole box:
```text
min(u_j-l_j)=(127/50,126/25,126/25,127/50,27/50).
```

Boundary cases included: all faces of the closed height box, `t=0`, and compactified infinity.

## Exhaustiveness
- Argument:
  - This audit certifies one new five-parameter exact subcell inside the selected manifest leaf `BND_(2,4)`.
  - It strictly expands the previous one-parameter adjacent certificate because it contains the diagonal subcell `h1=...=h5=h`, `1/50<=h<=11/500`.
  - It does not certify the full top-level `BND_(2,4)` leaf.
- Symmetry or quotient reductions:
  - Only `omega -> t=omega^2`, compactification `u=t/(1+t)`, and the already recorded fixed-`b` Kharitonov bridge are used.
  - No quotient of the endpoint domain is introduced.
- Missing cases:
  - All of `BND_(2,4)` outside the displayed height box remains uncertified.
  - The other residual manifest leaves remain as in the previous boundary-sector ledger.
  - No complete global cover, empty-cell certificate, or obstruction is claimed.

## Evidence

Exact rational tensor Bernstein bounds were computed on `[0,1]^5` in the variables `x1,...,x5`. For frequency positivity, use
```text
hat F_i(u)=(1-u)^5 F_i(u/(1-u)),
u=q/4+v/4, 0<=v<=1, q=0,1,2,3.
```

### Manifest Placement
For a ratio slot `(i,m)`,
```text
LOW(i,m) <=> S_im:=2 Delta_m(k_i)-Delta_{m-1}(k_i) <= 0.
```

Earlier-priority exclusions:
```text
k1 S1,...,S5 lower bounds:
1291/200, 645641/10000, 5781579943/8000000,
4705332163483/2560000000, 2584101060726549/5120000000000

k2 S1,S2,S3 lower bounds:
577/50, 1450757/20000, 5802879/80000
```

Selected slot:
```text
S_24 Bernstein coefficient range:
[-88322915361/12800000000, -113401291/50000000].
```

Thus the first `LOW` slot is exactly `(2,4)`, so the subcell is placed in selected manifest leaf:
```text
BND_(2,4).
```

### Hurwitz Certificates
Exact Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `1491/400, 170729/5000, 6054766343/16000000, 5674207557603/5120000000, 8263444051334349/10240000000000` |
| `k2` | `627/100, 1576157/40000, 17913777/320000, 628428884639/25600000000, 319870302281251/10240000000000` |
| `k3` | `627/100, 177551/2500, 1569598071/4000000, 9206330002239/25600000000, 4686021971139651/10240000000000` |
| `k4` | `1491/400, 2455981/160000, 6897398219/64000000, 3895883638817/6400000000, 4536103148575749/10240000000000` |

All are positive, so all four accepted vertices are Hurwitz on the whole subcell.

### All-Frequency `SPR5` Positivity
Exact compactified Bernstein lower bounds for `hat F_i` on the four frequency slabs:

| vertex | `[0,1/4]` | `[1/4,1/2]` | `[1/2,3/4]` | `[3/4,1]` |
|---|---:|---:|---:|---:|
| `k1` | `3901/8000` | `1969/1600` | `28479/25600` | `15489/32000` |
| `k2` | `3929/5120` | `1/6400` | `11/640` | `2837/3200` |
| `k3` | `22133/128000` | `4441/25600` | `3089/3200` | `1` |
| `k4` | `291/400` | `1653/1600` | `291/1024` | `36303/128000` |

Global strict lower bound:
```text
1/6400 > 0.
```

Strict endpoint ledgers:
```text
t=0:       F_i(0)=a5_i >= 291/400 > 0.
infinity: hat F_i(1)=1.
```

A wider probe with the same selector and same Bernstein format was not certified:
```text
1/50 <= h_j <= 23/1000
```
has first certificate blocker `k2` on slab `[1/4,1/2]`, Bernstein lower bound `-3/16000`. At upper height `1/44`, the same bound is `0`. This is only a certificate-format blocker, not a mathematical failure claim.

## Conclusion Mapping
- Computation result:
  ```text
  BND_2_4_INDEPENDENT_HEIGHT_BOX_CERT_FOUND
  ```
- Mathematical claim supported:
  - On the exact subcell `r=1/4`, `1/50<=h_j<=9/400`, the four accepted Kharitonov vertices are Hurwitz.
  - The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency `SPR5` positivity for all four vertices.
  - Under the boundary-sector priority rule, the entire subcell is selected as `BND_(2,4)`.
  - With the recorded fixed-`b` Kharitonov bridge, this is a local interval-family certificate.
- Coverage statement:
  - New certified coverage: one five-parameter selected-leaf subcell in `BND_(2,4)`.
  - It contains the previous diagonal adjacent certificate `1/50<=h<=11/500`.
  - It does not cover the full `BND_(2,4)` leaf or the full boundary-sector manifest.
- Remaining proof obligations:
  - Certify the residual part of `BND_(2,4)` outside this box.
  - Certify or subdivide the other residual manifest leaves.
  - Supply a finite global coverage checksum before any global proof route can proceed.
  - Do not dispatch Generator or claim Verifier readiness from this local packet alone.

## Recommendation
PASS_AUDIT for the declared local `BND_(2,4)` selected-leaf batch subcell only.

NEEDS_MORE_EVIDENCE remains for the full `BND_(2,4)` leaf, the residual boundary-sector manifest, the global cover, and the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_boundary_sector_leaf_certification_batch_1.md
