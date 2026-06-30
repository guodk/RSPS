# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_positive_search_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No scratch file
was created.  The exact replay used in-memory Python standard-library
`Fraction` arithmetic via
`UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp uv run --no-project python -B -`.
The only repository file written by this audit is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_h4_width_bisect_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: local positive-selector cells for first-SD14 transition qbits `0000` and `0001`.
- Computation artifacts: exact rational tensor-Bernstein Hurwitz and compactified direct-`P^5` frequency replays.
- Output file: this file.

## Finite Universe
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975,
  alpha in [4817457/102400000,12043643/256000000].
  ```
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
  The variable `h4` is the direct centered rational subband variable.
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
- Qbit cells, qbit order `(q1,q2,q3,q5)`:

| qbits | q1 | q2 | q3 | q5 |
|---|---|---|---|---|
| `0000` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[1/1024,33/32768]` |
| `0001` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[33/32768,17/16384]` |

- Previous certified centered h4 subband:
  ```text
  half-width = 2800/40000000,
  h4 in [246231/40000000,251831/40000000].
  ```
- New certified centered h4 subband:
  ```text
  half-width = 2861/40000000,
  h4 in [246170/40000000,251892/40000000].
  ```
- First failing centered rational over-box for qbits `0001`:
  ```text
  half-width = 2862/40000000,
  h4 in [246169/40000000,251893/40000000].
  ```
- Boundary cases:
  - All boxes are closed rational boxes.
  - The alpha interval is the accepted rational over-approximation used in the previous certificate.
  - Frequency is compactified by `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0`, and `u=1` is the leading-coefficient boundary.
  - The exact failure at half-width `2862/40000000` occurs at the rational alpha upper endpoint of the over-box.  It blocks this rational over-box certificate but is not a counterexample on the actual algebraic-alpha branch.

## Exhaustiveness
- Argument:
  - For each qbits cell and each vertex, I substituted the accepted chart into
    the Hurwitz rows `a5, Delta1, Delta2, Delta3, Delta4`.
  - Each Hurwitz row was mapped affinely to the unit cube in variables
    `(alpha,q1,q2,q3,q5,h4)` and converted to exact tensor-Bernstein form.
  - For the fixed direct-`P^5` selector, I formed the accepted frequency numerator
    ```text
    F_a(t)
      = t^5
        + (7530 a1-a2-10000)t^4
        + (7293-10000a1+10000a2-7530a3+a4)t^3
        + ((9/100)a1-7293a2+10000a3-10000a4+7530a5)t^2
        + (-(9/100)a3+7293a4-10000a5)t
        + (9/100)a5.
    ```
  - I checked `hat F_a(u)=(1-u)^5 F_a(u/(1-u))` by exact tensor-Bernstein
    subdivision in variable order `(alpha,q1,q2,q3,q5,h4,v)`, where
    `u=r+(s-r)v` on each slab.
  - The integer half-width search was monotone after the exact `2862` failure:
    every wider centered h4 interval contains the same failing h4 endpoint
    `251893/40000000`.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - This is not a full transition-band cover for qbits `0000` or `0001`; h4 outside `[246170/40000000,251892/40000000]` remains unresolved here.
  - No claim is made for qbits `1000`, `1001`, other SD14 children, other shards, the atlas, source bridges, final assembly, or a global theorem.

## Evidence

### Hurwitz Certificate

For `a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`, the checked rows are:

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 =
  a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
  - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

Certificate type: exact rational tensor-Bernstein lower-bound certificate on
`(alpha,q1,q2,q3,q5,h4)`.  The worst row at half-width
`2861/40000000` is `k2,Delta4` for both qbits cells:

| qbits | worst Hurwitz row | degree vector | power terms | Bernstein coeffs | min index | exact lower bound |
|---|---|---:|---:|---:|---:|---|
| `0000` | `k2,Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `772219744963297382920765722408534824376656673060239/123794003928538027489912422400000000000000000000000000` |
| `0001` | `k2,Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `96709097423555306035117862008490724371280122280607/61897001964269013744956211200000000000000000000000000` |

The immediate failing-width replay for `0001` at half-width
`2862/40000000` still passes Hurwitz; its worst Hurwitz row is
`k2,Delta4` with lower bound

```text
96417792026482326182600902581858936105523635747487
/61897001964269013744956211200000000000000000000000000.
```

Hence the width cutoff below is caused by the compactified frequency gate, not
by a Hurwitz determinant.

### Direct P5 Frequency Certificate

Certificate type: exact rational compactified tensor-Bernstein subdivision.
Every accepted slab has per-slab degree vector `(1,1,1,1,1,1,5)` and 384
Bernstein coefficients.  The leading coefficient boundary at `t=infinity` is
`1` for every vertex.

At half-width `2861/40000000`, the worst accepted compactified-frequency rows
are:

| qbits | worst vertex/slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---|---:|---:|---|
| `0000` | `k2`, `[503/1024,63/128]` | 10 | `(1,1,1,1,1,1,1)` | `858236281824825111996589129/590295810358705651712000000000` |
| `0001` | `k2`, `[16097/32768,32195/65536]` | 16 | `(1,1,1,1,1,1,2)` | `91940012218113862186312454627519/316912650057057350374175801344000000000` |

Subdivision counts:

| qbits | k1 checks/slabs | k2 checks/slabs | k3 checks/slabs | k4 checks/slabs | total checks | accepted slabs |
|---|---:|---:|---:|---:|---:|---:|
| `0000` | `1/1` | `21/11` | `15/8` | `7/4` | 44 | 24 |
| `0001` | `1/1` | `33/17` | `15/8` | `7/4` | 56 | 30 |

The displayed lower bounds are strictly positive.  Hence every compactified
polynomial `hat F_i(u)` is positive on `0<=u<=1` over the two certified closed
q/h4 cells.

### Bisection Rows For `0001`

The bisection was run on integer half-width numerators in `[2800,3000]`, with
exact Hurwitz replay and compactified frequency subdivision.  Depth 16 already
gave a tight certificate bracket; depth 18 then turned the width `2862` row
into an exact endpoint failure over the rational alpha over-box.

| half-width numerator | h4 interval | status | deciding frequency row |
|---:|---|---|---|
| 2850 | `[246181/40000000,251881/40000000]` | PASS | `k2`, slab `[503/1024,8049/16384]`, depth 14, index `(1,1,1,1,1,1,3)`, lower `27716304840197688655487126171/1934281311383406679529881600000000` |
| 2856 | `[246175/40000000,251887/40000000]` | PASS | `k2`, slab `[503/1024,8049/16384]`, depth 14, index `(1,1,1,1,1,1,3)`, lower `1032540385904798525694558751/386856262276681335905976320000000` |
| 2859 | `[246172/40000000,251890/40000000]` | PASS | `k2`, slab `[16097/32768,8049/16384]`, depth 15, index `(1,1,1,1,1,1,1)`, lower `133161308846552931300789248370999/39614081257132168796771975168000000000` |
| 2860 | `[246171/40000000,251891/40000000]` | PASS | `k2`, slab `[16097/32768,8049/16384]`, depth 15, index `(1,1,1,1,1,1,1)`, lower `56178345047423157131222088460599/39614081257132168796771975168000000000` |
| 2861 | `[246170/40000000,251892/40000000]` | PASS | `k2`, slab `[16097/32768,32195/65536]`, depth 16, index `(1,1,1,1,1,1,2)`, lower `91940012218113862186312454627519/316912650057057350374175801344000000000` |
| 2862 | `[246169/40000000,251893/40000000]` | FAIL over rational alpha over-box | `k2`, slab `[16097/32768,128777/262144]`, depth 18, endpoint index `(1,1,1,1,1,1,5)`, value `-400230053291815908156456060268548749/519229685853482762853049632922009600000000` |
| 2875 | `[246156/40000000,251906/40000000]` | FAIL/INCONCLUSIVE at depth 16 | `k2`, slab `[503/1024,32193/65536]`, depth 16, index `(1,1,1,1,1,1,5)`, lower `-4301835779443811324398979322413061/507060240091291760598681282150400000000` |
| 2900 | `[246131/40000000,251931/40000000]` | FAIL/INCONCLUSIVE at depth 16 | `k2`, slab `[32191/65536,503/1024]`, depth 16, index `(1,1,1,1,1,1,5)`, lower `-465900920548257240463979/18889465931478580854784000000` |
| 3000 | `[246031/40000000,252031/40000000]` | FAIL/INCONCLUSIVE at depth 16 | `k2`, slab `[8047/16384,32189/65536]`, depth 16, index `(1,1,1,1,1,1,5)`, lower `-19325360311578704375489436601553/811296384146066816957890051440640000` |

The exact width `2862` failure row is an endpoint row in the frequency slab.
It is attained at

```text
alpha = 12043643/256000000,
q1 = 169/32768,
q2 = 49/32768,
q3 = 33/32768,
q5 = 17/16384,
h4 = 251893/40000000,
u = 128777/262144,
vertex = k2.
```

Because every centered half-width larger than `2862/40000000` contains this
same rational over-box point, no larger centered h4 half-width can be certified
over the accepted rational alpha interval with this selector and this closed
over-box formulation.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_000X_H4_WIDTH_EXTENDED
  QBITS_CERTIFIED = 0000,0001
  H4_CERTIFIED = [246170/40000000,251892/40000000]
  HALF_WIDTH_CERTIFIED = 2861/40000000
  FIRST_0001_RATIONAL_OVERBOX_FAILURE_HALF_WIDTH = 2862/40000000
  FIRST_0001_FAILURE_H4_BOX = [246169/40000000,251893/40000000]
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  CERTIFICATE = exact rational Hurwitz tensor-Bernstein plus compactified direct-P5 frequency tensor-Bernstein subdivision
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On each displayed certified closed q/h4 cell, all four accepted Kharitonov
    vertices satisfy the fifth-order Hurwitz rows and the fixed selector has
    positive direct-`P^5` frequency numerator for all `t>=0`.
  - The previous half-width `2800/40000000` is extended to
    `2861/40000000` for both qbits `0000` and `0001`.
- Remaining proof obligations:
  - The exact failure at `2862/40000000` is a rational-over-box failure at the
    alpha upper endpoint, not a target-level obstruction on the actual
    algebraic-alpha branch.
  - h4 outside `[246170/40000000,251892/40000000]` for the actual branch remains
    unresolved unless a sharper alpha treatment, different over-box, or
    different selector is supplied.
  - Any promotion into a selected leaf, transition-band cover, shard, atlas
    region, or final theorem still requires the corresponding source,
    interval-family, selected-leaf, and final verification bridges.

## Recommendation
PASS_AUDIT for the two local positive-selector cells at centered half-width
`2861/40000000`.

NEEDS_MORE_EVIDENCE for any extension beyond that width on the actual
algebraic-alpha branch.  Under the current rational alpha over-box and fixed
selector, the integer half-width cutoff is tight: `2861` passes and `2862`
has an exact compactified-frequency negative endpoint row.

Output status: `QBITS_000X_H4_WIDTH_EXTENDED`.

COMPUTATION_AUDITOR_DONE
