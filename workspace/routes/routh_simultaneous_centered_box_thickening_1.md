# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_inf11_residual_certification_pilot_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_single_slot_thickening_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_manifest_local_positive_embedding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/one_parameter_spr5_continuation_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/bernstein_cell_spr5_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/STATUS.md`, active branch 85
- Computation artifacts: listed route packets and exact rational replay described below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_simultaneous_centered_box_thickening_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch file, generator directory, verifier directory, or unrelated route artifact was edited. Filesystem writes to the assigned route directory were blocked, so no companion log was written.

## Finite Universe
- Parameters:
  ```text
  c=(5,10,10,5,1),  0<=r<=1/10,  0<=h_j<=1/100 for j=1,...,5.
  ```
- Endpoint cell:
  ```text
  l_j=(1-r)c_j-h_j,  u_j=(1+r)c_j+h_j.
  ```
  Explicitly,
  ```text
  l=(5-5r-h1, 10-10r-h2, 10-10r-h3, 5-5r-h4, 1-r-h5),
  u=(5+5r+h1, 10+10r+h2, 10+10r+h3, 5+5r+h4, 1+r+h5).
  ```
- Accepted Kharitonov vertices:
  ```text
  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Fixed numerator:
  ```text
  b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
  ```
- Boundary cases included: `r=0`, `r=1/10`, every face `h_j=0` and `h_j=1/100`, `t=0`, and compactified infinity.

## Exhaustiveness
- The audit covers exactly the closed six-parameter box above and all compactified frequencies.
- Normalization used
  ```text
  x0=10r,  xj=100h_j,  0<=x_i<=1.
  ```
- For each polynomial `P(r,h)`, the replay expanded `P(x0/10,x1/100,...,x5/100)` in the tensor Bernstein basis on `[0,1]^6`. A positive minimum control coefficient is a rigorous lower bound on the box.
- For frequency positivity, with `u=t/(1+t)`,
  ```text
  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
  ```
  The degree-five Bernstein coefficients in `u` were then bounded over the six endpoint parameters.
- Symmetry or quotient reductions: only the audited `omega -> t=omega^2` and compactification `t -> u/(1-u)` are used.
- Missing cases: all parts of `INF_(1,1)` outside this simultaneous centered box remain uncertified; no global cover is claimed.

## Evidence

### Endpoint Ordering
For every slot,
```text
u_j-l_j=2c_j r+2h_j >= 0.
```
The minimum Bernstein control coefficient is `0` in each slot, so degenerate endpoints at `r=h_j=0` are included and no endpoint order is violated.

### Hurwitz Certificates
For each vertex, the table gives exact lower bounds for the Bernstein control coefficients of `Delta1,...,Delta5`.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `449/100, 1919/50, 698599/2500, 102079521999/100000000, 10140640468101/10000000000` |
| `k2` | `5, 799/20, 4061259/20000, 1494922951/2000000, 206391757/250000` |
| `k3` | `5, 40, 2796999/10000, 55876061/62500, 2472831009/2500000` |
| `k4` | `449/100, 293551/10000, 215930049/1000000, 9727935009/10000000, 8677121068171/10000000000` |

All are positive, so all four accepted vertices are Hurwitz throughout the simultaneous box.

### Manifest Placement
No `LOW` is certified by checking
```text
S_m=2 Delta_m-Delta_{m-1} > 0,  Delta_0=1.
```

| vertex | lower bounds for `S1,...,S5` |
|---|---:|
| `k1` | `399/50, 7227/100, 324362/625, 88092596949/50000000, 4480738259361/5000000000` |
| `k2` | `9, 749/10, 3656709/10000, 1291502501/1000000, 56288661/62500` |
| `k3` | `9, 75, 2596949/5000, 181834569/125000, 1020800001/1000000` |
| `k4` | `399/50, 271101/5000, 201247499/500000, 8647052259/5000000, 3802333951221/5000000000` |

Thus every ratio slot has `y_im>1/3`. Also
```text
Delta_1(k1)-2 = 3-5r-h1 >= 249/100 > 0.
```
So `y_11>=2/3`. Under the recorded priority rule, no `LOW` and first-slot `HIGH` place the whole box in selected manifest leaf `INF_(1,1)`.

### All-Frequency SPR5 Positivity
The compactified polynomial is
```text
hat F_i(u)=sum_{m=0}^5 beta_{i,m} binom(5,m) u^m(1-u)^(5-m).
```

Exact Bernstein coefficient polynomials and lower bounds:

| vertex | `beta_0,...,beta_5` | lower bounds |
|---|---|---:|
| `k1` | `1-h5-r`, `1+2h5-h4-h3/5-5r`, `1-h5/2+h4+h3-h2/2-h1/10+9r`, `1-h4/10-h3/2+h2+h1+19r/2`, `1-h2/5-h1-7r`, `1` | `89/100, 61/125, 989/1000, 497/500, 36/125, 1` |
| `k2` | `1+h5+r`, `1-2h5+h4+h3/5+5r`, `1+h5/2-h4-h3+h2/2+h1/10-9r`, `1+h4/10+h3/2-h2-h1-19r/2`, `1+h2/5+h1+7r`, `1` | `1, 49/50, 2/25, 3/100, 1, 1` |
| `k3` | `1+h5+r`, `1-2h5-h4+h3/5-5r`, `1+h5/2+h4-h3-h2/2+h1/10-9r`, `1-h4/10+h3/2+h2-h1+19r/2`, `1-h2/5+h1+3r`, `1` | `1, 47/100, 17/200, 989/1000, 499/500, 1` |
| `k4` | `1-h5-r`, `1+2h5+h4-h3/5+5r`, `1-h5/2-h4+h3+h2/2-h1/10+9r`, `1+h4/10-h3/2-h2+h1-19r/2`, `1+h2/5-h1-3r`, `1` | `89/100, 499/500, 123/125, 7/200, 69/100, 1` |

The global minimum displayed lower bound is `3/100>0`. Since the Bernstein basis in `u` is nonnegative and sums to one, `hat F_i(u)>0` for every `u in [0,1]`, every point of the six-parameter box, and every vertex.

At `t=0`, `beta_0>=89/100`. At infinity, `beta_5=1`. The numerator has exact order five because its leading coefficient is `1`.

## Conclusion Mapping
- Computation result: `SIMULTANEOUS_CENTERED_BOX_H_1_100_CERT_FOUND_LOCAL`.
- The full independent box with `0<=h_j<=1/100` passed; no fallback to `1/1000` or coupled height was needed.
- Mathematical claim supported: for every endpoint family in this box, all four accepted Kharitonov vertices are Hurwitz, the fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency `SPR5` positivity on all four vertices, and the fixed-`b` Kharitonov bridge from the source packet applies locally.
- Relation to prior subleaves: the centered ray and all five single-slot thickenings with height `1/100` occur as faces of this simultaneous box. This packet certifies their mixed simultaneous thickening, not merely their union.
- Remaining proof obligations: this is still a local subleaf of `INF_(1,1)`. The residual part of `INF_(1,1)` outside this box and the remaining boundary-sector manifest leaves remain uncertified. The original universal fifth-order target remains open.

## Recommendation
PASS_AUDIT for the declared simultaneous centered-box local subleaf only. NEEDS_MORE_EVIDENCE remains for the full residual `INF_(1,1)` region, the global boundary-sector manifest, and the original universal target.

COMPUTATION_AUDITOR_DONE output=routes/routh_simultaneous_centered_box_thickening_1.md
