# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 40 rank-351 taxonomy-seed SD3 restartable
  subchildren with aggregate digest
  `3c093c4f56ed325016c4b212a56db96e641f89dfa6374f37661498954e69b19e`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` selected/Hurwitz Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md`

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
9e76e82cacbecd2b32d7944448c921e1292716536ad2b6ed1308af01d3a20087  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md
256606bb8c6cffe351f7d117b242aff70b7388a01323c81b2e6006635294cef9  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md
0d5b43d4a04088d0feeffad862a35868121dd7283a04265bfbfe32d822850586  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 355
  input_source_rank = 351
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
- Input SD3 universe:
  ```text
  input_taxonomy_seed_sd3_children_expected: 40
  input_taxonomy_seed_sd3_aggregate_digest_sha256: 3c093c4f56ed325016c4b212a56db96e641f89dfa6374f37661498954e69b19e
  input_taxonomy_seed_sd3_aggregate_digest_status: matched_rank351_before_counting
  ```
- The 40 SD3 children are exactly the rank-351 restartable children under
  the six all-lower-eighth SD2 survivors:
  ```text
  AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0
  AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0
  AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0
  AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0
  AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0
  AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0
  ```
- Raw SD3 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N00_j: closed q_j in [0,1/8], raw 0 < q_j <= 1/8
  N01_j: closed q_j in [1/8,1/4], raw 1/8 < q_j <= 1/4
  Lo_j: 0 <= h_j <= H
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD3 internal faces `q_j=1/8` are assigned to the lower `N00_j` child.
  - Complement `Lo` faces retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-351 SD3 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd2_batch_1.md`.
  - The aggregate SHA-256 digest
    `3c093c4f56ed325016c4b212a56db96e641f89dfa6374f37661498954e69b19e`
    matched before any outcome was counted.
  - Each of the 40 declared SD3 children was processed once.
  - Selected-leaf emptiness was tested first using the exact selected
    `BND_(2,4)` predicates:
    ```text
    Delta_0=1
    S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i)
    S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23 > 0
    S_24 <= 0
    ```
  - Hurwitz emptiness was then tested using the fifth-order determinant
    formulas in `routes/computation_spr5_encoding_1.md`. All Hurwitz-empty
    cells in this batch used `k2,Delta4<=0`.
  - Seven SD3 children survived selected-leaf and Hurwitz emptiness. The local
    `uv run python` environment had no `numpy`, `scipy`, or `sympy`, so no LP
    backend was available for an adaptive cell-constant selector. No accepted
    active-row replay data or Shape C open-face certificate was available in
    the required inputs. Each survivor was therefore replaced by a finite
    restartable SD4 strict-coordinate subdivision list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 40 rank-351 taxonomy-seed SD3
  subchildren. The 42 new SD4 children are restartable pending children, not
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

Selected-empty certificates below use `S_23` with all Bernstein coefficients
nonpositive on the closed SD3 box. Hurwitz-empty certificates use
`k2,Delta4` with all Bernstein coefficients nonpositive on the closed SD3 box.

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: f91cbed2f32069f2c9561d320ee02a0a5902900eff639036698681f9352c03f8
empty_status_digest_sha256: af35c4e9a79528d10ed7cc9428530c4cef772b359279c780de4e3a1788557279
subdivided_status_digest_sha256: 204588d643b036baf41cb8ea031e863175f0656a73f9e5253755668c68e79e51
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=16 | child_digest=9f79938917e3679c2f238d981b3964dd700d7ef2894ba6f5997111ca3bc9afae
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N01 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N01_h5N00 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N01_h5N01 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N00_h5N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N00_h5N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N01_h5N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N01_h3N01_h5N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N00_h5N00 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N00_h5N01 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N01_h5N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N00_h3N01_h5N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N00_h5N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N00_h5N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N01_h5N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N01_h2N01_h3N01_h5N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=8 | child_digest=6e433331405f9cf3acf3b9c8b12bced2e05293f12b8cbf2ce5f5a1992edc6034
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N01 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N01_h5N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N01_h5N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N00_h5N00 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N00_h5N01 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N01_h5N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N01_h2N01_h5N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=4 | child_digest=19261ae31a47edcdbc2326e00391fa2f3653d85029b90da7a2206fbcf2bb6b72
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N01 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N01_h3N00 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N01_h3N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=8 | child_digest=7893dfe428e3e6ea119257d699fa5b093955bc901da52789e3480ee57764804e
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N01 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N01_h4N00 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N01_h4N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N00_h4N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N00_h4N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N01_h4N00 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N01_h3N01_h4N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=2 | child_digest=fccb266dacd279dddec0115ccd3e103e1f60b4fde1a8c19bd38315671d418317
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01 | status=subdivided | cert=SD4_strict_coordinate_halving | children=2 | child_digest=9712a25f82bb5974e304d8dd27bf8eea6a1806a6c7166279d6e624388e374bc0
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=2 | child_digest=e99697480d0261fa5dadc0d40d23c37ea1bce763a60acb67d19f1f81e09e0a98
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N01 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD3 children | selected-leaf empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD4 children |
|---|---:|---:|---:|---:|---:|---:|---:|
| `AX_1235__...__SD2__h1N0_h2N0_h3N0_h5N0` | 16 | 10 | 5 | 0 | 0 | 1 | 16 |
| `AX_125__...__SD2__h1N0_h2N0_h5N0` | 8 | 4 | 3 | 0 | 0 | 1 | 8 |
| `AX_13__...__SD2__h1N0_h3N0` | 4 | 1 | 2 | 0 | 0 | 1 | 4 |
| `AX_234__...__SD2__h2N0_h3N0_h4N0` | 8 | 5 | 2 | 0 | 0 | 1 | 8 |
| `AX_5__...__SD2__h5N0` | 2 | 0 | 0 | 0 | 0 | 2 | 4 |
| `AX_2__...__SD2__h2N0` | 2 | 1 | 0 | 0 | 0 | 1 | 2 |
| total | 40 | 21 | 12 | 0 | 0 | 7 | 42 |

### Selector And Open-Face Stage
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: computation-readiness check for Q(alpha) cell-constant LP/active-row replay
normalization_b0: 1 required for any accepted adaptive replay
c5_positive_requirement: required for any accepted adaptive replay
LP_backend_modules: numpy=0, scipy=0, sympy=0
exact_active_row_status: no accepted active-row data available from required inputs
accepted_selector_certificates: 0
open_face_shape_C_certificates: 0
```

This is a local certificate-format limitation only. It is not no-common-`P^5`
evidence, not an obstruction, and not an infeasibility certificate. Because
each survivor is replaced by a finite restartable child list below, it is not
a remaining blocker for the declared 40-input batch.

### SD4 Restart List
For each subdivided `N00` SD3 child, every strict coordinate interval
`q_j in [0,1/8]` was split once at `q_j=1/16`. The internal face
`q_j=1/16` is assigned to the lower child:

```text
N000_j: closed q_j in [0,1/16], raw 0 < q_j <= 1/16
N001_j: closed q_j in [1/16,1/8], raw 1/16 < q_j <= 1/8
```

For the surviving `AX_5` `N01` child, `q_5 in [1/8,1/4]` was split at
`q_5=3/16`, with the internal face assigned to the lower child:

```text
N010_5: closed q_5 in [1/8,3/16], raw 1/8 < q_5 <= 3/16
N011_5: closed q_5 in [3/16,1/4], raw 3/16 < q_5 <= 1/4
```

Canonical SD4 lines are newline-terminated. The aggregate digest is:

```text
new_sd4_children_expected: 42
new_sd4_aggregate_digest_sha256: 164440ff80cc11434fedc82ee834b13c25248472755bbc6e0a3fc33c85c5ee75
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[0,1/16]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N000_h5N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N001_h5N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N000_h3N001_h5N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N000_h5N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N000_h5N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N001_h5N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N000_h2N001_h3N001_h5N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N000_h5N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[0,1/16]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N000_h5N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N001_h5N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N000_h3N001_h5N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N000_h5N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N000_h5N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h5:q=[1/16,1/8]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N001_h5N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h5:q=[0,1/16]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0__SD3__h1N00_h2N00_h3N00_h5N00__SD4__h1N001_h2N001_h3N001_h5N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h5:q=[0,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N000_h5N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h5:q=[1/16,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N001_h5N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h5:q=[0,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N000_h2N001_h5N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N000_h5N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h5:q=[0,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N000_h5N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h5:q=[1/16,1/8]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N001_h5N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h5:q=[0,1/16]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0__SD3__h1N00_h2N00_h5N00__SD4__h1N001_h2N001_h5N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h5:q=[1/16,1/8]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N000 | h1:q=[0,1/16]; h3:q=[0,1/16]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N000_h3N001 | h1:q=[0,1/16]; h3:q=[1/16,1/8]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N001_h3N000 | h1:q=[1/16,1/8]; h3:q=[0,1/16]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0__SD3__h1N00_h3N00__SD4__h1N001_h3N001 | h1:q=[1/16,1/8]; h3:q=[1/16,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N000 | h2:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N000_h4N001 | h2:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N001_h4N000 | h2:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N000_h3N001_h4N001 | h2:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N000_h4N000 | h2:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N000_h4N001 | h2:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N001_h4N000 | h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0__SD3__h2N00_h3N00_h4N00__SD4__h2N001_h3N001_h4N001 | h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N000 | h5:q=[0,1/16]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N00__SD4__h5N001 | h5:q=[1/16,1/8]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N010 | h5:q=[1/8,3/16]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0__SD3__h5N01__SD4__h5N011 | h5:q=[3/16,1/4]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N000 | h2:q=[0,1/16]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0__SD3__h2N00__SD4__h2N001 | h2:q=[1/16,1/8]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1
rank_or_sidecar: 355
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 351
input_taxonomy_seed_sd3_children_expected: 40
input_taxonomy_seed_sd3_children_processed: 40
input_taxonomy_seed_sd3_digest_sha256: 3c093c4f56ed325016c4b212a56db96e641f89dfa6374f37661498954e69b19e
selected_leaf_empty_children: 21
Hurwitz_empty_children: 12
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 7
declared_sd3_children_still_pending: 0
new_sd4_children_expected: 42
new_sd4_children_pending: 42
new_sd4_aggregate_digest_sha256: 164440ff80cc11434fedc82ee834b13c25248472755bbc6e0a3fc33c85c5ee75
selector_stage_accepted_certificates: 0
selector_stage_blocker: no local LP backend; no accepted active-row or Shape C certificate in required inputs
status_table_digest_sha256: f91cbed2f32069f2c9561d320ee02a0a5902900eff639036698681f9352c03f8
empty_status_digest_sha256: af35c4e9a79528d10ed7cc9428530c4cef772b359279c780de4e3a1788557279
subdivided_status_digest_sha256: 204588d643b036baf41cb8ea031e863175f0656a73f9e5253755668c68e79e51
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK351_TAXONOMY_SEED_SD3_BATCH_PROCESSED = 40
  SELECTED_LEAF_EMPTY = 21
  HURWITZ_EMPTY = 12
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 7
  NEW_SD4_RESTARTABLE_CHILDREN = 42
  DECLARED_SD3_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 40 rank-351
    taxonomy-seed SD3 subchildren.
  - The 21 selected-empty SD3 children are locally empty for selected
    `BND_(2,4)` by the sufficient closed-box certificate `S_23<=0`.
  - The 12 Hurwitz-empty SD3 children are locally empty for Hurwitz-open
    selected contributions by the sufficient closed-box certificate
    `k2,Delta4<=0`.
  - The remaining seven SD3 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD4
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 42 new SD4 children.
  - Continue the larger strict alpha-exterior lane outside this 40-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-351 40 taxonomy-seed SD3 subchild batch only:
every declared SD3 subchild was selected-leaf empty, Hurwitz empty, or replaced
by a finite restartable SD4 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md
