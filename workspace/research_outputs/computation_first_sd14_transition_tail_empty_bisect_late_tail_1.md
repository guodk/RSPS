# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. No scratch file was
created. The only written file is this assigned output:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_late_tail_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first-SD14 transition-band late-tail local Hurwitz-empty bisection for selected q-half classes.
- Computation artifacts: exact rational tensor Bernstein replays for `k2,Delta4`.
- Output file: this file.

## Finite Universe
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in [4817457/102400000,12043643/256000000].
  ```
- First SD14 q-half intervals, with bit order `(q1,q2,q3,q5)` and bit `0`
  meaning the lower half:
  ```text
  q1_0=[21/4096,169/32768],     q1_1=[169/32768,85/16384],
  q2_0=[3/2048,49/32768],       q2_1=[49/32768,25/16384],
  q3_0=[1/1024,33/32768],       q3_1=[33/32768,17/16384],
  q5_0=[1/1024,33/32768],       q5_1=[33/32768,17/16384].
  ```
- Relevant h4 endpoints:
  ```text
  eta_6 = 141490440568421/21474836480000000
  eta_7 = 290773827779649/42949672960000000
  eta_8 = 37320846802807/5368709120000000
  ```
- q boxes audited here:

| qbits | q1 | q2 | q3 | q5 |
|---|---|---|---|---|
| `0010` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[33/32768,17/16384]` | `[1/1024,33/32768]` |
| `0011` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[33/32768,17/16384]` | `[33/32768,17/16384]` |
| `0100` | `[21/4096,169/32768]` | `[49/32768,25/16384]` | `[1/1024,33/32768]` | `[1/1024,33/32768]` |
| `0101` | `[21/4096,169/32768]` | `[49/32768,25/16384]` | `[1/1024,33/32768]` | `[33/32768,17/16384]` |
| `1100` | `[169/32768,85/16384]` | `[49/32768,25/16384]` | `[1/1024,33/32768]` | `[1/1024,33/32768]` |

- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted vertex:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),
  k2=(u1,l2,l3,u4,u5).
  ```
- Hurwitz determinant row:
  ```text
  Delta4 =
    a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
    - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
  ```
- Boundary cases:
  - All displayed q/h4 boxes are closed rational boxes.
  - `Delta4(k2)<=0` on a closed box is a local Hurwitz-empty certificate for
    this first-SD14 child box, because accepted vertex `k2` fails the strict
    fifth-order Hurwitz checklist.
  - A positive Bernstein maximum in a lower row is only a failure of this
    certificate route. It is not positive-selector evidence and not a target
    obstruction.

## Exhaustiveness
- Argument:
  - I replayed the same exact rational polynomial used in the joint
    decomposition artifact: after substitution into `(alpha,q1,q2,q3,q5,h4)`,
    `Delta4(k2)` has degree vector `(4,2,2,2,2,2)`, 146 power-basis terms, and
    1215 tensor Bernstein coefficients.
  - For each listed qbits class, I bisected the possible lower h4 start inside
    `[eta_6,eta_7]` for 30 exact rational steps.
  - The final passing and failing rows below were replayed directly on the
    merged tail interval `[sigma,eta_8]`.
  - A nonpositive maximum tensor Bernstein coefficient certifies
    `Delta4(k2)<=0` on the full closed merged tail.
- Symmetry or quotient reductions:
  - None beyond the accepted Kharitonov vertex convention and the q-half
    decomposition already recorded by Faraday.
- Missing cases:
  - This is only the requested late-tail bisection for qbits
    `0010,0011,0100,0101,1100`.
  - The lower side of each final bisection bracket remains unresolved by this
    `k2,Delta4` certificate.
  - No positive-selector cell, target obstruction, global cover, other SD14
    child, shard, source bridge, or final theorem is claimed.

## Evidence

### Certificate Type

```text
certificate = exact rational tensor Bernstein upper-bound certificate
row = k2,Delta4
box variable order = (alpha,q1,q2,q3,q5,h4)
degree vector = (4,2,2,2,2,2)
power-basis terms = 146
Bernstein coefficients = 1215
maximum Bernstein index in every displayed row = (0,0,0,0,0,0)
bisection depth = 30
final bracket width =
  7792946642807/46116860184273879040000000
```

### Passing Merged Tail Intervals

Each row certifies `Delta4(k2)<=0` on the whole displayed merged tail
`[sigma_pass,eta_8]`.

| qbits | certified h4 merged tail | max Bernstein upper bound for `Delta4(k2)` | status |
|---|---|---:|---|
| `0010` | `[965160341063795262687/144115188075855872000000, eta_8]` | `-93369509837622063838065211135542041218202492796311624809/5846006549323611672814739330865132078623730171904000000000000000000` | PASS |
| `0011` | `[307705930294902904088197/46116860184273879040000000, eta_8]` | `-469468954087159084708918289825468260698990732316042908316929/598631070650737835296229307480589524851069969602969600000000000000000000` | PASS |
| `0100` | `[62089813576786698477139/9223372036854775808000000, eta_8]` | `-3726819938731586689245800305945347511340174721514006589233301/119726214130147567059245861496117904970213993920593920000000000000000000` | PASS |
| `0101` | `[61860768229789486672777/9223372036854775808000000, eta_8]` | `-3418560790004378539198730259917916561689810527739730221083613/119726214130147567059245861496117904970213993920593920000000000000000000` | PASS |
| `1100` | `[60963477583484428333503/9223372036854775808000000, eta_8]` | `-20539767830946719605971131465102238731995591238914965084641101681/957809713041180536473966891968943239761711951364751360000000000000000000000` | PASS |

### First Lower Bisection Failure/Inconclusive Rows

For each qbits class, the following row is the nearest lower tested start in
the final 30-step bisection bracket. The positive maximum means only that this
exact tensor-Bernstein `k2,Delta4<=0` certificate did not certify the larger
merged tail `[sigma_fail,eta_8]`.

| qbits | first lower tested h4 merged tail | max Bernstein upper bound for `Delta4(k2)` | status |
|---|---|---:|---|
| `0010` | `[308851309132621537417033/46116860184273879040000000, eta_8]` | `9483227208021406246367039199157763466443455893927582047917191/598631070650737835296229307480589524851069969602969600000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |
| `0011` | `[30770593028710995744539/4611686018427387904000000, eta_8]` | `185745681971627016961535918579703723091797543019543539865919/5986310706507378352962293074805895248510699696029696000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |
| `0100` | `[38806133484517568217861/5764607523034234880000000, eta_8]` | `6418563877137693223969830547676221748651358050943120041471/9353610478917778676503582929384211325797968275046400000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |
| `0101` | `[154651920570577243360539/23058430092136939520000000, eta_8]` | `487963998562372521576663723008851375052501815520276539528511/149657767662684458824057326870147381212767492400742400000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |
| `1100` | `[76204346977407298756177/11529215046068469760000000, eta_8]` | `15519227926467438913510743213532371484877717924896584529354637679/1496577676626844588240573268701473812127674924007424000000000000000000000000` | CERTIFICATE_FAIL_INCONCLUSIVE |

## Conclusion Mapping
- Computation result:
  ```text
  STATUS = LATETAIL_EMPTY_EXTENDED
  QBITS_EXTENDED = 0010,0011,0100,0101,1100
  CERTIFICATE = k2,Delta4 <= 0 by exact rational tensor Bernstein upper bounds
  LOCAL_ONLY = 1
  TARGET_OBSTRUCTION_CLAIM = 0
  GLOBAL_COVER_CLAIM = 0
  ```
- Mathematical claim supported:
  - The five displayed first-SD14 q-half boxes are locally Hurwitz-empty on
    their displayed merged h4 tails.
- Remaining proof obligations:
  - Resolve the lower bisection-bracket side for each qbits class by further
    subdivision, another empty-cell certificate, or a positive-selector route.
  - Do not use the inconclusive rows as positive evidence or as any global
    obstruction.
  - Any promotion into a larger decomposition still requires deterministic
    overlap ownership, source bridges, and final verification.

## Recommendation
PASS_AUDIT for the five displayed late-tail Hurwitz-empty merged intervals.

NEEDS_MORE_EVIDENCE below the five recorded lower bisection failure rows.

COMPUTATION_AUDITOR_DONE
