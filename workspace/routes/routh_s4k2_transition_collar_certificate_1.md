# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`
- `routes/regulator_after_routh_local_cover_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/routh_manifest_local_positive_embedding_1.md`
- `routes/routh_centered_ray_height_frontier_1.md`
- `routes/routh_s4k2_adjacent_leaf_certificate_1.md`
- `routes/routh_boundary_sector_leaf_certification_batch_1.md`
- `routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`
- `routes/routh_centered_ray_full_range_thickening_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No proof file or workspace route file was edited.

## Finite Universe
Constants:
```text
H0=3/200,  L=1/50,  C=9/400,  H=23/1000.
```

Height chart:
```text
r=1/4,
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5),  k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),  k4=(l1,l2,u3,u4,l5).
```

Fixed exact `P^5` selector:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

Transition cells use the Sketcher first-raised/first-low constraints:
```text
T_pq:
  h_i <= H0 for i<p,
  H0 <= h_p <= H,
  h_i >= L for i<q,
  0 <= h_q <= L,
  0 <= h_i <= H for all i.
```

For each nonempty ambient cell, normalize by
```text
h_j=alpha_j+(beta_j-alpha_j)x_j,  0<=x_j<=1.
```
The selected `BND_(2,4)` part is the semialgebraic intersection with
```text
S_11,...,S_15,S_21,S_22,S_23>0,  S_24<=0,
S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i).
```

Endpoint ordering is strict on all ambient transition cells:
```text
u1-l1 >= 5/2, u2-l2 >= 5, u3-l3 >= 5,
u4-l4 >= 5/2, u5-l5 >= 1/2.
```

## Exhaustiveness
Because `H0=3/200 < L=1/50`, every `T_pq` with `p>1` and `q>1` is structurally empty: it imposes `h1<=H0` and `h1>=L`.

The only ambient nonempty transition cells are:
```text
T11,T12,T13,T14,T15,T21,T31,T41,T51.
```

Exact `S_24` Bernstein bounds show:
- `T41` and `T51` have empty intersection with selected `BND_(2,4)` because `S_24>0` throughout.
- `T11,T12,T13,T14,T15,T21,T31` have nonempty selected intersections. They are certified without nested subdivision because Hurwitz and all-frequency positivity were proved on the full ambient boxes, hence also on the selected subparts `S_24<=0`.

No nested height subdivision was started.

## Evidence

### Ambient Cell Boxes
```text
T11: alpha=(H0,0,0,0,0),      beta=(L,H,H,H,H)
T12: alpha=(L,0,0,0,0),       beta=(H,L,H,H,H)
T13: alpha=(L,L,0,0,0),       beta=(H,H,L,H,H)
T14: alpha=(L,L,L,0,0),       beta=(H,H,H,L,H)
T15: alpha=(L,L,L,L,0),       beta=(H,H,H,H,L)
T21: alpha=(0,H0,0,0,0),      beta=(H0,H,H,H,H)
T31: alpha=(0,0,H0,0,0),      beta=(H0,H0,H,H,H)
T41: alpha=(0,0,0,H0,0),      beta=(H0,H0,H0,H,H)
T51: alpha=(0,0,0,0,H0),      beta=(H0,H0,H0,H0,H)
```

### Selected-Leaf Ledger
For each row, all earlier selected-leaf exclusions
`S_11,...,S_15,S_21,S_22,S_23` are at least the displayed lower bound.

| cell | earlier `S` lower bound | `S_24` Bernstein range | status |
|---|---:|---:|---|
| `T11` | `323/50` | `[-33517307791/5000000000, 372753/12800]` | selected intersection certified |
| `T12` | `3227/500` | `[-3431147285101/500000000000, 87353/3200]` | selected intersection certified |
| `T13` | `3227/500` | `[-1665934448171/250000000000, 8321317/400000]` | selected intersection certified |
| `T14` | `3227/500` | `[-3424287635851/500000000000, 26175569/2000000]` | selected intersection certified |
| `T15` | `3227/500` | `[-324839527159/50000000000, 13214973/2000000]` | selected intersection certified |
| `T21` | `647/100` | `[-96662548161/20000000000, 76071/2560]` | selected intersection certified |
| `T31` | `647/100` | `[-9052952117/4000000000, 2303043/80000]` | selected intersection certified |
| `T41` | `647/100` | `[16773351039/20000000000, 15267/512]` | empty selected `BND_(2,4)` intersection |
| `T51` | `647/100` | `[13695195579/4000000000, 2230839/80000]` | empty selected `BND_(2,4)` intersection |

Nonempty selected-intersection witnesses with `S_24<0` were found, for example:
```text
T11: (39/2000,H,H,H,H)
T12: (H,39/2000,H,H,H)
T13: (H,H,39/2000,H,H)
T14: (H,H,H,39/2000,H)
T15: (H,H,H,H,39/2000)
T21: (H0,H,H,H,H)
T31: (H0,H0,H,H,H)
```

### Hurwitz Certificates
Exact tensor-Bernstein bounds were computed on each ambient certified box.
For each row below, every Hurwitz determinant `Delta_m(k_i)`, `m=1,...,5`, is
at least the displayed bound for that vertex.

| cell | `k1` | `k2` | `k3` | `k4` |
|---|---:|---:|---:|---:|
| `T11` | `373/100` | `1253/200` | `1253/200` | `373/100` |
| `T12` | `3727/1000` | `627/100` | `627/100` | `3727/1000` |
| `T13` | `3727/1000` | `627/100` | `627/100` | `3727/1000` |
| `T14` | `3727/1000` | `627/100` | `627/100` | `3727/1000` |
| `T15` | `3727/1000` | `627/100` | `627/100` | `3727/1000` |
| `T21` | `747/200` | `25/4` | `25/4` | `747/200` |
| `T31` | `747/200` | `25/4` | `25/4` | `747/200` |

Thus all four accepted Kharitonov vertices are Hurwitz on the certified selected intersections.

### All-Frequency `SPR5` Positivity
Use
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```
The refined slabs were:
```text
[0,1/4], [1/4,3/8], [3/8,1/2], [1/2,3/4], [3/4,1].
```

For each row, all five slab Bernstein lower bounds for the vertex are at least
the displayed number.

| cell | `k1` | `k2` | `k3` | `k4` | global min |
|---|---:|---:|---:|---:|---:|
| `T11` | `38783/80000` | `699/80000` | `27611/160000` | `45449/160000` | `699/80000` |
| `T12` | `38711/80000` | `693/80000` | `27629/160000` | `9079/32000` | `693/80000` |
| `T13` | `77431/160000` | `351/40000` | `553/3200` | `22687/80000` | `351/40000` |
| `T14` | `77419/160000` | `87/10000` | `3463/20000` | `11339/40000` | `87/10000` |
| `T15` | `9677/20000` | `141/16000` | `27803/160000` | `45353/160000` | `141/16000` |
| `T21` | `9727/20000` | `1503/160000` | `55257/320000` | `91227/320000` | `1503/160000` |
| `T31` | `9729/20000` | `1639/160000` | `55409/320000` | `91507/320000` | `1639/160000` |

Therefore `hat F_i(u)>0` for all `u in [0,1]`, all parameters in the certified selected intersections, and all four vertices.

Strict endpoint ledgers:
```text
t=0:       F_i(0)=a_{i5} b5=a_{i5} >= 727/1000 > 0.
infinity: b0=1, so hat F_i(1)=1.
```

## Coverage Checksum
Transition-cell ledger:
```text
certified selected intersections: 7
  T11,T12,T13,T14,T15,T21,T31

empty selected intersections: 18
  structural empty: T22,T23,T24,T25,
                    T32,T33,T34,T35,
                    T42,T43,T44,T45,
                    T52,T53,T54,T55
  selected-BND empty: T41,T51

subdivided cells: 0
pending T_pq cells: 0
```

Local height-window priority checksum:
```text
1 certified INF cell [0,H0]^5
+ 1 certified BND core [L,C]^5
+ 5 certified upper-shell cells U_p
+ 25 classified transition cells T_pq
= 32 priority cells before nested subdivision,
uncovered local-window remainder: NONE.
```

Overlap priority:
- Prior `INF_(1,1)` box `[0,H0]^5` is selected first.
- Prior `[L,H]^5` coverage, namely `[L,C]^5` plus `U_1,...,U_5`, is selected before transition cells.
- The certified transition intersections are counted only for the residual mixed collar after removing those prior cells.
- Boundary overlaps such as `h_p=H0` or `h_q=L` are assigned by this priority rule and are not double-counted.

## Conclusion Mapping
Computation result:
```text
BND_2_4_TRANSITION_COLLAR_RESTARTABLE_BATCH_CLASSIFIED
```

Mathematical claim supported:
- On the seven selected `BND_(2,4)` transition intersections listed above, the accepted Kharitonov vertices are Hurwitz.
- The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency `SPR5` positivity for all four accepted vertices.
- Eighteen transition cells have empty selected `BND_(2,4)` contribution.
- Together with the prior INF/core/upper-shell packets, the local height window has no uncovered transition remainder.

Remaining proof obligations:
- This is still only a local height-window packet for selected leaf `BND_(2,4)`.
- It is not a full top-level `BND_(2,4)` manifest certificate.
- It is not a complete 46-leaf boundary-sector cover.
- It does not prove the original universal fifth-order interval-family target.
- No proof, counterexample, obstruction, Verifier readiness, or branch exhaustion is claimed.

## Recommendation
PASS_AUDIT for the restartable transition-collar batch classification above.

Recommended next owner/action:
- Regulator should classify the completed `BND_(2,4)` core, upper-shell, and transition packets together and decide the next residual boundary-sector dispatch.
- Suggested target: `routes/regulator_after_routh_s4k2_residual_batch_1.md`.

COMPUTATION_AUDITOR_DONE output=routes/routh_s4k2_transition_collar_certificate_1.md
