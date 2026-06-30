# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/source_theorem_wspr_region_first_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/sketch_wspr_region_first_route_plan_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_3_batch_1.md`
- targeted read: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_sd13_subchildren_batch_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. This is a small
WSPR-region-first pilot, not a full SD13 or SD14 cell certificate.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the target contract.
- Claim file: one explicit endpoint instance inside the first subdivided parent of rank-386 shard `sd13-002`.
- Computation artifacts: the exact rational WSPR/Sturm replay described below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_pilot_alpha_exterior_sd13_1.md`

## Finite Universe
- Scope: one rational endpoint instance inside one closed SD13 parent from completed shard data.
- Parent status source:
  ```text
  shard: sd13-002
  status_run_ledger_first_rows:
    2000001-2000423 subdivided
  ```
  Thus the selected parent was not accepted as Hurwitz-empty in the shard
  packet and was replaced by canonical SD14 children.
- Exact parent line:
  ```text
  AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000__SD5__h1N0000_h2N0000_h3N0000_h5N0000__SD6__h1N000000_h2N000000_h3N000000_h5N000000__SD8__h1N0000001_h2N0000000_h3N0000000_h5N0000000__SD9__h1N00000010_h2N00000000_h3N00000000_h5N00000000__SD10__h1N000000101_h2N000000001_h3N000000001_h5N000000001__SD11__h1N0000001010_h2N0000000011_h3N0000000010_h5N0000000010__SD12__h1N00000010101_h2N00000000110_h3N00000000100_h5N00000000100__SD13__h1N000000101010_h2N000000001100_h3N000000001000_h5N000000001000 | h1:q=[21/4096,43/8192]; h2:q=[3/2048,13/8192]; h3:q=[1/1024,9/8192]; h5:q=[1/1024,9/8192]
  ```
- First SD14 child recorded by the shard packet:
  ```text
  ...__SD13__h1N000000101010_h2N000000001100_h3N000000001000_h5N000000001000__SD14__h1N0000001010100_h2N0000000011000_h3N0000000010000_h5N0000000010000 | h1:q=[21/4096,85/16384]; h2:q=[3/2048,25/16384]; h3:q=[1/1024,17/16384]; h5:q=[1/1024,17/16384]
  ```
- Alpha data:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0
  alpha in (4817457/102400000, 12043643/256000000)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Rational representative in the local height chart:
  ```text
  h1=3313/50000, h2=2921/50000, h3=2739/50000,
  h4=0, h5=23887/500000.
  ```
  For strict coordinates, membership in the parent q-interval is certified by
  rewriting `q_lo <= (h_j-alpha)/(U_j-alpha) <= q_hi` as rational upper/lower
  bounds for `alpha`. The recorded isolating interval lies inside:
  ```text
  j=1: 4769399/101862500 <= alpha <= 2408137/50937500
  j=2: 2381729/51118750  <= alpha <= 607151/12781250
  j=3: 2382861/51143750  <= alpha <= 101239/2131250
  j=5: 3434059/73062500  <= alpha <= 3010661/63937500
  ```
- Endpoint map from the alpha-exterior plan:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5)
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5)
  ```
- Resulting exact endpoints:
  ```text
  l=(184187/50000, 372079/50000, 372261/50000, 15/4, 351113/500000)
  u=(315813/50000, 627921/50000, 627739/50000, 25/4, 648887/500000)
  ```
- Kharitonov vertices in accepted order:
  ```text
  k1=(184187/50000, 627921/50000, 627739/50000, 15/4, 351113/500000)
  k2=(315813/50000, 372079/50000, 372261/50000, 25/4, 648887/500000)
  k3=(315813/50000, 627921/50000, 372261/50000, 15/4, 648887/500000)
  k4=(184187/50000, 372079/50000, 627739/50000, 25/4, 351113/500000)
  ```

## Exhaustiveness
- Argument:
  - This finite universe has exactly one endpoint instance. No whole-cell or
    full-shard coverage is claimed.
  - The height-to-endpoint map is supplied by the alpha-exterior plan, so there
    is no inverse-map blocker for this one representative.
  - The four vertices are Hurwitz by exact Routh-Hurwitz determinants. For
    each vertex, `Delta1, Delta2, Delta3, Delta4` are positive; `a5>0`, so
    `Delta5=a5 Delta4>0`.
- Hurwitz determinant audit:
  ```text
  k1: Delta1=184187/50000,
      Delta2=84267935227/2500000000,
      Delta3=46860712085429253/125000000000000,
      Delta4=69860645547328886801429/62500000000000000000.
  k2: Delta1=315813/50000,
      Delta2=98894335227/2500000000,
      Delta3=6671060448780747/125000000000000,
      Delta4=67009942004212601429/62500000000000000000.
  k3: Delta1=315813/50000,
      Delta2=179692564773/2500000000,
      Delta3=49216321548929253/125000000000000,
      Delta4=20880834583906570301429/62500000000000000000.
  k4: Delta1=184187/50000,
      Delta2=37145164773/2500000000,
      Delta3=13039304912280747/125000000000000,
      Delta4=36874773330726529101429/62500000000000000000.
  ```
- Symmetry or quotient reductions:
  - Only the accepted WSPR quotient `t=omega^2 >= 0` is used.
- Missing cases:
  - The entire SD13 parent is not certified.
  - The first SD14 child is not certified as a cell.
  - Other endpoint choices in the parent and all other shard children remain
    untested by this packet.

## Evidence

### Discovery
Numerical LP over compactified sample frequencies found a common WSPR-region
candidate. The candidate was then rationalized and checked exactly; numerical
solver status is not used as proof.

### Common WSPR Seed
Use
```text
x=(x1,x2,x3,x4)=(125/34, 229/51, 67/76, 5/12)
c_x(s)=s^4+(125/34)s^3+(229/51)s^2+(67/76)s+5/12.
```

For each Kharitonov vertex `ki`, the WSPR oracle polynomial
`W_i(t)=W_{ki}(x,t)` is:

```text
W1(t)= (6179/850000)t^4
     + (1740008669/96900000)t^3
     + (5451034919/161500000)t^2
     - (1640313417/323000000)t
     + 351113/1200000.

W2(t)= (2243821/850000)t^4
     - (244386223/32300000)t^3
     + (1263215081/161500000)t^2
     - (3313559749/969000000)t
     + 648887/1200000.

W3(t)= (2243821/850000)t^4
     + (363238527/32300000)t^3
     + (1009539993/80750000)t^2
     - (5449184749/969000000)t
     + 648887/1200000.

W4(t)= (6179/850000)t^4
     - (82865581/96900000)t^3
     + (2347585007/80750000)t^2
     - (928438417/323000000)t
     + 351113/1200000.
```

### Exact Half-Line Positivity Certificate
For replay, multiply each `W_i` by the positive scalar `1938000000`. The
primitive integer quartics are:

```text
P1=14088120 t^4 + 34800173380 t^3 + 65412419028 t^2
   -9841880502 t + 567047495.

P2=5115911880 t^4 - 14663173380 t^3 + 15158580972 t^2
   -6627119498 t + 1047952505.

P3=5115911880 t^4 + 21794311620 t^3 + 24228959832 t^2
   -10898369498 t + 1047952505.

P4=14088120 t^4 - 1657311620 t^3 + 56342040168 t^2
   -5570630502 t + 567047495.
```

Exact Sturm replay sign data:

```text
P1: signs at 0      = (+,-,-,-,-), variations=1
    signs at +infty = (+,+,+,+,-), variations=1
P2: signs at 0      = (+,-,+,+,+), variations=2
    signs at +infty = (+,+,+,-,+), variations=2
P3: signs at 0      = (+,-,-,+,+), variations=2
    signs at +infty = (+,+,+,-,+), variations=2
P4: signs at 0      = (+,-,+,+,+), variations=2
    signs at +infty = (+,+,+,-,+), variations=2
```

For all four `P_i`, the exact Sturm count on `(0,infty)` is
`V(0)-V(infty)=0`. Each has positive value at `t=0` and positive leading
coefficient. Hence `P_i(t)>0`, and therefore `W_i(t)>0`, for every `t>=0`.

The exact Sturm chains are reconstructed from the primitive integer inputs
above by:

```python
import sympy as sp
t = sp.symbols("t")
polys = [
    14088120*t**4 + 34800173380*t**3 + 65412419028*t**2 - 9841880502*t + 567047495,
    5115911880*t**4 - 14663173380*t**3 + 15158580972*t**2 - 6627119498*t + 1047952505,
    5115911880*t**4 + 21794311620*t**3 + 24228959832*t**2 - 10898369498*t + 1047952505,
    14088120*t**4 - 1657311620*t**3 + 56342040168*t**2 - 5570630502*t + 567047495,
]
def sgn(q):
    return 1 if q > 0 else -1 if q < 0 else 0
def variations(signs):
    nz = [s for s in signs if s]
    return sum(1 for a, b in zip(nz, nz[1:]) if a*b < 0)
for p in polys:
    chain = [sp.Poly(s, t, domain=sp.QQ) for s in sp.sturm(p, t)]
    s0 = [sgn(q.eval(0)) for q in chain]
    si = [sgn(q.LC()) for q in chain]
    assert p.subs(t, 0) > 0 and sp.Poly(p, t).LC() > 0
    assert variations(s0) - variations(si) == 0
```

### Optional Exact `epsilon s^5+c_x` Lift
For the same endpoint instance, the lift

```text
b(s)=(1/100)s^5+c_x(s)
```

also passed exact Sturm replay for the four accepted vertices, using
`F_i(t)=W_i(t)+(1/100)t^3(t^2-a2_i t+a4_i)`.

The degree-five coefficient lists, descending in `t`, are:

```text
F1: 1/100, -10056757/85000000, 1743642419/96900000,
    5451034919/161500000, -1640313417/323000000, 351113/1200000.
F2: 1/100, 218056757/85000000, -242367473/32300000,
    1263215081/161500000, -3313559749/969000000, 648887/1200000.
F3: 1/100, 213707443/85000000, 364449777/32300000,
    1009539993/80750000, -5449184749/969000000, 648887/1200000.
F4: 1/100, -5707443/85000000, -76809331/96900000,
    2347585007/80750000, -928438417/323000000, 351113/1200000.
```

Sturm variation data:

```text
F1: V(0)=2, V(infty)=2
F2: V(0)=2, V(infty)=2
F3: V(0)=2, V(infty)=2
F4: V(0)=2, V(infty)=2
```

Each `F_i(0)>0` and each leading coefficient is positive, so this is also a
point-instance exact `P^5` SPR certificate for the four vertices. It is not a
cell certificate and does not invoke the fixed-`b` interval bridge beyond this
single endpoint instance.

## Conclusion Mapping
- Computation result:
  - `POINT_COMMON_WSPR_CERTIFIED` for one rational endpoint instance inside
    the first subdivided `sd13-002` parent.
  - `POINT_EPSILON_LIFT_CERTIFIED` for `epsilon=1/100` on the same four
    vertices.
- Mathematical claim supported:
  - WSPR-region-first is locally promising on this alpha-exterior bottleneck:
    a parent that the old directed row policy subdivided nevertheless contains
    at least one exact rational endpoint instance with a rational common WSPR
    seed and an exact lifted `P^5` certificate.
  - This supports further Computation Auditor work on a cell-level WSPR
    selector or subcell WSPR certificate.
- Remaining proof obligations:
  - No assertion is made for the whole closed SD13 parent.
  - No assertion is made for any SD14 child as a cell.
  - No uniform margin over the q-box or over `h4 in [0,H]` is supplied.
  - No full alpha-exterior, full `BND_(2,4)`, off-chart, 46-leaf atlas, theorem
    proof, counterexample, or branch exhaustion result is supplied.

## Recommendation
PASS_AUDIT for this declared one-instance WSPR pilot only.

For the route, the next owner should remain `Computation Auditor`: try the same
seed or a nearby rational selector on the first SD14 child and look for an exact
compactified Bernstein/Sturm-with-parameter margin. If that fails, subdivide
the SD14 child or return a precise ansatz-failure packet. This pilot is positive
evidence for WSPR-region-first, not terminal evidence for the target.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_pilot_alpha_exterior_sd13_1.md
