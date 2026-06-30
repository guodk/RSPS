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

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No scratch file
was created.  The exact replay used
`UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp uv run python -B -`
with Python standard-library `Fraction` arithmetic.  The only written file is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_positive_search_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: local positive-selector cells in first-SD14 transition-band qbits `1000` and `1001`.
- Computation artifacts: exact rational tensor-Bernstein Hurwitz and compactified frequency replays for the fixed direct-`P^5` selector.
- Output file: this file.

## Finite Universe
- Accepted alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975,
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- Target qbit order is `(q1,q2,q3,q5)`, with closed halves:
  ```text
  q1_1=[169/32768,85/16384],
  q2_0=[3/2048,49/32768],
  q3_0=[1/1024,33/32768],
  q5_0=[1/1024,33/32768],
  q5_1=[33/32768,17/16384].
  ```
- Transition h4 band:
  ```text
  eta_0=11/2000,
  eta_8=37320846802807/5368709120000000.
  ```
- Fixed selector imported from the certified `B_wide_h` packet and replayed here:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Certified local target boxes:

| box | qbits | q1 | q2 | q3 | q5 | h4 |
|---|---|---|---|---|---|---|
| `B1000_qmid_adjacent` | `1000` | `[169/32768,1353/262144]` | `[391/262144,49/32768]` | `[263/262144,33/32768]` | `[263/262144,33/32768]` | `[249021/40000000,249041/40000000]` |
| `B1001_qmid_adjacent` | `1001` | `[169/32768,1353/262144]` | `[391/262144,49/32768]` | `[263/262144,33/32768]` | `[33/32768,265/262144]` | `[249021/40000000,249041/40000000]` |

- These boxes are the two closed qbit-side subboxes of the previously certified
  `B_wide_h` boundary cell that lie in qbits `1000` and `1001`.  The center
  h4 value is `249031/40000000`.
- Accepted height and vertex maps:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4),

  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Boundary cases:
  - Both certified boxes are closed rational boxes.
  - The alpha interval is a rational over-approximation of the accepted algebraic branch.
  - The compactified frequency coordinate is `t=u/(1-u)`, `0<=u<=1`; `u=0`
    is `t=0`, and `u=1` is the leading-coefficient boundary.

## Exhaustiveness
- Argument:
  - This audit covers exactly the two displayed adjacent boxes, one in qbits
    `1000` and one in qbits `1001`.
  - For each box and each accepted vertex, I substituted the chart into
    `a5,Delta1,Delta2,Delta3,Delta4`, mapped
    `(alpha,q1,q2,q3,q5,h4)` affinely to `[0,1]^6`, and converted the exact
    rational polynomial to tensor Bernstein form.
  - For direct `P^5` frequency positivity, I formed the accepted numerator
    `F_a(t)`, compactified to
    `hat F_a(u)=(1-u)^5 F_a(u/(1-u))`, replayed the same dyadic `u` slabs used
    in the certified `B_wide_h` packet, and converted each slab to tensor
    Bernstein form over `(alpha,q1,q2,q3,q5,h4,v)`.
  - Every displayed lower bound is strictly positive, so every checked row is
    strictly positive on the relevant closed box.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient
    `t=omega^2>=0` are used.
- Missing cases:
  - This is not an exhaustive cover of qbits `1000` or `1001`.
  - No claim is made for h4 outside `[249021/40000000,249041/40000000]`, for
    qbit interiors away from the q-mid boundary, for other qbits classes, for
    any other SD14 child, or for the global theorem.
  - No direct-P5 selector search beyond the fixed selector was needed because
    the first declared boundary subboxes passed.

## Evidence

### Hurwitz Certificate

Rows checked for every vertex:

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
         - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

Certificate type:

```text
exact rational tensor-Bernstein lower-bound certificate
box variable order = (alpha,q1,q2,q3,q5,h4)
positivity criterion = minimum Bernstein coefficient > 0
degree vectors:
  a5      (1,0,0,0,1,0)
  Delta1  (1,1,0,0,0,0)
  Delta2  (2,1,1,1,0,0)
  Delta3  (3,2,1,2,1,1)
  Delta4  (4,2,2,2,2,2)
```

Worst Hurwitz rows:

| box | worst row | min index | exact lower bound |
|---|---|---:|---|
| `B1000_qmid_adjacent` | `k2,Delta4` | `(4,2,2,2,2,2)` | `16620011352046471389516589758473576605111415834819567/990352031428304219919299379200000000000000000000000000` |
| `B1001_qmid_adjacent` | `k2,Delta4` | `(4,2,2,2,2,2)` | `128329646820524228136964965388842479764691067264850311/7922816251426433759354395033600000000000000000000000000` |

Both lower bounds are strictly positive.  The full Hurwitz replay checked
twenty rows per box.  Representative exact rows:

```text
B1000_qmid_adjacent:
  k1,Delta4 min index (0,2,0,0,0,2):
    362069735008569289389891944743049852953999067044719273919841/
    324518553658426726783156020576256000000000000000000000000
  k2,Delta4 min index (4,2,2,2,2,2):
    16620011352046471389516589758473576605111415834819567/
    990352031428304219919299379200000000000000000000000000
  k3,Delta4 min index (4,2,2,2,2,2):
    329395357473908005288645402983736305745024865399834819567/
    990352031428304219919299379200000000000000000000000000
  k4,Delta4 min index (4,2,2,0,0,0):
    4676154559835221774762609621786434237141305137362873574761/
    7922816251426433759354395033600000000000000000000000000

B1001_qmid_adjacent:
  k1,Delta4 min index (0,2,0,0,0,2):
    45258760074566965041728262249745198828552295460067320905527/
    40564819207303340847894502572032000000000000000000000000
  k2,Delta4 min index (4,2,2,2,2,2):
    128329646820524228136964965388842479764691067264850311/
    7922816251426433759354395033600000000000000000000000000
  k3,Delta4 min index (4,2,2,2,2,2):
    2635144633043964466592547622332808658043539127378304850311/
    7922816251426433759354395033600000000000000000000000000
  k4,Delta4 min index (4,2,2,0,0,0):
    584519494976919264079766761098643210895163728715532483567/
    990352031428304219919299379200000000000000000000000000
```

### Direct P5 Frequency Certificate

For a vertex `a=(a1,...,a5)`, the fixed-selector numerator is

```text
F_a(t)
  = t^5
    + (7530 a1-a2-10000)t^4
    + (7293-10000a1+10000a2-7530a3+a4)t^3
    + ((9/100)a1-7293a2+10000a3-10000a4+7530a5)t^2
    + (-(9/100)a3+7293a4-10000a5)t
    + (9/100)a5.
```

Certificate type:

```text
exact rational compactified tensor-Bernstein subdivision
parameter variable order = (alpha,q1,q2,q3,q5,h4,v)
u slab variable = v, where u=r+(s-r)v
per-slab degree vector = (1,1,1,1,1,1,5)
Bernstein coefficients per slab = 384
```

The same dyadic slab schedule from `B_wide_h` passed for both target boxes:

```text
k1: [0,1]
k2: [0,1/4], [1/4,3/8], [3/8,7/16], [7/16,15/32],
    [15/32,31/64], [31/64,125/256], [125/256,251/512],
    [251/512,503/1024], [503/1024,63/128], [63/128,1/2], [1/2,1]
k3: [0,1/4], [1/4,5/16], [5/16,21/64], [21/64,43/128],
    [43/128,11/32], [11/32,3/8], [3/8,1/2], [1/2,1]
k4: [0,1/2], [1/2,5/8], [5/8,3/4], [3/4,1]
```

Worst compactified frequency rows:

| box | worst frequency row | min index | exact lower bound |
|---|---|---:|---|
| `B1000_qmid_adjacent` | `k2`, slab `[503/1024,63/128]`, depth `10` | `(1,1,1,1,1,1,1)` | `27495206610815417038144924401/4722366482869645213696000000000` |
| `B1001_qmid_adjacent` | `k2`, slab `[503/1024,63/128]`, depth `10` | `(1,1,1,1,1,1,1)` | `13180439986553458577309684813/2361183241434822606848000000000` |

Both lower bounds are strictly positive.  Endpoint strictness is also included
in the compactified replay: `t=0` is the positive constant term `(9/100)a5`,
and `t=infinity` has exact boundary value `1`.

Representative per-vertex lower bounds:

```text
B1000_qmid_adjacent:
  k1 [0,1]:
    10603568423511/167772160000000
  k2 [503/1024,63/128]:
    27495206610815417038144924401/4722366482869645213696000000000
  k3 [43/128,11/32]:
    308539531088991760230037/4503599627370496000000000
  k4 [0,1/2]:
    10603568423511/167772160000000

B1001_qmid_adjacent:
  k1 [0,1]:
    424141117333227/6710886400000000
  k2 [503/1024,63/128]:
    13180439986553458577309684813/2361183241434822606848000000000
  k3 [43/128,11/32]:
    151916385882980328789281/2251799813685248000000000
  k4 [0,1/2]:
    424141117333227/6710886400000000
```

## Conclusion Mapping
- Computation result:
  ```text
  Output status: QBITS_100X_POSITIVE_CELL_PASS
  CERTIFIED_BOXES = B1000_qmid_adjacent, B1001_qmid_adjacent
  CERTIFICATE = exact rational tensor-Bernstein Hurwitz rows plus compactified direct-P5 frequency subdivision
  VERTICES = k1,k2,k3,k4
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  FIXED_SELECTOR_WORKED = YES
  DIRECT_P5_SELECTOR_SEARCH_BEYOND_FIXED_SELECTOR = NOT_NEEDED
  FIRST_FAILING_OR_INCONCLUSIVE_ROW = NONE_FOR_THE_TWO_DECLARED_BOXES
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On each of the two displayed closed rational boxes in qbits `1000` and
    `1001`, all four accepted Kharitonov vertices satisfy the fifth-order
    Hurwitz rows, and the fixed selector has positive compactified direct-`P^5`
    frequency numerator for every `t>=0`.
- Remaining proof obligations:
  - These two positive cells do not cover all of qbits `1000` or `1001`.
  - The qbit interiors away from the q-mid boundary and h4 outside the displayed
    small interval remain unresolved by this packet.
  - Source bridges, selected-leaf assembly, overlap ownership, and any full
    transition-band or global theorem claim remain outside this local audit.

## Recommendation
PASS_AUDIT for the two displayed local positive selector cells.

NEEDS_MORE_EVIDENCE for the rest of qbits `1000` and `1001`.  Recommended next
split: keep the same qbit-side orientation and try dyadic outward enlargements
from these boxes, first in h4 around `[249021/40000000,249041/40000000]`, then
in the q1/q2/q3/q5 directions one coordinate at a time.  If the fixed selector
first fails, record the first nonpositive Hurwitz lower bound or compactified
frequency slab before searching a nearby rational direct-`P^5` selector.

COMPUTATION_AUDITOR_DONE
