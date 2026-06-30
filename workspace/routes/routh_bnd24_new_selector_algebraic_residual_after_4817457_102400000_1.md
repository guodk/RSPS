# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`
- `routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`
- `routes/routh_bnd24_new_selector_after_3010897_64000000_1.md`
- `routes/routh_bnd24_boundary_shell_after_301091_6400000_1.md`
- `routes/routh_bnd24_boundary_shell_after_6021821_128000000_1.md`
- `routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, orchestration log, or RSPR workspace file was edited. The active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace/routes`, so this complete artifact was staged at `/tmp/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`.

## Finite Universe
- Parameters:
  ```text
  r=1/4,
  L=4817457/102400000,
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975.
  ```
- Algebraic boundary:
  ```text
  alpha = the unique root of P in
  (4817457/102400000, 12043643/256000000).
  ```
- Residual chart:
  ```text
  h_j=L+(alpha-L)x_j,  0<x_j<1,  j=1,...,5.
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
- New exact `P^5` selector:
  ```text
  b(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125,
  ```
  where, in `Q(alpha)`,
  ```text
  beta =
  2798692856480693/6402452008000
  - 19097863311121929/8003065010000 alpha
  - 67325352553869/400153250500 alpha^2
  - 6355211671371/500191563125 alpha^3
  ```
  and numerically `beta=324.48907269438425089227476568093829598455600411912...`.

Boundary cases:
- The lower face `h_j=L` is assigned to rank 111 by overlap priority.
- The face `h_j=alpha` is excluded from the Hurwitz-open residual.
- No coverage is claimed beyond `alpha`.

## Exhaustiveness
- Argument:
  - For fixed `b`, the compactified frequency numerator
    ```text
    hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
    ```
    is affine in the five height variables and degree five in `u`.
  - Therefore every non-boundary all-frequency check reduces to the 32 height corners and exact univariate Bernstein coefficients on the declared rational `u`-slabs.
  - The single high-corner `k2` boundary polynomial is treated separately, because every numerator has a zero at the excluded imaginary-axis Hurwitz boundary.
- Symmetry or quotient reductions:
  - Only `omega -> t=omega^2` and `u=t/(1+t)` are used.
- Missing cases: NONE for the declared open residual `L<h_j<alpha`. Global `BND_(2,4)`, other leaves, final assembly, and the original interval-family theorem remain outside this local audit.

## Evidence

### Algebraic Sign Method
All coefficients were reduced in `Q(alpha)` to cubic representatives modulo
```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```
Signs were certified by exact rational interval evaluation on the isolating interval `(L,12043643/256000000)`, refined only when the initial interval did not separate zero. Zero was accepted only for the exact zero representative.

Exact replay used Python standard-library `fractions.Fraction` through `uv run python -B -`. No persistent scratch script was written; the replay formulas, selector, slabs, and sign tables are recorded here.

### Selected-Leaf Ledger
Rank 113 already completed the selected-leaf algebraic ledger on the closure. The relevant certified signs are:

| priority test | sign certificate |
|---|---:|
| `k1 S1,...,S5` | all strictly `>0`; minimum lower bound `819956357/128000000` |
| `k2 S1,S2,S3` | all strictly `>0`; minimum lower bound `4320836437597538111/65536000000000000` |
| selected `k2 S4` | max coefficient `-2897470577736010000429112138628801/54975581388800000000000000000000 < 0` |

Thus every point in the residual closure remains in selected leaf `BND_(2,4)`.

### Hurwitz Ledger
Rank 113 also completed the Hurwitz algebraic ledger. For `k1,k3,k4`, all tensor-Bernstein coefficients of `Delta1,...,Delta4` are strictly positive. For `k2,Delta4`, all coefficients are nonnegative and the only zero is the high-corner coefficient
```text
(2,2,2,2,2):  -P(alpha)/256=0.
```
The least nonzero certified lower bound for `k2,Delta4` is
```text
219401696087484578676814247401/
1759218604441600000000000000000000000 > 0.
```
Since `0<x_j<1`, the excluded high-corner coefficient cannot be the only active Bernstein weight in the open residual. Hence all four vertices are Hurwitz throughout the open residual.

### All-Frequency Ledger
The audited encoding is
```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5.
```

For the 127 corner polynomials other than the excluded high-corner `k2` polynomial, all compactified Bernstein coefficients are strictly positive on these slabs:
```text
k1: [0,1/2], [1/2,3/4], [3/4,7/8], [7/8,15/16], [15/16,1].

k2: [0,1/4], [1/4,3/8], [3/8,7/16], [7/16,15/32],
    [15/32,31/64], [31/64,63/128], [63/128,1009/2048],
    [1009/2048,8073/16384],
    [8073/16384,16147/32768],
    [16147/32768,32295/65536],
    [32295/65536,4037/8192],
    [4037/8192,2019/4096], [2019/4096,16153/32768],
    [16153/32768,8077/16384], [8077/16384,16155/32768],
    [16155/32768,4039/8192], [4039/8192,16157/32768],
    [16157/32768,8079/16384], [8079/16384,16159/32768],
    [16159/32768,505/1024], [505/1024,253/512],
    [253/512,507/1024], [507/1024,127/256],
    [127/256,509/1024], [509/1024,255/512],
    [255/512,511/1024], [511/1024,1/2], [1/2,1].

k3: [0,1/16], [1/16,5/64], [5/64,11/128], [11/128,3/32],
    [3/32,1/8], [1/8,1/4], [1/4,1/2], [1/2,1].

k4: [0,1/2], [1/2,3/4], [3/4,7/8], [7/8,15/16],
    [15/16,31/32], [31/32,125/128], [125/128,63/64], [63/64,1].
```

This is `9240` positive algebraic Bernstein coefficients. The least rational lower bounds found by vertex were:

| vertex | least certified lower bound | location |
|---|---:|---|
| `k1` | `6706357/80000000` | bits `3`, slab `[15/16,1]` |
| `k2` | `452630650539720586557436972376682930489548452627048066371471/6808254760562360133267241843149175338834486886400000000000000000000000` | bits `7`, slab `[16147/32768,32295/65536]` |
| `k3` | `587852801189324670704878411174481672457018677/90106501492144637109862400000000000000000000000` | bits `31`, slab `[11/128,3/32]` |
| `k4` | `216418527419642316618705466521642002836942911/90106501492144637109862400000000000000000000000` | bits `31`, slab `[31/32,125/128]` |

No non-boundary Bernstein coefficient was zero or negative.

### Excluded High-Corner Frequency Zero
At the excluded high-corner `k2` boundary put
```text
p=25/4+alpha,   q=15/2-alpha,   r=5/4+alpha,
t0=(p^2-r)/(q(p-1)),   u0=t0/(1+t0).
```
Equivalently,
```text
u0 =
67881/136172
- 20549/170215 alpha
- 436/34043 alpha^2
- 176/170215 alpha^3
=0.49278658850317266092571592639812265536207136018226...
```
The boundary denominator has both real and imaginary parts zero at `t0`. The value of `beta` above is the exact solution of the linear condition making the high-corner `k2` frequency zero double. Exact division in `Q(alpha)` gives
```text
hat F_{k2,high}(u)=(u-u0)^2 Q(u),
```
with zero remainder after two divisions by `u-u0`.

The degree-three quotient `Q` has strictly positive Bernstein coefficients on `[0,1]`. Certified lower bounds are:
```text
beta_0 >= 1991679403965227118046316715813/
          48402268160000000000000000000 > 0

beta_1 >= 24515889596167501076215423633060354366711/
          25175465687777280000000000000000000000 > 0

beta_2 >= 28909913980438308948727373505817/
          37172941946880000000000000000 > 0

beta_3 >= 37628269836695105938146361969/
          9680453632000000000000000000 > 0
```
Thus the high-corner boundary polynomial is nonnegative on `[0,1]`, with its only zero at the excluded frequency `u0`.

For any interior residual point, `hat F_{k2}(u;x)` is the positive-weight multilinear interpolation of the 32 corner values. At `u=u0`, the high-corner value is zero but every other `k2` corner value is strictly positive by the Bernstein ledger above; since `0<x_j<1`, at least one strictly positive non-high-corner weight is active. For `u != u0`, the high-corner value is also nonnegative and the same interpolation gives strict positivity.

### Endpoint And Infinity Strictness
- `u=0` is included in the slab ledgers. For non-boundary corners, all `u=0` Bernstein endpoint coefficients are strictly positive. At the excluded high corner, the factorization gives `hat F(0)=u0^2 Q(0)>0`.
- `u=1` is included in the slab ledgers. Since `b0=1`, the compactified infinity value is `hat F_i(1)=1` for every vertex and height corner; at the high-corner factorization this is also `(1-u0)^2 Q(1)>0`.

## Conclusion Mapping
- Computation result:
  ```text
  BND_2_4_ALGEBRAIC_RESIDUAL_NEW_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported:
  - On the open residual `4817457/102400000<h_j<alpha`, the selected leaf is `BND_(2,4)`.
  - The four accepted Kharitonov vertices are Hurwitz.
  - The exact algebraic numerator
    ```text
    s^5+255s^4+1000s^3+1000s^2+beta s+963/125
    ```
    gives strict all-frequency `SPR5` positivity for all four vertices.
  - The fixed-`b` Kharitonov bridge packet supplies the local interval-family step for this supplied numerator.
- Overlap and coverage ledger:
  ```text
  prior local all-large BND_(2,4) coverage: h_j <= L
  this packet owns: L < h_j < alpha
  combined local all-large BND_(2,4) coverage: 23/1000 <= h_j < alpha
  excluded boundary: h_j=alpha is not Hurwitz because k2,Delta4=0
  coverage beyond alpha: not claimed
  ```
- Remaining proof obligations:
  - full top-level `BND_(2,4)` coverage outside this all-large local chart,
  - non-all-large residual regions,
  - other boundary-sector leaves,
  - complete 46-leaf atlas assembly,
  - final proof assembly and verification for the original fifth-order interval-family target.

## Recommendation
PASS_AUDIT for the declared algebraic open residual only:
```text
r=1/4, 4817457/102400000 < h_j < alpha, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the global boundary-sector atlas and the original target. No no-common-`P^5` evidence and no target obstruction are claimed.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
