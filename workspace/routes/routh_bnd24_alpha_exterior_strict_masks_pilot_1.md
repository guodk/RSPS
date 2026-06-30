# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md`

The requested workspace path `memory.md` is absent under
`/home/gdk/guodk/RSPR/workspace`; the project memory file above was read
instead.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `sketch/routh_bnd24_alpha_exterior_plan_1.md`, restricted to
  the strict-exterior masks `AX_J`
- Computation artifacts:
  `routes/computation_spr5_encoding_1.md`,
  `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`,
  `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`,
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md`,
  and the exact non-persistent replay described below
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, existing route certificate,
or sidecar output was edited.

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  coefficient field = Q(alpha)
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
- Strict masks:
  ```text
  J is a nonempty subset of {1,2,3,4,5}

  AX_J raw:
    alpha < h_j < U_j for j in J
    0 <= h_j <= alpha for j notin J
    selected BND_(2,4), four accepted vertices Hurwitz

  AX_J closed box:
    alpha <= h_j <= U_j for j in J
    0 <= h_j <= alpha for j notin J
  ```
- Normalized variables:
  ```text
  h_j = alpha + (U_j-alpha)x_j, 0<=x_j<=1, for j in J
  h_j = alpha x_j,               0<=x_j<=1, for j notin J
  ```
- Finite Hurwitz-empty bound ledger:

  | bound cell | exact upper bound | Hurwitz-empty reason |
  |---|---:|---|
  | `OUT_1` | `h1>=U1=15/4` | `a1(k1)=a1(k4)=15/4-h1<=0` |
  | `OUT_2` | `h2>=U2=15/2` | `a2(k2)=a2(k4)=15/2-h2<=0` |
  | `OUT_3` | `h3>=U3=15/2` | `a3(k2)=a3(k3)=15/2-h3<=0` |
  | `OUT_4` | `h4>=U4=15/4` | `a4(k1)=a4(k3)=15/4-h4<=0` |
  | `OUT_5` | `h5>=U5=3/4` | `a5(k1)=a5(k4)=3/4-h5<=0` |

  A Hurwitz polynomial has all coefficients strictly positive, so every
  `OUT_m` cell is locally Hurwitz-empty. The faces `h_m=U_m` are
  Hurwitz-boundary faces, not strict certificate interiors.

- Boundary cases:
  - Every closed `AX_J` contains auxiliary faces with some strict slot lowered
    to `h_j=alpha`; these faces are assigned by rank 329 to smaller strict
    masks or to the alpha-boundary layer.
  - The all-high alpha point `h1=...=h5=alpha` is an auxiliary face of every
    closed `AX_J`. Rank 114 records `k2,Delta4=-P(alpha)/256=0` there.
  - No certificate below claims full alpha-boundary closure, full top-level
    `BND_(2,4)`, an atlas closure, a theorem, a counterexample, an obstruction,
    or branch exhaustion.

## Exhaustiveness
- Argument:
  - The finite strict-mask universe has exactly the 31 nonempty subsets
    `J subset {1,2,3,4,5}`.
  - The masks were processed in the rank-329 priority order:
    `|J|=5`, then `|J|=4`, down to `|J|=1`, lexicographically within each
    size.
  - For each coarse closed mask, the replay formed the exact normalized
    `Q(alpha)` polynomials for the selected-leaf predicates and the Hurwitz
    determinants, then converted them to tensor Bernstein form on
    `[0,1]^5`.
  - The pilot only accepts a coarse empty certificate when the relevant
    Bernstein signs give a whole-box sign certificate. Mixed Bernstein signs
    are recorded as subdivision blockers, not as mathematical sign failure.
- Symmetry or quotient reductions: NONE. All 31 masks were tested directly.
- Missing cases:
  - The 30 nonempty coarse masks other than `AX_12345` require the rank-329
    complement-band subdivision before a strict-exterior certificate can be
    attempted.
  - No positive `P^5` selector certificate is accepted for those 30 masks in
    this pilot, because the coarse selected/Hurwitz ledgers are not
    certificate-ready.
  - Fixed selector `(s+1)^5` and the rank-114 algebraic selector remain the
    only allowed selector candidates for the next computation owner unless a
    later specialist changes the route.

## Evidence

### Exact Replay Method
The replay used `uv run python -B -` with only Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

All algebraic coefficients were represented as cubic representatives in
`Q(alpha)=Q[h]/(P(h))`, using

```text
alpha^4 =
11975/256 - (251440/256)alpha - (65696/256)alpha^2 - (4608/256)alpha^3.
```

Signs of algebraic coefficients were certified by exact interval evaluation on
the isolating interval
`(4817457/102400000,12043643/256000000)`, with rational bisection refinement
when needed. No floating solver, numerical root list, SDP status, or sampled
plot was used as certificate evidence.

The tested Hurwitz determinants were the exact fifth-order determinants from
`routes/computation_spr5_encoding_1.md`:

```text
Delta1 = a1
Delta2 = a1 a2 - a3
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5
Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
         - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2
Delta5 = a5 Delta4
```

### Coarse Mask Results
The table gives exact tensor-Bernstein sign counts in the order
`negative / zero / positive`. The `S-blockers` column counts how many of the
eight required positive selected-leaf predicates
`S_11,...,S_15,S_21,S_22,S_23` had at least one nonpositive Bernstein
coefficient on the coarse closed box. The `H-blockers` column counts how many
of the sixteen tested Hurwitz determinants `Delta1,...,Delta4` for
`k1,...,k4` had at least one nonpositive Bernstein coefficient on the coarse
closed box. These blockers mean the coarse whole-box certificate format is too
large; they are not target obstructions.

| mask `J` | `k2 Delta4` signs | `S_24` signs | selected-empty test | `S` blockers | `H` blockers | coarse action |
|---|---:|---:|---|---:|---:|---|
| `12345` | `242/1/0` | `243/0/0` | none | 7 | 13 | `hurwitz_empty` by `k2 Delta4<=0` |
| `1234` | `240/1/2` | `243/0/0` | none | 7 | 13 | subdivide |
| `1235` | `240/1/2` | `243/0/0` | none | 7 | 13 | subdivide |
| `1245` | `240/1/2` | `243/0/0` | none | 7 | 12 | subdivide |
| `1345` | `240/1/2` | `243/0/0` | none | 6 | 12 | subdivide |
| `2345` | `240/1/2` | `243/0/0` | none | 4 | 9 | subdivide |
| `123` | `234/1/8` | `243/0/0` | none | 7 | 13 | subdivide |
| `124` | `234/1/8` | `243/0/0` | none | 7 | 12 | subdivide |
| `125` | `234/1/8` | `243/0/0` | none | 7 | 12 | subdivide |
| `134` | `234/1/8` | `243/0/0` | none | 6 | 12 | subdivide |
| `135` | `234/1/8` | `243/0/0` | none | 6 | 12 | subdivide |
| `145` | `234/1/8` | `243/0/0` | none | 6 | 11 | subdivide |
| `234` | `234/1/8` | `243/0/0` | none | 4 | 9 | subdivide |
| `235` | `234/1/8` | `243/0/0` | none | 3 | 8 | subdivide |
| `245` | `234/1/8` | `243/0/0` | none | 4 | 8 | subdivide |
| `345` | `234/1/8` | `243/0/0` | none | 3 | 5 | subdivide |
| `12` | `216/1/26` | `242/0/1` | none | 7 | 12 | subdivide |
| `13` | `216/1/26` | `243/0/0` | none | 6 | 12 | subdivide |
| `14` | `216/1/26` | `242/0/1` | none | 6 | 11 | subdivide |
| `15` | `216/1/26` | `243/0/0` | none | 6 | 11 | subdivide |
| `23` | `216/1/26` | `242/0/1` | none | 2 | 8 | subdivide |
| `24` | `216/1/26` | `242/0/1` | none | 4 | 8 | subdivide |
| `25` | `216/1/26` | `243/0/0` | none | 3 | 7 | subdivide |
| `34` | `216/1/26` | `242/0/1` | none | 3 | 5 | subdivide |
| `35` | `216/1/26` | `243/0/0` | none | 2 | 4 | subdivide |
| `45` | `216/1/26` | `243/0/0` | none | 3 | 4 | subdivide |
| `1` | `162/1/80` | `233/0/10` | none | 6 | 10 | subdivide |
| `2` | `162/1/80` | `229/0/14` | none | 2 | 7 | subdivide |
| `3` | `162/1/80` | `233/0/10` | none | 1 | 4 | subdivide |
| `4` | `162/1/80` | `230/0/13` | none | 3 | 4 | subdivide |
| `5` | `162/1/80` | `238/0/5` | none | 1 | 2 | subdivide |

Consequences:
- `AX_12345` is locally Hurwitz-empty in the raw strict exterior. All tensor
  Bernstein coefficients of `k2,Delta4` are nonpositive on the closed box
  `alpha<=h_j<=U_j`, with the only zero at the auxiliary all-high alpha
  boundary coefficient. On the raw strict mask `alpha<h_j<U_j` for all five
  coordinates, at least one negative Bernstein weight is active, hence
  `k2,Delta4<0`.
- No other coarse `AX_J` has a whole-box selected-leaf empty certificate from
  the tested `S` predicates.
- No other coarse `AX_J` has a whole-box Hurwitz-empty certificate from the
  tested determinants.
- The fixed selector `(s+1)^5` and the rank-114 algebraic selector were not
  accepted as positive certificates on any nonempty coarse mask. For the 30
  remaining masks, the prerequisite selected/Hurwitz coarse ledgers are
  blocked by the sign table above. This is a certificate-format blocker, not a
  selector refutation and not no-common-`P^5` evidence.

### Restartable Subdivision Table
For every pending coarse mask, use the rank-329 complement-band refinement:

```text
Lo_j:  0 <= h_j <= H
Mid_j: H <= h_j <= G
Hi0_j: G <= h_j <= alpha
```

In normalized complement variables `h_j=alpha x_j`, these are exactly

```text
Lo_j:  0 <= x_j <= H/alpha
Mid_j: H/alpha <= x_j <= G/alpha
Hi0_j: G/alpha <= x_j <= 1
```

with

```text
1/alpha =
(251440 + 65696 alpha + 4608 alpha^2 + 256 alpha^3)/11975.
```

The restartable child id is always
`AX_J__B1B2B3B4B5`, where `Bj=Strict` for `j in J` and
`Bj in {Lo,Mid,Hi0}` for `j notin J`.

| coarse mask | restart child ids | child count | tested predicates to replay |
|---|---|---:|---|
| `AX_1234` | `AX_1234__StrictStrictStrictStrict{Lo,Mid,Hi0}` | 3 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_1235` | `AX_1235__StrictStrictStrict{Lo,Mid,Hi0}Strict` | 3 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_1245` | `AX_1245__StrictStrict{Lo,Mid,Hi0}StrictStrict` | 3 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_1345` | `AX_1345__Strict{Lo,Mid,Hi0}StrictStrictStrict` | 3 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_2345` | `AX_2345__{Lo,Mid,Hi0}StrictStrictStrictStrict` | 3 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_123` | `AX_123__StrictStrictStrictB4B5`, `B4,B5 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_124` | `AX_124__StrictStrictB3StrictB5`, `B3,B5 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_125` | `AX_125__StrictStrictB3B4Strict`, `B3,B4 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_134` | `AX_134__StrictB2StrictStrictB5`, `B2,B5 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_135` | `AX_135__StrictB2StrictB4Strict`, `B2,B4 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_145` | `AX_145__StrictB2B3StrictStrict`, `B2,B3 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_234` | `AX_234__B1StrictStrictStrictB5`, `B1,B5 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_235` | `AX_235__B1StrictStrictB4Strict`, `B1,B4 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_245` | `AX_245__B1StrictB3StrictStrict`, `B1,B3 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_345` | `AX_345__B1B2StrictStrictStrict`, `B1,B2 in {Lo,Mid,Hi0}` | 9 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_12` | `AX_12__StrictStrictB3B4B5`, `B3,B4,B5 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_13` | `AX_13__StrictB2StrictB4B5`, `B2,B4,B5 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_14` | `AX_14__StrictB2B3StrictB5`, `B2,B3,B5 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_15` | `AX_15__StrictB2B3B4Strict`, `B2,B3,B4 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_23` | `AX_23__B1StrictStrictB4B5`, `B1,B4,B5 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_24` | `AX_24__B1StrictB3StrictB5`, `B1,B3,B5 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_25` | `AX_25__B1StrictB3B4Strict`, `B1,B3,B4 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_34` | `AX_34__B1B2StrictStrictB5`, `B1,B2,B5 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_35` | `AX_35__B1B2StrictB4Strict`, `B1,B2,B4 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_45` | `AX_45__B1B2B3StrictStrict`, `B1,B2,B3 in {Lo,Mid,Hi0}` | 27 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_1` | `AX_1__StrictB2B3B4B5`, `B2,B3,B4,B5 in {Lo,Mid,Hi0}` | 81 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_2` | `AX_2__B1StrictB3B4B5`, `B1,B3,B4,B5 in {Lo,Mid,Hi0}` | 81 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_3` | `AX_3__B1B2StrictB4B5`, `B1,B2,B4,B5 in {Lo,Mid,Hi0}` | 81 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_4` | `AX_4__B1B2B3StrictB5`, `B1,B2,B3,B5 in {Lo,Mid,Hi0}` | 81 | selected `S`, Hurwitz `Delta`, then fixed selectors only |
| `AX_5` | `AX_5__B1B2B3B4Strict`, `B1,B2,B3,B4 in {Lo,Mid,Hi0}` | 81 | selected `S`, Hurwitz `Delta`, then fixed selectors only |

Restart checksum:

```text
strict_masks_expected: 31
strict_masks_empty_by_this_pilot: 1
strict_masks_certified_positive_by_this_pilot: 0
strict_masks_subdivision_needed: 30
refined_child_cells_pending: 780
adaptive_selector_count: 0
rank114_selector_used: 0
fixed_selector_certificate_count: 0
local_alpha_exterior_status: partial
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  AX_12345_HURWITZ_EMPTY_BY_K2_DELTA4
  30_COARSE_STRICT_MASKS_REQUIRE_COMPLEMENT_BAND_SUBDIVISION
  ```
- Mathematical claim supported:
  - Within the local `r=1/4`, selected `BND_(2,4)` alpha-exterior chart,
    the raw all-strict mask `AX_12345` has no Hurwitz-open selected
    contribution because `k2,Delta4<0` on its strict interior.
  - The finite `U_m` ledger gives local Hurwitz-empty bookkeeping for all
    `h_m>=U_m` faces.
  - The remaining 30 coarse strict masks are too large for the tested
    whole-box selected-leaf or Hurwitz-empty certificates. The table above is
    restartable for the next Computation Auditor owner.
- Remaining proof obligations:
  - Replay the 780 refined cells `AX_J__B1...B5` listed by pattern above.
  - On each refined cell, test selected-leaf emptiness first, then Hurwitz
    emptiness, especially `k2,Delta4`, then a positive certificate using only
    `(s+1)^5` or the rank-114 algebraic selector unless a later route changes
    the selector policy.
  - If a positive selector is tested, provide fresh exact
    `F_SPR5(t)>0` ledgers over `Q(alpha)` for all four accepted vertices,
    including `t=0`, compactified infinity, overlap, and boundary-face
    ledgers.
  - Alpha-boundary faces, mixed alpha-face harvest, all-large proper alpha
    faces, full top-level `BND_(2,4)`, off-chart regions, the 46-leaf atlas,
    theorem proof, counterexample, obstruction, and branch exhaustion remain
    open.
- Next owner: Computation Auditor, continuing with the refined strict-mask
  children in the priority order inherited from rank 329.

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md
