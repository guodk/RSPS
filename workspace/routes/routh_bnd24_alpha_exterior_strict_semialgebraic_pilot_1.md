# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: the 780 pending refined strict-alpha-exterior children recorded
  in the size-4, size-3, size-2, and size-1 sidecars.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` pilot computations described below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, existing route certificate,
or other sidecar output was edited.

Selected source checksums:

```text
74cb77dac5597017df0b5e09194c0a4852554755004c07e66326eeb7aa0b7461  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
366973580f67e0c781a02141cd163d7f906b9c887f7a82bfa9cba62b0f88e173  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md
```

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  coefficient_field = Q(alpha)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Child ids:
  ```text
  AX_J__B1B2B3B4B5
  J nonempty, |J|=1,2,3,4
  Bj=Strict for j in J
  Bj in {Lo,Mid,Hi0} for j notin J
  ```
  The all-strict coarse mask `AX_12345` was already locally Hurwitz-empty in
  `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`, so it is not
  part of the 780 pending refined children.
- Raw child semantics:
  ```text
  Strict_j: alpha < h_j < U_j
  Lo_j:     0 <= h_j <= H
  Mid_j:    H <= h_j <= G
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates
  ```
- Selected `BND_(2,4)` predicates:
  ```text
  Delta_0=1
  S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i)
  S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0
  S_24 <= 0
  ```
- Boundary cases:
  - Strict lower faces `h_j=alpha` are auxiliary and assigned to smaller
    strict masks or to alpha-boundary bookkeeping.
  - Strict upper faces `h_j=U_j` are auxiliary coefficient/Hurwitz-boundary
    faces. They are not raw strict-exterior points.
  - The all-high alpha point remains the excluded Hurwitz boundary point from
    prior packets.

## Exhaustiveness
- Argument:
  - This is a pilot, not a closure packet. It does not attempt all-frequency
    or emptiness certificates for all 780 children.
  - The exact cheap scan did enumerate all 780 child ids once at a deterministic
    rational/algebraic-nearby diagnostic point, but that scan is only
    representative evidence about nonemptiness and selector behavior at one
    point per child.
  - The representative table below records exact selected/Hurwitz predicate
    margins for eight child points and one exact rank-114 selector failure
    witness.
- Symmetry or quotient reductions: NONE.
- Missing cases:
  - All 780 pending refined children remain pending as cells.
  - No child is certified positive or empty by this pilot.
  - No CAD/QE, Positivstellensatz/SOS, or full adaptive Bernstein certificate
    is supplied here.

## Evidence

### Exact Method
The pilot used `uv run python -B -` with Python standard-library
`fractions.Fraction`. No persistent scratch script was written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)=Q[h]/(P(h))`, reducing by

```text
alpha^4 =
11975/256 - (251440/256)alpha
           - (65696/256)alpha^2
           - (4608/256)alpha^3.
```

Signs were certified by exact rational interval evaluation on
`(4817457/102400000,12043643/256000000)`, with bisection using the monotone
polynomial `P`. Zero was accepted only for the exact zero representative.

The diagnostic frequency grid was

```text
u in {0,1/16,1/8,1/4,5/16,3/8,7/16,15/32,31/64,
      1/2,3/4,7/8,15/16},
t = u/(1-u).
```

This grid is not an all-frequency certificate. It is used only to find exact
selector failures or to record that no failure was found in the pilot grid.

### CAD/QE Tooling Check
The local shell returned no executable for:

```text
sage
qepcad
redlog
Singular
```

Therefore an exact CAD/QE pilot was not locally runnable in this environment.
This is a tooling blocker only, not a mathematical obstruction.

### Deterministic 780-Child Sample Scan
For each child, the diagnostic point was:

```text
Strict_j -> 941/20000
Lo_j     -> 0
Mid_j    -> H
Hi0_j    -> G
```

Since

```text
941/20000 > 12043643/256000000 > alpha,
```

every `Strict` coordinate is inside the raw strict interval. The scan checked
the selected predicates and Hurwitz predicates exactly at this one point per
child. Counts by strict-mask size:

| mask size | children | selected and Hurwitz at diagnostic point |
|---:|---:|---:|
| 4 | 15 | 10 |
| 3 | 90 | 80 |
| 2 | 270 | 255 |
| 1 | 405 | 347 |
| total | 780 | 692 |

For all 692 selected/Hurwitz diagnostic points, the fixed selector `(s+1)^5`
had no nonpositive value on the frequency grid above. For the same 692 points,
the rank-114 algebraic selector had no grid failure except the explicit
`AX_5` witness recorded below.

Interpretation:
- These exact points prove that many pending children are not empty under the
  accepted selected/Hurwitz semialgebraic predicates.
- The scan gives no all-frequency positivity certificate.
- Whole-box empty certificates should not be the next primary route for these
  representative near-alpha portions; the positive-certificate or
  semialgebraic-subset route is more plausible.

### Representative Checks
For each row, `minSpos` is the minimum of the eight required strict selected
predicates, `S24` is the selected nonpositive predicate, and `minHurwitzOrCoeff`
is the minimum over the vertex coefficient and `Delta_1,...,Delta_4` checks
used in the pilot. All entries are exact rational values.

| child id | sample `h` | `minSpos` | `S24` | `minHurwitzOrCoeff` | result |
|---|---|---:|---:|---:|---|
| `AX_1234__StrictStrictStrictStrictLo` | `(941/20000,941/20000,941/20000,941/20000,0)` | `64059/10000` | `-511241871186899/16000000000000` | `3/4` | selected/Hurwitz sample; no selector grid failure |
| `AX_1234__StrictStrictStrictStrictHi0` | `(941/20000,941/20000,941/20000,941/20000,G)` | `64059/10000` | `-10795249506036472466461/204800000000000000000` | `-1460509584772466461/409600000000000000000` | selected but not Hurwitz at this sample |
| `AX_123__StrictStrictStrictLoHi0` | `(941/20000,941/20000,941/20000,0,G)` | `64059/10000` | `-7574330950989623206461/204800000000000000000` | `71982543/102400000` | selected/Hurwitz sample; no selector grid failure |
| `AX_12__StrictStrictLoLoLo` | `(1/20,1/20,0,0,0)` | `32/5` | `-83/1600` | `3/4` | selected/Hurwitz sample; no selector grid failure |
| `AX_1__StrictLoLoLoLo` | `(1/10,0,0,0,0)` | `63/10` | `-303/128` | `3/4` | selected/Hurwitz sample; no selector grid failure |
| `AX_5__LoLoLoLoStrict` | `(0,0,0,0,1/10)` | `13/2` | `-32039/3200` | `13/20` | selected/Hurwitz sample; rank-114 selector fails |
| `AX_45__LoLoLoStrictStrict` | `(0,0,0,1/20,1/20)` | `13/2` | `-363/100` | `7/10` | selected/Hurwitz sample; no selector grid failure |
| `AX_35__LoLoStrictLoStrict` | `(0,0,1/20,0,1/20)` | `13/2` | `-22553/3200` | `7/10` | selected/Hurwitz sample; no selector grid failure |

For `AX_5__LoLoLoLoStrict`, with `h=(0,0,0,0,1/10)`, the rank-114 algebraic
selector

```text
b_alpha(s)=s^5+255s^4+1000s^3+1000s^2+beta s+963/125
```

fails at vertex `k3` and `u=1/16`, equivalently `t=1/15`. The exact
`Q(alpha)` value is

```text
16634204646206851153/777897918972000000
- 5578698071659950149/12004597515000000 alpha
- 58999450621373867/1800689627250000 alpha^2
- 5569283828011453/2250862034062500 alpha^3 < 0.
```

Exact interval evaluation on the isolating interval gave the negative bounds

```text
[-562733084760815560096216278488689555034317/
  1019606360354979840000000000000000000000000,
 -36014857801582268220776061130546941068383/
  65254807062718709760000000000000000000000].
```

This is a genuine failure of the rank-114 selector on a raw selected/Hurwitz
sample point, not only a closed-box Bernstein boundary artifact. It is local
selector evidence only; it is not no-common-`P^5` evidence.

### Open-Face Diagnostic
The sidecars record many first failures on the closed face `h_5=U_5=3/4`.
For `k1` and `k4`,

```text
a_5 = 3/4-h_5,
F_SPR5(0)=a_5 b_5.
```

Both tested selectors have `b_5>0`, so the endpoint zero at `u=0` on
`h_5=U_5` is removable on the raw open face `h_5<U_5`. However, the
`AX_5` witness above shows that open-face handling alone cannot rescue the
rank-114 selector on every singleton-5 child: it is negative at an interior
raw point and positive frequency `t=1/15`.

### Strict-Direction Grid
On four representative patterns, the selected/Hurwitz status was checked as
the strict coordinates moved away from alpha:

| pattern | selected/Hurwitz for listed strict values |
|---|---|
| `AX_1234__StrictStrictStrictStrictLo` | true at `941/20000`, `471/10000`, `1/20`; Hurwitz fails by `1/16` |
| `AX_123__StrictStrictStrictLoHi0` | true at `941/20000`, `471/10000`, `1/20`; Hurwitz fails by `1/16` |
| `AX_12__StrictStrictLoLoLo` | true at `1/20`, `1/16`, `1/10`; Hurwitz fails by `1/8` |
| `AX_1__StrictLoLoLoLo` | true at `1/10`, `1/8`; Hurwitz fails by `1/4` |

This suggests an adaptive strict-coordinate subdivision can prune large upper
collars by Hurwitz failure, but the required split depth is mask-dependent and
larger for singleton masks.

### Scalability Estimate
- The deterministic 780-point exact scan completed at pilot scale and is cheap
  enough to rerun.
- A naive in-memory exact tensor-Bernstein subdivision prototype over
  `Q(alpha)` was tried on five representative cells at depth six. It did not
  finish within the pilot window and was terminated. This non-result is not
  mathematical evidence; it is an implementation warning.
- Expected viable next implementation:
  - cache transformed Bernstein data per predicate and child band;
  - split strict coordinates first;
  - prune by selected/Hurwitz emptiness before all-frequency checks;
  - treat `h_j=U_j` open faces with explicit factor ledgers;
  - use rank-114 selector only where not refuted by exact sample witnesses;
  - allow a new selector for singleton-5 descendants, since `b_alpha` is
    already refuted there.

## Conclusion Mapping
- Computation result:
  ```text
  REPRESENTATIVE_SEMIALGEBRAIC_PILOT_COMPLETE
  CAD_QE_LOCAL_TOOLING_UNAVAILABLE
  692_OF_780_CANONICAL_POINTS_SELECTED_HURWITZ
  RANK114_SELECTOR_REFUTED_ON_AX_5_SAMPLE
  NO_CHILD_CERTIFIED_OR_EMPTIED
  ```
- Mathematical claim supported:
  - Several representative pending children have exact raw selected/Hurwitz
    points, so they cannot be closed by an emptiness certificate that covers
    those points.
  - The rank-114 algebraic selector cannot be the sole selector for all 780
    children, because it fails at an exact selected/Hurwitz point in
    `AX_5__LoLoLoLoStrict`.
  - Open-face handling removes some endpoint-zero artifacts at `h_5=U_5`, but
    it is not sufficient as a universal fix for the rank-114 selector.
- Remaining proof obligations:
  - No all-frequency certificate is supplied for any child.
  - No full selected/Hurwitz semialgebraic emptiness certificate is supplied
    for any child.
  - The full 780-cell alpha-exterior layer, full top-level `BND_(2,4)`, other
    atlas leaves, final theorem proof, counterexample, obstruction, and branch
    exhaustion remain outside this pilot.
- Precise next-owner instructions:
  - Next Computation Auditor should run a stronger cached Bernstein subdivision
    on a small batch first:
    `AX_1234__StrictStrictStrictStrictLo`,
    `AX_123__StrictStrictStrictLoHi0`,
    `AX_12__StrictStrictLoLoLo`,
    and `AX_1__StrictLoLoLoLo`.
  - Use stopping rules: selected-empty, Hurwitz-empty, fixed-selector positive
    certificate, then permitted adaptive/new-selector certificate. Do not use
    the rank-114 selector alone on descendants of `AX_5__LoLoLoLoStrict`.
  - If CAD/QE is desired, route to an environment with exact CAD tooling or
    produce projection/sign-invariant cell data explicitly; this workspace
    currently lacks the required executables.
  - If singleton masks remain hard after strict-coordinate pruning, route to
    Regulator/Synthesis for authorization of adaptive selectors rather than
    repeating the failed fixed/rank-114 whole-box format.

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md
