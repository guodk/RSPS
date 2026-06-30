# Computation Audit

## Height Ledger

| H | Status | Exact lower bound or first blocker |
|---:|---|---|
| `1/100` | `PASS` | prior baseline replay: min Hurwitz `187/50`, min manifest `8770824707/156250000`, min frequency `7/800` |
| `1/50` | `FAIL` | first blocker: manifest `S4(k2)=2Delta4-Delta3<0` |
| `1/40` | `FAIL` | first blocker: manifest `S4(k2)<0`; frequency also later failed |
| `1/25` | `FAIL` | first blocker: manifest `S4(k2)<0`; frequency also later failed |
| `1/20` | `FAIL_PARTIAL` | exact manifest witness found; full Hurwitz/frequency audit was not completed |
| `3/200` | `PASS` | best new PASS: min Hurwitz `747/200`, min manifest `647/100`, min frequency `17/3200` |
| `1/75` | `PASS` | bracket PASS: min Hurwitz `1121/300`, min manifest `971/150`, min frequency `31/4800` |

## First Failure Witness

For `H=1/50`:
```text
r=1/4, h1=h2=h3=h4=h5=1/50
k2=(627/100,187/25,187/25,627/100,127/100)
Delta3(k2)=450637/8000
Delta4(k2)=2703079959/100000000
S4(k2)=2Delta4-Delta3=-113401291/50000000<0
```

At `H=1/50`, before the manifest blocker:
```text
l5 >= 73/100
min Hurwitz Bernstein bound = 373/100
min compactified frequency slab bound = 3/1600
Delta_1(k1)-2 >= 173/100
```

## Best PASS Bounds

For `H=3/200`:
```text
l5 >= 147/200
min Hurwitz Bernstein bound = 747/200
min no-LOW manifest Bernstein bound = 647/100
Delta_1(k1)-2 >= 347/200
min compactified frequency slab bound = 17/3200
t=0: hat F_i(0) >= 147/200
infinity: hat F_i(1)=1
```

## Recommendation

`PASS_AUDIT` for the local centered-ray full-range independent thickening with `H=3/200`. `ROUTE_REPAIR_NEEDED` for pushing the same selected-leaf `INF_(1,1)` certificate format to `H=1/50` or larger, because manifest placement changes before the known Hurwitz/SPR checks fail.

COMPUTATION_AUDITOR_DONE output=routes/routh_centered_ray_height_frontier_1.md
