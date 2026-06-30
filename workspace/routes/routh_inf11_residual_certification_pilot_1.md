# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_manifest_local_positive_embedding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- local positive packets listed in the task.

## Finite Universe
- Parameters: `0<=r<=1/10`, `0<=h<=1/100`.
- Attempted and certified subcell:
  ```text
  l1=5-5r-h, u1=5+5r+h
  l2=10-10r, u2=10+10r
  l3=10-10r, u3=10+10r
  l4=5-5r, u4=5+5r
  l5=1-r,  u5=1+r
  ```
- This is a transverse thickening of the centered ray in coefficient slot `a1`.
- Fixed numerator:
  ```text
  b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
  ```
- Vertices:
  ```text
  k1=(5-5r-h,10+10r,10+10r,5-5r,1-r)
  k2=(5+5r+h,10-10r,10-10r,5+5r,1+r)
  k3=(5+5r+h,10+10r,10-10r,5-5r,1+r)
  k4=(5-5r-h,10-10r,10+10r,5+5r,1-r)
  ```

## Exhaustiveness
- The audit covers exactly this closed rectangle in `(r,h)` and all `t>=0`.
- No other part of `INF_(1,1)` is claimed.
- Boundary cases `h=0`, `r=0`, `t=0`, and `t=infinity` are included.

## Evidence
Exact replay used rational arithmetic with bivariate Bernstein lower bounds on `r in [0,1/10]`, `h in [0,1/100]`.

### Hurwitz Certificates
Minimum Bernstein control coefficients for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `449/100, 3839/100, 558979/2000, 408959/400, 408959/400` |
| `k2` | `5, 40, 8167/40, 301631/400, 3317941/4000` |
| `k3` | `5, 40, 280, 361311/400, 3974421/4000` |
| `k4` | `449/100, 2941/100, 4333409/20000, 38995279/40000, 350957511/400000` |

All are positive, so all four vertices are Hurwitz on the subcell.

### Manifest Placement
For no `LOW`, check `S_im=2 Delta_im-Delta_i,m-1>0`. Minimum Bernstein lower bounds:

| vertex | `S1,S2,S3,S4,S5` |
|---|---:|
| `k1` | `399/50, 7229/100, 519079/1000, 3530611/2000, 45902439/50000` |
| `k2` | `9, 75, 7357/20, 65199/50, 904893/1000` |
| `k3` | `9, 75, 520, 147313/100, 1024` |
| `k4` | `399/50, 5433/100, 4039309/10000, 3466187/2000, 38995279/50000` |

Also `Delta_1(k1)-2 >= 249/100>0`, so `y_11>=2/3`. Since `(1,1)` is the first ratio slot and no slot is `LOW`, the whole subcell lies in `INF_(1,1)`.

### All-Frequency Certificates
With `u=t/(1+t)`,
```text
hat F_i(u;r,h)=sum beta_i,m(r,h) binom(5,m) u^m(1-u)^(5-m).
```

Exact Bernstein coefficients:

| vertex | `beta_0,...,beta_5` |
|---|---|
| `k1` | `1-r, 1-5r, 1-h/10+9r, 1+h+19r/2, 1-h-7r, 1` |
| `k2` | `1+r, 1+5r, 1+h/10-9r, 1-h-19r/2, 1+h+7r, 1` |
| `k3` | `1+r, 1-5r, 1+h/10-9r, 1-h+19r/2, 1+h+3r, 1` |
| `k4` | `1-r, 1+5r, 1-h/10+9r, 1+h-19r/2, 1-h-3r, 1` |

Lower bounds:

| vertex | minimum |
|---|---:|
| `k1` | `29/100` |
| `k2` | `1/25` |
| `k3` | `1/10` |
| `k4` | `1/20` |

Thus `hat F_i(u;r,h)>=1/25>0` for all `u in [0,1]`, hence `F_i(t;r,h)>0` for all `t>=0`. At `t=0`, `beta_0>=9/10`; at infinity, `beta_5=1`.

## Conclusion Mapping
- Computation result: one new exact certified local subleaf of `INF_(1,1)` was found.
- Mathematical claim supported: for every endpoint family in the displayed subcell, the fixed exact `P^5` numerator `(s+1)^5` is SPR for all four accepted Kharitonov vertices, and the fixed-`b` bridge applies locally.
- Remaining proof obligations: the rest of `INF_(1,1)` remains uncertified; no full top-level leaf or global cover is certified.

## Recommendation
PASS_AUDIT for this declared new local subleaf only. NEEDS_MORE_EVIDENCE remains for the full residual `INF_(1,1)` region and the original universal target. Next owner: Computation Auditor for additional bounded residual subcells, or Regulator if reprioritizing after this local success.

COMPUTATION_AUDITOR_DONE output=routes/routh_inf11_residual_certification_pilot_1.md
