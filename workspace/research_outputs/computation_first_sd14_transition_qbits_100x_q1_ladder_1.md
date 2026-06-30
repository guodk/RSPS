# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_ladder_enlarge_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_enlarge_positive_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No helper script,
log, scratch file, or checkpoint was written.  The replay used stdin-only
Python standard-library `Fraction` arithmetic through `uv run python -B -`.
The only written path is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_q1_ladder_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`,
  via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: local qbits `1000` and `1001` q1 enlargement after the
  q2/q3/q5 full-ladder and h4 half-width `2013/40000000` pass.
- Computation artifacts: exact rational tensor-Bernstein Hurwitz and
  compactified direct-`P^5` frequency replays for the fixed selector.
- Output file: this file.

## Finite Universe
- Alpha interval:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Accepted height chart and vertices:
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
- Qbit order is `(q1,q2,q3,q5)`.  The q1 ladder tested is:
  ```text
  q1 in [169/32768,(1352+r)/262144], r=1,...,8.
  ```
  The full qbit-side high half is reached at `r=8`:
  ```text
  q1 in [169/32768,85/16384].
  ```
- The already promoted q2/q3/q5 ranges are kept fixed:
  ```text
  1000:
    q2 [3/2048,49/32768],
    q3 [1/1024,33/32768],
    q5 [1/1024,33/32768].

  1001:
    q2 [3/2048,49/32768],
    q3 [1/1024,33/32768],
    q5 [33/32768,17/16384].
  ```
- The h4 interval is the prior promoted half-width `2013/40000000` interval:
  ```text
  h4 [247018/40000000,251044/40000000].
  ```
- Boundary cases:
  - All tested boxes are closed rational over-boxes.
  - The compactified frequency coordinate is `t=u/(1-u)`, `0<=u<=1`; `u=0`
    is `t=0`, and `u=1` is the leading-coefficient boundary.
  - A negative Bernstein lower row is a certificate failure or inconclusive
    row for the declared rational over-box unless an accepted-audit point in
    the original target domain is separately produced.

## Exhaustiveness
- Argument:
  - I tested qbits `1000` and `1001` in increasing q1-ladder order.
  - For every passing row, all four accepted vertices `k1,k2,k3,k4` were
    checked on Hurwitz rows `a5, Delta1, Delta2, Delta3, Delta4`.
  - Hurwitz checks used exact rational tensor-Bernstein lower bounds in
    variable order `(alpha,q1,q2,q3,q5,h4)`.
  - For every row whose Hurwitz checks passed, all four accepted vertices were
    checked for the fixed-selector compactified direct-`P^5` numerator.
  - The initial frequency slab schedule was the prior qbits-`100x` schedule.
    When qbit `1000`, `r=3` had a negative control coefficient on the initial
    depth-10 `k2` slab, I refined that slab by exact dyadic subdivision.  The
    refined frequency certificate passed with maximum depth `14`, below the
    depth-`20` cap used in nearby transition-band packets.
  - The replay stopped at the first nonpositive Hurwitz row for each qbit, as
    requested by the "best pass/first fail" instruction.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient
    `t=omega^2>=0` are used.
- Missing cases:
  - NONE for qbit `1000` rows `r=1,2,3` and qbit `1001` row `r=1` at the
    displayed h4 interval.
  - Rows beyond the first failure are not promoted.
  - No h4 widening is promoted, because full q1 did not pass at h4 half-width
    `2013/40000000`.
  - This audit does not cover sharper algebraic-alpha treatment, asymmetric h4
    boxes, other qbits, selected-leaf assembly, transition-band assembly,
    source bridges, or the global theorem.

## Evidence

### Certificate Format

Hurwitz rows:

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 =
  a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
  - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

Hurwitz degree vectors:

```text
a5      (1,0,0,0,1,0)
Delta1  (1,1,0,0,0,0)
Delta2  (2,1,1,1,0,0)
Delta3  (3,2,1,2,1,1)
Delta4  (4,2,2,2,2,2)
```

For a vertex `a=(a1,...,a5)`, the fixed-selector frequency numerator is:

```text
F_a(t)
  = t^5
    + (7530 a1-a2-10000)t^4
    + (7293-10000a1+10000a2-7530a3+a4)t^3
    + ((9/100)a1-7293a2+10000a3-10000a4+7530a5)t^2
    + (-(9/100)a3+7293a4-10000a5)t
    + (9/100)a5.
```

Frequency checks used:

```text
hat F_a(u)=(1-u)^5 F_a(u/(1-u)), 0<=u<=1.
```

The frequency variable order is `(alpha,q1,q2,q3,q5,h4,v)`, with per-slab
degree vector `(1,1,1,1,1,1,5)` and 384 Bernstein coefficients per slab.

### Q1 Ladder Results At h4 Half-Width 2013

The following table lists the certified rows and the first failing or
inconclusive row for each qbit.  `N/A` for slab and depth means the deciding
row is a Hurwitz row, not a frequency row.

| qbits | r | q1 upper | status | worst/deciding row | slab | depth | index | exact lower value |
|---|---:|---|---|---|---|---:|---|---|
| `1000` | 1 | `1353/262144` | PASS | `k2,Delta4` | N/A | N/A | `(4,2,2,2,2,2)` | `7284355456951292633134360025089755962419179768658927/990352031428304219919299379200000000000000000000000000` |
| `1000` | 1 | `1353/262144` | PASS | `k2,hat F` | `[503/1024,63/128]` | 10 | `(1,1,1,1,1,1,1)` | `9082784941065323125514038001/4722366482869645213696000000000` |
| `1000` | 2 | `1354/262144` | PASS | `k2,Delta4` | N/A | N/A | `(4,2,2,2,2,2)` | `88770358912348543259720871831607115378572802563499/19807040628566084398385987584000000000000000000000000` |
| `1000` | 2 | `1354/262144` | PASS | `k2,hat F` | `[503/1024,63/128]` | 10 | `(1,1,1,1,1,1,1)` | `350450560059840599513974057/472236648286964521369600000000` |
| `1000` | 3 | `1355/262144` | PASS | `k2,Delta4` | N/A | N/A | `(4,2,2,2,2,2)` | `1592664965067060246632731264316848854480871562369757/990352031428304219919299379200000000000000000000000000` |
| `1000` | 3 | `1355/262144` | PASS | `k2,hat F` | `[503/1024,8049/16384]` | 14 | `(1,1,1,1,1,1,3)` | `117860122306181514948394480133/6189700196426901374495621120000000` |
| `1000` | 4 | `1356/262144` | FAIL/INCONCLUSIVE | `k2,Delta4` | N/A | N/A | `(4,2,2,2,2,2)` | `-313300871174952028981394239175191195231031482189163/247588007857076054979824844800000000000000000000000000` |
| `1001` | 1 | `1353/262144` | PASS | `k2,Delta4` | N/A | N/A | `(4,2,2,2,2,2)` | `1326962250712611992100065873850235558553254097476351/495176015714152109959649689600000000000000000000000000` |
| `1001` | 1 | `1353/262144` | PASS | `k2,hat F` | `[503/1024,63/128]` | 10 | `(1,1,1,1,1,1,1)` | `8171839397324057309599801/4722366482869645213696000000000` |
| `1001` | 2 | `1354/262144` | FAIL/INCONCLUSIVE | `k2,Delta4` | N/A | N/A | `(4,2,2,2,2,2)` | `-1919258748660480628705855219503108256797063112453/9903520314283042199192993792000000000000000000000000` |

For qbit `1000`, the initial depth-10 frequency slab at `r=3` had the
following negative control coefficient before refinement:

```text
vertex = k2
slab = [503/1024,63/128]
depth = 10
index = (1,1,1,1,1,1,1)
exact lower =
  -2073773739868511135234556861
  /4722366482869645213696000000000.
```

This row was repaired by exact dyadic subdivision.  The final frequency replay
for qbit `1000`, `r=3` checked 32 slabs, accepted 28 terminal slabs, used 4
splits, and reached maximum depth 14.  No max-depth frequency failure remained.

### Promoted Partial Boxes

The best qbit `1000` q1 enlargement certified by this audit is:

```text
B1000_q1_r3_q235_full_h4_w2013:
  q1 [169/32768,1355/262144],
  q2 [3/2048,49/32768],
  q3 [1/1024,33/32768],
  q5 [1/1024,33/32768],
  h4 [247018/40000000,251044/40000000].
```

The best qbit `1001` q1 enlargement certified by this audit is just the prior
q1 endpoint:

```text
B1001_q1_r1_q235_full_h4_w2013:
  q1 [169/32768,1353/262144],
  q2 [3/2048,49/32768],
  q3 [1/1024,33/32768],
  q5 [33/32768,17/16384],
  h4 [247018/40000000,251044/40000000].
```

Full q1 to `85/16384` is not certified for either qbit by this rational
over-box replay.

### Failure Interpretation

The first qbit `1000` failure and the first qbit `1001` failure are both
Hurwitz `k2,Delta4` failures at the top Bernstein index of the rational
over-box.  Therefore the displayed rational over-box certificate cannot
promote those rows.

This is not recorded as a target counterexample.  The computation treats
`alpha` by the rational enclosing interval
`[4817457/102400000,12043643/256000000]`; a failure at an endpoint of that
rational over-box does not by itself produce an accepted-domain object at the
exact algebraic value of `alpha`.

Because full q1 does not pass at h4 half-width `2013/40000000`, the conditional
h4-width `2014/40000000` promotion step is not applicable here.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_100X_Q1_LADDER_PARTIAL_PASS_FULL_FAIL
  CERTIFIED_PROMOTED_BOXES =
    B1000_q1_r3_q235_full_h4_w2013,
    B1001_q1_r1_q235_full_h4_w2013
  FIRST_FAILING_OR_INCONCLUSIVE_ROWS =
    1000: r=4, k2 Delta4, index (4,2,2,2,2,2)
    1001: r=2, k2 Delta4, index (4,2,2,2,2,2)
  FULL_Q1_ENDPOINT_PASS = NO
  H4_WIDENING_AFTER_FULL_Q1 = NOT_APPLICABLE
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  CERTIFICATE = exact rational tensor-Bernstein Hurwitz rows plus compactified direct-P5 frequency tensor-Bernstein subdivision
  VERTICES = k1,k2,k3,k4
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - Keeping the full qbit-side q2/q3/q5 ranges and h4 half-width
    `2013/40000000`, qbit `1000` can enlarge q1 through `r=3`, i.e. through
    upper endpoint `1355/262144`.
  - Under the same constraints, qbit `1001` has no certified q1 enlargement
    beyond the prior endpoint `1353/262144` by this rational over-box method.
- Remaining proof obligations:
  - Full q1 to `85/16384` needs more evidence, such as sharper alpha handling,
    a different box split, a different selector, or another exact positivity
    certificate.
  - This is local positive-selector evidence only.  It does not prove selected
    leaf membership, source-theorem bridges, transition-band assembly, other
    qbits, or any global theorem.

## Recommendation
PASS_AUDIT for `B1000_q1_r3_q235_full_h4_w2013` and
`B1001_q1_r1_q235_full_h4_w2013`.

NEEDS_MORE_EVIDENCE for full q1 enlargement to `85/16384`, for any h4
extension after full q1, and for transition-band or global assembly.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_q1_ladder_1.md
