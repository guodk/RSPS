# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_enlarge_direct_p5_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_late_tail_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_midtail_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_111x_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No repository
scratch file was created.  The exact replays used in-memory Python
standard-library `Fraction` arithmetic via
`UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp uv run python -B -`.
The only repository file written by this audit is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_positive_search_1.md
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
- Certified h4 subband:
  ```text
  h4 in [246231/40000000,251831/40000000].
  ```
  This is centered at `249031/40000000`, near the recorded `eta_4` boundary,
  and is contained in the transition band
  `[11/2000,37320846802807/5368709120000000]`.
- Certified q cells, qbit order `(q1,q2,q3,q5)`:

| qbits | q1 | q2 | q3 | q5 |
|---|---|---|---|---|
| `0000` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[1/1024,33/32768]` |
| `0001` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[33/32768,17/16384]` |

- Boundary cases:
  - Both q/h4 cells are closed rational boxes.
  - The alpha interval is the accepted rational over-approximation of the algebraic branch.
  - Frequency is compactified by `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0`, and `u=1` is the leading-coefficient boundary.

## Exhaustiveness
- Argument:
  - For each qbits cell and each vertex, I substituted the accepted chart into
    the Hurwitz rows `a5, Delta1, Delta2, Delta3, Delta4`.
  - Each Hurwitz row was mapped affinely to the unit cube in variables
    `(alpha,q1,q2,q3,q5,h4)` and converted to exact tensor-Bernstein form.
    Every one of the twenty row minima is strictly positive for both cells.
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
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - This is not a full transition-band cover for qbits `0000` or `0001`; h4 outside the displayed subband remains unresolved here.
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
`(alpha,q1,q2,q3,q5,h4)`.  The worst row in both cells is `k2,Delta4`:

| qbits | worst Hurwitz row | degree vector | power terms | Bernstein coeffs | min index | exact lower bound |
|---|---|---:|---:|---:|---:|---|
| `0000` | `k2,Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `807759042892378978202255923469369737997038752576911/123794003928538027489912422400000000000000000000000000` |
| `0001` | `k2,Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `114478720808203028630339463519078873874012602038943/61897001964269013744956211200000000000000000000000000` |

All forty Hurwitz row checks, twenty per qbits cell, have strictly positive
minimum Bernstein coefficients.

### Direct P5 Frequency Certificate

Certificate type: exact rational compactified tensor-Bernstein subdivision.
Every accepted slab has per-slab degree vector `(1,1,1,1,1,1,5)` and 384
Bernstein coefficients.  The leading coefficient boundary at `t=infinity` is
`1` for every vertex.

Endpoint `t=0` lower bounds:

| qbits | vertex | exact lower bound for `(9/100)a5` |
|---|---|---:|
| `0000` | `k1,k4` | `10603568423511/167772160000000` |
| `0000` | `k2,k3` | `1224693526599/10485760000000` |
| `0001` | `k1,k4` | `26508111255171/419430400000000` |
| `0001` | `k2,k3` | `7838168138811/67108864000000` |

Worst compactified-frequency rows:

| qbits | worst vertex/slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---|---:|---:|---|
| `0000` | `k2`, `[503/1024,63/128]` | 10 | `(1,1,1,1,1,1,1)` | `928328501111816857420358729/590295810358705651712000000000` |
| `0001` | `k2`, `[503/1024,2013/4096]` | 12 | `(1,1,1,1,1,1,1)` | `377326472222211304545383691/9444732965739290427392000000000` |

Subdivision counts:

| qbits | k1 checks/slabs | k2 checks/slabs | k3 checks/slabs | k4 checks/slabs | total checks |
|---|---:|---:|---:|---:|---:|
| `0000` | `1/1` | `21/11` | `15/8` | `7/4` | 44 |
| `0001` | `1/1` | `25/13` | `15/8` | `7/4` | 48 |

The displayed lower bounds are strictly positive.  Hence every compactified
polynomial `hat F_i(u)` is positive on `0<=u<=1` over the corresponding closed
q/h4 cell.

### Expansion Rows Not Promoted

The following larger centered h4 windows were tried as restart data only.
They are not counterexamples and are not claims that the selector fails on the
actual algebraic-alpha branch.

| qbits | attempted h4 half-width | gate | exact row | status |
|---|---:|---|---|---|
| `0001` | `3000/40000000` | adaptive compactified frequency, depth 16 | `k2`, slab `[8047/16384,32189/65536]`, index `(1,1,1,1,1,1,5)`, lower bound `-19325360311578704375489436601553/811296384146066816957890051440640000` | certificate failure/inconclusive |
| `0001` | `4096/40000000` | Hurwitz lower-bound replay | `k2,Delta4`, index `(4,2,2,2,2,2)`, lower bound `-263055419952849728212753869127163073704355886597473/61897001964269013744956211200000000000000000000000000` | certificate failure/inconclusive |
| `0000` | `4096/40000000` | fixed compactified frequency subdivision | `k2`, slab `[251/512,503/1024]`, index `(1,1,1,1,1,1,5)`, lower bound `-396823665024572436877089443/944473296573929042739200000000` | fixed-subdivision certificate failure/inconclusive |

The promoted h4 half-width `2800/40000000` was chosen because both qbits cells
pass all Hurwitz and direct-`P^5` frequency gates at that width.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_000X_POSITIVE_CELL_PASS
  QBITS_CERTIFIED = 0000,0001
  H4_CERTIFIED = [246231/40000000,251831/40000000]
  Q_INTERVALS = full q-half cells listed above
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  CERTIFICATE = exact rational Hurwitz tensor-Bernstein plus compactified direct-P5 frequency tensor-Bernstein subdivision
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On each displayed closed q/h4 cell, all four accepted vertices satisfy the fifth-order Hurwitz rows and the fixed selector has positive direct-`P^5` frequency numerator for all `t>=0`.
- Remaining proof obligations:
  - Resolve h4 outside `[246231/40000000,251831/40000000]` for qbits `0000` and `0001`.
  - Any promotion into a selected leaf, transition-band cover, shard, atlas region, or final theorem still requires the corresponding source, interval-family, selected-leaf, and final verification bridges.

## Recommendation
PASS_AUDIT for the two displayed local positive-selector cells.

NEEDS_MORE_EVIDENCE outside the displayed h4 subband.  Recommended next split
for further enlargement is a bisection of the h4 half-width interval
`[2800/40000000,3000/40000000]` for qbits `0001`, with special attention to
the `k2` frequency slabs near `u=0.491`.

Output status: `QBITS_000X_POSITIVE_CELL_PASS`.

COMPUTATION_AUDITOR_DONE
