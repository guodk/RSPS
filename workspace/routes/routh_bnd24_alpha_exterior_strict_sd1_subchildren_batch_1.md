# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/synthesis_after_alpha_exterior_strict_sidecars_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 30 rank-343 SD1 subchildren with aggregate digest
  `2772d9cb1be9959c03f47cf0d5c83ba43c1f2f183e36b6ed369abb5e64bd31fa`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein/active-row replays described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route certificate, or sidecar output was edited.

Source checksums read in this run:

```text
1deea2fc30e209c664d4d55a6255242d0648cafe6cf0da5a0744f32da2858db0  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
583f53faf4a620188affb9bbe63608fa6fd06646c1468d834bded8ae2a213af4  routes/synthesis_after_alpha_exterior_strict_sidecars_1.md
2bd357eaa3a5db982728d2023951caace80226330a9bfe245f11b00e791b05e9  routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
170b324b129eba49226319f164ded6d7d011c66baa05687787b97a31f738d18c  routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 346
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD1 subchildren: exactly the rank-343 finite list consisting of
  `16+8+4+2=30` children under the four representative parents
  ```text
  AX_1234__StrictStrictStrictStrictLo
  AX_123__StrictStrictStrictLoHi0
  AX_12__StrictStrictLoLoLo
  AX_1__StrictLoLoLoLo
  ```
- Input digest check:
  ```text
  sd1_children_expected: 30
  sd1_aggregate_digest_sha256: 2772d9cb1be9959c03f47cf0d5c83ba43c1f2f183e36b6ed369abb5e64bd31fa
  sd1_aggregate_digest_status: matched_rank343
  ```
- Raw subchild semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD1 N_j: closed q_j in [0,1/2], raw 0 < q_j <= 1/2
  SD1 F_j: closed q_j in [1/2,1], raw 1/2 < q_j < 1
  Lo_j:     0 <= h_j <= H
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - Strict upper faces `q_j=1`, equivalently `h_j=U_j`, are auxiliary OUT
    faces, not raw strict-exterior ownership.
  - SD1 internal face `q_j=1/2` is assigned to the `N_j` child, following
    rank 343.
  - Complement band faces retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-343 SD1 list was reconstructed and its SHA-256 digest
    matched the declared digest before any tests were run.
  - Each of the 30 SD1 children was processed once.
  - The exact selected-leaf empty test used tensor-Bernstein coefficients over
    `Q(alpha)` for the selected predicate
    `S_23=2 Delta_3(k_2)-Delta_2(k_2)`.
  - The exact Hurwitz empty test used the audited fifth-order determinant
    formulas from `routes/computation_spr5_encoding_1.md`.
  - For the four children not emptied by selected-leaf/Hurwitz tests, fixed
    `(s+1)^5`, high-corner, rank-114, and full-grid active-row
    `cell_constant` selector replays were attempted in the `b0=1` chart with
    `c5>0`.
  - No upper `q_j=1` Shape C repair was needed for the four unresolved
    children, because all four were all-`N` strict-coordinate children with
    closed `q_j<=1/2`. The children with `F` coordinates were already closed
    by selected-leaf emptiness.
  - The four non-empty/non-certified SD1 children were replaced by finite SD2
    strict-coordinate child lists.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 30 SD1 subchildren.

## Evidence

### Exact Method
The computations were run as `uv run python -B -` using Python
standard-library `fractions.Fraction`. No persistent scratch script was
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

For active selector replay, the full target row degree was fixed to
`(1,1,1,1,1,5)`, giving

```text
4 vertices * 40 u-slabs * 32 height-corners * 6 u-Bernstein rows
  = 30720 rows
```

per unresolved SD1 child.

### Local Outcomes
The status table below is canonical newline-terminated data; its digest is

```text
status_table_digest_sha256: fd1da28cd01682bb5cb60cf8731a53b43196df55a39292fd04fde7ad28be2453
empty_status_digest_sha256: f509ff8edf71bb485b76a9e9b6aabb6c42e2884678f33fb70136d51e352b0b4d
subdivided_status_digest_sha256: 0cad930161b40a7e695140be5f3e75f1457e99ff0e66a90e58b8a8d4a5615be4
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N | status=subdivided | cert=SD2_strict_coordinate_halving | children=16 | child_digest=0b45cf4514478ab59a854dc32f52d626b5ce965f7716e067a4bc78e163df400d
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3N_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2F_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3N_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2N_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3N_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1F_h2F_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N | status=subdivided | cert=SD2_strict_coordinate_halving | children=8 | child_digest=c28eac509fbc195946c63a19174056cab3a78a1ff295d437681df32b932e4ffa
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2F_h3N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2F_h3F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2N_h3N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2N_h3F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2F_h3N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1F_h2F_h3F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N | status=subdivided | cert=SD2_strict_coordinate_halving | children=4 | child_digest=54875bb9c8dda81933f3954347dc789dfb4645ec2091f394dc73dbceee01acaf
AX_12__StrictStrictLoLoLo__SD1__h1N_h2F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1F_h2N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1F_h2F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1__StrictLoLoLoLo__SD1__h1N | status=subdivided | cert=SD2_strict_coordinate_halving | children=2 | child_digest=5e58bb08d75de7b389cafd4f87c85a10b245b946728367bc7627e24b8c46f757
AX_1__StrictLoLoLoLo__SD1__h1F | status=empty | cert=S_23_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD1 children | empty | certified | subdivided | SD2 children |
|---|---:|---:|---:|---:|---:|
| `AX_1234__StrictStrictStrictStrictLo` | 16 | 15 | 0 | 1 | 16 |
| `AX_123__StrictStrictStrictLoHi0` | 8 | 7 | 0 | 1 | 8 |
| `AX_12__StrictStrictLoLoLo` | 4 | 3 | 0 | 1 | 4 |
| `AX_1__StrictLoLoLoLo` | 2 | 1 | 0 | 1 | 2 |
| total | 30 | 26 | 0 | 4 | 30 |

### Selector Replay On The Four Subdivided SD1 Children
Each of the four all-`N` SD1 children was tested with fixed `(s+1)^5`,
the high-corner selector, the rank-114 selector, and a full-grid active-row
cell-constant replay over `Q(alpha)`. In all four active replays the solved
candidate had `c5>0`, but at least one full-grid row was exactly negative.
No selector certificate is accepted from these failures.

| child | rows | active `c5` | active replay status | first failed active row |
|---|---:|---:|---|---|
| `AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N` | 30720 | `4/3` | failed | `k2`, slab `[1/8,1/4]`, index `(0,0,0,0,0,3)` |
| `AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N` | 30720 | `102400000/71982543` | failed | `k2`, slab `[1/8,1/4]`, index `(0,0,0,0,0,3)` |
| `AX_12__StrictStrictLoLoLo__SD1__h1N_h2N` | 30720 | `4/3` | failed | `k1`, slab `[1/8,1/4]`, index `(0,0,0,0,0,4)` |
| `AX_1__StrictLoLoLoLo__SD1__h1N` | 30720 | `4/3` | failed | `k1`, slab `[1/8,1/4]`, index `(0,0,0,0,0,3)` |

The first simple-selector blockers in the full row replay were:

```text
AX_1234 all-N:
  fixed:   k1 [3/4,7/8] idx=(1,0,1,0,0,5), value 87/16384 - (63/512) alpha < 0
  high:    k1 [7/8,15/16] idx=(1,0,1,0,0,5), value -10872477/8388608 - (202275/131072) alpha < 0
  rank114: k1 [7/8,15/16] idx=(1,0,1,0,0,5), exact Q(alpha) value < 0

AX_123 all-N:
  fixed:   k1 [3/4,7/8] idx=(1,0,1,0,0,5), value 1060607973/209715200000 - (259/2048) alpha < 0
  high:    k1 [7/8,15/16] idx=(1,0,1,0,0,5), value -139371883880031/107374182400000 - (1834935/1048576) alpha < 0
  rank114: k1 [7/8,15/16] idx=(1,0,1,0,0,5), exact Q(alpha) value < 0

AX_12 all-N:
  fixed:   k2 [5/16,3/8] idx=(1,1,0,0,0,5), value -991/16384 - (135/2048) alpha < 0
  high:    k1 [15/16,31/32] idx=(1,0,0,0,0,1), value -32023711/16777216 - (7719885/4194304) alpha < 0
  rank114: k1 [15/16,31/32] idx=(1,0,0,0,0,1), exact Q(alpha) value < 0

AX_1 all-N:
  fixed:   k2 [3/8,7/16] idx=(1,0,0,0,0,1), value -951/32768 - (471/8192) alpha < 0
  high:    k1 [15/16,31/32] idx=(1,0,0,0,0,1), value -32023711/16777216 - (18392943/4194304) alpha < 0
  rank114: k1 [15/16,31/32] idx=(1,0,0,0,0,1), exact Q(alpha) value < 0
```

These are certificate-format failures only. They are not no-common-`P^5`
evidence and not obstruction evidence.

### SD2 Restart List
For each subdivided all-`N` SD1 child, every strict coordinate interval
`q_j in [0,1/2]` was split once at `q_j=1/4`. The internal face `q_j=1/4`
is assigned to the `N0` child:

```text
N0_j: closed q_j in [0,1/4], raw 0 < q_j <= 1/4
N1_j: closed q_j in [1/4,1/2], raw 1/4 < q_j <= 1/2
```

Canonical SD2 lines are newline-terminated. The aggregate digest is:

```text
sd2_children_expected: 30
sd2_aggregate_digest_sha256: 986a810f9c202b513f55009160ea3022c8cd2d2f620e42230aec8b98358116f6
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N1_h4N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N1_h4N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N0_h4N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N0_h4N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N1_h4N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N1_h4N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N0_h4N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N0_h4N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N1_h4N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N1_h4N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N0_h4N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N0_h4N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N1_h4N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N1_h4N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[0,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h3:q=[1/4,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N1_h3N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[0,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N1_h3N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N0_h3N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[0,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N0_h3N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h3:q=[1/4,1/2]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N1_h3N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[0,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N1_h3N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h3:q=[1/4,1/2]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0 | h1:q=[0,1/4]; h2:q=[0,1/4]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N1_h2N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N1_h2N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0 | h1:q=[0,1/4]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N1 | h1:q=[1/4,1/2]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1
rank_or_sidecar: 346
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 343
input_sd1_children_expected: 30
input_sd1_children_processed: 30
input_sd1_digest_sha256: 2772d9cb1be9959c03f47cf0d5c83ba43c1f2f183e36b6ed369abb5e64bd31fa
selected_leaf_empty_children: 26
Hurwitz_empty_children: 0
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 4
declared_sd1_children_still_pending: 0
new_sd2_children_expected: 30
new_sd2_children_pending: 30
new_sd2_aggregate_digest_sha256: 986a810f9c202b513f55009160ea3022c8cd2d2f620e42230aec8b98358116f6
adaptive_selector_rows_per_subdivided_child: 30720
open_face_shape_C_status: not_needed_for_unresolved_all_N_children
status_table_digest_sha256: fd1da28cd01682bb5cb60cf8731a53b43196df55a39292fd04fde7ad28be2453
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK343_SD1_BATCH_PROCESSED = 30
  SELECTED_LEAF_EMPTY = 26
  HURWITZ_EMPTY = 0
  CERTIFIED_BY_SELECTOR = 0
  SUBDIVIDED = 4
  NEW_SD2_RESTARTABLE_CHILDREN = 30
  DECLARED_SD1_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 30 SD1
    subchildren from rank 343.
  - The 26 empty SD1 children are locally empty for selected `BND_(2,4)`
    by the sufficient certificate `S_23<=0` on their closed SD1 boxes.
  - The remaining four SD1 children have no accepted selector certificate in
    this packet and are replaced by finite restartable SD2 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 30 new SD2 children.
  - Continue the larger strict alpha-exterior lane outside this 30-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-343 30 SD1 subchild batch only: every
declared SD1 subchild was either selected-leaf empty or replaced by a finite
restartable SD2 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
