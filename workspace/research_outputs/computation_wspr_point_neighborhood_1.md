# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_pilot_alpha_exterior_sd13_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/sketch_wspr_region_first_route_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`
- Target output: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_point_neighborhood_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

## Finite Universe
- Local chart:
  ```text
  U=(15/4,15/2,15/2,15/4,3/4),
  h4 is the Lo coordinate, 0 <= h4 <= H=23/1000,
  q_j=(h_j-alpha)/(U_j-alpha) for j in {1,2,3,5}.
  ```
- Alpha data:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0,
  alpha in (4817457/102400000,12043643/256000000).
  ```
- First SD14 child:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Pilot representative point:
  ```text
  p=(3313/50000, 2921/50000, 2739/50000, 0, 23887/500000).
  ```
- Common seed and lift tested:
  ```text
  x=(125/34,229/51,67/76,5/12),
  c_x(s)=s^4+(125/34)s^3+(229/51)s^2+(67/76)s+5/12,
  epsilon=1/100.
  ```

Important geometric blocker: the pilot point is not inside the first SD14
child. For `q_j(p)<=q_hi`, one needs

```text
alpha >= (p_j-q_hi U_j)/(1-q_hi).
```

For `j=1,2,3`, the exact threshold is larger than the recorded upper
isolating endpoint for `alpha`:

```text
j=1: (p1-(85/16384)(15/4))/(1-85/16384) - 12043643/256000000
     = 15245783/4172544000000 > 0.
j=2: (p2-(25/16384)(15/2))/(1-25/16384) - 12043643/256000000
     = 9283843/4187904000000 > 0.
j=3: (p3-(17/16384)(15/2))/(1-17/16384) - 12043643/256000000
     = 5668139/4189952000000 > 0.
```

Thus `p` lies above the first SD14 child's upper face in coordinates
`h1,h2,h3`. Consequently no nondegenerate sub-box containing `p`, and no box
centered at `p`, can be contained in this child.

The certified replacement is the following tiny adjacent rational height box:

```text
B:
h1 in [33127/500000, 20705/312500],
h2 in [58415/1000000, 58417/1000000],
h3 in [54777/1000000, 27389/500000],
h4 in [0, 1/1000000],
h5 in [47773/1000000, 23887/500000].
```

Its geometric center is

```text
c_B=(13251/200000, 3651/62500, 21911/400000,
     1/2000000, 95547/2000000).
```

The box is adjacent to the pilot point on the lower side of the first SD14
upper face. The pilot point is above the box upper endpoint by
`1/250000, 3/1000000, 1/500000` in `h1,h2,h3`; it lies on the `h5` upper face
and on the `h4=0` lower face after projection to this adjacent box.

## Exhaustiveness
- Argument:
  - This packet certifies only the rational box `B` above.
  - It does not certify the full first SD14 child.
  - It does not certify any neighborhood containing the pilot representative
    point, because the point is outside the first SD14 child.
- Symmetry or quotient reductions:
  - Only `t=omega^2>=0` and the compactification `u=t/(1+t)` are used.
- Missing cases:
  - Whole SD14 child coverage: not claimed.
  - Any box containing the pilot point inside this child: impossible by the
    exact location audit above.
  - Atlas-level scaling: not supplied by this local packet.

## Evidence

### Containment Of `B` In The First SD14 Child

For a strict coordinate with child interval `[q_l,q_u]`, use the alpha
isolating interval to get the rational sufficient containment bounds

```text
q_l U_j+(1-q_l) alpha_hi <= h_j <= q_u U_j+(1-q_u) alpha_lo.
```

The exact margins for `B` are:

```text
j=1:
  lower margin = 234509079/1048576000000 > 0,
  upper margin = 3046567/8388608000000 > 0.
j=2:
  lower margin = 47406717/104857600000 > 0,
  upper margin = 6581779/8388608000000 > 0.
j=3:
  lower margin = 118815099/262144000000 > 0,
  upper margin = 5424571/8388608000000 > 0.
j=5:
  lower margin = 10758523/262144000000 > 0,
  upper margin = 7235003/8388608000000 > 0.
```

Also `0<=h4<=1/1000000<23/1000`, so the Lo coordinate condition is satisfied.

### Exact WSPR Certificate On `B`

For each accepted Kharitonov vertex `k_i(h)`, use the oracle polynomial

```text
W_i(t,h)
  = (a1-x1)t^4
    + (x3-a1 x2+a2 x1-a3)t^3
    + (a1 x4-a2 x3+a3 x2-a4 x1+a5)t^2
    + (-a3 x4+a4 x3-a5 x2)t
    + a5 x4.
```

The exact replay compactifies

```text
hat W_i(u,h)=(1-u)^4 W_i(u/(1-u),h)
```

and subdivides `u in [0,1]` into the `64` intervals
`[m/64,(m+1)/64]`. On each subinterval it converts `hat W_i` to degree-4
Bernstein form. Every Bernstein coefficient is an affine rational form in
`h1,...,h5`; it is lower-bounded on `B` by choosing the lower or upper endpoint
according to the sign of its `h_j` coefficient.

The minimum exact lower bound found for each vertex is:

```text
k1: 1932/265625 > 0.
k2: 185315840471/190513152000000 > 0.
k3: 1432992234149/2032140288000000 > 0.
k4: 2916643747799/4064280576000000 > 0.
```

Since all compactified Bernstein lower bounds are positive, `W_i(t,h)>0` for
all `t>=0`, all `h in B`, and all four vertices.

### Exact Epsilon-Lift Certificate On `B`

For `epsilon=1/100`, use

```text
F_i(t,h)=W_i(t,h)+(1/100)t^3(t^2-a2_i t+a4_i).
```

The exact replay compactifies

```text
hat F_i(u,h)=(1-u)^5 F_i(u/(1-u),h)
```

and subdivides `u in [0,1]` into the `32` intervals
`[m/32,(m+1)/32]`. The same affine-endpoint Bernstein lower-bound check gives
the following minimum exact lower bounds:

```text
k1: 2433871711/272000000000 > 0.
k2: 27898385437/62016000000000 > 0.
k3: 4456132324207/13547601920000000 > 0.
k4: 6361250320319593/1016070144000000000 > 0.
```

Therefore the same `epsilon=1/100` lift is certified on `B` for all four
vertices.

All displayed decimal interpretations used during exploration were heuristic
only. The containment and positivity certificates above use exact rational
arithmetic and exact positive rational margins.

## Conclusion Mapping
- Computation result:
  - `POINT_CENTERED_FIRST_SD14_NEIGHBORHOOD_BLOCKED`: the pilot point is not
    in the first SD14 child, so no contained box around that point exists.
  - `ADJACENT_TINY_BOX_COMMON_WSPR_CERTIFIED`: the same rational WSPR seed
    works on the declared adjacent rational sub-box `B`.
  - `ADJACENT_TINY_BOX_EPSILON_LIFT_CERTIFIED`: `epsilon=1/100` also works on
    `B`.
- Mathematical claim supported:
  - WSPR-region-first has genuine local robustness near the pilot point and
    just inside the first SD14 child.
  - This supports trying automated tiny-box or subdivision certificates on
    many hard cells.
- Remaining proof obligations:
  - This is not a certificate for the full SD14 child.
  - This is not a certificate for a box containing the original pilot point.
  - Scaling to many hard cells still needs a deterministic cell/subcell
    selection rule, coverage ledger, overlap rule, and exact replay checks.

## Recommendation
PASS_AUDIT for the declared adjacent rational sub-box `B` only.

Do not route this as an SD14-child certificate or as proof of the original
target. Use it as restartable positive evidence that very small exact WSPR
seed/lift neighborhoods can be certified near hard alpha-exterior cells.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_point_neighborhood_1.md
