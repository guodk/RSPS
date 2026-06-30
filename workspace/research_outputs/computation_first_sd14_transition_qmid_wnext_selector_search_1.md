# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_fail_diagnosis_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_bisect_2.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_frequency_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_q2q3_boundary_bisect_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. The numerical LP
proposal and exact replays used stdin-only `uv run python -B -`. No helper
script, scratch file, checkpoint, temp artifact, or log was written. The only
written path is this assigned audit artifact:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_wnext_selector_search_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: center combined q2/q3 box one denominator step past the fixed-selector boundary.
- Computation artifacts: sampled LP proposal, imported exact all-four-vertex Hurwitz certificate at combined width `(11/2)/1048576`, exact compactified direct-`P^5` frequency replays below.
- Output file: this file.

## Finite Universe
- Alpha interval:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- Fixed non-bisected coordinates:
  ```text
  q1 in [1351/262144,1353/262144],
  q5 in [263/262144,265/262144],
  h4 in [249021/40000000,249041/40000000].
  ```
- Combined q2/q3 width convention:
  ```text
  q2 in [49/32768 - W/1048576, 49/32768 + W/1048576],
  q3 in [33/32768 - W/1048576, 33/32768 + W/1048576].
  ```
- Old fixed selector:
  ```text
  b_old(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Promoted rational exact-`P^5` selector:
  ```text
  b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
  ```
- Widths tested exactly with `b_new`:
  ```text
  Wnext = 2755851/524288,
  Wnext+1 = 2755852/524288 = 688963/131072,
  Wnext+2 = 2755853/524288,
  Wouter = 11/2,
  Wfail = 6.
  ```
- The required one-step box is
  ```text
  Wnext = 2755851/524288,
  q2 in [819327733/549755813888, 824839435/549755813888],
  q3 in [550892277/549755813888, 556403979/549755813888].
  ```
- The strongest promoted pass in this audit is the imported Hurwitz-envelope width
  ```text
  Wouter = 11/2,
  q2 in [3125/2097152, 3147/2097152],
  q3 in [2101/2097152, 2123/2097152].
  ```
- The first larger exact frequency failure tested for `b_new` is
  ```text
  Wfail = 6,
  q2 in [781/524288, 787/524288],
  q3 in [525/524288, 531/524288].
  ```
- Accepted height chart:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted vertex map:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Boundary cases:
  - All tested boxes are closed rational boxes.
  - Frequency is compactified by `t=u/(1-u)`, `0<=u<=1`.
  - `u=0` is `t=0`; `u=1` is the leading-coefficient boundary.
  - A Bernstein frequency index `0` or `5` is an actual slab endpoint value.

## Exhaustiveness
- Argument:
  - I used numerical LP only to propose a selector. The promoted evidence is the exact rational replay below.
  - The LP fixed `b0=1` and `b5=9/100`, varied `b1,b2,b3,b4`, and used all 64 parameter corners, all four accepted vertices, and a compactified frequency grid.
  - The LP grid included `u=i/800`, dyadic samples near the old failure point `u=515111/1048576` with denominators `2^5,...,2^22`, the old failure point itself, and the nearby dyadic slab endpoints used in the prior certificates.
  - Perturbation bounds tested were `2,5,10,20,50,100,250` around `(7530,10000,10000,7293)`. The bound-10 LP returned
    ```text
    (b1,b2,b3,b4) = (7520,10010,10010,7298.72830197...)
    sampled margin = 0.0006436927082748931...
    ```
    which was rationalized to the integer selector `b_new` above.
  - For exact compactified frequency replay, I checked
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u))
    ```
    with variable order `(alpha,q1,q2,q3,q5,h4,v)`, per-slab degree vector `(1,1,1,1,1,1,5)`, and 384 Bernstein coefficients per frequency slab.
  - Since `hat F_i` is multilinear in the six parameter variables and degree five in the slab variable, each row was replayed exactly from all 64 parameter corners and the degree-five Bernstein coefficients on the frequency slab.
  - Hurwitz stability is imported for every promoted pass through `Wouter=11/2` from the exact all-four-vertex Hurwitz replay in `computation_first_sd14_transition_qmid_combined_q2q3_frequency_1.md`; each promoted pass box is a closed subbox of `Wouter`.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and `t=omega^2>=0` are used.
- Missing cases:
  - No width strictly between `11/2` and `6` was tested for `b_new`.
  - The `W=6` Hurwitz row is imported as `FAIL/INCONCLUSIVE`, not as an actual Hurwitz counterexample.
  - This packet is local positive-selector evidence only. It does not certify selected-leaf signs, source-theorem bridges, a transition-band cover, an atlas region, a global theorem, or any no-common-`P^5` claim.

## Evidence

### Search Result

The promoted selector changes only the four middle coefficients:

```text
old = (7530,10000,10000,7293,9/100)
new = (7520,10010,10010,7299,9/100)
delta = (-10,+10,+10,+6,0)
```

At the old exact failure point for `Wnext`,

```text
vertex = k2,
parameter corner = all upper in (alpha,q1,q2,q3,q5,h4),
u = 515111/1048576,
t = 515111/533465,
```

the new selector has

```text
hat F_k2(u) =
179619336969121714574350383251868815689381940717/
142724769270595988105828596944949513638274662400000 > 0,

F_k2(t) =
179619336969121714574350383251868815689381940717/
4864401782778614533737115880347412725760000000000 > 0.
```

### Direct P5 Frequency Formula

For a vertex `a=(a1,...,a5)`, the promoted selector gives

```text
F_a(t)
  = t^5
    + (7520 a1-a2-10010)t^4
    + (7299-10010a1+10010a2-7520a3+a4)t^3
    + ((9/100)a1-7299a2+10010a3-10010a4+7520a5)t^2
    + (-(9/100)a3+7299a4-10010a5)t
    + (9/100)a5.
```

### Imported Hurwitz Gate

All promoted pass widths are contained in the previously certified combined
box at `Wouter=11/2`. The imported smallest exact Hurwitz lower bound on that
outer box is

```text
k2, Delta4:
27789158764229529187135104084425000740029862578216941231/
32451855365842672678315602057625600000000000000000000000000 > 0.
```

At `W=6`, the prior combined Hurwitz replay has a `k2,Delta4`
`FAIL/INCONCLUSIVE` Bernstein lower bound:

```text
-1091857398215831369870386994027323511007302229286576449/
2028240960365167042394725128601600000000000000000000000000.
```

### Exact Frequency Passes

Replay status:

```text
SELECTOR = s^5+7520s^4+10010s^3+10010s^2+7299s+9/100
FREQUENCY_MAX_DEPTH = 24
Wnext_STATUS = PASS
Wnext_PLUS_1_STATUS = PASS
Wnext_PLUS_2_STATUS = PASS
Wouter_11_2_STATUS = PASS
```

The required one-step width `Wnext=2755851/524288` passes with these exact
compactified-frequency rows:

| vertex | checks | accepted slabs | worst accepted slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---:|---:|---|---:|---|---|
| `k1` | 1 | 1 | `[0,1]` | 0 | `(1,0,0,0,1,0,0)` | `424141117333227/6710886400000000` |
| `k2` | 23 | 12 | `[503/1024,1007/2048]` | 11 | `(1,1,1,1,1,1,2)` | `49700148140473417268562495449049053/316912650057057350374175801344000000000` |
| `k3` | 11 | 6 | `[0,1/4]` | 2 | `(0,0,0,0,0,0,0)` | `313526077709553/2684354560000000` |
| `k4` | 7 | 4 | `[0,1/2]` | 1 | `(1,0,0,0,1,0,0)` | `424141117333227/6710886400000000` |

The next two numerator steps also pass. Their controlling k2 rows are:

| width `W` | q2 interval | q3 interval | controlling k2 lower bound |
|---|---|---|---|
| `2755852/524288` | `[204831933/137438953472,206209859/137438953472]` | `[137723069/137438953472,139100995/137438953472]` | `12424862473631424006854725944537573/79228162514264337593543950336000000000` |
| `2755853/524288` | `[819327731/549755813888,824839437/549755813888]` | `[550892275/549755813888,556403981/549755813888]` | `49698751648577974786275312107251531/316912650057057350374175801344000000000` |

The stronger outer-width pass at `Wouter=11/2` has:

| vertex | checks | accepted slabs | worst accepted slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---:|---:|---|---:|---|---|
| `k1` | 1 | 1 | `[0,1]` | 0 | `(1,0,0,0,1,0,0)` | `424141117333227/6710886400000000` |
| `k2` | 25 | 13 | `[503/1024,2013/4096]` | 12 | `(1,1,1,1,1,1,3)` | `4830280397993139561381261402759/19342813113834066795298816000000000` |
| `k3` | 11 | 6 | `[0,1/4]` | 2 | `(0,0,0,0,0,0,0)` | `313526077709553/2684354560000000` |
| `k4` | 7 | 4 | `[0,1/2]` | 1 | `(1,0,0,0,1,0,0)` | `424141117333227/6710886400000000` |

Accepted slab schedule at `Wouter=11/2`:

```text
k1:
  [0,1]

k2:
  [0,1/4], [1/4,3/8], [3/8,7/16], [7/16,15/32],
  [15/32,31/64], [31/64,125/256], [125/256,251/512],
  [251/512,503/1024], [503/1024,2013/4096],
  [2013/4096,1007/2048], [1007/2048,63/128],
  [63/128,1/2], [1/2,1]

k3:
  [0,1/4], [1/4,5/16], [5/16,11/32],
  [11/32,3/8], [3/8,1/2], [1/2,1]

k4:
  [0,1/2], [1/2,5/8], [5/8,3/4], [3/4,1]
```

Thus `b_new` certifies the required `Wnext` box and, using the imported outer
Hurwitz pass, certifies the whole combined q2/q3 width `(11/2)/1048576`.

### First Larger Failure Tested

At `W=6`, the new selector has an actual negative compactified-frequency
endpoint value:

```text
vertex = k2
parameter corner = all upper in (alpha,q1,q2,q3,q5,h4)
slab = [4121337/8388608, 8242675/16777216]
depth = 24
index = (1,1,1,1,1,1,5)
u = 8242675/16777216
t = 8242675/8534541

hat F_k2(u) =
-3781565871192809392322062449637770777942948679/
17840596158824498513228574618118689204784332800000000 < 0,

F_k2(t) =
-3781565871192809392322062449637770777942948679/
607730074142199085029043295160104253181132800000000 < 0.
```

This is an actual frequency value because the Bernstein index is the
all-upper parameter corner and the upper endpoint of the frequency slab.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QMID_WNEXT_NEW_SELECTOR_PASS_OUTER_BRACKET
  OLD_SELECTOR_WNEXT_STATUS = FAIL_ACTUAL_FIXED_SELECTOR_VALUE
  NEW_SELECTOR = s^5+7520s^4+10010s^3+10010s^2+7299s+9/100
  REQUIRED_WIDTH_WNEXT = (2755851/524288)/1048576
  REQUIRED_WIDTH_STATUS = PASS
  NEXT_TWO_NUMERATOR_STEPS_TESTED = 2755852/524288, 2755853/524288
  NEXT_TWO_NUMERATOR_STEPS_STATUS = PASS, PASS
  BEST_PROMOTED_PASS_WIDTH = (11/2)/1048576
  BEST_PROMOTED_PASS_HURWITZ_STATUS = PASS by imported exact outer certificate
  BEST_PROMOTED_PASS_FREQUENCY_STATUS = PASS
  FIRST_LARGER_TESTED_FAIL_WIDTH = 6/1048576
  FIRST_LARGER_TESTED_FAIL_TYPE = ACTUAL_FREQUENCY_NEGATIVE_VALUE
  FIRST_LARGER_TESTED_HURWITZ_STATUS = FAIL_OR_INCONCLUSIVE by prior exact k2,Delta4 row
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - The exact rational selector `b_new` certifies the requested Wnext closed combined q2/q3 box.
  - The same selector also certifies the next two same-denominator numerator steps.
  - Using the imported exact Hurwitz certificate at `W=11/2`, the same selector certifies the larger closed combined q2/q3 box with half-width `(11/2)/1048576`.
  - The next coarse restart bracket is `[11/2 pass, 6 fail]` in the width variable `W`, with an actual negative `b_new` frequency value at `W=6`.
- Remaining proof obligations:
  - Widths strictly between `11/2` and `6` were not bisected.
  - Any extension beyond `11/2` requires fresh all-four-vertex Hurwitz promotion, because the imported Hurwitz pass only covers widths up to `11/2`.
  - Selected-leaf signs, source-theorem bridges, transition-band assembly, and global atlas or theorem claims remain outside this local computation audit.

## Recommendation
PASS_AUDIT for the center combined q2/q3 box at `Wnext`, and for the larger
combined q2/q3 width `(11/2)/1048576`, using
`b_new=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100`.

NEEDS_MORE_EVIDENCE for extension beyond `(11/2)/1048576`; the first larger
tested width `6/1048576` has an actual negative frequency value for this
selector and a prior exact Hurwitz `FAIL/INCONCLUSIVE` row.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qmid_wnext_selector_search_1.md
