# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_enlarge_positive_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_positive_search_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_bwider_direct_p5_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No helper script,
log, scratch file, or checkpoint was written.  The exact replay used stdin-only
Python standard-library `Fraction` arithmetic via `uv run python -B -`.  The
only written path is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_ladder_enlarge_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: local qbits `1000` and `1001` positive-selector outward ladder in the first-SD14 transition band.
- Computation artifacts: exact rational tensor-Bernstein Hurwitz and compactified direct-`P^5` frequency replays for the fixed selector.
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
- Qbit order is `(q1,q2,q3,q5)`.  The fixed q1 side is:
  ```text
  q1 in [169/32768,1353/262144].
  ```
- The q-ladder parameter is an integer `r=1,...,7`, where `r=1` is the already
  known one-unit enlargement and `r=7` reaches the qbit-side endpoints:
  ```text
  1000:
    q2 in [(391-r)/262144,49/32768],
    q3 in [(263-r)/262144,33/32768],
    q5 in [(263-r)/262144,33/32768].

  1001:
    q2 in [(391-r)/262144,49/32768],
    q3 in [(263-r)/262144,33/32768],
    q5 in [33/32768,(265+r)/262144].
  ```
- Baseline h4-doubled interval from the prior packet:
  ```text
  H20 = [249011/40000000,249051/40000000].
  ```
- Promoted qbit-side boxes at `r=7` and `H20`:
  ```text
  B1000_q235_full_h4_doubled:
    q1 [169/32768,1353/262144],
    q2 [3/2048,49/32768],
    q3 [1/1024,33/32768],
    q5 [1/1024,33/32768],
    h4 [249011/40000000,249051/40000000].

  B1001_q235_full_h4_doubled:
    q1 [169/32768,1353/262144],
    q2 [3/2048,49/32768],
    q3 [1/1024,33/32768],
    q5 [33/32768,17/16384],
    h4 [249011/40000000,249051/40000000].
  ```
- The h4 widening ladder was then run symmetrically around
  `249031/40000000`, keeping the full qbit-side q boxes above.  The best
  promoted h4-widened boxes are:
  ```text
  B1000_q235_full_h4_w2013:
    q1 [169/32768,1353/262144],
    q2 [3/2048,49/32768],
    q3 [1/1024,33/32768],
    q5 [1/1024,33/32768],
    h4 [247018/40000000,251044/40000000].

  B1001_q235_full_h4_w2013:
    q1 [169/32768,1353/262144],
    q2 [3/2048,49/32768],
    q3 [1/1024,33/32768],
    q5 [33/32768,17/16384],
    h4 [247018/40000000,251044/40000000].
  ```
- First h4 failing/inconclusive row found:
  ```text
  B1001_q235_full_h4_w2014:
    same q ranges as B1001_q235_full_h4_w2013,
    h4 [247017/40000000,251045/40000000].
  ```

## Exhaustiveness
- Argument:
  - For q enlargement, I tested every in-qbit integer ladder row `r=1,...,7`
    for qbits `1000` and `1001`.
  - The row `r=8` is outside the declared qbits: it would push q2 below
    `3/2048`, q3 below `1/1024`, q5 below `1/1024` in qbit `1000`, and q5
    above `17/16384` in qbit `1001`.
  - For every promoted pass, all four accepted vertices `k1,k2,k3,k4` were
    checked on the Hurwitz rows `a5,Delta1,Delta2,Delta3,Delta4`.
  - Hurwitz checks used exact rational tensor-Bernstein lower bounds in
    variable order `(alpha,q1,q2,q3,q5,h4)`.
  - Frequency checks used the accepted compactified direct-`P^5` numerator
    `hat F_a(u)=(1-u)^5 F_a(u/(1-u))`, `0<=u<=1`.
  - Since the compactified frequency polynomial is degree at most one in each
    of the six parameter variables and degree five in the slab variable, its
    tensor-Bernstein coefficients with degree vector `(1,1,1,1,1,1,5)` were
    computed exactly by evaluating all 64 parameter Bernstein corners and then
    converting the univariate degree-five slab polynomial to Bernstein form.
  - For h4 widening, after the full qbit-side q row passed, I tested symmetric
    integer half-widths around `249031/40000000`.  Bisection gave the tight
    integer bracket `2013/40000000` pass and `2014/40000000` fail for qbit
    `1001`.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient
    `t=omega^2>=0` are used.
- Missing cases:
  - NONE for the displayed q-ladder rows `r=1,...,7` with h4 interval `H20`.
  - NONE for the two h4-widened boxes at half-width `2013/40000000`.
  - This audit does not cover q1 enlargement, asymmetric h4 widening, h4
    outside the displayed promoted intervals, other qbits, selected-leaf
    assembly, transition-band assembly, source bridges, or the global theorem.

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

Frequency slab schedule:

```text
k1: [0,1]
k2: [0,1/4], [1/4,3/8], [3/8,7/16], [7/16,15/32],
    [15/32,31/64], [31/64,125/256], [125/256,251/512],
    [251/512,503/1024], [503/1024,63/128], [63/128,1/2],
    [1/2,1]
k3: [0,1/4], [1/4,5/16], [5/16,21/64], [21/64,43/128],
    [43/128,11/32], [11/32,3/8], [3/8,1/2], [1/2,1]
k4: [0,1/2], [1/2,5/8], [5/8,3/4], [3/4,1]
```

### Q Ladder At Baseline H20

All q-ladder rows `r=1,...,7` passed all Hurwitz rows and all compactified
frequency slabs.  The displayed rows are the worst rows over all four vertices
and all checked rows/slabs.

For qbit `1000`, the worst Bernstein index remains at the upper q endpoints,
so the worst lower bounds are unchanged for all `r=1,...,7`:

| qbits | r rows | worst Hurwitz row | exact Hurwitz lower bound | worst frequency row | exact frequency lower bound |
|---|---:|---|---|---|---|
| `1000` | `1,...,7` | `k2,Delta4`, index `(4,2,2,2,2,2)` | `16573403477254751730564932584527161599897930339073007/990352031428304219919299379200000000000000000000000000` | `k2`, `[503/1024,63/128]`, depth `10`, index `(1,1,1,1,1,1,1)` | `27403282388799690158900636401/4722366482869645213696000000000` |

For qbit `1001`, the margins decrease as the q5 upper endpoint moves outward:

| r | q2 lower | q3 lower | q5 upper | worst Hurwitz lower bound | worst frequency lower bound |
|---:|---|---|---|---|---|
| 1 | `390/262144` | `262/262144` | `266/262144` | `61663169923295369297846212424521504557221554742585803/3961408125713216879677197516800000000000000000000000000` | `25134629113382690391849526851/4722366482869645213696000000000` |
| 2 | `389/262144` | `261/262144` | `267/262144` | `118695895689953962350901871743006551636872942871465381/7922816251426433759354395033600000000000000000000000000` | `6000075618918547627080993019/1180591620717411303424000000000` |
| 3 | `388/262144` | `260/262144` | `268/262144` | `28516362854843773423131657127167637600625694064439789/1980704062856608439838598758400000000000000000000000000` | `22865975837965690624798417301/4722366482869645213696000000000` |
| 4 | `387/262144` | `259/262144` | `269/262144` | `109435007034854132620566695146035005411332609644052931/7922816251426433759354395033600000000000000000000000000` | `10865824600128595370636431263/2361183241434822606848000000000` |
| 5 | `386/262144` | `258/262144` | `270/262144` | `52402281268195539567511035827549958331681221515173353/3961408125713216879677197516800000000000000000000000000` | `20597322562548690857747307751/4722366482869645213696000000000` |
| 6 | `385/262144` | `257/262144` | `271/262144` | `100174117923985933235892758035865284158592276416640481/7922816251426433759354395033600000000000000000000000000` | `1216437245302511935888859561/295147905179352825856000000000` |
| 7 | `384/262144` | `256/262144` | `272/262144` | `5971479574852418432698672143020694243563881862683391/495176015714152109959649689600000000000000000000000000` | `18328669287131691090696198201/4722366482869645213696000000000` |

The `r=7` row is the full qbit-side row in the q2, q3, and q5 directions.
There is no first q-ladder failing row inside qbits `1000` and `1001`; the
next integer row `r=8` exits the declared finite qbit universe.

Representative full-Hurwitz Delta4 rows for the promoted `r=7`, `H20` boxes:

| box | vertex | min index | exact `Delta4` lower bound |
|---|---|---:|---|
| `B1000_q235_full_h4_doubled` | `k1` | `(0,2,0,0,0,2)` | `86320412139841746863204467803490928506796928394269759/77371252455336267181195264000000000000000000000000` |
| `B1000_q235_full_h4_doubled` | `k2` | `(4,2,2,2,2,2)` | `16573403477254751730564932584527161599897930339073007/990352031428304219919299379200000000000000000000000000` |
| `B1000_q235_full_h4_doubled` | `k3` | `(4,2,2,2,2,2)` | `329395294878414043191699272777609742647986663754339073007/990352031428304219919299379200000000000000000000000000` |
| `B1000_q235_full_h4_doubled` | `k4` | `(4,2,2,0,0,0)` | `18266069266759316489773354656851774812634744385124056591/30948500982134506872478105600000000000000000000000000` |
| `B1001_q235_full_h4_doubled` | `k1` | `(0,2,0,0,0,2)` | `2762274280778991497736421520067591449602530438972741663/2475880078570760549798248448000000000000000000000000` |
| `B1001_q235_full_h4_doubled` | `k2` | `(4,2,2,2,2,2)` | `5971479574852418432698672143020694243563881862683391/495176015714152109959649689600000000000000000000000000` |
| `B1001_q235_full_h4_doubled` | `k3` | `(4,2,2,2,2,2)` | `164688534065324287600037289122624698782532918920582683391/495176015714152109959649689600000000000000000000000000` |
| `B1001_q235_full_h4_doubled` | `k4` | `(4,2,2,0,0,0)` | `584515616548333706951114688803709329745260562861356104687/990352031428304219919299379200000000000000000000000000` |

### H4 Widening After Q Ladder

The h4 ladder was run after promoting the full qbit-side q boxes.  The
deciding rows are:

| h4 half-width | qbits | Hurwitz status | worst Hurwitz lower bound | frequency status | worst frequency lower bound |
|---:|---|---|---|---|---|
| `20/40000000` | `1000` | PASS | `16573403477254751730564932584527161599897930339073007/990352031428304219919299379200000000000000000000000000` | PASS | `27403282388799690158900636401/4722366482869645213696000000000` |
| `20/40000000` | `1001` | PASS | `5971479574852418432698672143020694243563881862683391/495176015714152109959649689600000000000000000000000000` | PASS | `18328669287131691090696198201/4722366482869645213696000000000` |
| `1920/40000000` | `1001` | PASS | not limiting in this row | PASS | `863067104143584034281478201/4722366482869645213696000000000` |
| `2013/40000000` | `1000` | PASS | `7284355456951292633134360025089755962419179768658927/990352031428304219919299379200000000000000000000000000` | PASS | `9082784941065323125514038001/4722366482869645213696000000000` |
| `2013/40000000` | `1001` | PASS | `1326962250712611992100065873850235558553254097476351/495176015714152109959649689600000000000000000000000000` | PASS | `8171839397324057309599801/4722366482869645213696000000000` |
| `2014/40000000` | `1000` | PASS | `291187782830952916395648329392155053969813100723527/39614081257132168796771975168000000000000000000000000` | PASS | `9073592518863750437589609201/4722366482869645213696000000000` |
| `2014/40000000` | `1001` | PASS | `52985272439144988342232758807309356303113304487639/19807040628566084398385987584000000000000000000000000` | FAIL/INCONCLUSIVE | `-1020582804248630614828999/4722366482869645213696000000000` |

The first failing/inconclusive h4 row is therefore:

```text
box: B1001_q235_full_h4_w2014
vertex/slab: k2, [503/1024,63/128], depth 10
Bernstein index: (1,1,1,1,1,1,1)
exact lower bound:
  -1020582804248630614828999
  /4722366482869645213696000000000.
```

This is a compactified-frequency certificate failure for the declared closed
rational over-box, not a counterexample to the target.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_100X_Q_LADDER_FULL_AND_H4_W2013_PASS
  CERTIFIED_Q_LADDER_ROWS = r=1,...,7 for qbits 1000 and 1001 at H20
  BEST_Q_PROMOTED_BOXES =
    B1000_q235_full_h4_doubled,
    B1001_q235_full_h4_doubled
  BEST_H4_PROMOTED_BOXES =
    B1000_q235_full_h4_w2013,
    B1001_q235_full_h4_w2013
  FIRST_Q_FAILING_OR_INCONCLUSIVE_ROW_INSIDE_QBITS = NONE
  FIRST_Q_OUT_OF_UNIVERSE_ROW = r=8
  FIRST_H4_FAILING_OR_INCONCLUSIVE_ROW =
    B1001_q235_full_h4_w2014,
    k2 compactified-frequency slab [503/1024,63/128]
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  CERTIFICATE = exact rational tensor-Bernstein Hurwitz rows plus compactified direct-P5 frequency tensor-Bernstein subdivision
  VERTICES = k1,k2,k3,k4
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - Inside qbits `1000` and `1001`, the fixed selector certifies the entire
    qbit-side range in the q2, q3, and q5 directions for the fixed q1 interval
    and baseline h4 interval `H20`.
  - Keeping those full qbit-side q ranges, the same fixed selector certifies
    the symmetric h4 interval
    `[247018/40000000,251044/40000000]`.
- Remaining proof obligations:
  - This is local positive-selector evidence only.  It does not prove selected
    leaf membership, source-theorem bridges, q1 enlargement, asymmetric h4
    enlargement, other qbits, transition-band assembly, or any global theorem.
  - The h4 row at half-width `2014/40000000` is only a failure of the current
    fixed-selector compactified Bernstein certificate on the rational closed
    over-box.
  - Any extension beyond the promoted h4 interval requires a new split,
    asymmetric h4 treatment, sharper alpha treatment, refined frequency
    certificate, or different selector.

## Recommendation
PASS_AUDIT for `B1000_q235_full_h4_w2013` and
`B1001_q235_full_h4_w2013`.

NEEDS_MORE_EVIDENCE for any h4 extension beyond half-width
`2013/40000000`, for q1 enlargement, and for transition-band or global
assembly.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_100x_ladder_enlarge_1.md
