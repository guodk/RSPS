# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 42 rank-352 second-taxonomy-seed SD1 subchildren
  with expected aggregate digest
  `83261d14daae2d2e81bde0d049f19fafe47a0857108c0abb505908678f9597c6`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` directed Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route packet, or sidecar output was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
01056de845af221e04b2b8d33e59598f5380137bf0bf17f49b7cf8a3c5782b10  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
e2833b453d3cd955e477523d405e4723f9363be28ba663fb46cd46fe43085456  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
0d5b43d4a04088d0feeffad862a35868121dd7283a04265bfbfe32d822850586  routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_1.md
2bd357eaa3a5db982728d2023951caace80226330a9bfe245f11b00e791b05e9  routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 356
  input_source_rank = 352
  directed_policy_source_rank = 353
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
- Input universe:
  - Exactly the 42 SD1 child lines in
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_guided_batch_seed_2.md`.
  - The canonical list was reconstructed before outcome counting.
  - Digest status:
    ```text
    seed2_sd1_children_expected: 42
    seed2_sd1_aggregate_digest_expected_sha256: 83261d14daae2d2e81bde0d049f19fafe47a0857108c0abb505908678f9597c6
    seed2_sd1_aggregate_digest_observed_sha256: 83261d14daae2d2e81bde0d049f19fafe47a0857108c0abb505908678f9597c6
    seed2_sd1_aggregate_digest_status: matched
    ```
- Raw subchild semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD1 N_j: closed q_j in [0,1/2], raw 0 < q_j <= 1/2
  SD1 F_j: closed q_j in [1/2,1], raw 1/2 < q_j < 1
  Lo_j:     0 <= h_j <= H
  Mid_j:    H <= h_j <= G
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - Strict upper faces `q_j=1`, equivalently `h_j=U_j`, are auxiliary OUT
    faces, not raw strict-exterior ownership.
  - SD1 internal face `q_j=1/2` is assigned to the `N_j` child, following the
    rank-352 packet.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier
    closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-352 SD1 list was reconstructed and its SHA-256 digest
    matched the expected digest before any cell outcome was counted.
  - Each of the 42 SD1 children was processed exactly once.
  - The rank-353 directed row policy was used:
    1. first test `S_23=2 Delta3(k2)-Delta2(k2)` by tensor Bernstein
       coefficients on the closed child box;
    2. if that failed and coordinate 5 was a strict coordinate, test
       `S_15=2 Delta5(k1)-Delta4(k1)`;
    3. if those failed, test `k2,Delta4` Hurwitz emptiness.
  - A selected-empty certificate was accepted only when all Bernstein
    coefficients of the selected row were nonpositive on the closed child box.
  - A Hurwitz-empty certificate was accepted only when all Bernstein
    coefficients of `k2,Delta4` were nonpositive on the closed child box.
  - No adaptive `Q(alpha)` selector certificate was accepted. The local
    environment has no `numpy`, `scipy`, or `sympy`; no replayable exact
    cell-constant selector ledger was available for the six survivors.
  - No open-face certificate was accepted. The factor ledger rejects simple
    Shape C/factor shortcuts without exact zero-locus or weighted strictness
    data, and no such survivor-specific ledger was available here.
  - Every SD1 child not emptied by the directed rows was replaced by a finite
    exact SD2 strict-coordinate quartering list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 42 rank-352 second-seed SD1 children.
  The 42 new SD2 children are restartable pending children, not certified
  leaves.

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

Directed rows used the degree vectors recorded in the rank-353 factor ledger:

```text
S_23 degree vector:        (2,1,2,1,1)
S_15 degree vector:        (2,2,2,2,3)
k2_Delta4 degree vector:   (2,2,2,2,2)
```

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: c37b8144cb6954cab064def91d7acda17cab5f9dcdf6ddaac6d8a26aae88e77b
empty_status_digest_sha256: 870c330bfab38cc52d96acf36037f83f710acdf5b3be46436a32ff71a8ad0891
subdivided_status_digest_sha256: 2c7b44f74c9f7fa7ddf14f398de667dc8c55c74111e5efc3ce36c176429b4a94
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=16 | child_digest=a01a88f113d0044b028bf56ec6d713aa1e8cddbb3e5cf447c83f323f41e15ee7
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4N_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2F_h4F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4N_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2N_h4F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4N_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1F_h2F_h4F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=8 | child_digest=074b53677634dcae7bd212715e89152c3381e2a6c52b7910c0a03dbbbbb75f13
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4N_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4N_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2F_h4F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=8 | child_digest=c2589803ffb620effe24067056ffd912ece36c053f37abf6eeab1b5faaf12591
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3N_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1F_h3F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=4 | child_digest=6fdd88974ade6b7fa94575b3e754a0b654cdc4b2749246c71058796049a7cb60
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2F_h4N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2F_h4F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=4 | child_digest=61dd0ef2f5b4a225bb161d20bc5a240713f5b5216acf78eeb10777ab32733d00
AX_35__MidLoStrictLoStrict__SD1__h3N_h5F | status=empty | cert=S_15_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3F_h5N | status=empty | cert=S_23_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3F_h5F | status=empty | cert=S_23_all_bernstein_nonpositive
AX_3__LoMidStrictLoHi0__SD1__h3N | status=subdivided | cert=SD2_strict_coordinate_quartering | children=2 | child_digest=e10d92ed8dccbcebc9a82d0d1d8d3ab4df02c9afb0dc2e3f2ac99806d139dc31
AX_3__LoMidStrictLoHi0__SD1__h3F | status=empty | cert=S_23_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD1 children | S_23 empty | S_15 empty | Hurwitz empty | selector/open-face certified | subdivided | SD2 children |
|---|---:|---:|---:|---:|---:|---:|---:|
| `AX_1245__StrictStrictLoStrictStrict` | 16 | 14 | 1 | 0 | 0 | 1 | 16 |
| `AX_245__LoStrictMidStrictStrict` | 8 | 6 | 1 | 0 | 0 | 1 | 8 |
| `AX_134__StrictMidStrictStrictLo` | 8 | 7 | 0 | 0 | 0 | 1 | 8 |
| `AX_24__LoStrictHi0StrictLo` | 4 | 3 | 0 | 0 | 0 | 1 | 4 |
| `AX_35__MidLoStrictLoStrict` | 4 | 2 | 1 | 0 | 0 | 1 | 4 |
| `AX_3__LoMidStrictLoHi0` | 2 | 1 | 0 | 0 | 0 | 1 | 2 |
| total | 42 | 33 | 3 | 0 | 0 | 6 | 42 |

Representative surviving-row Bernstein counts are `negative/zero/positive`:

| survivor | `S_23` | `S_15` if tested | `k2_Delta4` |
|---|---:|---:|---:|
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N` | `60/0/12` | `162/0/162` | `240/0/3` |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N` | `54/0/18` | `162/0/162` | `234/0/9` |
| `AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N` | `64/0/8` | `not_applicable` | `234/0/9` |
| `AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N` | `54/0/18` | `not_applicable` | `216/0/27` |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N` | `48/0/24` | `162/0/162` | `216/0/27` |
| `AX_3__LoMidStrictLoHi0__SD1__h3N` | `48/0/24` | `not_applicable` | `162/0/81` |

### Selector And Open-Face Stage
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: none_accepted_after_directed_rows
normalization_b0: 1 required for any future accepted cell-constant replay
LP_backend_status: unavailable; numpy/scipy/sympy not installed
exact_active_row_status: no completed accepted replay in this sidecar
adaptive_selector_certificates_accepted: 0
open_face_shape_C_certificates_accepted: 0
```

This is a local certificate-format limitation only. Since every survivor is
replaced by a finite restartable child list below, it is not a blocker for the
declared 42-input batch.

### SD2 Restart List
For each subdivided all-`N` SD1 child, every strict coordinate interval
`q_j in [0,1/2]` was split once at `q_j=1/4`. The internal face `q_j=1/4`
is assigned to the `N0_j` child:

```text
N0_j: closed q_j in [0,1/4], raw 0 < q_j <= 1/4
N1_j: closed q_j in [1/4,1/2], raw 1/4 < q_j <= 1/2
```

Canonical SD2 lines are newline-terminated. Per-survivor subdivision digests:

| survivor | SD2 children | digest |
|---|---:|---|
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N` | 16 | `a01a88f113d0044b028bf56ec6d713aa1e8cddbb3e5cf447c83f323f41e15ee7` |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N` | 8 | `074b53677634dcae7bd212715e89152c3381e2a6c52b7910c0a03dbbbbb75f13` |
| `AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N` | 8 | `c2589803ffb620effe24067056ffd912ece36c053f37abf6eeab1b5faaf12591` |
| `AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N` | 4 | `6fdd88974ade6b7fa94575b3e754a0b654cdc4b2749246c71058796049a7cb60` |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N` | 4 | `61dd0ef2f5b4a225bb161d20bc5a240713f5b5216acf78eeb10777ab32733d00` |
| `AX_3__LoMidStrictLoHi0__SD1__h3N` | 2 | `e10d92ed8dccbcebc9a82d0d1d8d3ab4df02c9afb0dc2e3f2ac99806d139dc31` |

Aggregate digest:

```text
new_sd2_children_expected: 42
new_sd2_aggregate_digest_sha256: e922a37e8fffedc965238ecf363634bf25325ed8d4f92338ec790cf8ed726514
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h4:q=[0,1/4]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h4:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N1_h5N0 | h1:q=[0,1/4]; h2:q=[0,1/4]; h4:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N1_h5N1 | h1:q=[0,1/4]; h2:q=[0,1/4]; h4:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N0_h5N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h4:q=[0,1/4]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N0_h5N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h4:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N1_h5N0 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h4:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N1_h4N1_h5N1 | h1:q=[0,1/4]; h2:q=[1/4,1/2]; h4:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N0_h5N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h4:q=[0,1/4]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N0_h5N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h4:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N1_h5N0 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h4:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N0_h4N1_h5N1 | h1:q=[1/4,1/2]; h2:q=[0,1/4]; h4:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N0_h5N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h4:q=[0,1/4]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N0_h5N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h4:q=[0,1/4]; h5:q=[1/4,1/2]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N1_h5N0 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h4:q=[1/4,1/2]; h5:q=[0,1/4]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N1_h2N1_h4N1_h5N1 | h1:q=[1/4,1/2]; h2:q=[1/4,1/2]; h4:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0 | h2:q=[0,1/4]; h4:q=[0,1/4]; h5:q=[0,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N1 | h2:q=[0,1/4]; h4:q=[0,1/4]; h5:q=[1/4,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N1_h5N0 | h2:q=[0,1/4]; h4:q=[1/4,1/2]; h5:q=[0,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N1_h5N1 | h2:q=[0,1/4]; h4:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N0_h5N0 | h2:q=[1/4,1/2]; h4:q=[0,1/4]; h5:q=[0,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N0_h5N1 | h2:q=[1/4,1/2]; h4:q=[0,1/4]; h5:q=[1/4,1/2]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N1_h5N0 | h2:q=[1/4,1/2]; h4:q=[1/4,1/2]; h5:q=[0,1/4]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N1_h4N1_h5N1 | h2:q=[1/4,1/2]; h4:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0 | h1:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N1 | h1:q=[0,1/4]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N1_h4N0 | h1:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N1_h4N1 | h1:q=[0,1/4]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N0_h4N0 | h1:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[0,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N0_h4N1 | h1:q=[1/4,1/2]; h3:q=[0,1/4]; h4:q=[1/4,1/2]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N1_h4N0 | h1:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[0,1/4]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N1_h3N1_h4N1 | h1:q=[1/4,1/2]; h3:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0 | h2:q=[0,1/4]; h4:q=[0,1/4]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N1 | h2:q=[0,1/4]; h4:q=[1/4,1/2]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N1_h4N0 | h2:q=[1/4,1/2]; h4:q=[0,1/4]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N1_h4N1 | h2:q=[1/4,1/2]; h4:q=[1/4,1/2]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0 | h3:q=[0,1/4]; h5:q=[0,1/4]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N1 | h3:q=[0,1/4]; h5:q=[1/4,1/2]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N1_h5N0 | h3:q=[1/4,1/2]; h5:q=[0,1/4]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N1_h5N1 | h3:q=[1/4,1/2]; h5:q=[1/4,1/2]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0 | h3:q=[0,1/4]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N1 | h3:q=[1/4,1/2]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1
rank_or_sidecar: 356
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 352
directed_policy_source_rank: 353
seed2_sd1_children_expected: 42
seed2_sd1_children_processed: 42
seed2_sd1_aggregate_digest_sha256: 83261d14daae2d2e81bde0d049f19fafe47a0857108c0abb505908678f9597c6
seed2_sd1_aggregate_digest_status: matched
S_23_selected_empty: 33
S_15_selected_empty: 3
Hurwitz_empty: 0
selector_certified: 0
open_face_certified: 0
subdivided: 6
still_pending: 0
new_sd2_children_expected: 42
new_sd2_children_pending: 42
new_sd2_aggregate_digest_sha256: e922a37e8fffedc965238ecf363634bf25325ed8d4f92338ec790cf8ed726514
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  SECOND_TAXONOMY_SEED_SD1_BATCH_PROCESSED = 42
  S_23_SELECTED_LEAF_EMPTY = 33
  S_15_SELECTED_LEAF_EMPTY = 3
  HURWITZ_EMPTY = 0
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 6
  NEW_SD2_RESTARTABLE_CHILDREN = 42
  DECLARED_SD1_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 42 rank-352
    second-taxonomy-seed SD1 subchildren.
  - Thirty-six SD1 children are locally selected-empty under the directed
    `S_23`/coordinate-5 `S_15` Bernstein tests.
  - No SD1 child was locally Hurwitz-empty under the directed
    `k2,Delta4` test.
  - Adaptive selector and open-face certification were not accepted in this
    sidecar.
  - Each of the six surviving SD1 children was replaced by a finite
    restartable SD2 child list with exact rational split point `q_j=1/4` and
    SHA-256 digest data.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 42 new SD2 children.
  - Continue the larger strict alpha-exterior lane outside this seed-2 SD1
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared local rank-352 second-taxonomy-seed SD1 batch
only: every declared SD1 subchild was either locally emptied by an accepted
directed Bernstein row or replaced by a finite restartable SD2 child list with
checksum data.

NEEDS_MORE_EVIDENCE remains for the 42 new SD2 children and every larger
alpha-exterior or global target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md
