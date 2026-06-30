# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_first_sd14_h4_low_split_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first SD14 child of the alpha-exterior `BND_(2,4)` shard, low positive slab Hurwitz persistence.
- Computation artifacts: exact rational tensor-Bernstein replay described below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_low_slab_hurwitz_audit_1.md`

## Finite Universe
- Target child and slab:
  ```text
  first SD14 child from rank-386 shard 2 / first new SD14 line
  family = AX_1235__StrictStrictStrictLoStrict
  strict coordinates = (1,2,3,5)
  low coordinate = h4
  0 <= h4 <= 11/2000
  ```
- First SD14 q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in (4817457/102400000,12043643/256000000).
  ```
- Strict-coordinate map:
  ```text
  U=(15/4,15/2,15/2,15/4,3/4),
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5}.
  ```
- Endpoint map:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
  ```
- Accepted Kharitonov vertices audited:
  ```text
  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Hurwitz determinant rows for a monic quintic
  `s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`:
  ```text
  Delta1 = a1

  Delta2 = a1 a2 - a3

  Delta3 = a1 a2 a3
           - a1^2 a4
           - a3^2
           + a1 a5

  Delta4 = a1 a2 a3 a4
           - a1 a2^2 a5
           + a2 a3 a5
           - a1^2 a4^2
           - a3^2 a4
           + 2 a1 a4 a5
           - a5^2
  ```
- Auxiliary determinant-product row:
  ```text
  Delta5 = a5 Delta4.
  ```
  Therefore I also audited `a5>0` for each accepted vertex. This gives
  `Delta5>0` once `Delta4>0`.
- Boundary cases:
  - All q-box endpoints and both slab endpoints `h4=0` and `h4=11/2000` are included.
  - The closed alpha interval used in the computation over-approximates the recorded isolating interval, so it contains the algebraic-alpha value.
  - No selected-leaf, WSPR, lift, global atlas, source-theorem, or final assembly claim is audited here.

## Exhaustiveness
- Argument:
  1. For each of the four accepted vertices and each row `a5, Delta1, Delta2, Delta3, Delta4`, I substituted the exact chart and endpoint maps above.
  2. I mapped the closed parameter box to a unit cube in variable order
     ```text
     (alpha,q1,q2,q3,h4,q5).
     ```
  3. For a row polynomial `P(y)=sum_m p_m y^m` with tensor degree `d`, I computed exact rational tensor-Bernstein coefficients
     ```text
     B_i = sum_{m<=i} p_m prod_j binom(i_j,m_j)/binom(d_j,m_j).
     ```
  4. Since the Bernstein basis is a nonnegative partition of unity on the unit cube, `P(y) >= min_i B_i` on the whole closed box.
  5. Every listed minimum Bernstein coefficient is strictly positive. Hence all four accepted vertices satisfy `a5>0` and `Delta1,...,Delta4>0` on the full enlarged slab `0<=h4<=11/2000`.
- Alpha interval rule:
  - This audit did not reduce in `Q(alpha)`; it used the full rational alpha interval as an independent unit-cube coordinate.
  - For affine rows `A+B alpha`, the compatible monotone lower substitution rule is:
    ```text
    A+B alpha >= A+B alpha_lo  if B >= 0,
    A+B alpha >= A+B alpha_hi  if B < 0.
    ```
    The corresponding upper rule reverses the endpoint choice.
- Symmetry or quotient reductions:
  - NONE beyond the accepted four Kharitonov vertices. No three-vertex reduction is used.
- Missing cases:
  - NONE for the stated low-slab Hurwitz persistence claim on this first SD14 child.
  - This packet does not certify `h4>11/2000`, any other SD14 child, any other shard, or the original target theorem.

## Evidence

### Certificate Format

A future verifier can reproduce the certificate from these exact data:

```text
box variable order = (alpha,q1,q2,q3,h4,q5)
alpha interval = [4817457/102400000,12043643/256000000]
q1 interval = [21/4096,85/16384]
q2 interval = [3/2048,25/16384]
q3 interval = [1/1024,17/16384]
h4 interval = [0,11/2000]
q5 interval = [1/1024,17/16384]
row polynomial source = endpoint vertices and Delta formulas above
certificate type = exact rational tensor Bernstein lower bound
coefficient digest convention =
  SHA-256 over lexicographic Python tuple index lines
  str(index) + "=" + numerator + "/" + denominator + "\n"
```

The degree tuple and minimum-index tuple in the following ledger use the same
variable order `(alpha,q1,q2,q3,h4,q5)`.

### Lower-Bound Ledger

All entries in the `min Bernstein lower bound` column are exact positive
rationals. Thus every Bernstein coefficient in that row is positive.

```text
vertex row     degree tuple      coeffs  min index              min Bernstein lower bound
k1     a5      (1,0,0,0,0,1)     4       (1,0,0,0,0,1)          2945345695019/4194304000000
k1     Delta1  (1,1,0,0,0,0)     4       (1,1,0,0,0,0)          15450740662743/4194304000000
k1     Delta2  (2,1,1,1,0,0)     24      (2,1,0,1,0,0)          14823852042086322168334341/439804651110400000000000
k1     Delta3  (3,2,1,2,1,1)     288     (3,2,0,0,0,1)          43217882656586478621418735525552081049/115292150460684697600000000000000000
k1     Delta4  (4,2,2,2,2,2)     1215    (0,2,0,0,2,0)          345343410661231834402364464381334736757244019643/309485009821345068724781056000000000000000000

k2     a5      (1,0,0,0,0,1)     4       (0,0,0,0,0,0)          136077058511/104857600000
k2     Delta1  (1,1,0,0,0,0)     4       (0,0,0,0,0,0)          105965405491/16777216000
k2     Delta2  (2,1,1,1,0,0)     24      (0,0,1,0,0,0)          1113390677540383331981067/28147497671065600000000
k2     Delta3  (3,2,1,2,1,1)     288     (3,2,1,2,1,0)          3921705729576824838419365790439553653929/73786976294838206464000000000000000000
k2     Delta4  (4,2,2,2,2,2)     1215    (4,2,2,2,2,2)          12195327588089258360108041840607475399236444018427/309485009821345068724781056000000000000000000000000

k3     a5      (1,0,0,0,0,1)     4       (0,0,0,0,0,0)          136077058511/104857600000
k3     Delta1  (1,1,0,0,0,0)     4       (0,0,0,0,0,0)          105965405491/16777216000
k3     Delta2  (2,1,1,1,0,0)     24      (0,0,0,0,0,0)          50574578371199361612683/703687441776640000000
k3     Delta3  (3,2,1,2,1,1)     288     (0,0,0,2,0,0)          464796568689333549408032030127650123/1180591620717411303424000000000000
k3     Delta4  (4,2,2,2,2,2)     1215    (4,2,2,2,2,2)          102966935542838970979449858468736786566812900188018427/309485009821345068724781056000000000000000000000000

k4     a5      (1,0,0,0,0,1)     4       (1,0,0,0,0,1)          2945345695019/4194304000000
k4     Delta1  (1,1,0,0,0,0)     4       (1,1,0,0,0,0)          15450740662743/4194304000000
k4     Delta2  (2,1,1,1,0,0)     24      (2,1,1,1,0,0)          261386502806161535358719109/17592186044416000000000000
k4     Delta3  (3,2,1,2,1,1)     288     (3,2,1,0,1,1)          480717665025424977114343573710197983001/4611686018427387904000000000000000000
k4     Delta4  (4,2,2,2,2,2)     1215    (4,2,2,0,0,0)          11411992597502029841435462042585245560174499853977163/19342813113834066795298816000000000000000000000000
```

The controlling determinant row is:

```text
vertex = k2
row = Delta4
degree tuple = (4,2,2,2,2,2)
min index = (4,2,2,2,2,2)
lower bound =
  12195327588089258360108041840607475399236444018427/
  309485009821345068724781056000000000000000000000000
  > 0.
```

The smallest auxiliary `a5` row is:

```text
vertex = k1 or k4
row = a5
lower bound = 2945345695019/4194304000000 > 0.
```

### Coefficient-Digest Ledger

These hashes are reproducibility checks for the full Bernstein coefficient
tables, not separate mathematical assumptions.

```text
vertex row     coefficient digest
k1     a5      c60ca2b6545cdd878c2aefabbc35314b7c01d9b93620302f3a534c61f2fac821
k1     Delta1  f6bf231b114cca943442fed9391431ae6e5f76a8155cb2a2ce6f7c4ad557ea72
k1     Delta2  0b0de8cdad404b63923124d94377ae1fd41676a2e2a763c981eeb47bb8d3cd2d
k1     Delta3  8c32b36115d3f9886d910c256a31ef60c2b75741c35a750233d8a36a817b75ea
k1     Delta4  e34aacc3cb73aeac96f9284a269ad561b99b69732d544eef5e5c023fd782d01f

k2     a5      47eb5e6ff414b445f17a4e201453be4190c0df0c17a5a8beb7412654709786c3
k2     Delta1  e3fa95abf8cc947fe0bf2211ccb116308c8e49bde1306b32b97ce9f8b1b3b48c
k2     Delta2  d71ddc3696601aa594ae2d3b7962b2d45d17714f51fa18417616d8a58bae02dd
k2     Delta3  1e04d8c3862a74cf8a65170cd1d570144d04d68dd9361836b4b75f57f857f81b
k2     Delta4  7fea3c478624c06401c52704f30e72090020f8fc254667246fcf50f0e81cfef7

k3     a5      47eb5e6ff414b445f17a4e201453be4190c0df0c17a5a8beb7412654709786c3
k3     Delta1  e3fa95abf8cc947fe0bf2211ccb116308c8e49bde1306b32b97ce9f8b1b3b48c
k3     Delta2  e9220def3ade9c3f57d0784c59420ec870df6a9e13a63fb1a9b6e206dc14e2c6
k3     Delta3  b785b0418b5ae4d50b50588363bf0068c2e580f7c3587ab80bb6fa06e85a5642
k3     Delta4  036b24e24c94eff73b6a789ac2279bc650e34004d25e818fef78b532bff7089a

k4     a5      c60ca2b6545cdd878c2aefabbc35314b7c01d9b93620302f3a534c61f2fac821
k4     Delta1  f6bf231b114cca943442fed9391431ae6e5f76a8155cb2a2ce6f7c4ad557ea72
k4     Delta2  5b282b58cbab5e3e089831f1723acf12f089718e8fa918c026e1c1f5a059186a
k4     Delta3  b5f6757f8cfd7074378a8e6ffe5b73f78532511254a0109827bff41c2a26e974
k4     Delta4  279ed4e54e37de9f852eba9290377278b46638547e546a5017b23a1aca2baba6
```

### Reproducibility Notes

- Exact arithmetic was run with `uv run python -` and SymPy rational expansion; no script file or data file was written.
- Floating arithmetic was not used to accept any row.
- The run did not edit `proof.tex`, any `RSPR/workspace` file, or any file other than this assigned output.
- The previous packets supply the separate WSPR and small-epsilon lift data on the same low slab:
  ```text
  fixed WSPR seed x=(125/34,229/51,67/76,5/12)
  selected epsilon=1/1000
  slab = 0 <= h4 <= 11/2000
  ```
  This packet supplies only the missing Hurwitz persistence ledger for the same chart and box.

## Conclusion Mapping
- Computation result:
  ```text
  FIRST_SD14_LOW_SLAB_HURWITZ_PERSISTENCE = PASS
  SLAB = [0,11/2000]
  VERTICES_AUDITED = k1,k2,k3,k4
  ROWS_AUDITED = a5,Delta1,Delta2,Delta3,Delta4
  WORST_DETERMINANT_ROW = k2,Delta4
  WORST_DETERMINANT_LOWER_BOUND =
    12195327588089258360108041840607475399236444018427/
    309485009821345068724781056000000000000000000000000
  ```
- Mathematical claim supported:
  - On the first SD14 child q-box and enlarged low slab `0<=h4<=11/2000`, all four accepted Kharitonov vertices are Hurwitz stable by exact rational Bernstein certificates for `Delta1,...,Delta4` plus `a5>0`.
  - This closes the previously missing standalone Hurwitz persistence input for pairing the prior fixed WSPR seed and `epsilon=1/1000` lift packets on the same low positive slab.
- Remaining proof obligations:
  - The fixed-numerator Kharitonov SPR source bridge and final assembly remain outside this computation audit.
  - No coverage is claimed for `h4>11/2000`, other SD14 children, other alpha-exterior shards, off-chart regions, the global atlas, or the original fifth-order interval-family theorem.

## Recommendation
PASS_AUDIT for the requested all-four-vertex Hurwitz persistence audit on the closed enlarged low slab `0<=h4<=11/2000`.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_low_slab_hurwitz_audit_1.md
