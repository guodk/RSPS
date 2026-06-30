# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Additional exclusion-only inputs read:
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: the six second-seed strict alpha-exterior parent children listed
  below.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein replay summarized here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route packet, or sidecar output was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
aa0432dc7ca1b647e13cf74c1418d7b59e19278d427d33ef4b9561a452356b80  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
2bd357eaa3a5db982728d2023951caace80226330a9bfe245f11b00e791b05e9  routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
0d5b43d4a04088d0feeffad862a35868121dd7283a04265bfbfe32d822850586  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
744e02b49e16a1d8fb2849eb54a63c203dc107e0d67f4690ebf8485916e4c86c  routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
ffcc2c63311452023f69d409391c84a7b1fd35e19a3bf2663626a2a160d77b19  routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md
d4ac72234f309d4187fed94b70bcc12d278f4ac06c2d795d1b32ce947e0dac1d  routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
256606bb8c6cffe351f7d117b242aff70b7388a01323c81b2e6006635294cef9  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md
9e76e82cacbecd2b32d7944448c921e1292716536ad2b6ed1308af01d3a20087  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 352
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Raw parent semantics:
  ```text
  Strict_j: alpha < h_j < U_j
  Lo_j:     0 <= h_j <= H
  Mid_j:    H <= h_j <= G
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Excluded parent labels:
  ```text
  rank343:
    AX_1234__StrictStrictStrictStrictLo
    AX_123__StrictStrictStrictLoHi0
    AX_12__StrictStrictLoLoLo
    AX_1__StrictLoLoLoLo
  rank347:
    AX_1235__StrictStrictStrictLoStrict
    AX_125__StrictStrictLoLoStrict
    AX_13__StrictLoStrictLoLo
    AX_234__LoStrictStrictStrictLo
    AX_5__LoLoLoLoStrict
    AX_2__LoStrictLoLoLo
  ```
- Descendant avoidance:
  - Rank 350 descendants are under the rank-343 parent set.
  - Rank 351 descendants are under the rank-347 parent set.
  - No rank-354 output file was present in `routes/` at run time; `STATUS.md`
    assigns rank 354 to SD4 descendants of rank 350, hence under the same
    rank-343 parent set.
  - None of the selected labels below has one of those parent labels as a
    prefix, and none equals an already assigned parent.

### Chosen Parent Set Before Counting Outcomes
Canonical chosen-parent lines are the six labels below, in displayed order,
newline-terminated, with a final newline.

```text
AX_1245__StrictStrictLoStrictStrict
AX_245__LoStrictMidStrictStrict
AX_134__StrictMidStrictStrictLo
AX_24__LoStrictHi0StrictLo
AX_35__MidLoStrictLoStrict
AX_3__LoMidStrictLoHi0
```

```text
chosen_parent_count: 6
chosen_parent_digest_sha256: 1ac289df95c52346bc6ebf69b7cd708e845b14aac697b304c6756336466c1654
```

Selection rationale:

| parent | family role from rank-344 taxonomy | reason selected |
|---|---|---|
| `AX_1245__StrictStrictLoStrictStrict` | size-4, coordinate-5, open-face repair family | size-4 coordinate-5 seed disjoint from the rank-343 and rank-347 size-4 parents |
| `AX_245__LoStrictMidStrictStrict` | size-3, coordinate-5, open-face repair family | tests a coordinate-5 size-3 family with a `Mid` complement band, not just all-`Lo` complements |
| `AX_134__StrictMidStrictStrictLo` | size-3, non-coordinate-5, selected/Hurwitz CAD/QE family | balances the coordinate-5 seeds with a non-coordinate-5 size-3 family |
| `AX_24__LoStrictHi0StrictLo` | size-2, non-coordinate-5, adaptive-LP family | includes a size-2 adaptive family and a `Hi0` complement band |
| `AX_35__MidLoStrictLoStrict` | size-2, coordinate-5, open-face/adaptive family | tests coordinate-5 behavior at size 2 with a `Mid` complement band |
| `AX_3__LoMidStrictLoHi0` | singleton, non-coordinate-5, strict-coordinate subdivision family | singleton control seed away from ranks 343 and 347, with mixed complement bands |

Boundary cases:
- Strict lower faces `h_j=alpha` are auxiliary and remain assigned to smaller
  strict masks or alpha-boundary bookkeeping.
- Strict upper faces `h_j=U_j` are auxiliary OUT faces, not raw
  strict-exterior ownership.
- The SD1 internal face `q_j=1/2` below is assigned to the `N_j` child.
- Complement band faces at `H`, `G`, and `alpha` retain the earlier
  closed-face priority convention.

## Exhaustiveness
- Argument:
  - This packet is a local family-balanced seed batch, not an exhaustive
    processing of the 780 rank-344 pending parents.
  - The six selected parent ids were fixed and digested before outcome
    counting.
  - Each chosen parent was checked once for selected-leaf emptiness and
    Hurwitz emptiness by exact tensor-Bernstein coefficients over
    `Q(alpha)`.
  - The local environment has no `numpy`, `scipy`, or `sympy`, so adaptive
    LP-based `Q(alpha)` selector search is not computation-ready in this
    sidecar. No floating solver status or partial row replay is used as
    evidence.
  - No open-face Shape C zero-locus, weighted strictness, or semialgebraic
    implication ledger was available for these parent boxes. Open-face
    certification is therefore not accepted here.
  - Since no chosen parent was emptied or certified, every chosen parent was
    replaced by a finite exact SD1 strict-coordinate subdivision list.
- Symmetry or quotient reductions: NONE.
- Missing cases:
  - NONE for the declared six parent inputs.
  - The 42 new SD1 children are restartable pending children, not certified
    leaves.
  - All other rank-344 parents are outside this local seed batch.

## Evidence

### Exact Method
The selected/Hurwitz computations were run as `uv run python -B -` using
Python standard-library `fractions.Fraction`. No persistent scratch script was
written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`, with bisection against `P` when needed. Zero was
accepted only for the exact zero representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Selected `BND_(2,4)` predicates used

```text
Delta_0=1
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i)
S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0
S_24 <= 0
```

Hurwitz predicates used the fifth-order determinant formulas from
`routes/computation_spr5_encoding_1.md`.

### Parent Emptiness Replay
No parent below has a selected-empty certificate or a Hurwitz-empty
certificate under the sufficient closed-box Bernstein tests. Counts are
`negative/zero/positive` Bernstein coefficients.

| parent | selected-empty | Hurwitz-empty | representative selected counts | representative Hurwitz counts |
|---|---|---|---|---|
| `AX_1245__StrictStrictLoStrictStrict` | none | none | `S_15=150/27/147`, `S_23=66/0/6`, `S_24=243/0/0` | `k2_Delta4=240/0/3` |
| `AX_245__LoStrictMidStrictStrict` | none | none | `S_15=153/27/144`, `S_23=54/0/18`, `S_24=243/0/0` | `k2_Delta4=234/0/9` |
| `AX_134__StrictMidStrictStrictLo` | none | none | `S_15=144/0/180`, `S_23=68/0/4`, `S_24=243/0/0` | `k2_Delta4=234/0/9` |
| `AX_24__LoStrictHi0StrictLo` | none | none | `S_15=108/0/216`, `S_23=54/0/18`, `S_24=243/0/0` | `k2_Delta4=216/0/27` |
| `AX_35__MidLoStrictLoStrict` | none | none | `S_15=243/0/81`, `S_23=48/0/24`, `S_24=243/0/0` | `k2_Delta4=216/0/27` |
| `AX_3__LoMidStrictLoHi0` | none | none | `S_15=0/0/324`, `S_23=48/0/24`, `S_24=243/0/0` | `k2_Delta4=162/0/81` |

Interpretation:
- `S_24<=0` is supported on these closed parent boxes by the displayed
  negative Bernstein counts, but other selected predicates have mixed signs,
  so this is not a selected-leaf certificate.
- `k2,Delta4` also has mixed signs in every chosen parent, and no Hurwitz
  determinant was found all nonpositive on a whole chosen parent.
- These mixed-sign rows are only certificate-routing data. They are not
  obstruction evidence and not no-common-`P^5` evidence.

### Selector And Open-Face Status
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: not computation-ready beyond exact closed-box emptiness
normalization_b0: 1 required for any future accepted cell-constant replay
LP_backend_status: unavailable; numpy/scipy/sympy not installed
fixed_selector_replay_status: not rerun here; rank-344 whole-parent fixed/rank114 formats already left all 780 pending
adaptive_selector_certificates_accepted: 0
open_face_shape_C_certificates_accepted: 0
```

This is a local certificate-format limitation only. Since every chosen parent
is replaced by a finite restartable child list below, it is not a blocker for
the declared six-parent batch.

### SD1 Restart List
For every strict coordinate use

```text
q_j = (h_j-alpha)/(U_j-alpha),       0 < q_j < 1.
N_j: closed q_j in [0,1/2], raw 0 < q_j <= 1/2
F_j: closed q_j in [1/2,1], raw 1/2 < q_j < 1
```

Canonical SD1 lines are newline-terminated.

Per-parent subdivision digests:

| parent | SD1 children | digest |
|---|---:|---|
| `AX_1245__StrictStrictLoStrictStrict` | 16 | `491f3e664fba270a1df82af0a6c120a7f01973444a210a02df2f4235f5509407` |
| `AX_245__LoStrictMidStrictStrict` | 8 | `0e8255c9d4f30fadf8bf9d67b7625736bbb7f98d85114950caa0eaa1f4e9706b` |
| `AX_134__StrictMidStrictStrictLo` | 8 | `270596bd78954213a9d5f7756380fc37f900a2eeb86de69d996a83e3957d385f` |
| `AX_24__LoStrictHi0StrictLo` | 4 | `6ac03c7c93a333ea6434d8fcbbce59605a7757377b7cc3f3e7003efba57392bf` |
| `AX_35__MidLoStrictLoStrict` | 4 | `fda0cc91b19476ac79d76e7dc0d640525ee1a6036750a7f2c0c08f54333846b3` |
| `AX_3__LoMidStrictLoHi0` | 2 | `5a85c2fb1700e9e71443e9feb679850aecdb0e417d7fa490b944e80435155f0a` |

Aggregate restart digest:

```text
new_sd1_children_expected: 42
new_sd1_aggregate_digest_sha256: 83261d14daae2d2e81bde0d049f19fafe47a0857108c0abb505908678f9597c6
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N | h1:q=[0,1/2]; h2:q=[0,1/2]; h4:q=[0,1/2]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5F | h1:q=[0,1/2]; h2:q=[0,1/2]; h4:q=[0,1/2]; h5:q=[1/2,1]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4F_h5N | h1:q=[0,1/2]; h2:q=[0,1/2]; h4:q=[1/2,1]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4F_h5F | h1:q=[0,1/2]; h2:q=[0,1/2]; h4:q=[1/2,1]; h5:q=[1/2,1]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4N_h5N | h1:q=[0,1/2]; h2:q=[1/2,1]; h4:q=[0,1/2]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4N_h5F | h1:q=[0,1/2]; h2:q=[1/2,1]; h4:q=[0,1/2]; h5:q=[1/2,1]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4F_h5N | h1:q=[0,1/2]; h2:q=[1/2,1]; h4:q=[1/2,1]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4F_h5F | h1:q=[0,1/2]; h2:q=[1/2,1]; h4:q=[1/2,1]; h5:q=[1/2,1]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4N_h5N | h1:q=[1/2,1]; h2:q=[0,1/2]; h4:q=[0,1/2]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4N_h5F | h1:q=[1/2,1]; h2:q=[0,1/2]; h4:q=[0,1/2]; h5:q=[1/2,1]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4F_h5N | h1:q=[1/2,1]; h2:q=[0,1/2]; h4:q=[1/2,1]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4F_h5F | h1:q=[1/2,1]; h2:q=[0,1/2]; h4:q=[1/2,1]; h5:q=[1/2,1]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4N_h5N | h1:q=[1/2,1]; h2:q=[1/2,1]; h4:q=[0,1/2]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4N_h5F | h1:q=[1/2,1]; h2:q=[1/2,1]; h4:q=[0,1/2]; h5:q=[1/2,1]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4F_h5N | h1:q=[1/2,1]; h2:q=[1/2,1]; h4:q=[1/2,1]; h5:q=[0,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4F_h5F | h1:q=[1/2,1]; h2:q=[1/2,1]; h4:q=[1/2,1]; h5:q=[1/2,1]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N | h2:q=[0,1/2]; h4:q=[0,1/2]; h5:q=[0,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5F | h2:q=[0,1/2]; h4:q=[0,1/2]; h5:q=[1/2,1]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4F_h5N | h2:q=[0,1/2]; h4:q=[1/2,1]; h5:q=[0,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4F_h5F | h2:q=[0,1/2]; h4:q=[1/2,1]; h5:q=[1/2,1]
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4N_h5N | h2:q=[1/2,1]; h4:q=[0,1/2]; h5:q=[0,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4N_h5F | h2:q=[1/2,1]; h4:q=[0,1/2]; h5:q=[1/2,1]
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4F_h5N | h2:q=[1/2,1]; h4:q=[1/2,1]; h5:q=[0,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4F_h5F | h2:q=[1/2,1]; h4:q=[1/2,1]; h5:q=[1/2,1]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N | h1:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4F | h1:q=[0,1/2]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3F_h4N | h1:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3F_h4F | h1:q=[0,1/2]; h3:q=[1/2,1]; h4:q=[1/2,1]
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3N_h4N | h1:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[0,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3N_h4F | h1:q=[1/2,1]; h3:q=[0,1/2]; h4:q=[1/2,1]
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3F_h4N | h1:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[0,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3F_h4F | h1:q=[1/2,1]; h3:q=[1/2,1]; h4:q=[1/2,1]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N | h2:q=[0,1/2]; h4:q=[0,1/2]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4F | h2:q=[0,1/2]; h4:q=[1/2,1]
AX_24__LoStrictHi0StrictLo__SD1__h2F_h4N | h2:q=[1/2,1]; h4:q=[0,1/2]
AX_24__LoStrictHi0StrictLo__SD1__h2F_h4F | h2:q=[1/2,1]; h4:q=[1/2,1]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N | h3:q=[0,1/2]; h5:q=[0,1/2]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5F | h3:q=[0,1/2]; h5:q=[1/2,1]
AX_35__MidLoStrictLoStrict__SD1__h3F_h5N | h3:q=[1/2,1]; h5:q=[0,1/2]
AX_35__MidLoStrictLoStrict__SD1__h3F_h5F | h3:q=[1/2,1]; h5:q=[1/2,1]
AX_3__LoMidStrictLoHi0__SD1__h3N | h3:q=[0,1/2]
AX_3__LoMidStrictLoHi0__SD1__h3F | h3:q=[1/2,1]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2
rank_or_sidecar: 352
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 344
chosen_parent_children_expected: 6
chosen_parent_children_processed: 6
chosen_parent_digest_sha256: 1ac289df95c52346bc6ebf69b7cd708e845b14aac697b304c6756336466c1654
excluded_rank343_parent_count: 4
excluded_rank347_parent_count: 6
rank350_descendant_avoidance_status: avoided_by_parent_disjointness
rank351_descendant_avoidance_status: avoided_by_parent_disjointness
rank354_descendant_avoidance_status: no_output_file_present; assigned_descendants_under_rank343_parents_avoided
selected_leaf_empty: 0
Hurwitz_empty: 0
selector_certified: 0
open_face_certified: 0
subdivided: 6
chosen_parents_still_pending: 0
new_sd1_children_expected: 42
new_sd1_children_pending: 42
new_sd1_aggregate_digest_sha256: 83261d14daae2d2e81bde0d049f19fafe47a0857108c0abb505908678f9597c6
selector_stage_accepted_certificates: 0
selector_stage_blocker: no local LP backend; no accepted open-face Shape C ledger
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  SECOND_TAXONOMY_GUIDED_SEED_BATCH_PROCESSED = 6
  SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 0
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 6
  NEW_SD1_RESTARTABLE_CHILDREN = 42
  CHOSEN_PARENT_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared six rank-344
    parent children.
  - No chosen parent was certified or emptied by the attempted whole-parent
    selected-leaf or Hurwitz Bernstein checks.
  - Adaptive selector and open-face certification were not accepted in this
    sidecar.
  - Each chosen parent was replaced by a finite restartable SD1 child list
    with exact rational split point `q_j=1/2` and SHA-256 digest data.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 42 new SD1 children.
  - Continue the larger strict alpha-exterior lane outside this six-parent
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared local second taxonomy-guided seed batch only:
every chosen parent was replaced by a finite restartable SD1 child list with
checksum data.

NEEDS_MORE_EVIDENCE remains for the 42 new SD1 children and every larger
alpha-exterior or global target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md
