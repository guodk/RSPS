# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No scratch file
was created.  The only written file is this assigned output:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_tail_empty_bisect_midtail_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first-SD14 transition-band local Hurwitz-empty midtail continuation for qbits `0110,0111,1010,1011,1101`.
- Computation artifacts: exact rational tensor Bernstein replays for `k2,Delta4` on merged q/h4 tail boxes.
- Output file: this file.

## Finite Universe
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in [4817457/102400000,12043643/256000000].
  ```
- Parent first-SD14 q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Faraday h4 endpoints used here:
  ```text
  eta_5 = 55037586898807/8589934592000000
  eta_6 = 141490440568421/21474836480000000
  eta_8 = 37320846802807/5368709120000000
  ```
- Strict-coordinate map:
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
- Hurwitz determinant row:
  ```text
  Delta4 =
    a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
    - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
  ```
- Boundary cases:
  - Every certified box below is closed.
  - The alpha interval is the same closed rational over-approximation used in the Faraday joint-decomposition packet.
  - A row with maximum Bernstein coefficient `<= 0` certifies `Delta4(k2)<=0` on the closed box, hence local Hurwitz emptiness for this selected first-SD14 child.
  - Rows with positive maximum Bernstein coefficient are certificate failures or inconclusive rows only. They are not positive-selector evidence, not target obstructions, and not global claims.

## Exhaustiveness
- Argument:
  - I used the q half-intervals and bit order `(q1,q2,q3,q5)` exactly as recorded in Faraday's joint decomposition artifact:
    ```text
    q1_0=[21/4096,169/32768],     q1_1=[169/32768,85/16384],
    q2_0=[3/2048,49/32768],       q2_1=[49/32768,25/16384],
    q3_0=[1/1024,33/32768],       q3_1=[33/32768,17/16384],
    q5_0=[1/1024,33/32768],       q5_1=[33/32768,17/16384].
    ```
  - The five audited qbits classes therefore mean:
    ```text
    0110: q1_0, q2_1, q3_1, q5_0
    0111: q1_0, q2_1, q3_1, q5_1
    1010: q1_1, q2_0, q3_1, q5_0
    1011: q1_1, q2_0, q3_1, q5_1
    1101: q1_1, q2_1, q3_0, q5_1
    ```
  - The existing passing tail `[eta_6,eta_8]` was used as the starting certified interval.
  - For each qbits class, I bisected the candidate lower endpoint `sigma` inside `[eta_5,eta_6]` for 30 dyadic rounds and tested the whole merged tail `[sigma,eta_8]`, not merely the new adjacent slice.
  - On every tested q/h4 box, I substituted the affine box coordinates into `Delta4(k2)` and converted the resulting exact rational polynomial to the tensor Bernstein basis.
  - The polynomial degree list in variables `(alpha,q1,q2,q3,q5,h4)` was `(4,2,2,2,2,2)`. The power-basis polynomial had 146 terms and the tensor Bernstein grid had 1215 coefficients.
- Symmetry or quotient reductions:
  - None beyond the accepted four-vertex Kharitonov reduction already recorded in the inputs.
- Missing cases:
  - This is not a full transition-band decomposition.
  - This does not certify any positive-selector cell.
  - This does not claim anything for other qbits classes, other SD14 children, other shards, the atlas, source bridges, final assembly, target obstruction, or global completion.

## Evidence

### Exact q Boxes

| qbits | q1 interval | q2 interval | q3 interval | q5 interval |
|---|---|---|---|---|
| `0110` | `[21/4096,169/32768]` | `[49/32768,25/16384]` | `[33/32768,17/16384]` | `[1/1024,33/32768]` |
| `0111` | `[21/4096,169/32768]` | `[49/32768,25/16384]` | `[33/32768,17/16384]` | `[33/32768,17/16384]` |
| `1010` | `[169/32768,85/16384]` | `[3/2048,49/32768]` | `[33/32768,17/16384]` | `[1/1024,33/32768]` |
| `1011` | `[169/32768,85/16384]` | `[3/2048,49/32768]` | `[33/32768,17/16384]` | `[33/32768,17/16384]` |
| `1101` | `[169/32768,85/16384]` | `[49/32768,25/16384]` | `[1/1024,33/32768]` | `[33/32768,17/16384]` |

### Reproducibility Notes

The exact replay reproduced the prior `0110` row on `[eta_6,eta_8]`:

```text
qbits = 0110
h4 interval = [141490440568421/21474836480000000,
               37320846802807/5368709120000000]
max Bernstein index = (0,0,0,0,0,0)
max_B Delta4(k2) =
-2719032652443540998586771290889106286150795664197601/
 129807421463370690713262408230502400000000000000000000
```

This matches the recorded Faraday joint-decomposition artifact.

The full unresolved direct slice `[eta_5,eta_6]` fails the current
`k2,Delta4<=0` upper-bound certificate for all five qbits classes.  In every
row below the maximum Bernstein index is `(0,0,0,0,0,0)`.

| qbits | h4 slice `[eta_5,eta_6]` exact maximum Bernstein upper bound for `Delta4(k2)` | status |
|---|---:|---|
| `0110` | `274389345595730067413132931604945876190360900854343/20769187434139310514121985316880384000000000000000000` | certificate failure only |
| `0111` | `177285355162366473294891847392166400173981932151367/20769187434139310514121985316880384000000000000000000` | certificate failure only |
| `1010` | `26244282981326978118175141604534698752878174427811780799/830767497365572420564879412675215360000000000000000000000` | certificate failure only |
| `1011` | `22359686141723730584916279382179926904114826609561540799/830767497365572420564879412675215360000000000000000000000` | certificate failure only |
| `1101` | `27780119263861300334293162879964711512064385110132717759/830767497365572420564879412675215360000000000000000000000` | certificate failure only |

The following table gives the successful 30-round merged-tail extensions
instead.

### Certified Merged Tail Intervals

Certificate type in every row:

```text
exact rational tensor Bernstein upper-bound certificate for k2,Delta4<=0
variable order = (alpha,q1,q2,q3,q5,h4)
degree vector = (4,2,2,2,2,2)
power-basis terms = 146
Bernstein coefficients = 1215
max Bernstein index = (0,0,0,0,0,0)
```

| qbits | status | certified h4 merged tail `[sigma,eta_8]` | exact maximum Bernstein upper bound for `Delta4(k2)` |
|---|---|---|---:|
| `0110` | `MIDTAIL_EMPTY_EXTENDED` | `[298717228386231481615227/46116860184273879040000000, 37320846802807/5368709120000000]` | `-9065215650314664934941289889704545823639754344608100512592129/598631070650737835296229307480589524851069969602969600000000000000000000` |
| `0111` | `MIDTAIL_EMPTY_EXTENDED` | `[14878594841416006509823/2305843009213693952000000, 37320846802807/5368709120000000]` | `-6675292117811713153433025388135913985148476728802625069781/299315535325368917648114653740294762425534984801484800000000000000000` |
| `1010` | `MIDTAIL_EMPTY_EXTENDED` | `[75804854878116663815533/11529215046068469760000000, 37320846802807/5368709120000000]` | `-1876167598413576616845534937154966755238131594409106301488518361/1496577676626844588240573268701473812127674924007424000000000000000000000000` |
| `1011` | `MIDTAIL_EMPTY_EXTENDED` | `[151037008312857341115447/23058430092136939520000000, 37320846802807/5368709120000000]` | `-100088893482627286855825372499759741354441355778037492082689288641/5986310706507378352962293074805895248510699696029696000000000000000000000000` |
| `1101` | `MIDTAIL_EMPTY_EXTENDED` | `[30367213714119568958611/4611686018427387904000000, 37320846802807/5368709120000000]` | `-7279168012362889765976200070578818794040711414882476516861591769/239452428260295134118491722992235809940427987841187840000000000000000000000` |

Thus every requested qbits class extends its certified Hurwitz-empty tail
strictly below `eta_6`.

### First Lower Failed Candidate Rows

For each qbits class, the table below records the lower bisection candidate
tail immediately below the final certified lower endpoint after 30 merged-tail
bisection rounds.  Each row was tested as a full merged tail `[sigma_fail,eta_8]`
and has positive maximum Bernstein upper bound, so it is classified only as
failure or inconclusive for the present certificate format.

Common final bracket width:

```text
7792946642807/46116860184273879040000000
```

| qbits | failed candidate h4 interval `[sigma_fail,eta_8]` | exact maximum Bernstein upper bound for `Delta4(k2)` | classification |
|---|---|---:|---|
| `0110` | `[14935861418921926748621/2305843009213693952000000, 37320846802807/5368709120000000]` | `24945894451924661973153976147571996492329659363211876184943/1496577676626844588240573268701473812127674924007424000000000000000000` | certificate failure only |
| `0111` | `[297571896820527183553653/46116860184273879040000000, 37320846802807/5368709120000000]` | `5692761339592805169149763273742247152597090127363246637416351/598631070650737835296229307480589524851069969602969600000000000000000000` | certificate failure only |
| `1010` | `[12128776780186948344773/1844674407370955161600000, 37320846802807/5368709120000000]` | `1170813197596995891070257900757528257593549240220499058043308279/38312388521647221458958675678757729590468478054590054400000000000000000000` | certificate failure only |
| `1011` | `[302074016617921735588087/46116860184273879040000000, 37320846802807/5368709120000000]` | `361412241101629402557836901814080988520776914740844966283628893119/23945242826029513411849172299223580994042798784118784000000000000000000000000` | certificate failure only |
| `1101` | `[303672137133402742943303/46116860184273879040000000, 37320846802807/5368709120000000]` | `33875927385122302962460202398787082824010386001849214202808152159/23945242826029513411849172299223580994042798784118784000000000000000000000000` | certificate failure only |

These failed rows do not assert `Delta4(k2)>0` on any whole box.  They only say
that this exact rational tensor-Bernstein upper-bound test did not certify the
larger candidate tails.

## Conclusion Mapping
- Computation result:
  ```text
  TASK_STATUS = MIDTAIL_EMPTY_EXTENDED
  QBIT_CLASSES_AUDITED = 0110,0111,1010,1011,1101
  BISECTION_MODE = merged_tail_lower_endpoint_search
  BISECTION_DEPTH = 30
  EXISTING_PASS_IMPORTED = [eta_6,eta_8]
  NEW_CERTIFIED_TAILS = five rows listed above
  CERTIFICATE = k2,Delta4 <= 0 by exact rational tensor Bernstein upper bound
  ```
- Mathematical claim supported:
  - The five displayed first-SD14 q-half boxes are locally Hurwitz-empty on their listed merged h4 tails.
  - The support is local to these q/h4 boxes and to the accepted `k2,Delta4` Hurwitz determinant failure.
- Remaining proof obligations:
  - The lower failed candidate rows and the rest of `[eta_5,eta_6]` remain unresolved by this certificate format.
  - No positive-selector cell is certified here.
  - No target obstruction, global theorem, atlas completion, source bridge, or final assembly claim is made.

## Recommendation
PASS_AUDIT for the five listed local Hurwitz-empty merged tail intervals.

NEEDS_MORE_EVIDENCE for the lower unresolved portions of `[eta_5,eta_6]` and
for any use outside the displayed local q/h4 boxes.

COMPUTATION_AUDITOR_DONE
