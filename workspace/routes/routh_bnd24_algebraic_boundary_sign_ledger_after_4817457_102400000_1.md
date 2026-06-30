# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- project `memory.md` from `/home/gdk/guodk/project/InformalProver`; no RSPR-local `memory.md` was found in the workspace listing
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- `routes/routh_bnd24_new_selector_after_3010897_64000000_1.md`
- `routes/routh_bnd24_boundary_shell_after_301091_6400000_1.md`
- `routes/routh_bnd24_boundary_shell_after_6021821_128000000_1.md`
- `routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- prior ranks 95-112 through `STATUS.md`, the regulator packet, and the recent local all-large packets as needed
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, RSPR route file, or log file was edited. The active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace/routes`; this artifact was staged at `/tmp/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md` for mechanical placement.

## Finite Universe
- Local chart:
  ```text
  r=1/4,
  L < h_j < alpha,  j=1,...,5,
  L=4817457/102400000.
  ```
- Algebraic boundary:
  ```text
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975,
  alpha = the unique root of P in
  (4817457/102400000, 12043643/256000000).
  ```
- Root isolation:
  ```text
  P(4817457/102400000)
  = -159978825108230087861371199/
    429496729600000000000000000000 < 0,

  P(12043643/256000000)
  = 2193571242478752803743679601/
    16777216000000000000000000000000 > 0.
  ```
  Since
  ```text
  P'(h)=1024h^3+13824h^2+131392h+251440 > 0
  ```
  for `h>=0`, this isolates the unique positive boundary root.
- Algebraic replay coordinates:
  ```text
  h_j=L+(alpha-L)x_j,  0<x_j<1.
  ```
- Endpoints:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
  ```
- Accepted Kharitonov vertices:
  ```text
  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5).
  ```
- Current selector tested:
  ```text
  b(s)=s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125.
  ```

Boundary cases:
- The lower face `h_j=L` remains assigned to prior rational-shell packets by overlap priority.
- The face `h_j=alpha` is excluded from the open Hurwitz residual.
- The high-corner `k2, Delta4` Bernstein coefficient at multi-index `(2,2,2,2,2)` is exactly `-P(alpha)/256=0`; it is a Hurwitz-boundary coefficient, not an interior coefficient.

## Exhaustiveness
The algebraic selected-leaf and Hurwitz ledgers below were completed over the closure `0<=x_j<=1`, with the expected high-corner boundary zero explicitly separated.

The all-frequency ledger for the current selector cannot be completed, because the current selector has an exact negative `k2` value at an interior algebraic point of the open residual. This is not a certificate-format blocker: it is an actual fixed-selector failure. It is not a target obstruction and gives no no-common-`P^5` evidence.

Missing cases:
- no exact `P^5` replacement selector was adopted;
- no all-frequency positive ledger exists for the open residual;
- no coverage statement beyond the previously certified rational endpoint `L` is supported by this selector.

## Evidence

### Algebraic Sign Method
All algebraic coefficients were represented in `Q(alpha)` as reduced cubic representatives modulo `P(alpha)=0`. Signs were certified by exact rational enclosures of the isolated root interval, refined until the algebraic coefficient interval had a strict sign. Zero was used only when the reduced representative was exactly zero.

Exact replay used rational arithmetic with Python `fractions.Fraction` via `uv run python -B -u`; scratch script: `/tmp/rspr_bnd24_alpha_audit.py`.

### Selected-Leaf Placement Ledger
Let `Delta0=1` and
```text
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i).
```
`LOW(i,m)` is equivalent to `S_im<=0`. Tensor-Bernstein signs over `0<=x_j<=1` give:

| priority test | coefficient sign certificate |
|---|---:|
| `k1 S1` | min lower bound `819956357/128000000 > 0` |
| `k1 S2` | min lower bound `840502241426124149/13107200000000000 > 0` |
| `k1 S3` | min lower bound `4837115564418886697351475851/6710886400000000000000000 > 0` |
| `k1 S4` | min lower bound `246600366430320650785800951/134217728000000000000000 > 0` |
| `k1 S5` | min lower bound `24710227382643865029211024863886403/54975581388800000000000000000000 > 0` |
| `k2 S1` | min lower bound `593617457/51200000 > 0` |
| `k2 S2` | min lower bound `952372200683724149/13107200000000000 > 0` |
| `k2 S3` | min lower bound `4320836437597538111/65536000000000000 > 0` |
| `k2 S4` | max coefficient `-2897470577736010000429112138628801/54975581388800000000000000000000 < 0` |

Thus the selected leaf remains `BND_(2,4)` throughout the algebraic residual closure.

### Hurwitz Ledger
For `k1,k3,k4`, all tensor-Bernstein coefficients of `Delta1,...,Delta4` are strictly positive. For `k2,Delta4`, all coefficients are nonnegative and the only zero is the high-corner coefficient `(2,2,2,2,2)=-P(alpha)/256`.

| vertex determinant | coefficient sign certificate |
|---|---:|
| `k1 Delta1` | min lower bound `947956357/256000000 > 0` |
| `k1 Delta2` | min lower bound `889037606904524149/26214400000000000 > 0` |
| `k1 Delta3` | min lower bound `5064709191799552079495475851/13421772800000000000000000 > 0` |
| `k1 Delta4` | min lower bound `297247458383551081601800951/268435456000000000000000 > 0` |
| `k2 Delta1` | min lower bound `644817457/102400000 > 0` |
| `k2 Delta2` | min lower bound `1034908835179724149/26214400000000000 > 0` |
| `k2 Delta3` | min lower bound `3454054263314413331/65536000000000000 > 0` |
| `k2 Delta4` | all coefficients `>=0`; unique zero `(2,2,2,2,2)`; min nonzero lower bound `219401696087484578676814247401/1759218604441600000000000000000000000 > 0` |
| `k3 Delta1` | min lower bound `644817457/102400000 > 0` |
| `k3 Delta2` | min lower bound `750322832928746849/10485760000000000 > 0` |
| `k3 Delta3` | min lower bound `2118714961451671092733973151/5368709120000000000000000 > 0` |
| `k3 Delta4` | min lower bound `2729538932616028720239619051/8388608000000000000000000 > 0` |
| `k4 Delta1` | min lower bound `947956357/256000000 > 0` |
| `k4 Delta2` | min lower bound `157820189580266849/10485760000000000 > 0` |
| `k4 Delta3` | min lower bound `14106703285672087814431724469/134217728000000000000000000 > 0` |
| `k4 Delta4` | min lower bound `65847913455617473223476544555131199/109951162777600000000000000000000 > 0` |

Because `x_j` is interior (`0<x_j<1`), every Bernstein basis function is positive. The single `k2 Delta4` zero coefficient is supported only on the excluded high-corner boundary face, so `Delta4(k2)>0` on the open residual.

### Current-Selector Fixed Failure
Use the interior point
```text
x_1=...=x_5=15/16,
h_j=L+(alpha-L)15/16,
u=258363/524288,
t=u/(1-u)=258363/265925.
```
This lies in the requested open residual `L<h_j<alpha`.

For the current selector and the `k2` vertex, the compactified all-frequency numerator is
```text
hat F_2(u) =
(6430741501769756418872250644822221527
 - 136692016075164613850993876719104000000*alpha)
/1298074214633706907132624082305024000.
```
Exact rational enclosure gives
```text
hat F_2(u)
< -219054341136934890659009308671/
   332306998946228968225951765070086144000 < 0.
```
Since `(1-u)^5>0` and the Hurwitz ledger gives the denominator side for this interior point, the current fixed selector fails Definition 11.1 SPR positivity at this point.

This is a fixed-selector failure only. It is not a no-common-`P^5` certificate, not a target obstruction, and not evidence against the interval-family theorem.

### Replacement-Selector Diagnostics
A bounded diagnostic checked simple replacements in the same chart, but no complete exact replacement certificate was produced.

For example, `b4=325,b5=9` repairs the displayed interior value but has exact high-corner `k2` negativity at `u=63/128`:
```text
(362889838611 - 7713644159520*alpha)/68719476736 < 0.
```

The sampled candidate `b4=1305/4,b5=39/4` has exact high-corner `k2` negativity at `u=8073/16384`:
```text
(99546611862236401716243
 - 2115965760877676328982764*alpha)
/18889465931478580854784 < 0.
```

These diagnostics do not rule out other selectors; they only show that the quick one/two-parameter repairs attempted here are not adopted certificates.

## Conclusion Mapping
Computation result:
```text
BOUNDARY_BLOCKER / ROUTE_REPAIR_NEEDED.
```

Exact facts established:
- `alpha` is exactly isolated as the unique positive root of
  `256h^4+4608h^3+65696h^2+251440h-11975`.
- Selected-leaf placement remains `BND_(2,4)` on the algebraic residual closure.
- Hurwitz positivity holds on the open residual; the only zero in the algebraic Hurwitz Bernstein ledger is the excluded high-corner `k2,Delta4` coefficient `-P(alpha)/256=0`.
- The current selector
  `s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125`
  has an exact negative `k2` all-frequency value at an interior point of `L<h_j<alpha`.

Mathematical claim supported:
- The prior local all-large `BND_(2,4)` coverage remains through
  ```text
  23/1000 <= h_j <= 4817457/102400000.
  ```
- No coverage beyond `L` is added by this artifact.

Not supported:
- no PASS_AUDIT for the open residual;
- no all-frequency ledger for the current selector;
- no valid replacement-selector ledger;
- no no-common-`P^5` evidence;
- no target obstruction;
- no global `BND_(2,4)` or 46-leaf atlas coverage.

## Recommendation
ROUTE_REPAIR_NEEDED / BOUNDARY_BLOCKER.

Next owner recommendation: Computation Auditor, but as a new exact selector-search/certificate branch rather than further refinement of the current selector. The branch should search for a new exact `P^5` selector over the algebraic residual and must include the same selected-leaf, Hurwitz, all-frequency, endpoint, and excluded-boundary ledgers. If the next selector cycle also fails or the selector search needs a different residual decomposition, route to Regulator or Sketcher for a revised boundary-residual plan.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md
