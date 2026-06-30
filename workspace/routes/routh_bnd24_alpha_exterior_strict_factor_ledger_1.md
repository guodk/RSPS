# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: rank-344 strict alpha-exterior taxonomy and the processed
  rank-343/rank-347 subdivision sidecars named above.
- Computation artifacts: the route packets above and the non-persistent exact
  rational polynomial replays summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator/synthesis artifact, existing route
packet, or non-assigned sidecar was edited.

## Source Checksums

Fresh checksums at this run:

```text
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
aa0432dc7ca1b647e13cf74c1418d7b59e19278d427d33ef4b9561a452356b80  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
d5afe0988754fb7696baf58da947d160206d6f42cec6bdd7399b4d5c6775244a  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md
d8ac7f7120c7be7a0cc3fcee5f93b9496cc4dcee2f4f13dbe272b48aa60766ad  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md
e0344dc7bd75d5bc28f9406c47f5035577d86d6b26b010a89bd357f00cdc9d6b  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md
366973580f67e0c781a02141cd163d7f906b9c887f7a82bfa9cba62b0f88e173  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md
170b324b129eba49226319f164ded6d7d011c66baa05687787b97a31f738d18c  routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
2bd357eaa3a5db982728d2023951caace80226330a9bfe245f11b00e791b05e9  routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
744e02b49e16a1d8fb2849eb54a63c203dc107e0d67f4690ebf8485916e4c86c  routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
ffcc2c63311452023f69d409391c84a7b1fd35e19a3bf2663626a2a160d77b19  routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md
d4ac72234f309d4187fed94b70bcc12d278f4ac06c2d795d1b32ce947e0dac1d  routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md
0d5b43d4a04088d0feeffad862a35868121dd7283a04265bfbfe32d822850586  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
256606bb8c6cffe351f7d117b242aff70b7388a01323c81b2e6006635294cef9  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe

- Local chart:
  ```text
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = unique root of P in
          (4817457/102400000,12043643/256000000)
  base field = Q(alpha)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Rank-344 finite taxonomy:
  ```text
  30 nonempty strict masks with 1 <= |J| <= 4
  AX_J__B1B2B3B4B5
  Bj=Strict for j in J
  Bj in {Lo,Mid,Hi0} for j notin J
  child counts: 15 + 90 + 270 + 405 = 780
  ```
- Processed subdivision sidecar scope audited for common certificates:
  ```text
  representative SD1/SD2/SD3 batches: 30 + 30 + 30 subchildren
  taxonomy-seed SD1 batch: 40 subchildren
  processed subchildren in this pattern ledger: 130
  ```
- Boundary cases:
  - Strict lower faces `h_j=alpha` are auxiliary and belong to smaller strict
    masks or alpha-boundary bookkeeping.
  - Strict upper faces `h_j=U_j` are auxiliary out-bound/coefficient or
    Hurwitz-boundary faces, not raw strict-exterior ownership.
  - Complement faces at `H`, `G`, and `alpha` retain prior overlap priority.
  - The all-high point has `k2,Delta4=0` and remains an excluded Hurwitz
    boundary point, not a strict-exterior cell.

## Exhaustiveness

- Argument:
  - All required input packets were read.
  - The factor tests below were run on the exact symbolic rows
    `S_15`, `S_23`, `S_24`, `k2,Delta3`, and `k2,Delta4` in the height chart.
  - The subchild certificate counts were mechanically replayed from the four
    processed batch status tables named in the source list.
  - The rank-344 taxonomy itself was not reprocessed cell-by-cell by this
    ledger; this ledger does not certify or empty any of the 780 parent
    children.
- Symmetry or quotient reductions: NONE.
- Missing cases:
  - No factor, monotonicity, or selector-row pattern here closes the 780-cell
    universe.
  - The rank-350 SD4 children, rank-349 taxonomy-seed SD2 children, active
    rank-352 seed batch, and all unprocessed rank-344 parent children remain
    outside this ledger's finite certificate scope.

## Evidence

### Exact Replay Method

The symbolic checks used `uv run python -B -` with Python standard-library
`fractions.Fraction` and a small in-memory dictionary representation for
rational polynomials. No persistent scratch script was written. The replay
used the audited quintic Hurwitz determinants from
`routes/computation_spr5_encoding_1.md` and the accepted height chart from
`sketch/routh_bnd24_alpha_exterior_plan_1.md`.

### Selected and Hurwitz Row Factor Ledger

Exact row statistics in variables `(h1,h2,h3,h4,h5)`:

| row | support | degree vector | total degree | reusable status |
|---|---:|---|---:|---|
| `S_23=2 Delta3(k2)-Delta2(k2)` | 15 | `(2,1,2,1,1)` | 3 | accepted as a recurring Bernstein-empty row on processed subchildren |
| `S_15=2 Delta5(k1)-Delta4(k1)` | 61 | `(2,2,2,2,3)` | 5 | accepted only for coordinate-5 seed SD1 selected-empty rows |
| `S_24=2 Delta4(k2)-Delta3(k2)` | 36 | `(2,2,2,2,2)` | 4 | rejected as an empty-row source in this scope; parent packets record `S_24<=0` compatibility |
| `k2,Delta3` | 15 | `(2,1,2,1,1)` | 3 | blocker row for open-face attempts, not an empty certificate in this ledger |
| `k2,Delta4` | 36 | `(2,2,2,2,2)` | 4 | accepted as recurring Hurwitz-empty row on processed subchildren |

The exact `S_23` formula used in the replay is:

```text
S_23 =
2515/32 + 25/2*h5 - 625/8*h4 - 259/4*h3 - 175/2*h2 - 195/4*h1
- 2*h3^2 + 25/2*h2*h3 + 2*h1*h5 - 25*h1*h4
- 15*h1*h3 - 14*h1*h2 - 25/2*h1^2
+ 2*h1*h2*h3 - 2*h1^2*h4.
```

Divisibility tests:

```text
tested rows:
  S_15, S_23, S_24, k2_Delta3, k2_Delta4
tested rational boundary factors:
  h_j, h_j-H, h_j-G, h_j-U_j for j=1,...,5
tested alpha-face factors:
  h_j-alpha for j=1,...,5, by exact substitution h_j=alpha
result:
  no tested row is divisible by any tested single boundary factor
```

Accepted exact boundary identity:

```text
k2_Delta4(alpha,alpha,alpha,alpha,alpha)
  = -P(alpha)/256
  = 0.
```

This explains the all-high boundary zero only. It does not give a reusable
single-face factor such as `h_j-alpha`, and it does not empty a strict raw
cell.

Accepted coefficient-bound factors from the chart:

```text
h1=U1 gives a1(k1)=a1(k4)=0
h2=U2 gives a2(k2)=a2(k4)=0
h3=U3 gives a3(k2)=a3(k3)=0
h4=U4 gives a4(k1)=a4(k3)=0
h5=U5 gives a5(k1)=a5(k4)=0
```

These are only OUT/Hurwitz-boundary bookkeeping factors. They do not by
themselves certify strict-exterior raw positivity.

### Common Bernstein Certificate Ledger

Processed subchild outcomes from the four completed batch packets:

| packet | processed | `S_23<=0` empty | `S_15<=0` empty | `k2,Delta4<=0` empty | subdivided |
|---|---:|---:|---:|---:|---:|
| rank 346 SD1 | 30 | 26 | 0 | 0 | 4 |
| rank 348 SD2 | 30 | 22 | 0 | 4 | 4 |
| rank 350 SD3 | 30 | 19 | 0 | 7 | 4 |
| rank 349 taxonomy-seed SD1 | 40 | 27 | 7 | 0 | 6 |
| total | 130 | 94 | 7 | 11 | 18 |

Accepted reusable finite pattern:
- `S_23_all_bernstein_nonpositive` is the dominant selected-empty certificate
  in the processed subchild universe.
- `S_15_all_bernstein_nonpositive` appears only in the coordinate-5 taxonomy
  seed branch, especially where an `h5F` subchild is present.
- `k2_Delta4_all_bernstein_nonpositive` is the recurring Hurwitz-empty fallback
  after selected-leaf tests fail in the representative SD2/SD3 chain.

Rejected extension:
- This does not imply a whole-family closure of all rank-344 cells. The
  rank-334 through rank-337 parent packets record zero selected-empty and zero
  Hurwitz-empty children under their coarser full-box tests, and the present
  ledger supplies no CAD/QE or Positivstellensatz implication for the raw
  selected-Hurwitz subset.

### Frequency-Row and Shape C Ledger

The parent and seed packets consistently put simple-selector failures on
auxiliary upper strict faces, but the recorded first bad rows are often
strictly negative at those faces rather than zero. Therefore an open-face
Shape C certificate cannot be accepted merely by deleting `h_j=U_j`.

Representative exact rows from the inputs:

| family | selector | upper-face row | exact sign |
|---|---|---|---|
| `AX_5__LoLoLoLoStrict` | fixed `(s+1)^5` | `bits=00001,k2,[5/16,3/8],B_5` | `-1/1024 < 0` |
| `AX_125__StrictStrictLoLoStrict` | fixed `(s+1)^5` | `bits=00001,k2,[5/16,3/8],B_5` | `-1/1024-(135/1024)alpha < 0` |
| `AX_1235__StrictStrictStrictLoStrict` | fixed `(s+1)^5` | `bits=00001,k2,[5/16,3/8],B_5` | `-1/1024-(645/2048)alpha < 0` |
| `AX_234__LoStrictStrictStrictLo` | fixed `(s+1)^5` | `bits=00010,k1,[0,1/16],B_4` | `-3201/32768-(1247/40960)alpha < 0` |
| `AX_2__LoStrictLoLoLo` | fixed `(s+1)^5` | `bits=01000,k2,[3/8,7/16],B_1` | `-849/16384 < 0` |

Rejected reusable Shape C pattern:
- No tested selector row is accepted as a nonnegative-closure plus boundary
  factor certificate.
- No weighted strictness multiplier `M_C` was produced.
- No exact zero-locus ledger was produced for the negative upper-face rows.

Accepted routing pattern:
- Parent-level constant selectors are a poor scalable unit for the tested
  families. The finite packets repeatedly replace all-lower survivors by
  strict-coordinate subdivisions, while many non-all-lower subchildren are
  emptied by the `S_23`, `S_15`, or `k2,Delta4` rows above.

### Monotonicity Ledger

The replay did not find a monotone sign pattern strong enough to replace the
Bernstein certificates. The only simple global derivative sign recorded in
the tested rows was

```text
partial S_23 / partial h5 = 25/2 + 2 h1 > 0
```

on the local chart. This derivative direction is not sufficient to certify
the recurring `S_23<=0` subchildren, and the other relevant derivatives have
mixed algebraic expressions on the full strict-exterior bounds. Therefore no
family-level monotonicity reduction is accepted in this ledger.

## Conclusion Mapping

- Computation result:
  ```text
  STRICT_FACTOR_LEDGER_LOCAL_WRITTEN
  NO_NEW_CHILD_CERTIFIED_BY_THIS_LEDGER
  ACCEPTED_REUSABLE_ROWS_IN_PROCESSED_SUBCHILD_SCOPE:
    S_23 selected-empty, S_15 coordinate-5 selected-empty, k2_Delta4 Hurwitz-empty
  REJECTED_SIMPLE_FACTOR_PATTERNS:
    h_j, h_j-H, h_j-G, h_j-U_j, h_j-alpha factors for S_15/S_23/S_24/k2Delta3/k2Delta4
  REJECTED_SHAPE_C_SHORTCUT:
    upper-face selector failures are often strictly negative, not just zero-factor failures
  ```
- Mathematical claim supported:
  - This is a local reusable computation ledger for choosing next strict
    alpha-exterior computations.
  - It supports using `S_23`, `S_15`, and `k2,Delta4` as first-pass directed
    Bernstein rows on future subchildren whose geometry matches the processed
    sidecars.
  - It supports avoiding parent-level closed-box constant selector retries
    unless the cell or certificate shape changes.
- Remaining proof obligations:
  - Exact processing of rank-350 SD4 children and rank-349 taxonomy-seed SD2
    children.
  - Further taxonomy-guided seed processing outside the ten already selected
    parent/seed families.
  - Any attempted open-face Shape C certificate must include exact
    nonnegative closure, zero-locus/factor, weighted strictness, or
    semialgebraic implication data.
  - Any cell counted as certified or empty still needs its own finite,
    replayable local certificate. This ledger alone certifies no global cell.

## Recommendation

NEEDS_MORE_EVIDENCE

Recommended next owner/action:
- Computation Auditor should process the active SD4 and taxonomy-seed SD2
  subchildren using a directed first pass:
  `S_23` Bernstein, then coordinate-5 `S_15` where applicable, then
  `k2,Delta4`, before spending on selector LP rows.
- If a future packet wants an open-face Shape C certificate, it must target a
  specific subcell and provide the missing exact zero-locus or weighted
  strictness ledger; the current parent-row failures are not enough.
- Regulator/Synthesis should be invoked only if the route policy changes away
  from subdivision plus directed selected/Hurwitz rows.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
