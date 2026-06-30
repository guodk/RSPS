# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_bisect_2.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_frequency_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_q2q3_boundary_bisect_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. The exact replay
used stdin-only Python standard-library `Fraction` arithmetic via
`uv run python -B -`. No helper script, checkpoint, temp file, scratch artifact,
or log was created. The only written path is this assigned output file:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_fail_diagnosis_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: center combined q2/q3 fixed-selector frequency certificate failure immediately above the prior best pass.
- Computation artifacts: imported exact Hurwitz certificate at outer width `(11/2)/1048576`, exact compactified direct-`P^5` frequency replays below.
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
- Imported prior best pass:
  ```text
  Wp = 2755849/524288,
  half-width = (2755849/524288)/1048576.
  ```
- Repaired tested width:
  ```text
  Wf = 1377925/262144 = 2755850/524288,
  half-width = (2755850/524288)/1048576,
  q2 in [819327734/549755813888, 824839434/549755813888],
  q3 in [550892278/549755813888, 556403978/549755813888].
  ```
- Next immediate numerator step at the same denominator:
  ```text
  Wnext = 2755851/524288,
  half-width = (2755851/524288)/1048576,
  q2 in [819327733/549755813888, 824839435/549755813888],
  q3 in [550892277/549755813888, 556403979/549755813888].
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
  - The compactified frequency variable is `t=u/(1-u)`, `0<=u<=1`; `u=0` is `t=0`, and `u=1` is the leading-coefficient boundary.
  - A Bernstein frequency index `0` or `5` is an actual slab endpoint value. Indices `1,2,3,4` are control coefficients and are not point evaluations.

## Exhaustiveness
- Argument:
  - I reproduced the recorded Wf depth-20 certificate failure exactly:
    ```text
    vertex = k2
    slab = [515111/1048576, 64389/131072]
    depth = 20
    index = (1,1,1,1,1,1,1)
    exact lower =
    -49020922117410636832698028050266086098179/
    44601490397061246283071436545296723011960832000000.
    ```
  - I then allowed deeper dyadic subdivision in the compactified frequency coordinate only. The same Wf closed parameter box passes at max depth `22`.
  - For the compactified frequency replay, I used
    ```text
    hat F_i(u)=(1-u)^5 F_i(u/(1-u)),
    ```
    variable order `(alpha,q1,q2,q3,q5,h4,v)`, and per-slab degree vector `(1,1,1,1,1,1,5)`.
  - Since `hat F_i` is multilinear in the six parameter variables and degree five in the slab variable, each tensor-Bernstein row was replayed exactly by checking the 64 parameter corners and the 6 degree-five Bernstein coefficients on the frequency slab.
  - Hurwitz stability for Wf and Wnext is imported from the exact all-four-vertex Hurwitz replay at the larger width `(11/2)/1048576`; both tested boxes are closed subboxes of that outer box.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient `t=omega^2>=0` are used.
- Missing cases:
  - NONE for Wf under the fixed selector with max compactified-frequency depth `22`.
  - The next same-denominator width Wnext was tested only for the same fixed selector, not with a perturbed selector.
  - Widths strictly between Wf and Wnext with finer denominators were not tested.
  - This packet is local computation evidence only. It does not certify a selected leaf, full SD14 child, transition-band cover, atlas region, global theorem, or global obstruction.

## Evidence

### Direct P5 Frequency Formula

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

### Repaired Wf Frequency Certificate

Replay status:

```text
TESTED_WIDTH = Wf = 2755850/524288
FREQUENCY_STATUS = PASS
MAX_FREQUENCY_DEPTH = 22
HURWITZ_STATUS = PASS by imported outer certificate
```

Per-vertex compactified subdivision summary:

| vertex | status | accepted slabs | Bernstein checks | controlling/worst accepted row |
|---|---:|---:|---:|---|
| k1 | PASS | 1 | 1 | `[0,1]`, depth `0`, index `(1,0,0,0,1,0,0)`, lower `424141117333227/6710886400000000` |
| k2 | PASS | 23 | 45 | `[515111/1048576,2060445/4194304]`, depth `22`, index `(1,1,1,1,1,1,3)`, lower `102560035535045498729988278293270078798022489/2854495385411919762116571938898990272765493248000000000` |
| k3 | PASS | 8 | 15 | `[43/128,11/32]`, depth `7`, index `(1,1,1,1,1,1,4)`, lower `270521266686819726498573877287/4722366482869645213696000000000` |
| k4 | PASS | 4 | 7 | `[0,1/2]`, depth `1`, index `(1,0,0,0,1,0,0)`, lower `424141117333227/6710886400000000` |

The depth-20 failing Wf parent slab is repaired by these accepted leaves:

```text
k2, [515111/1048576,2060445/4194304], depth 22,
  index (1,1,1,1,1,1,3),
  lower =
  102560035535045498729988278293270078798022489/
  2854495385411919762116571938898990272765493248000000000.

k2, [2060445/4194304,1030223/2097152], depth 22,
  index (1,1,1,1,1,1,0),
  lower =
  3228986034706674151930176997640035553084945277/
  9134385233318143238773030204476768872849578393600000000.

k2, [1030223/2097152,64389/131072], depth 21,
  index (1,1,1,1,1,1,0),
  lower =
  1037751197430861128765187741413786942110917119/
  285449538541191976211657193889899027276549324800000000.
```

All three repair lower bounds are strictly positive.

### Wf Control-Coefficient Diagnosis

At Wf, the reproduced negative depth-20 coefficient has frequency index `1`.
It is not a slab endpoint. At the all-upper parameter corner on the same parent
slab, the actual compactified endpoint values are positive:

```text
parameter corner:
alpha = 12043643/256000000
q1    = 1353/262144
q2    = 412419717/274877906944
q3    = 278201989/274877906944
q5    = 265/262144
h4    = 249041/40000000

u = 515111/1048576, t = 515111/533465:
hat F_k2(u) =
75103443350542966803337320201272506442179/
71362384635297994052914298472474756819137331200000 > 0.

u = 64389/131072, t = 64389/66683:
hat F_k2(u) =
6027700854866866613116129938350887266693/
272225893536750770770699685945414569164800000000 > 0.
```

The parent Wf negative coefficient is therefore coefficient conservatism for
this certificate format. The repaired depth-22 leaves above certify strict
positivity on the whole closed parent slab.

### Next Same-Denominator Width

Replay status:

```text
TESTED_WIDTH = Wnext = 2755851/524288
HURWITZ_STATUS = PASS by imported outer certificate
FREQUENCY_STATUS = FAIL_ACTUAL_FIXED_SELECTOR_VALUE
```

At max depth `22`, the first k2 failure/inconclusive row in left-to-right
depth-first replay is:

```text
vertex = k2
slab = [2060443/4194304,515111/1048576]
depth = 22
index = (1,1,1,1,1,1,5)
exact lower =
-162819106593078962827440335301884764606163/
142724769270595988105828596944949513638274662400000.
```

The frequency index is `5`, so this is the actual compactified endpoint value
at `u=515111/1048576`. The all-upper parameter corner is:

```text
alpha = 12043643/256000000
q1    = 1353/262144
q2    = 824839435/549755813888
q3    = 556403979/549755813888
q5    = 265/262144
h4    = 249041/40000000
```

At this point,

```text
u = 515111/1048576,
t = u/(1-u) = 515111/533465,

hat F_k2(u) =
-162819106593078962827440335301884764606163/
142724769270595988105828596944949513638274662400000 < 0.
```

Equivalently, because `(1-u)^5>0`,

```text
F_k2(t) =
-162819106593078962827440335301884764606163/
4864401782778614533737115880347412725760000000000 < 0.
```

Thus Wnext fails for the fixed selector by an actual parameter/frequency value,
not only by Bernstein conservatism. Deeper frequency subdivision cannot repair
this fixed-selector failure on the same Wnext closed box.

For completeness, the non-k2 Wnext rows passed under the same max-depth replay:

```text
k1: PASS, 1 accepted slab, 1 check,
  worst lower = 424141117333227/6710886400000000.
k3: PASS, 8 accepted slabs, 15 checks,
  worst row [43/128,11/32], depth 7, index (1,1,1,1,1,1,4),
  lower = 541042498487498479835157092873/
          9444732965739290427392000000000.
k4: PASS, 4 accepted slabs, 7 checks,
  worst lower = 424141117333227/6710886400000000.
```

No nearby rational selector perturbation was attempted, because the requested
Wf certificate repair succeeded with the original fixed selector.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = COMBINED_Q2Q3_WF_REPAIRED_NEXT_ACTUAL_FAIL
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  REPAIRED_WIDTH_PASS = (2755850/524288)/1048576
  REPAIRED_WIDTH_FREQUENCY_MAX_DEPTH = 22
  REPAIRED_WIDTH_HURWITZ_STATUS = PASS by imported outer certificate
  REPAIRED_WIDTH_FREQUENCY_STATUS = PASS
  NEXT_TESTED_WIDTH = (2755851/524288)/1048576
  NEXT_TESTED_WIDTH_HURWITZ_STATUS = PASS by imported outer certificate
  NEXT_TESTED_WIDTH_FREQUENCY_STATUS = FAIL_ACTUAL_FIXED_SELECTOR_VALUE
  NEXT_FAIL_VERTEX = k2
  NEXT_FAIL_PARAMETER_CORNER = all upper in (alpha,q1,q2,q3,q5,h4)
  NEXT_FAIL_U = 515111/1048576
  NEXT_FAIL_T = 515111/533465
  SELECTOR_PERTURBATION_TESTED = 0
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - The combined q2/q3 box with half-width `(2755850/524288)/1048576` passes the imported Hurwitz rows and all four compactified direct-`P^5` frequency rows for the fixed selector, after repairing the frequency subdivision depth to `22`.
  - The next same-denominator width `(2755851/524288)/1048576` is not certified by this selector because `F_k2(t)<0` at the exact parameter/frequency point displayed above.
  - This is a local fixed-selector frequency diagnosis only.
- Remaining proof obligations:
  - Widths strictly between Wf and Wnext with finer denominators were not tested.
  - Any enlargement to Wnext or beyond would require a different exact selector or a different exact certificate target; the present fixed selector has an actual negative frequency value at Wnext.
  - The selected-leaf bridge, source theorem bridge, transition-band cover, atlas assembly, and any global theorem or global obstruction claim remain outside this local computation audit.

## Recommendation
PASS_AUDIT for the repaired Wf combined q2/q3 box under the fixed selector with
max compactified-frequency depth `22`.

ROUTE_REPAIR_NEEDED for any attempt to promote Wnext using the same fixed
selector, because Wnext has an actual negative fixed-selector frequency value.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_fail_diagnosis_1.md
