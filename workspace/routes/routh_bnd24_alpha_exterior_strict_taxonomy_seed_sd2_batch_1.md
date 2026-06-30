# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 40 rank-349 taxonomy-seed SD2 restartable
  subchildren with aggregate digest
  `5bc5422c343450933f11817ddf1b9664fbb5841376988b219d90f89c45fd499a`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` selected/Hurwitz Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route packet, or sidecar output was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
31bd6cf2fd5a3d2b86db4894ff88593a6ff0ee178179ef7ddc90a26e42ddedd0  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
256606bb8c6cffe351f7d117b242aff70b7388a01323c81b2e6006635294cef9  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md
0d5b43d4a04088d0feeffad862a35868121dd7283a04265bfbfe32d822850586  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 351
  input_source_rank = 349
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
- Input SD2 universe:
  ```text
  input_taxonomy_seed_sd2_children_expected: 40
  input_taxonomy_seed_sd2_aggregate_digest_sha256: 5bc5422c343450933f11817ddf1b9664fbb5841376988b219d90f89c45fd499a
  input_taxonomy_seed_sd2_aggregate_digest_status: matched_rank349_before_counting
  ```
- The 40 SD2 children are exactly the rank-349 restartable children under
  the six all-lower-quarter SD1 survivors:
  ```text
  AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N
  AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N
  AX_13__StrictLoStrictLoLo__SD1__h1N_h3N
  AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N
  AX_5__LoLoLoLoStrict__SD1__h5N
  AX_2__LoStrictLoLoLo__SD1__h2N
  ```
- Raw SD2 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD2 N0_j: closed q_j in [0,1/4], raw 0 < q_j <= 1/4
  SD2 N1_j: closed q_j in [1/4,1/2], raw 1/4 < q_j <= 1/2
  Lo_j:      0 <= h_j <= H
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD2 internal faces `q_j=1/4` are assigned to the lower `N0_j` child.
  - SD1 internal faces `q_j=1/2` were already assigned to the `N_j` child by
    rank 349.
  - Complement `Lo` faces retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-349 SD2 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md`.
  - The aggregate SHA-256 digest
    `5bc5422c343450933f11817ddf1b9664fbb5841376988b219d90f89c45fd499a`
    matched before any outcome was counted.
  - Each of the 40 declared SD2 children was processed once.
  - Selected-leaf emptiness was tested first using the exact selected
    `BND_(2,4)` predicates:
    ```text
    Delta_0=1
    S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i)
    S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0
    S_24 <= 0
    ```
  - Hurwitz emptiness was then tested using the fifth-order determinant
    formulas in `routes/computation_spr5_encoding_1.md`.
  - Six SD2 children survived selected-leaf and Hurwitz emptiness. The local
    `uv run python` environment had no `numpy`, `scipy`, or `sympy`, so no LP
    backend was available for an adaptive cell-constant selector. Exact
    closed-box Bernstein replay of the two computation-ready constant
    selectors, fixed `(s+1)^5` and the high-corner selector
    `s^5+255s^4+1000s^3+1000s^2+326s+8`, failed on each survivor. No
    accepted active-row or Shape C open-face certificate is recorded here.
  - Each surviving SD2 child was therefore replaced by a finite restartable
    SD3 strict-coordinate bisection list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 40 rank-349 taxonomy-seed SD2
  subchildren. The 40 new SD3 children are restartable pending children, not
  certified leaves.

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
interval for `alpha`, with bisection against `P` when the initial interval did
not separate the sign. Zero was accepted only for the exact zero
representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

For selected-empty certificates, all Bernstein coefficients of the displayed
`S_23` polynomial were nonpositive on the closed SD2 box. For Hurwitz-empty
certificates, all Bernstein coefficients of `k2,Delta4` were nonpositive on
the closed SD2 box.

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: 68708fb2d6eed753118762d2f02eabdd6d1fd55caddde908c16815c904b58d7b
empty_status_digest_sha256: 1e046ff34cb733d97ccb814884457698d2f2564f1c71afe1e5fb17015f2f5bca
subdivided_status_digest_sha256: 42124eaac4618883e400ac5c9af5a6d35feaaf3bdfba21114907e00f33c775d9
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0 | status=subdivided | cert=SD3_strict_coordinate_bisection | children=16 | child_digest=49bf496d91ed5f795f37930e4b9ad5175247b261e23d90a1e34ba299b40ab1e0
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N0_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N0_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N0_h5N0 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N0_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N0_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0 | status=subdivided | cert=SD3_strict_coordinate_bisection | children=8 | child_digest=781553a2f1123987f2a6b897b682b2c4e1aceb1cc42c7d5e1d85f2f32fa84022
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N0_h5N0 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N0_h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N1_h5N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N1_h5N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0 | status=subdivided | cert=SD3_strict_coordinate_bisection | children=4 | child_digest=846b3f3db26097cc19c4154ac8344cdbdac07be679144dd36e4a5f8865310acf
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N1_h3N0 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N1_h3N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0 | status=subdivided | cert=SD3_strict_coordinate_bisection | children=8 | child_digest=38100063cb79d7612ba9c341c3e4e4c73585c67c1dd5535b62dac6777a4dc268
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N1_h4N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N1_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N0_h4N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N0_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N1_h4N0 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N1_h4N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0 | status=subdivided | cert=SD3_strict_coordinate_bisection | children=2 | child_digest=9fa4a45ea9942ff483f20edddf24a79bff8e319bba13b710e4ec55882c9718d9
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N1 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0 | status=subdivided | cert=SD3_strict_coordinate_bisection | children=2 | child_digest=5f60ed691083928d1c161c0737b75e3efac81b43a069bf1f2f9171648d6643b2
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N1 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD2 children | selected-leaf empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD3 children |
|---|---:|---:|---:|---:|---:|---:|---:|
| `AX_1235__StrictStrictStrictLoStrict` | 16 | 12 | 3 | 0 | 0 | 1 | 16 |
| `AX_125__StrictStrictLoLoStrict` | 8 | 4 | 3 | 0 | 0 | 1 | 8 |
| `AX_13__StrictLoStrictLoLo` | 4 | 2 | 1 | 0 | 0 | 1 | 4 |
| `AX_234__LoStrictStrictStrictLo` | 8 | 7 | 0 | 0 | 0 | 1 | 8 |
| `AX_5__LoLoLoLoStrict` | 2 | 0 | 1 | 0 | 0 | 1 | 2 |
| `AX_2__LoStrictLoLoLo` | 2 | 1 | 0 | 0 | 0 | 1 | 2 |
| total | 40 | 26 | 8 | 0 | 0 | 6 | 40 |

### Selector And Open-Face Stage
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: declared constant selector replay; LP/active-row backend unavailable
normalization_b0: 1 for tested selectors
c5_positive_requirement: enforced for any acceptable replay
LP_backend_status: unavailable; numpy/scipy/sympy not installed
fixed_selector_replay: fixed_s_plus_1_pow5 failed on all six survivors
high_corner_selector_replay: failed on all six survivors
exact_active_row_status: not computation-ready without LP backend or full active-row data
accepted_selector_certificates: 0
open_face_shape_C_certificates: 0
```

This is a local certificate-format limitation only. It is not no-common-`P^5`
evidence, not an obstruction, and not an infeasibility certificate. Because
each survivor is replaced by a finite restartable child list below, it is not
a remaining blocker for the declared 40-input batch.

### SD3 Restart List
For each subdivided SD2 child, every strict coordinate interval
`q_j in [0,1/4]` was split once at `q_j=1/8`. The internal face `q_j=1/8`
is assigned to the lower child:

```text
N00_j: closed q_j in [0,1/8], raw 0 < q_j <= 1/8
N01_j: closed q_j in [1/8,1/4], raw 1/8 < q_j <= 1/4
```

Canonical SD3 lines are newline-terminated. The aggregate digest is:

```text
new_sd3_children_expected: 40
new_sd3_aggregate_digest_sha256: 3c093c4f56ed325016c4b212a56db96e641f89dfa6374f37661498954e69b19e
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[0,1/8]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N01_h5N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N01_h5N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N00_h5N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N00_h5N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N01_h5N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N01_h5N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N00_h5N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[0,1/8]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N00_h5N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N01_h5N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N01_h5N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N00_h5N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N00_h5N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h5:q=[1/8,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N01_h5N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h5:q=[0,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N01_h5N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h5:q=[0,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h5:q=[1/8,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N01_h5N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h5:q=[0,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N01_h5N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N00_h5N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h5:q=[0,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N00_h5N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h5:q=[1/8,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N01_h5N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h5:q=[0,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N01_h5N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h5:q=[1/8,1/4]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00 | h1:q=[0,1/8]; h3:q=[0,1/8]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N01 | h1:q=[0,1/8]; h3:q=[1/8,1/4]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N01_h3N00 | h1:q=[1/8,1/4]; h3:q=[0,1/8]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N01_h3N01 | h1:q=[1/8,1/4]; h3:q=[1/8,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00 | h2:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N01 | h2:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N01_h4N00 | h2:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N01_h4N01 | h2:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N00_h4N00 | h2:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N00_h4N01 | h2:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N01_h4N00 | h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N01_h4N01 | h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00 | h5:q=[0,1/8]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01 | h5:q=[1/8,1/4]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00 | h2:q=[0,1/8]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N01 | h2:q=[1/8,1/4]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1
rank_or_sidecar: 351
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 349
input_taxonomy_seed_sd2_children_expected: 40
input_taxonomy_seed_sd2_children_processed: 40
input_taxonomy_seed_sd2_digest_sha256: 5bc5422c343450933f11817ddf1b9664fbb5841376988b219d90f89c45fd499a
selected_leaf_empty_children: 26
Hurwitz_empty_children: 8
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 6
declared_sd2_children_still_pending: 0
new_sd3_children_expected: 40
new_sd3_children_pending: 40
new_sd3_aggregate_digest_sha256: 3c093c4f56ed325016c4b212a56db96e641f89dfa6374f37661498954e69b19e
selector_stage_accepted_certificates: 0
selector_stage_blocker: no local LP backend; fixed and high-corner constant selectors failed exact Bernstein replay
status_table_digest_sha256: 68708fb2d6eed753118762d2f02eabdd6d1fd55caddde908c16815c904b58d7b
empty_status_digest_sha256: 1e046ff34cb733d97ccb814884457698d2f2564f1c71afe1e5fb17015f2f5bca
subdivided_status_digest_sha256: 42124eaac4618883e400ac5c9af5a6d35feaaf3bdfba21114907e00f33c775d9
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK349_TAXONOMY_SEED_SD2_BATCH_PROCESSED = 40
  SELECTED_LEAF_EMPTY = 26
  HURWITZ_EMPTY = 8
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 6
  NEW_SD3_RESTARTABLE_CHILDREN = 40
  DECLARED_SD2_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 40 rank-349
    taxonomy-seed SD2 subchildren.
  - The 26 selected-empty SD2 children are locally empty for selected
    `BND_(2,4)` by sufficient closed-box certificates `S_23<=0`.
  - The 8 Hurwitz-empty SD2 children are locally empty for Hurwitz-open
    selected contributions by sufficient closed-box certificates
    `k2,Delta4<=0`.
  - The remaining six SD2 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD3
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 40 new SD3 children.
  - Continue the larger strict alpha-exterior lane outside this 40-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-349 40 taxonomy-seed SD2 subchild batch only:
every declared SD2 subchild was either selected-leaf empty, Hurwitz empty, or
replaced by a finite restartable SD3 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md
