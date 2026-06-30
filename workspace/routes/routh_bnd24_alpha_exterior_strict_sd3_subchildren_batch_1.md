# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 30 rank-348 SD3 subchildren with aggregate digest
  `d89c0945642a8c5e4f6810862fdef90cc1fb75844d072a19198482d9bd745353`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein and active-row replays described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route certificate, or sidecar output was edited.

Source checksums read in this run:

```text
31bd6cf2fd5a3d2b86db4894ff88593a6ff0ee178179ef7ddc90a26e42ddedd0  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
ffcc2c63311452023f69d409391c84a7b1fd35e19a3bf2663626a2a160d77b19  routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md
744e02b49e16a1d8fb2849eb54a63c203dc107e0d67f4690ebf8485916e4c86c  routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 350
  input_source_rank = 348
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD3 subchildren: exactly the rank-348 finite list consisting of
  `16+8+4+2=30` children under the four all-lower SD2 survivors:
  ```text
  AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0
  AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0
  AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0
  AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0
  ```
- Input digest check:
  ```text
  sd3_children_expected: 30
  sd3_aggregate_digest_sha256: d89c0945642a8c5e4f6810862fdef90cc1fb75844d072a19198482d9bd745353
  sd3_aggregate_digest_status: matched_rank348
  ```
- Raw SD3 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N00_j: closed q_j in [0,1/8], raw 0 < q_j <= 1/8
  N01_j: closed q_j in [1/8,1/4], raw 1/8 < q_j <= 1/4
  Lo_j: 0 <= h_j <= H
  Hi0_j: G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD3 internal faces `q_j=1/8` are assigned to the lower `N00_j` child.
  - Complement band faces retain the prior closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-348 SD3 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md`,
    and its SHA-256 digest matched the declared digest before status
    accounting.
  - Each of the 30 SD3 subchildren was processed once.
  - The selected-leaf empty test was run first. It used tensor-Bernstein
    coefficients over `Q(alpha)` for the selected predicates
    `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`.
  - The Hurwitz empty test was run only after the selected-leaf test failed.
    All accepted Hurwitz-empty cells below use `k2,Delta4`.
  - For the four cells surviving selected-leaf and Hurwitz emptiness, fixed
    `(s+1)^5`, high-corner, rank-114, and deterministic active-row
    `cell_constant` selector replays were attempted in the `b0=1` chart with
    `c5>0`.
  - No selector certificate was accepted. Open-face Shape C was not accepted:
    the four surviving closed boxes also have selected/Hurwitz closed-positive
    blockers, and no exact zero-locus or weighted strictness ledger was
    produced for a selector. The four survivors were therefore replaced by
    finite SD4 strict-coordinate subchildren.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 30 SD3 subchildren.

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

Selected-empty `S_23` certificates have Bernstein degree `(2,1,2,1,1)` and
coefficient count `72`, all strictly negative. Hurwitz-empty `k2,Delta4`
certificates have Bernstein degree `(2,2,2,2,2)` and coefficient count `243`,
all strictly negative.

For selector replay, the finite row system used

```text
32 height corners * 4 vertices * 40 rational u-slabs * 6 Bernstein rows
  = 30720 frequency rows
```

plus the `c5>0` endpoint row. The audited formula for `F_SPR5` was taken from
`routes/computation_spr5_encoding_1.md`, compactified by
`hat F(u)=(1-u)^5 F(u/(1-u))`.

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: 0eef46745951f05c8079d510b5a4980a3290d573e772cb58c984dde69fece359
empty_status_digest_sha256: 0c107ef12e848ed3ac1c571945ff6df99b89120d6f2b1f2d0907d30cfc76c675
subdivided_status_digest_sha256: 8e53ce7ca19d54d49df3554eaf334fda55072a5aaf279ae22850b7ad9e10ae1e
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=16 | child_digest=181252bda896ffca0ce3653a992d799d143d0d23575339bc013341390fb6b526
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N01 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N01_h4N00 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N01_h4N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N00_h4N00 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N00_h4N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N01_h4N00 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N01_h4N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N00_h4N00 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N00_h4N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N01_h4N00 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N01_h4N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N00_h4N00 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N00_h4N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N01_h4N00 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N01_h4N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=8 | child_digest=587dd766c605d30dfc6249ea5d7f89ab57ca7c11d444a99dd33d16bec5aaea1a
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N01 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N01_h3N00 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N01_h3N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N00_h3N00 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N00_h3N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N01_h3N00 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N01_h3N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=4 | child_digest=e9dd53117e05c7e2d7f108992ecfe9e7707c601bd9fa3be06377be03e7f8bb22
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N01_h2N00 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N01_h2N01 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00 | status=subdivided | cert=SD4_strict_coordinate_halving | children=2 | child_digest=e3493d207156b70b4828060bd18b9671cbe72b7ad6c3dbcef1b8176354deb999
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N01 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD3 children | selected-leaf empty | Hurwitz empty | certified | subdivided | SD4 children |
|---|---:|---:|---:|---:|---:|---:|
| `AX_1234__...__SD2__h1N0_h2N0_h3N0_h4N0` | 16 | 12 | 3 | 0 | 1 | 16 |
| `AX_123__...__SD2__h1N0_h2N0_h3N0` | 8 | 5 | 2 | 0 | 1 | 8 |
| `AX_12__...__SD2__h1N0_h2N0` | 4 | 2 | 1 | 0 | 1 | 4 |
| `AX_1__...__SD2__h1N0` | 2 | 0 | 1 | 0 | 1 | 2 |
| total | 30 | 19 | 7 | 0 | 4 | 30 |

### Selector Replay On The Four Surviving SD3 Children
All selector attempts used the normalized exact-order-five form

```text
b(s)=s^5+c1 s^4+c2 s^3+c3 s^2+c4 s+c5.
```

Simple selectors tested:

| selector id | formula | field | endpoint status |
|---|---|---|---|
| `fixed` | `(s+1)^5` | `Q` | `c5=1>0`, `b0=1>0` |
| `high` | `s^5+255s^4+1000s^3+1000s^2+326s+8` | `Q` | `c5=8>0`, `b0=1>0` |
| `rank114` | `s^5+255s^4+1000s^3+1000s^2+beta s+963/125` | `Q(alpha)` | `c5=963/125>0`, `b0=1>0` |

Each simple selector had an exact negative row in the 30720-row replay. The
deterministic active-row replay then solved five independent exact row
equations over `Q(alpha)` for each survivor. Each active candidate had
`c5>0`, but each failed a full-row replay:

| child | active `c5` | first failed active replay row |
|---|---:|---|
| `AX_1234...SD3__h1N00_h2N00_h3N00_h4N00` | `4/3` | `bits=00000,k1,[3/4,7/8],B_3 < 0` |
| `AX_123...SD3__h1N00_h2N00_h3N00` | `102400000/71982543` | `bits=00000,k1,[3/4,7/8],B_2 < 0` |
| `AX_12...SD3__h1N00_h2N00` | `4/3` | `bits=00000,k1,[0,1/16],B_4 < 0` |
| `AX_1...SD3__h1N00` | `4/3` | `bits=00000,k1,[1/8,1/4],B_2 < 0` |

These failures are certificate-format failures only. They are not no-common
`P^5` evidence and not obstruction evidence. No cell-constant selector is
accepted in this packet.

### Open-Face Shape C Status
No open-face Shape C certificate is accepted. For the four surviving SD3
closed boxes, the closed selected/Hurwitz positive checks also have blockers:

```text
AX_1234 survivor: selected S_23>0 blocker; Hurwitz k2_Delta3>0 blocker.
AX_123 survivor:  selected S_23>0 blocker; Hurwitz k2_Delta3>0 blocker.
AX_12 survivor:   selected S_23>0 blocker; Hurwitz k2_Delta3>0 blocker.
AX_1 survivor:    selected S_24<=0 blocker; Hurwitz k2_Delta4>0 blocker.
```

The packet therefore does not discard a negative selector row by raw-face
ownership. The four unresolved cells are instead replaced by the finite SD4
subdivision below.

### SD4 Restart List
For each subdivided all-`N00` SD3 child, every strict coordinate interval
`q_j in [0,1/8]` was split once at `q_j=1/16`. The internal face `q_j=1/16`
is assigned to the lower child:

```text
N000_j: closed q_j in [0,1/16], raw 0 < q_j <= 1/16
N001_j: closed q_j in [1/16,1/8], raw 1/16 < q_j <= 1/8
```

Canonical SD4 lines are newline-terminated. The aggregate digest is:

```text
new_sd4_children_expected: 30
new_sd4_aggregate_digest_sha256: 62c8053969778500532142ce9421f1abf437a81d91c64487e0f6d7616db84756
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N001_h4N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N001_h4N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N000_h4N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N000_h4N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N001_h4N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N001_h4N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N000_h4N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N000_h4N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N001_h4N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N001_h4N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N000_h4N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N000_h4N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[0,1/16]; h4:q=[1/16,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N001_h4N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[0,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N001_h4N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]; h4:q=[1/16,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[0,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N001 | h1:q=[0,1/16]; h2:q=[0,1/16]; h3:q=[1/16,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N001_h3N000 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[0,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N001_h3N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N000_h3N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[0,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N000_h3N001 | h1:q=[1/16,1/8]; h2:q=[0,1/16]; h3:q=[1/16,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N001_h3N000 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[0,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N001_h3N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]; h3:q=[1/16,1/8]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000 | h1:q=[0,1/16]; h2:q=[0,1/16]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N001 | h1:q=[0,1/16]; h2:q=[1/16,1/8]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N001_h2N000 | h1:q=[1/16,1/8]; h2:q=[0,1/16]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N001_h2N001 | h1:q=[1/16,1/8]; h2:q=[1/16,1/8]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000 | h1:q=[0,1/16]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N001 | h1:q=[1/16,1/8]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1
rank_or_sidecar: 350
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 348
input_sd3_children_expected: 30
input_sd3_children_processed: 30
input_sd3_digest_sha256: d89c0945642a8c5e4f6810862fdef90cc1fb75844d072a19198482d9bd745353
selected_leaf_empty_children: 19
Hurwitz_empty_children: 7
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 4
declared_sd3_children_still_pending: 0
new_sd4_children_expected: 30
new_sd4_children_pending: 30
new_sd4_aggregate_digest_sha256: 62c8053969778500532142ce9421f1abf437a81d91c64487e0f6d7616db84756
selector_replay_status: no_accepted_selector_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
status_table_digest_sha256: 0eef46745951f05c8079d510b5a4980a3290d573e772cb58c984dde69fece359
empty_status_digest_sha256: 0c107ef12e848ed3ac1c571945ff6df99b89120d6f2b1f2d0907d30cfc76c675
subdivided_status_digest_sha256: 8e53ce7ca19d54d49df3554eaf334fda55072a5aaf279ae22850b7ad9e10ae1e
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK348_SD3_BATCH_PROCESSED = 30
  SELECTED_LEAF_EMPTY = 19
  HURWITZ_EMPTY = 7
  CERTIFIED_BY_SELECTOR = 0
  SUBDIVIDED = 4
  NEW_SD4_RESTARTABLE_CHILDREN = 30
  DECLARED_SD3_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 30 rank-348
    SD3 subchildren.
  - The 19 selected-leaf empty children are locally empty for selected
    `BND_(2,4)` by the sufficient closed-box certificate `S_23<=0`.
  - The seven Hurwitz-empty children are locally empty by `k2,Delta4<=0` on
    their closed SD3 boxes.
  - The remaining four SD3 children have no accepted selector or Shape C
    certificate in this packet and are replaced by finite restartable SD4
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 30 new SD4 children.
  - Continue the larger strict alpha-exterior lane outside this 30-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-348 30 SD3 subchild batch only: every
declared SD3 subchild was selected-leaf empty, Hurwitz empty, or replaced by a
finite restartable SD4 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md
