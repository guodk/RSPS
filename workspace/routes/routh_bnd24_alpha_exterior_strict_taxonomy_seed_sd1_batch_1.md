# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 40 rank-347 taxonomy-seed SD1 subchildren with
  aggregate digest
  `df41805106eed39d59db3f5e91e26714f30a59ee70e3b70e404582d418900379`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` selected/Hurwitz Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route certificate, or sidecar output was edited.

Source checksums read in this run:

```text
18af6aa3e7da46e7d751b6efc654eb8be9aeaee589e8565f165a0bc951515b10  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
0d5b43d4a04088d0feeffad862a35868121dd7283a04265bfbfe32d822850586  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
744e02b49e16a1d8fb2849eb54a63c203dc107e0d67f4690ebf8485916e4c86c  routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 349
  input_source_rank = 347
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
- Input SD1 subchildren: exactly the rank-347 finite list consisting of
  `16+8+4+8+2+2=40` children under the six taxonomy-seed parents
  ```text
  AX_1235__StrictStrictStrictLoStrict
  AX_125__StrictStrictLoLoStrict
  AX_13__StrictLoStrictLoLo
  AX_234__LoStrictStrictStrictLo
  AX_5__LoLoLoLoStrict
  AX_2__LoStrictLoLoLo
  ```
- Input digest check:
  ```text
  taxonomy_seed_sd1_children_expected: 40
  taxonomy_seed_sd1_aggregate_digest_sha256: df41805106eed39d59db3f5e91e26714f30a59ee70e3b70e404582d418900379
  taxonomy_seed_sd1_aggregate_digest_status: matched_rank347
  ```
- Raw subchild semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD1 N_j: closed q_j in [0,1/2], raw 0 < q_j <= 1/2
  SD1 F_j: closed q_j in [1/2,1], raw 1/2 < q_j < 1
  Lo_j:     0 <= h_j <= H
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - Strict upper faces `q_j=1`, equivalently `h_j=U_j`, are auxiliary OUT
    faces, not raw strict-exterior ownership.
  - SD1 internal face `q_j=1/2` is assigned to the `N_j` child, following
    rank 347.
  - Complement `Lo` band faces retain the earlier closed-face priority
    convention.

## Exhaustiveness
- Argument:
  - The canonical rank-347 SD1 list was reconstructed and its SHA-256 digest
    matched the declared digest before any cell outcome was counted.
  - Each of the 40 SD1 children was processed once.
  - The selected-leaf empty test used tensor-Bernstein coefficients over
    `Q(alpha)` for the selected predicates
    `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`.
  - The first accepted selected-empty certificate in this batch was either
    `S_15<=0` or `S_23<=0` on the closed SD1 box.
  - The Hurwitz empty test used the fifth-order determinant formulas from
    `routes/computation_spr5_encoding_1.md`; no child was Hurwitz-empty after
    the selected-leaf pass.
  - Six all-`N` strict-coordinate children survived selected/Hurwitz
    emptiness. The local environment had no `numpy`, `scipy`, or `sympy` LP
    backend; exact active-row Gaussian replay over `Q(alpha)` was attempted
    but did not complete in this sidecar. No selector certificate is accepted
    from that stage.
  - Since no `b0=1`, `c5>0` cell-constant selector certificate was accepted
    for the six survivors, and no open-face Shape C certificate was available,
    each survivor was replaced by a finite SD2 strict-coordinate child list.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 40 rank-347 taxonomy-seed SD1
  subchildren. The 40 new SD2 children are restartable pending children, not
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

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: 367e6e0169c768d3990abccab49d550441c76883fff86e0e731848fd1ab531a8
empty_status_digest_sha256: 0db6111efe7a7906d33a8e7e6ef23b6c8ceba4fc179cfbf07305e343b910c8b7
subdivided_status_digest_sha256: 523e5a148006d266c69e327f101ef8a26baa0e3a64a1598cb1c6687ae516de03
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=16 | child_digest=6b97247a99fb13fe8e86d215f1a515dde0f759fb34cd43261370a34983f4ea9e
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3F_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3N_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2F_h3F_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3N_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2N_h3F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3N_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1235__StrictStrictStrictLoStrict__SD1__h1F_h2F_h3F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=8 | child_digest=af777b61907498cad98c5e932e0f35b312f668dc1ade5e6e3b87c75b16e799f3
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2F_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2N_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_125__StrictStrictLoLoStrict__SD1__h1F_h2F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=4 | child_digest=8f6df4f07339a1b4ff437c1b5d46108c5a5a0715090aadf86b27d65c74f24546
AX_13__StrictLoStrictLoLo__SD1__h1N_h3F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1F_h3N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_13__StrictLoStrictLoLo__SD1__h1F_h3F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=8 | child_digest=de6ee4a52d53d014951716b1a605e6aebfb11729796e5ee05ea415b61fec5b23
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3N_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_234__LoStrictStrictStrictLo__SD1__h2F_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_5__LoLoLoLoStrict__SD1__h5N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=2 | child_digest=9d21f7167d5726bc83dffc9982a11278ca67f69264d6c3612decd938cdd1ba70
AX_5__LoLoLoLoStrict__SD1__h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_2__LoStrictLoLoLo__SD1__h2N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=2 | child_digest=caeafc26c6349f2ae7db96f8fa5c9f1d848f71b33c56aee0bcafba33f82f17da
AX_2__LoStrictLoLoLo__SD1__h2F | status=empty | cert=S_23_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD1 children | selected-leaf empty | Hurwitz empty | certified | subdivided | SD2 children |
|---|---:|---:|---:|---:|---:|---:|
| `AX_1235__StrictStrictStrictLoStrict` | 16 | 15 | 0 | 0 | 1 | 16 |
| `AX_125__StrictStrictLoLoStrict` | 8 | 7 | 0 | 0 | 1 | 8 |
| `AX_13__StrictLoStrictLoLo` | 4 | 3 | 0 | 0 | 1 | 4 |
| `AX_234__LoStrictStrictStrictLo` | 8 | 7 | 0 | 0 | 1 | 8 |
| `AX_5__LoLoLoLoStrict` | 2 | 1 | 0 | 0 | 1 | 2 |
| `AX_2__LoStrictLoLoLo` | 2 | 1 | 0 | 0 | 1 | 2 |
| total | 40 | 34 | 0 | 0 | 6 | 40 |

### Selector And Open-Face Stage
For the six all-`N` survivors, no selected-leaf or Hurwitz empty certificate
was found. The next prescribed selector stage did not produce an accepted
certificate:

```text
selector_mode_attempted: cell_constant / active-row replay
normalization_b0: 1
c5_positive_requirement: enforced for any acceptable replay
LP_backend_status: unavailable; numpy/scipy/sympy not installed
exact_active_row_status: attempted; no completed accepted replay in this sidecar
accepted_selector_certificates: 0
open_face_shape_C_certificates: 0
```

This is a local certificate-format blocker only. It is not no-common-`P^5`
evidence, not an obstruction, and not an infeasibility certificate. Because
each survivor is replaced by a finite restartable child list below, it is not
a remaining blocker for the declared 40-input batch.

### SD2 Restart List
For each subdivided all-`N` SD1 child, every strict coordinate interval
`q_j in [0,1/2]` was split once at `q_j=1/4`. The internal face `q_j=1/4`
is assigned to the `N0_j` child:

```text
N0_j: closed q_j in [0,1/4], raw 0 < q_j <= 1/4
N1_j: closed q_j in [1/4,1/2], raw 1/4 < q_j <= 1/2
```

Canonical SD2 lines are newline-terminated. The aggregate digest is:

```text
new_sd2_children_expected: 40
new_sd2_aggregate_digest_sha256: 5bc5422c343450933f11817ddf1b9664fbb5841376988b219d90f89c45fd499a
```

```text
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[0,1/4]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N0_h5N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N1_h5N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N0_h3N1_h5N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N0_h5N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N0_h5N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N1_h5N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N0_h2N1_h3N1_h5N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N0_h5N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[0,1/4]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N0_h5N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N1_h5N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N0_h3N1_h5N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N0_h5N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N0_h5N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N1_h5N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1235__StrictStrictStrictLoStrict__SD1__h1N_h2N_h3N_h5N__SD2__h1N1_h2N1_h3N1_h5N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h5:q=[0,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N0_h5N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h5:q=[1/4,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N1_h5N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h5:q=[0,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N0_h2N1_h5N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N0_h5N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h5:q=[0,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N0_h5N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h5:q=[1/4,1/2]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N1_h5N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h5:q=[0,1/4]
AX_125__StrictStrictLoLoStrict__SD1__h1N_h2N_h5N__SD2__h1N1_h2N1_h5N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N0 | h1:q=[0,1/4]; h3:q=[0,1/4]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N0_h3N1 | h1:q=[0,1/4]; h3:q=[1/4,1/2]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N1_h3N0 | h1:q=[1/4,1/2]; h3:q=[0,1/4]
AX_13__StrictLoStrictLoLo__SD1__h1N_h3N__SD2__h1N1_h3N1 | h1:q=[1/4,1/2]; h3:q=[1/4,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N0 | h2:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N0_h4N1 | h2:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N1_h4N0 | h2:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N0_h3N1_h4N1 | h2:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N0_h4N0 | h2:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N0_h4N1 | h2:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N1_h4N0 | h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_234__LoStrictStrictStrictLo__SD1__h2N_h3N_h4N__SD2__h2N1_h3N1_h4N1 | h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N0 | h5:q=[0,1/4]
AX_5__LoLoLoLoStrict__SD1__h5N__SD2__h5N1 | h5:q=[1/4,1/2]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N0 | h2:q=[0,1/4]
AX_2__LoStrictLoLoLo__SD1__h2N__SD2__h2N1 | h2:q=[1/4,1/2]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1
rank_or_sidecar: 349
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 347
input_taxonomy_seed_sd1_children_expected: 40
input_taxonomy_seed_sd1_children_processed: 40
input_taxonomy_seed_sd1_digest_sha256: df41805106eed39d59db3f5e91e26714f30a59ee70e3b70e404582d418900379
selected_leaf_empty_children: 34
Hurwitz_empty_children: 0
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 6
declared_sd1_children_still_pending: 0
new_sd2_children_expected: 40
new_sd2_children_pending: 40
new_sd2_aggregate_digest_sha256: 5bc5422c343450933f11817ddf1b9664fbb5841376988b219d90f89c45fd499a
selector_stage_accepted_certificates: 0
selector_stage_blocker: no local LP backend; exact active-row replay produced no accepted certificate before subdivision
status_table_digest_sha256: 367e6e0169c768d3990abccab49d550441c76883fff86e0e731848fd1ab531a8
empty_status_digest_sha256: 0db6111efe7a7906d33a8e7e6ef23b6c8ceba4fc179cfbf07305e343b910c8b7
subdivided_status_digest_sha256: 523e5a148006d266c69e327f101ef8a26baa0e3a64a1598cb1c6687ae516de03
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK347_TAXONOMY_SEED_SD1_BATCH_PROCESSED = 40
  SELECTED_LEAF_EMPTY = 34
  HURWITZ_EMPTY = 0
  CERTIFIED_BY_SELECTOR = 0
  SUBDIVIDED = 6
  NEW_SD2_RESTARTABLE_CHILDREN = 40
  DECLARED_SD1_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 40 rank-347
    taxonomy-seed SD1 subchildren.
  - The 34 empty SD1 children are locally empty for selected `BND_(2,4)` by
    sufficient closed-box certificates `S_15<=0` or `S_23<=0`.
  - The remaining six SD1 children have no accepted selector certificate in
    this packet and are replaced by finite restartable SD2 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 40 new SD2 children.
  - Continue the larger strict alpha-exterior lane outside this 40-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-347 40 taxonomy-seed SD1 subchild batch only:
every declared SD1 subchild was either selected-leaf empty or replaced by a
finite restartable SD2 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd1_batch_1.md
