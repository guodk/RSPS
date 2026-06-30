# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_2.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_fixed_seed_transition_refine_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. No scratch file was
created. The only written file is this assigned output:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first SD14 child, remaining transition band only.
- Computation artifacts: exact rational tensor Bernstein replays for `k2,Delta4` on joint q/h4 subboxes.
- Output file: this file.

## Finite Universe
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in [4817457/102400000,12043643/256000000].
  ```
- First SD14 child q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Remaining transition band attacked here:
  ```text
  h4 in (11/2000,37320846802807/5368709120000000).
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
- Determinant used for Hurwitz-empty cells:
  ```text
  Delta4 =
    a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
    - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
  ```
- Boundary cases:
  - All certified cells below are closed subboxes.
  - A cell with `Delta4(k2)<=0` on its closure is locally Hurwitz-empty for this selected child, because the accepted vertex `k2` fails the strict Hurwitz determinant checklist.
  - Failed Bernstein tests below are certificate failures only. They are not positive-selector evidence and not counterexamples to any target statement.

## Exhaustiveness
- Argument:
  - I split each q-coordinate once at its midpoint, producing q-bit cells in order `(q1,q2,q3,q5)`, where bit `0` is the lower half and bit `1` is the upper half:
    ```text
    q1_0=[21/4096,169/32768],     q1_1=[169/32768,85/16384],
    q2_0=[3/2048,49/32768],       q2_1=[49/32768,25/16384],
    q3_0=[1/1024,33/32768],       q3_1=[33/32768,17/16384],
    q5_0=[1/1024,33/32768],       q5_1=[33/32768,17/16384].
    ```
  - I split the remaining h4 band into eight closed slices with endpoints
    `eta_m=11/2000 + m*(37320846802807/5368709120000000-11/2000)/8`:
    ```text
    eta_0 = 11/2000
    eta_1 = 244016147922807/42949672960000000
    eta_2 = 125904547282807/21474836480000000
    eta_3 = 259602041208421/42949672960000000
    eta_4 = 66848746962807/10737418240000000
    eta_5 = 55037586898807/8589934592000000
    eta_6 = 141490440568421/21474836480000000
    eta_7 = 290773827779649/42949672960000000
    eta_8 = 37320846802807/5368709120000000
    ```
  - On every tested q/h4 subbox, I substituted the affine box coordinates into `Delta4(k2)` and converted the resulting exact rational polynomial to the tensor Bernstein basis.
  - The polynomial degree list in variables `(alpha,q1,q2,q3,q5,h4)` was `(4,2,2,2,2,2)`. The power-basis polynomial had 146 terms and the tensor Bernstein grid had 1215 coefficients.
  - A nonpositive maximum Bernstein coefficient certifies `Delta4(k2)<=0` on the whole closed subbox. The alpha interval is a rational over-approximation, so this certificate applies to the actual algebraic alpha.
- Symmetry or quotient reductions:
  - None beyond the accepted four-vertex Kharitonov reduction already recorded in the inputs.
- Missing cases:
  - This is not an exhaustive decomposition of the remaining transition band.
  - No positive cell was certified in this run.
  - No claim is made for any other SD14 child, shard, atlas, source bridge, final theorem, target obstruction, or global completion.

## Evidence

### Certified Hurwitz-Empty Joint Subboxes

The following merged tail boxes are certified by exact rational tensor
Bernstein upper bounds for `Delta4(k2)`.  In all rows, the maximum Bernstein
index is `(0,0,0,0,0,0)` and the displayed maximum is strictly negative.

| qbits `(q1q2q3q5)` | h4 interval | exact maximum Bernstein upper bound for `Delta4(k2)` |
|---|---|---:|
| `0010` | `[eta_7,eta_8]` | `-7132097403094405858950700745114758304682781640589481/519229685853482762853049632922009600000000000000000000` |
| `0011` | `[eta_7,eta_8]` | `-9559865404133119431920204966841424216530959140749481/519229685853482762853049632922009600000000000000000000` |
| `0100` | `[eta_7,eta_8]` | `-749092297056573096399717686134108150955953176940373/103845937170696552570609926584401920000000000000000000` |
| `0101` | `[eta_7,eta_8]` | `-1234598266458806198482478018131930897433195947495253/103845937170696552570609926584401920000000000000000000` |
| `0110` | `[eta_6,eta_8]` | `-2719032652443540998586771290889106286150795664197601/129807421463370690713262408230502400000000000000000000` |
| `0111` | `[eta_6,eta_8]` | `-3325926210122100066281896928748741095850205780191201/129807421463370690713262408230502400000000000000000000` |
| `1010` | `[eta_6,eta_8]` | `-13332450122660310640031584064540276666560992130012180809/5192296858534827628530496329220096000000000000000000000000` |
| `1011` | `[eta_6,eta_8]` | `-37610925064414271813785395484871833682884513641436180809/5192296858534827628530496329220096000000000000000000000000` |
| `1100` | `[eta_7,eta_8]` | `-627345495378625213660317344027812684498404171455378875249/20769187434139310514121985316880384000000000000000000000000` |
| `1101` | `[eta_6,eta_8]` | `-3736413833776928906420222026755230914546923468738273609/5192296858534827628530496329220096000000000000000000000000` |
| `1110` | `[eta_5,eta_8]` | `-8123092783233968921324813253372691894428115557264072001/830767497365572420564879412675215360000000000000000000000` |
| `1111` | `[eta_5,eta_8]` | `-12007338735308413202481417793028595516825741719880801601/830767497365572420564879412675215360000000000000000000000` |

Thus this run gives exact rational evidence for twelve nontrivial joint q/h4
subcells in the remaining transition band.  The largest simple certificate is
the all-upper q cell

```text
q1 in [169/32768,85/16384],
q2 in [49/32768,25/16384],
q3 in [33/32768,17/16384],
q5 in [33/32768,17/16384],
h4 in [55037586898807/8589934592000000,
       37320846802807/5368709120000000],
```

with

```text
max_Bernstein Delta4(k2) =
-12007338735308413202481417793028595516825741719880801601/
 830767497365572420564879412675215360000000000000000000000
< 0.
```

### Coverage Ledger

In the table below, `P` means `k2,Delta4<=0` was certified on that q-half
cell and h4 slice.  `.` means the exact Bernstein maximum for this determinant
test was positive, so this determinant route did not certify the cell.

Columns are h4 slices `[eta_0,eta_1]`, `[eta_1,eta_2]`, ..., `[eta_7,eta_8]`.

```text
qbits  k2-Delta4 empty map
0000   ........
0001   ........
0010   .......P
0011   .......P
0100   .......P
0101   .......P
0110   ......PP
0111   ......PP
1000   ........
1001   ........
1010   ......PP
1011   ......PP
1100   .......P
1101   ......PP
1110   .....PPP
1111   .....PPP
```

Representative failed determinant row:

```text
qbits=1111, h4 in [eta_4,eta_5]
max_Bernstein Delta4(k2) =
25577383581516341861457992264164749428827897364535700799/
1298074214633706907132624082305024000000000000000000000000
> 0.
```

This only says the `k2,Delta4<=0` certificate does not start at `eta_4` for
that q cell under this coarse h4 split. It is not positive evidence.

### Point Evidence Not Upgraded To Cell Evidence

The prior point packet records exact point-level positive evidence at

```text
q1=169/32768, q2=49/32768, q3=33/32768, q5=33/32768,
h4=249031/40000000
```

with direct normalized selector

```text
b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
```

This run did not upgrade that point selector to a positive subcell.  A small
centered q-neighborhood probe was stopped at the Hurwitz determinant gate: for

```text
q1 in [337/65536,339/65536],
q2 in [97/65536,99/65536],
q3 in [65/65536,67/65536],
q5 in [65/65536,67/65536],
h4 in [248991/40000000,249071/40000000],
```

the attempted all-four-vertex Hurwitz persistence replay had worst exact
Bernstein lower bound

```text
k2, Delta4:
-77141439916232018782719847421752580238786438751299529/
 1980704062856608439838598758400000000000000000000000000
< 0.
```

Therefore the direct `P^5` selector above remains point evidence only in this
packet.  No selector coefficients are claimed for a positive cell here.

## Conclusion Mapping
- Computation result:
  ```text
  JOINT_Q_HALF_H4_EIGHTH_GRID_RUN = completed for k2,Delta4
  CERTIFIED_HURWITZ_EMPTY_SUBCELLS = 12 merged tail boxes listed above
  POSITIVE_SELECTOR_CELLS_CERTIFIED = NONE
  POINT_DIRECT_P5_SELECTOR_IMPORTED_ONLY = b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  ```
- Mathematical claim supported:
  - The listed first-SD14 joint q/h4 subboxes are locally Hurwitz-empty by `k2,Delta4<=0`.
  - This is subcell evidence inside the remaining transition band only.
- Remaining proof obligations:
  - Certify or otherwise dispose of all `.` entries in the coverage ledger.
  - Upgrade point-level positive selectors to cell-level certificates only after all-four-vertex Hurwitz persistence and all-frequency positivity are replayed on declared closed cells.
  - Do not use this packet as a global theorem proof, an obstruction, or a completed first-SD14 decomposition.

## Recommendation
PASS_AUDIT for the twelve listed Hurwitz-empty joint q/h4 subcells.

NEEDS_MORE_EVIDENCE for the full remaining transition band.

Ranked next split:
1. For determinant-empty continuation, bisect the h4 slice immediately below the first passing tail for each qbits class: `[eta_4,eta_5]` for `1110,1111`, `[eta_5,eta_6]` for `0110,0111,1010,1011,1101`, and `[eta_6,eta_7]` for `0010,0011,0100,0101,1100`.
2. For qbits `0000,0001,1000,1001`, switch earlier to positive-selector search; the coarse `k2,Delta4` route gave no h4-slice pass.
3. Keep the direct selector `s^5+7530s^4+10000s^3+10000s^2+7293s+9/100` as point-level restart data only.  Any cell use should first find a smaller Hurwitz-persistent q/h4 box around the point and then replay compactified `F_i(t)>0` exactly.

COMPUTATION_AUDITOR_DONE
