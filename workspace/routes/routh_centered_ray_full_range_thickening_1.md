# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- requested route packets: centered ray, simultaneous box, single-slot batch, manifest embedding, boundary-sector manifest, `SPR5` encoding, and fixed-`b` Kharitonov bridge.

## Attempt Ledger
| Shape | Status | First blocker |
|---|---|---|
| `0<=r<=1/4`, independent `0<=h_j<=1/100` | `PASS_AUDIT` | none |
| `0<=r<=1/4`, independent `0<=h_j<=1/1000` | `PASS_BY_CONTAINMENT` in the passing cell above | none |
| `0<=r<=1/4`, coupled `h_1=...=h_5=h`, `0<=h<=1/100` | `PASS_BY_CONTAINMENT` in the passing independent cell | none |
| Any `R>1/10`, independent height | `PASS_AUDIT` with `R=1/4`, `H=1/100` | none |

No broader search was continued after the first requested cell passed.

## Finite Universe
Certified subcell:
```text
c=(5,10,10,5,1),
0<=r<=1/4,
0<=h_j<=1/100 for j=1,...,5.
```

Endpoints:
```text
l_j=(1-r)c_j-h_j,  u_j=(1+r)c_j+h_j.
```

Accepted vertices:
```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Fixed numerator:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

Endpoint ordering:
```text
u_j-l_j=2c_j r+2h_j >= 0.
```
Also `l_5=1-r-h5 >= 37/50>0`.

## Exhaustiveness
Normalize by
```text
x0=4r,  xj=100h_j.
```
The parameter box is exactly `[0,1]^6`. Hurwitz and manifest inequalities were checked by exact tensor Bernstein lower bounds on this box.

For frequency, use
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```
Split `u` into four slabs `[q/4,(q+1)/4]`, `q=0,1,2,3`; write `u=q/4+v/4`; use exact tensor Bernstein bounds in `(x0,...,x5,v)`.

## Evidence

### Hurwitz Lower Bounds
Exact Bernstein control-coefficient lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `187/50, 856/25, 698599/2500, 102079521999/100000000, 256427596793/312500000` |
| `k2` | `5, 629/16, 1151943/20000, 461622353/12500000, 29082208239/625000000` |
| `k3` | `5, 40, 2796999/10000, 4710600303/12500000, 296767819089/625000000` |
| `k4` | `187/50, 77513/5000, 27278181/250000, 1225778439/2000000, 567578624747/1250000000` |

All are positive, so all four vertices are Hurwitz throughout the subcell.

### Manifest Placement
No `LOW` is certified by `S_m=2 Delta_m-Delta_{m-1}>0`, `Delta_0=1`.

| vertex | lower bounds for `S1,...,S5` |
|---|---:|
| `k1` | `162/25, 3237/50, 324362/625, 88092596949/50000000, 20791426767/39062500` |
| `k2` | `9, 579/8, 757969/10000, 202497831/12500000, 8770824707/156250000` |
| `k3` | `9, 75, 2596949/5000, 4523859981/12500000, 89501405757/156250000` |
| `k4` | `162/25, 68163/2500, 12669553/62500, 1116488439/1000000, 46019888493/156250000` |

The first slot is `HIGH`:
```text
Delta_1(k1)-2 = 3-5r-h1 >= 87/50 > 0.
```
Thus the whole certified box is placed in selected manifest leaf:
```text
INF_(1,1).
```

### All-Frequency `SPR5` Positivity
For the four compactified frequency slabs, exact tensor Bernstein lower bounds for `hat F_i` are:

| vertex | `[0,1/4]` | `[1/4,1/2]` | `[1/2,3/4]` | `[3/4,1]` |
|---|---:|---:|---:|---:|
| `k1` | `989/2000` | `1597/1600` | `6387/6400` | `7817/16000` |
| `k2` | `617/800` | `7/800` | `1/40` | `5663/6400` |
| `k3` | `2931/16000` | `587/3200` | `193/200` | `1999/2000` |
| `k4` | `37/50` | `399/400` | `37/128` | `4621/16000` |

Global lower bound: `7/800>0`.

Endpoint frequencies:
```text
t=0:       hat F_1(0),hat F_4(0) >= 37/50; hat F_2(0),hat F_3(0) >= 1.
infinity: hat F_i(1)=1 for all i.
```

Hence `F_SPR5(t)>0` for all `t>=0`, all four vertices, and all parameters in the subcell.

## Conclusion Mapping
Computation result:
```text
CENTERED_RAY_FULL_RANGE_INDEPENDENT_H_1_100_CERT_FOUND_LOCAL
```

Supported local claim: on
```text
0<=r<=1/4, 0<=h_j<=1/100,
```
the accepted Kharitonov vertices are Hurwitz and the fixed exact `P^5` numerator `(s+1)^5` is strictly positive real for all four vertices. With the recorded fixed-`b` Kharitonov bridge, this is a local interval-family certificate.

Relation to previous box: this strictly extends the prior simultaneous box from `r<=1/10` to `r<=1/4` at the same independent height `1/100`, and contains the centered ray and single-slot thickenings as faces. It remains only a local subleaf of `INF_(1,1)`; residual `INF_(1,1)` and other manifest leaves are not globally covered.

## Recommendation
PASS_AUDIT for the declared local centered-ray full-range independent thickening subleaf only. NEEDS_MORE_EVIDENCE remains for the global fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_centered_ray_full_range_thickening_1.md
