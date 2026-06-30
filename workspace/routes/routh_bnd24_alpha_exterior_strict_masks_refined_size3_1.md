# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md`
- `routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: rank-333 refined strict alpha-exterior children with `|J|=3`,
  restricted to the rank-335 sidecar assignment.
- Computation artifacts: the context route packets above and the exact
  non-persistent `Q(alpha)` replay described below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, existing route certificate,
or sidecar output was edited.

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 335
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  coefficient_field = Q(alpha)=Q[h]/(P(h))
  ```
- Local chart:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5)
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5)

  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5)
  ```
- Selected `BND_(2,4)` predicates:
  ```text
  Delta_0=1
  S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i)
  S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0
  S_24 <= 0
  ```
- Assigned strict masks:
  ```text
  AX_123, AX_124, AX_125, AX_134, AX_135,
  AX_145, AX_234, AX_235, AX_245, AX_345.
  ```
- Complement bands:
  ```text
  Lo_j:  0 <= h_j <= H
  Mid_j: H <= h_j <= G
  Hi0_j: G <= h_j <= alpha
  ```
- Closed certificate variable normalization:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha)x_j, 0<=x_j<=1
  Lo_j:     h_j = H x_j,                   0<=x_j<=1
  Mid_j:    h_j = H + (G-H)x_j,            0<=x_j<=1
  Hi0_j:    h_j = G + (alpha-G)x_j,        0<=x_j<=1
  ```
  with
  `U=(15/4,15/2,15/2,15/4,3/4)`.
- Semialgebraic child definition:
  for each table row `AX_J__B1B2B3B4B5`, the closed certificate box is obtained
  by expanding each `Bj` by the normalization above, requiring `Bj=Strict` for
  `j in J` and `Bj in {Lo,Mid,Hi0}` for `j notin J`, then intersecting with
  the selected `BND_(2,4)` predicates and the four-vertex Hurwitz predicates.
  The raw strict ownership replaces each strict slot by
  `alpha<h_j<U_j`.
- Boundary cases:
  - A strict lower face `h_j=alpha` is auxiliary closed evidence and is assigned
    to a smaller strict mask or to the alpha-boundary layer.
  - A strict upper face `h_j=U_j` is Hurwitz-boundary or out-bound auxiliary
    evidence, not raw strict ownership.
  - Band faces `h_j=H` and `h_j=G` are closed certificate overlaps, assigned
    by the prior lower-window, rational-shell, all-large, or adjacent-band
    priority convention.
  - No row below claims full alpha-exterior closure, full top-level
    `BND_(2,4)`, global 46-leaf coverage, a theorem, a counterexample, an
    obstruction, or branch exhaustion.

## Exhaustiveness
- Argument:
  - There are exactly `binom(5,3)=10` assigned size-3 masks.
  - Each mask has two complement slots, and each complement slot has exactly
    the three bands `Lo,Mid,Hi0`, hence `10*3^2=90` children.
  - All 90 child ids listed below were tested in lexicographic mask order and
    lexicographic band order.
  - For each child the tests were performed in the requested order:
    selected-leaf emptiness, Hurwitz emptiness, fixed `(s+1)^5` selector, then
    the rank-114 algebraic selector over `Q(alpha)`.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE within the assigned rank-335 size-3 refined batch.
  The 90 children are not locally certified or emptied by the permitted tests,
  so they remain pending blockers for a later owner.

## Evidence

### Exact Replay Method
The replay used `uv run python -B -` with Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

All algebraic coefficients were reduced to cubic representatives in
`Q(alpha)` using
```text
alpha^4 =
11975/256 - (251440/256)alpha - (65696/256)alpha^2
            - (4608/256)alpha^3.
```
Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`, refined by bisection using the monotonic polynomial `P`.
Zero was accepted only for the exact zero representative.

The Hurwitz determinants and `F_SPR5(t)` were exactly those audited in
`routes/computation_spr5_encoding_1.md`. Frequency checks used
`u=t/(1+t)` and exact Bernstein coefficients on the compactified slabs. No
floating root data, SDP status, numerical plot, or sampled-frequency result was
used as certificate evidence.

### Selected-Leaf Emptiness Ledger
Selected-empty candidates tested:
```text
S_11,...,S_15,S_21,S_22,S_23 <= 0 on the whole child,
or S_24 > 0 on the whole child.
```
Result:
```text
selected_empty_child_count = 0
```
For every one of the 90 children, the exact tensor-Bernstein signs for
`S_24` are
```text
negative/zero/positive = 243/0/0.
```
For the first eight selected-leaf priority predicates, every child has at
least one positive Bernstein coefficient for each predicate, so no predicate
gives a whole-child `<=0` selected-empty certificate. The first-eight replay
also showed that no child is a whole selected box by this Bernstein test.

Aggregate first-eight sign patterns, reported as
`negative/zero/positive` coefficient counts:

| predicate | exact child-counted patterns |
|---|---|
| `S_11` | `54*(1/0/1) + 36*(0/0/2)` |
| `S_12` | `54*(4/0/4) + 36*(0/0/8)` |
| `S_13` | `54*(24/0/48) + 36*(0/0/72)` |
| `S_14` | `54*(81/0/162) + 27*(108/0/135) + 9*(0/0/243)` |
| `S_15` | mixed by child; no child has zero positive coefficients |
| `S_21` | `90*(0/0/2)` |
| `S_22` | `54*(4/0/4) + 36*(0/0/8)` |
| `S_23` | `36*(60/0/12) + 18*(68/0/4) + 18*(66/0/6) + 9*(64/0/8) + 9*(54/0/18)` |

### Hurwitz Emptiness Ledger
Hurwitz-empty candidates tested:
```text
Delta_m(k_i) <= 0 on the whole child,
i=1,2,3,4, m=1,...,5.
```
Result:
```text
hurwitz_empty_child_count = 0
```
No tested determinant had all Bernstein coefficients nonpositive on any child.
The most relevant determinant, `k2,Delta4`, had the following exact patterns:
```text
80 children: negative/zero/positive = 234/0/9
10 children: negative/zero/positive = 234/1/8
```
The 10 children with one zero coefficient are precisely the rows whose two
complement bands are both `Hi0`; the zero is an auxiliary all-high alpha
boundary coefficient, not a raw strict-exterior certificate.

Aggregate determinant blockers to whole-box Hurwitz positivity:
```text
k1 Delta1: 54,  k1 Delta2: 54,  k1 Delta3: 54,
k1 Delta4: 81,  k1 Delta5: 90,
k2 Delta2: 54,  k2 Delta3: 90,  k2 Delta4: 90,  k2 Delta5: 90,
k3 Delta3: 54,  k3 Delta4: 90,  k3 Delta5: 90,
k4 Delta1: 54,  k4 Delta2: 81,  k4 Delta3: 81,
k4 Delta4: 81,  k4 Delta5: 90.
```
These are certificate-format blockers to whole-box Hurwitz positivity; they
are not target obstructions.

### Selector Ledger
Selector order was exactly the requested order.

1. Fixed selector:
   ```text
   b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
   ```
   It was tested first on every child.
   Result:
   ```text
   fixed_selector_first_test_passed = 0 for all 90 children.
   ```
   The compactified frequency replay used the same 9 slabs as the prior fixed
   selector sidecars:
   ```text
   [0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
   [7/16,15/32], [15/32,31/64], [31/64,1/2],
   [1/2,3/4], [3/4,1].
   ```
   Each child test contained `4*32*9*6=6912` exact Bernstein coefficients.
   Every child had at least one nonpositive coefficient, and in fact every
   child had negative coefficients.

2. Rank-114 algebraic selector:
   ```text
   b_alpha(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125,
   ```
   with
   ```text
   beta =
   2798692856480693/6402452008000
   - 19097863311121929/8003065010000 alpha
   - 67325352553869/400153250500 alpha^2
   - 6355211671371/500191563125 alpha^3.
   ```
   It was tested only over `Q(alpha)`, with the exact selector field and source
   checksum recorded below.
   Result:
   ```text
   rank114_selector_tested = 1 for all 90 children
   rank114_selector_used = 0 for all 90 children
   ```
   The replay used the rank-114 vertex slabs:
   ```text
   k1: 5 slabs, k2: 28 slabs, k3: 8 slabs, k4: 8 slabs.
   ```
   Each child test contained `32*6*(5+28+8+8)=9408` exact Bernstein
   coefficients. Every child had at least one nonpositive coefficient, and
   every child had negative coefficients.

Endpoint and infinity status:
- For both selectors, `u=0` and `u=1` were included in the exact slab
  Bernstein checks.
- For rows with strict slot `5`, some first bad coefficients are zero at the
  auxiliary closed face `h5=U5=3/4`; these zeros are not raw strict ownership.
  The same rows also have negative Bernstein coefficients, so this is still a
  selector failure, not only an endpoint-boundary bookkeeping issue.
- The infinity coefficient has `b0=1` for both selectors, but all-frequency
  positivity fails before either selector can be accepted.

### Child Ledger
Legend:
```text
SE0 = selected-empty tests completed; no selected-empty certificate.
HE0 = Hurwitz-empty tests completed; no Hurwitz-empty certificate.
F0  = fixed (s+1)^5 tested first; exact frequency certificate failed.
A0  = rank-114 algebraic selector tested over Q(alpha); exact frequency
      certificate failed.
P+1 = pending_alpha_exterior_cell_count_delta +1.
```
Every row has
```text
certified_strict_exterior_cell_count_delta = 0
empty_strict_exterior_cell_count_delta = 0
global_46_leaf_full_certified_delta = 0
```

| child id | semialgebraic pattern and normalization | selected | Hurwitz | frequency / selector / endpoints / infinity | overlap and checksum delta |
|---|---|---|---|---|---|
| `AX_123__StrictStrictStrictLoLo` | expand `Strict,Strict,Strict,Lo,Lo` by the definitions above | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | auxiliary strict and band faces by priority; `P+1` |
| `AX_123__StrictStrictStrictLoMid` | expand `Strict,Strict,Strict,Lo,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_123__StrictStrictStrictLoHi0` | expand `Strict,Strict,Strict,Lo,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_123__StrictStrictStrictMidLo` | expand `Strict,Strict,Strict,Mid,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_123__StrictStrictStrictMidMid` | expand `Strict,Strict,Strict,Mid,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_123__StrictStrictStrictMidHi0` | expand `Strict,Strict,Strict,Mid,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_123__StrictStrictStrictHi0Lo` | expand `Strict,Strict,Strict,Hi0,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_123__StrictStrictStrictHi0Mid` | expand `Strict,Strict,Strict,Hi0,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_123__StrictStrictStrictHi0Hi0` | expand `Strict,Strict,Strict,Hi0,Hi0` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high alpha corner auxiliary; `P+1` |
| `AX_124__StrictStrictLoStrictLo` | expand `Strict,Strict,Lo,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictLoStrictMid` | expand `Strict,Strict,Lo,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictLoStrictHi0` | expand `Strict,Strict,Lo,Strict,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictMidStrictLo` | expand `Strict,Strict,Mid,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictMidStrictMid` | expand `Strict,Strict,Mid,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictMidStrictHi0` | expand `Strict,Strict,Mid,Strict,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictHi0StrictLo` | expand `Strict,Strict,Hi0,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictHi0StrictMid` | expand `Strict,Strict,Hi0,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_124__StrictStrictHi0StrictHi0` | expand `Strict,Strict,Hi0,Strict,Hi0` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high alpha corner auxiliary; `P+1` |
| `AX_125__StrictStrictLoLoStrict` | expand `Strict,Strict,Lo,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictLoMidStrict` | expand `Strict,Strict,Lo,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictLoHi0Strict` | expand `Strict,Strict,Lo,Hi0,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictMidLoStrict` | expand `Strict,Strict,Mid,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictMidMidStrict` | expand `Strict,Strict,Mid,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictMidHi0Strict` | expand `Strict,Strict,Mid,Hi0,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictHi0LoStrict` | expand `Strict,Strict,Hi0,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictHi0MidStrict` | expand `Strict,Strict,Hi0,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_125__StrictStrictHi0Hi0Strict` | expand `Strict,Strict,Hi0,Hi0,Strict` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high and `h5=U5` faces auxiliary; `P+1` |
| `AX_134__StrictLoStrictStrictLo` | expand `Strict,Lo,Strict,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictLoStrictStrictMid` | expand `Strict,Lo,Strict,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictLoStrictStrictHi0` | expand `Strict,Lo,Strict,Strict,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictMidStrictStrictLo` | expand `Strict,Mid,Strict,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictMidStrictStrictMid` | expand `Strict,Mid,Strict,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictMidStrictStrictHi0` | expand `Strict,Mid,Strict,Strict,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictHi0StrictStrictLo` | expand `Strict,Hi0,Strict,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictHi0StrictStrictMid` | expand `Strict,Hi0,Strict,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_134__StrictHi0StrictStrictHi0` | expand `Strict,Hi0,Strict,Strict,Hi0` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high alpha corner auxiliary; `P+1` |
| `AX_135__StrictLoStrictLoStrict` | expand `Strict,Lo,Strict,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictLoStrictMidStrict` | expand `Strict,Lo,Strict,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictLoStrictHi0Strict` | expand `Strict,Lo,Strict,Hi0,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictMidStrictLoStrict` | expand `Strict,Mid,Strict,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictMidStrictMidStrict` | expand `Strict,Mid,Strict,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictMidStrictHi0Strict` | expand `Strict,Mid,Strict,Hi0,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictHi0StrictLoStrict` | expand `Strict,Hi0,Strict,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictHi0StrictMidStrict` | expand `Strict,Hi0,Strict,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_135__StrictHi0StrictHi0Strict` | expand `Strict,Hi0,Strict,Hi0,Strict` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high and `h5=U5` faces auxiliary; `P+1` |
| `AX_145__StrictLoLoStrictStrict` | expand `Strict,Lo,Lo,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictLoMidStrictStrict` | expand `Strict,Lo,Mid,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictLoHi0StrictStrict` | expand `Strict,Lo,Hi0,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictMidLoStrictStrict` | expand `Strict,Mid,Lo,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictMidMidStrictStrict` | expand `Strict,Mid,Mid,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictMidHi0StrictStrict` | expand `Strict,Mid,Hi0,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictHi0LoStrictStrict` | expand `Strict,Hi0,Lo,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictHi0MidStrictStrict` | expand `Strict,Hi0,Mid,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_145__StrictHi0Hi0StrictStrict` | expand `Strict,Hi0,Hi0,Strict,Strict` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high and `h5=U5` faces auxiliary; `P+1` |
| `AX_234__LoStrictStrictStrictLo` | expand `Lo,Strict,Strict,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__LoStrictStrictStrictMid` | expand `Lo,Strict,Strict,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__LoStrictStrictStrictHi0` | expand `Lo,Strict,Strict,Strict,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__MidStrictStrictStrictLo` | expand `Mid,Strict,Strict,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__MidStrictStrictStrictMid` | expand `Mid,Strict,Strict,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__MidStrictStrictStrictHi0` | expand `Mid,Strict,Strict,Strict,Hi0` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__Hi0StrictStrictStrictLo` | expand `Hi0,Strict,Strict,Strict,Lo` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__Hi0StrictStrictStrictMid` | expand `Hi0,Strict,Strict,Strict,Mid` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | priority faces only; `P+1` |
| `AX_234__Hi0StrictStrictStrictHi0` | expand `Hi0,Strict,Strict,Strict,Hi0` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high alpha corner auxiliary; `P+1` |
| `AX_235__LoStrictStrictLoStrict` | expand `Lo,Strict,Strict,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__LoStrictStrictMidStrict` | expand `Lo,Strict,Strict,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__LoStrictStrictHi0Strict` | expand `Lo,Strict,Strict,Hi0,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__MidStrictStrictLoStrict` | expand `Mid,Strict,Strict,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__MidStrictStrictMidStrict` | expand `Mid,Strict,Strict,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__MidStrictStrictHi0Strict` | expand `Mid,Strict,Strict,Hi0,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__Hi0StrictStrictLoStrict` | expand `Hi0,Strict,Strict,Lo,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__Hi0StrictStrictMidStrict` | expand `Hi0,Strict,Strict,Mid,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_235__Hi0StrictStrictHi0Strict` | expand `Hi0,Strict,Strict,Hi0,Strict` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high and `h5=U5` faces auxiliary; `P+1` |
| `AX_245__LoStrictLoStrictStrict` | expand `Lo,Strict,Lo,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__LoStrictMidStrictStrict` | expand `Lo,Strict,Mid,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__LoStrictHi0StrictStrict` | expand `Lo,Strict,Hi0,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__MidStrictLoStrictStrict` | expand `Mid,Strict,Lo,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__MidStrictMidStrictStrict` | expand `Mid,Strict,Mid,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__MidStrictHi0StrictStrict` | expand `Mid,Strict,Hi0,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__Hi0StrictLoStrictStrict` | expand `Hi0,Strict,Lo,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__Hi0StrictMidStrictStrict` | expand `Hi0,Strict,Mid,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_245__Hi0StrictHi0StrictStrict` | expand `Hi0,Strict,Hi0,Strict,Strict` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high and `h5=U5` faces auxiliary; `P+1` |
| `AX_345__LoLoStrictStrictStrict` | expand `Lo,Lo,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__LoMidStrictStrictStrict` | expand `Lo,Mid,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__LoHi0StrictStrictStrict` | expand `Lo,Hi0,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__MidLoStrictStrictStrict` | expand `Mid,Lo,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__MidMidStrictStrictStrict` | expand `Mid,Mid,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__MidHi0StrictStrictStrict` | expand `Mid,Hi0,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__Hi0LoStrictStrictStrict` | expand `Hi0,Lo,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__Hi0MidStrictStrictStrict` | expand `Hi0,Mid,Strict,Strict,Strict` | `SE0` | `HE0` | `F0`, then `A0`; endpoints and infinity included | strict `h5=U5` face auxiliary; `P+1` |
| `AX_345__Hi0Hi0StrictStrictStrict` | expand `Hi0,Hi0,Strict,Strict,Strict` | `SE0` | `HE0`; `k2Delta4` has one auxiliary zero | `F0`, then `A0`; endpoints and infinity included | all-high and `h5=U5` faces auxiliary; `P+1` |

Source artifact checksums:
```text
acdc5852b16057074b7b05a2514b0780422e80d34160a9d203b232813b633a8e  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
d4965d302ed17536ccd9c8663233e04f22ac620a011a6da3e0d8faeb874503aa  routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md
4a4ae12b8e922596f25b9b3d8cf0b68b5dbc3c0170c2348ff8eac35ee3034c86  routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md
337fde7dcf7d1e48141ecd2acf635fcb80742e92497af223aadf36f4a4176e99  routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726  routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
```

Machine-readable summary:
```text
packet_id: routh_bnd24_alpha_exterior_strict_masks_refined_size3_1
rank_or_sidecar: 335
local_chart: r=1/4 selected BND_(2,4) alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
coefficient_field: Q(alpha)
cell_layer: strict_exterior
strict_masks_processed: AX_123,AX_124,AX_125,AX_134,AX_135,AX_145,AX_234,AX_235,AX_245,AX_345
refined_child_cells_expected_this_packet: 90
refined_child_cells_processed_this_packet: 90
selected_leaf_empty_count_delta: 0
hurwitz_empty_count_delta: 0
fixed_selector_tested_count: 90
fixed_selector_first_test_passed_count: 0
rank114_selector_tested_count: 90
rank114_selector_used_count: 0
adaptive_selector_count: 0
frequency_certificate_status: failed for both allowed selectors on all 90 children
frequency_slab_count_fixed: 9 per vertex
frequency_slab_count_rank114: k1:5,k2:28,k3:8,k4:8
t0_endpoint_status: included in exact slab replay; no accepted selector
infinity_status: b0=1 for both selectors; no accepted selector
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
pending_alpha_exterior_cell_count_delta: 90
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  SIZE3_REFINED_STRICT_ALPHA_EXTERIOR_BATCH_PROCESSED
  SELECTED_EMPTY_CHILDREN = 0
  HURWITZ_EMPTY_CHILDREN = 0
  FIXED_SELECTOR_CERTIFIED_CHILDREN = 0
  RANK114_SELECTOR_CERTIFIED_CHILDREN = 0
  PENDING_CHILDREN = 90
  ```
- Mathematical claim supported:
  - The assigned rank-335 universe has exactly 90 refined size-3 strict
    alpha-exterior children, and all 90 were processed.
  - None of the 90 children is emptied by the selected-leaf whole-child tests.
  - None of the 90 children is emptied by the Hurwitz whole-child determinant
    tests.
  - The two permitted selectors, `(s+1)^5` and the rank-114 algebraic
    selector in `Q(alpha)`, do not provide a full-child exact frequency
    certificate for any of the 90 children.
- Remaining proof obligations:
  - All 90 assigned children remain pending local alpha-exterior cells.
  - A later owner needs either a finer semialgebraic subdivision, a different
    exact selector policy, or adaptive exact `P^5` selectors with full
    selected/Hurwitz/frequency/endpoint/infinity ledgers.
  - Because the current task restricted selector use to fixed `(s+1)^5` and
    the rank-114 algebraic selector, no adaptive selector was searched here.
  - Full alpha-exterior closure, full top-level `BND_(2,4)`, off-chart work,
    the global 46-leaf atlas, theorem proof, counterexample, obstruction, and
    branch exhaustion remain open.
- Precise blocker:
  ```text
  blocker_type: allowed-selector-exhausted-on-size3-refined-children
  blocked_cells: all 90 rows in the child ledger
  failed_allowed_selectors: (s+1)^5, rank-114 b_alpha over Q(alpha)
  next_owner: Computation Auditor for finer subdivision or adaptive exact
              selector certificates if authorized; otherwise Regulator to
              reclassify the strict alpha-exterior route policy.
  ```

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md
