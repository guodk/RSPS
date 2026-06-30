# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_hurwitz_gate_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_direct_p5_subcell_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No Hurwitz row was
certified in this packet.  The audit writes only:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_direct_p5_frequency_1.md
```

## Finite Universe
- Exact box `B_tiny`:
  ```text
  alpha in [4817457/102400000, 12043643/256000000],
  q1 in [5407/1048576, 5409/1048576],
  q2 in [1567/1048576, 1569/1048576],
  q3 in [1055/1048576, 1057/1048576],
  q5 in [1055/1048576, 1057/1048576],
  h4 in [249030/40000000, 249032/40000000].
  ```
- Accepted height chart:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Boundary cases:
  - The parameter box is closed and rational.
  - The frequency line is compactified by `t=u/(1-u)`.
  - `t=0` is the boundary `u=0`.
  - Strictness at `t=infinity` is the boundary value `hat F_i(1)=1`.

## Exhaustiveness
- Argument:
  - For each accepted vertex `a=(a1,...,a5)`, I used the accepted formula from
    `routes/computation_spr5_encoding_1.md`.
  - With the fixed selector, the frequency numerator is
    ```text
    F_i(t)
      = t^5
        + (7530 a1-a2-10000)t^4
        + (7293-10000a1+10000a2-7530a3+a4)t^3
        + ((9/100)a1-7293a2+10000a3-10000a4+7530a5)t^2
        + (-(9/100)a3+7293a4-10000a5)t
        + (9/100)a5.
    ```
  - I formed
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u)),  0<=u<=1.
    ```
  - On each declared `u` slab `[r,s]`, I substituted
    `u=r+(s-r)v`, `0<=v<=1`, and mapped every box variable affinely to
    `[0,1]`.
  - The resulting exact rational polynomial was converted to tensor Bernstein
    form.  For a power monomial `x^e` in degree `n`, the conversion coefficient
    is `binom(i,e)/binom(n,e)` for Bernstein index `i>=e`, and `0` otherwise;
    the multivariate conversion is the tensor product of these factors.
  - A strictly positive minimum Bernstein coefficient is an exact lower bound
    on the whole slab by the Bernstein convex-hull property.
- Symmetry or quotient reductions:
  - Only the accepted four vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - No Hurwitz determinant row is certified here.
  - No selected-leaf, shard, atlas, transition-band, or global theorem claim is
    made.

## Evidence

### Certificate Type

```text
certificate = exact rational tensor-Bernstein subdivision
parameter variable order = (alpha,q1,q2,q3,q5,h4,v)
u slab variable = v, where u=r+(s-r)v
per-slab degree vector = (1,1,1,1,1,1,5)
power-basis terms per unsplit vertex polynomial = 55
Bernstein coefficients per slab = 384
```

The initial unsplit slab `[0,1]` already passes for `k1`.  For `k2`, `k3`,
and `k4`, the unsplit Bernstein row is too coarse, so the positive certificate
uses the dyadic slabs listed below.  No exact failing or inconclusive row
remains.

### Endpoint Strictness

The `t=0` lower bounds below are exact minima of `(9/100)a5` on `B_tiny` for
the relevant vertex.  The `t=infinity` compactified boundary is exact because
the leading coefficient of every `F_i` is `1`.

```text
vertex  t=0 lower bound                                  t=infinity
k1      1696569328154547/26843545600000000 > 0           1 > 0
k2      1254106254366873/10737418240000000 > 0           1 > 0
k3      1254106254366873/10737418240000000 > 0           1 > 0
k4      1696569328154547/26843545600000000 > 0           1 > 0
```

### Per-Vertex Frequency Lower-Bound Ledger

Index format is `(alpha,q1,q2,q3,q5,h4,v)`.

```text
k1:
  [0,1], depth 0,
    min_index = (1,0,0,0,1,0,0),
    lower =
      1696569328154547/26843545600000000.

k2:
  [0,1/4], depth 2,
    min_index = (0,0,0,0,0,0,0),
    lower =
      1254106254366873/10737418240000000.
  [1/4,3/8], depth 3,
    min_index = (1,1,0,1,1,0,5),
    lower =
      3097319107356894580269/7036874417766400000.
  [3/8,7/16], depth 4,
    min_index = (1,1,1,1,1,1,5),
    lower =
      2793353158622738888334757/28147497671065600000000.
  [7/16,15/32], depth 5,
    min_index = (1,1,1,1,1,1,5),
    lower =
      15887763720935436975829341/900719925474099200000000.
  [15/32,31/64], depth 6,
    min_index = (1,1,1,1,1,1,5),
    lower =
      9560017909477431594187049/5764607523034234880000000.
  [31/64,125/256], depth 8,
    min_index = (1,1,1,1,1,1,5),
    lower =
      9271559418480761453471222903/29514790517935282585600000000.
  [125/256,251/512], depth 9,
    min_index = (1,1,1,1,1,1,5),
    lower =
      7930257072582987327952588189/188894659314785808547840000000.
  [251/512,503/1024], depth 10,
    min_index = (1,1,1,1,1,1,5),
    lower =
      182208290949479556103489673333/30223145490365729367654400000000.
  [503/1024,63/128], depth 10,
    min_index = (1,1,1,1,1,1,1),
    lower =
      104191557787041370643255065601/18889465931478580854784000000000.
  [63/128,1/2], depth 7,
    min_index = (1,1,1,1,1,1,0),
    lower =
      271997192446965914491377/7378697629483820646400000.
  [1/2,1], depth 1,
    min_index = (0,0,0,0,0,0,5),
    lower =
      1.

k3:
  [0,1/4], depth 2,
    min_index = (0,0,0,0,0,0,0),
    lower =
      1254106254366873/10737418240000000.
  [1/4,5/16], depth 4,
    min_index = (1,1,1,1,1,1,5),
    lower =
      609310938550389237891743/28147497671065600000000.
  [5/16,21/64], depth 6,
    min_index = (1,1,1,1,1,1,5),
    lower =
      29870155874450140900085571/5764607523034234880000000.
  [21/64,43/128], depth 7,
    min_index = (1,1,1,1,1,1,5),
    lower =
      8811614601600953033597957/7378697629483820646400000.
  [43/128,11/32], depth 7,
    min_index = (1,1,1,1,1,1,4),
    lower =
      1215236784179776796821173/18014398509481984000000000.
  [11/32,3/8], depth 5,
    min_index = (1,1,1,1,1,1,0),
    lower =
      29201883694042057496221/180143985094819840000000.
  [3/8,1/2], depth 3,
    min_index = (1,1,1,1,1,1,0),
    lower =
      38040869536153540617/1407374883553280000.
  [1/2,1], depth 1,
    min_index = (0,0,0,0,0,0,5),
    lower =
      1.

k4:
  [0,1/2], depth 1,
    min_index = (1,0,0,0,1,0,0),
    lower =
      1696569328154547/26843545600000000.
  [1/2,5/8], depth 3,
    min_index = (1,1,1,1,1,1,5),
    lower =
      66293120248205750486081/879609302220800000000.
  [5/8,3/4], depth 3,
    min_index = (1,1,1,1,1,1,1),
    lower =
      110094920338562146999891/2199023255552000000000.
  [3/4,1], depth 2,
    min_index = (0,0,0,0,0,0,5),
    lower =
      1.
```

The smallest lower bound in the full ledger is the `k2` slab
`[503/1024,63/128]`:

```text
104191557787041370643255065601/
18889465931478580854784000000000
> 0.
```

Therefore every compactified polynomial `hat F_i(u)` is strictly positive on
`0<=u<=1` over the whole closed box `B_tiny`.  Consequently each original
frequency numerator `F_i(t)` is strictly positive for every finite `t>=0`, with
the leading-coefficient boundary at infinity also strict.

## Conclusion Mapping
- Computation result:
  ```text
  BTINY_DIRECT_P5_FREQUENCY_PASS
  CERTIFICATE = exact rational compactified tensor-Bernstein subdivision
  VERTICES = k1,k2,k3,k4
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  BOX = B_tiny
  LOCAL_ONLY = 1
  CONDITIONAL_ON_HURWITZ = 1
  ```
- Mathematical claim supported:
  - For the displayed fixed selector and the accepted direct `SPR5` numerator
    formula, all four accepted vertices have `F_SPR5_i(t)>0` for all `t>=0`
    throughout the exact box `B_tiny`.
- Remaining proof obligations:
  - Hurwitz rows on `B_tiny` are separate and are not certified in this packet.
  - The interval-family vertex/source bridge, selected-leaf bridge, final cell
    assembly, and any global theorem claim remain outside this local
    computation audit.

## Recommendation
PASS_AUDIT for compactified direct-`P^5` frequency positivity on `B_tiny` only.

NEEDS_MORE_EVIDENCE for Hurwitz, selector-cell, SD14, transition-band, atlas,
or global claims.

COMPUTATION_AUDITOR_DONE
