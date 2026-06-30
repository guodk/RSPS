# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- requested route packets through `bernstein_cell_spr5_certificate_1.md`

## Finite Universe
Parameters: `0<=r<=1/10`, `0<=h<=1/100`, center `c=(5,10,10,5,1)`, fixed numerator
`b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1`.

Cells:
- `a2`: `l=(5-5r,10-10r-h,10-10r,5-5r,1-r)`, `u=(5+5r,10+10r+h,10+10r,5+5r,1+r)`
- `a3`: `l=(5-5r,10-10r,10-10r-h,5-5r,1-r)`, `u=(5+5r,10+10r,10+10r+h,5+5r,1+r)`
- `a4`: `l=(5-5r,10-10r,10-10r,5-5r-h,1-r)`, `u=(5+5r,10+10r,10+10r,5+5r+h,1+r)`
- `a5`: `l=(5-5r,10-10r,10-10r,5-5r,1-r-h)`, `u=(5+5r,10+10r,10+10r,5+5r,1+r+h)`

Kharitonov vertices use the accepted pattern:
`k1=(l1,u2,u3,l4,l5)`, `k2=(u1,l2,l3,u4,u5)`, `k3=(u1,u2,l3,l4,u5)`, `k4=(l1,l2,u3,u4,l5)`.

## Exhaustiveness
Exact rational replay used bivariate Bernstein lower bounds on `[0,1/10]x[0,1/100]`. The audit covers exactly the four single-slot rectangles above and all compactified frequencies `u=t/(1+t) in [0,1]`, including `t=0` and infinity. No other part of `INF_(1,1)` is claimed.

## Evidence
All entries below are exact positive Bernstein control-coefficient lower bounds.

| slot | h tried | Hurwitz lower bound | no-LOW lower bound | `y_11` HIGH margin | `F_SPR5` Bernstein lower bound | result |
|---|---:|---:|---:|---:|---:|---|
| `a2` | `1/100` | `9/2` | `8` | `Delta_1(k1)-2 >= 5/2` | `1/25` | PASS |
| `a3` | `1/100` | `9/2` | `8` | `Delta_1(k1)-2 >= 5/2` | `9/200` | PASS |
| `a4` | `1/100` | `9/2` | `8` | `Delta_1(k1)-2 >= 5/2` | `1/20` | PASS |
| `a5` | `1/100` | `9/2` | `8` | `Delta_1(k1)-2 >= 5/2` | `1/20` | PASS |

For manifest placement, `S_q=2 Delta_q-Delta_{q-1}>0` for all slots, vertices, and `q=1,...,5`, so there is no LOW. Since `Delta_1(k1)-2>=5/2`, the selected leaf remains `INF_(1,1)` in all four slots.

For all-frequency positivity, the compactified Bernstein coefficients of each `hat F_i(u;r,h)` are all positive with the exact lower bounds listed above. Thus `F_SPR5(t)>0` for all `t>=0`, including `t=0`; infinity is certified by `b0=1`.

## Conclusion Mapping
Computation result: all four requested single-slot transverse thickenings pass with the original height `h<=1/100`; no smaller rational `h_m` was needed.

Mathematical claim supported: these are local certified subleaves of `INF_(1,1)` for the fixed exact `P^5` numerator `(s+1)^5`, conditional on the already recorded fixed-`b` Kharitonov bridge.

Remaining proof obligations: this is non-terminal for the universal fifth-order target. The residual `INF_(1,1)` region and the global boundary-sector manifest remain uncertified.

## Recommendation
PASS_AUDIT for the four declared local subleaves only. NEEDS_MORE_EVIDENCE remains for the universal target and global cover.

COMPUTATION_AUDITOR_DONE output=routes/routh_single_slot_thickening_batch_1.md
