# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 30 rank-346 SD2 subchildren with aggregate digest
  `986a810f9c202b513f55009160ea3022c8cd2d2f620e42230aec8b98358116f6`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein replays described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md`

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
744e02b49e16a1d8fb2849eb54a63c203dc107e0d67f4690ebf8485916e4c86c  routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
2bd357eaa3a5db982728d2023951caace80226330a9bfe245f11b00e791b05e9  routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 348
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD2 subchildren: exactly the rank-346 finite list consisting of
  `16+8+4+2=30` children under the four all-`N` SD1 survivors:
  ```text
  AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N
  AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N
  AX_12__StrictStrictLoLoLo__SD1__h1N_h2N
  AX_1__StrictLoLoLoLo__SD1__h1N
  ```
- Input digest check:
  ```text
  sd2_children_expected: 30
  sd2_aggregate_digest_sha256: 986a810f9c202b513f55009160ea3022c8cd2d2f620e42230aec8b98358116f6
  sd2_aggregate_digest_status: matched_rank346
  ```
- Raw SD2 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N0_j: closed q_j in [0,1/4], raw 0 < q_j <= 1/4
  N1_j: closed q_j in [1/4,1/2], raw 1/4 < q_j <= 1/2
  Lo_j: 0 <= h_j <= H
  Hi0_j: G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD2 internal faces `q_j=1/4` are assigned to the lower `N0_j` child.
  - Complement band faces retain the prior closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-346 SD2 list was reconstructed and its SHA-256 digest
    matched the declared digest before status accounting.
  - Each of the 30 SD2 children was processed once.
  - The selected-leaf empty test used tensor-Bernstein coefficients over
    `Q(alpha)` for the selected predicate
    `S_23=2 Delta_3(k_2)-Delta_2(k_2)`.
  - The Hurwitz empty test used the audited fifth-order determinant formulas
    from `routes/computation_spr5_encoding_1.md`; the four Hurwitz-empty
    cases below use `k2,Delta4`.
  - No selector certificate is accepted in this packet. The environment had no
    exact LP backend available, and partial fixed/active-row replay was not
    used as evidence. The four non-empty/non-Hurwitz-empty SD2 children were
    conservatively replaced by finite SD3 strict-coordinate subdivisions.
  - No open-face Shape C certificate was needed for an accepted conclusion,
    because the remaining four SD2 children are not certified; they are
    restartably subdivided instead.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 30 SD2 subchildren.

## Evidence

### Exact Method
The exact selected/Hurwitz computations were run as `uv run python -B -` using
Python standard-library `fractions.Fraction`. No persistent scratch script was
written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`, with bisection against `P` when needed. Zero was accepted
only for the exact zero representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Selected-empty certificates have `S_23` Bernstein degree
`(2,1,2,1,1)` and coefficient count `72`, all strictly negative. Hurwitz-empty
certificates have `k2,Delta4` Bernstein degree `(2,2,2,2,2)` and coefficient
count `243`, all strictly negative.

### Local Outcomes
The status table below is canonical newline-terminated data; its digest is

```text
status_table_digest_sha256: f4bf0504e68cff72cf9a847e198ee7cb32b88626fb689f2ada05cd3e9cdca490
empty_status_digest_sha256: 01e460277be5080cdc6cdedcfd0425e9d3e3dfb5577735a0707d581265b87c2d
subdivided_status_digest_sha256: 51330c15e5378a41e3a3a8f94678a62248fbacf10f9bff4fbefab799b0918a35
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=16 | child_digest=91c30cc9344d3ef1aeb1bc8a49b74ac3821f557e7d7749e7ca98b840f26e29ce
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N1_h4N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N1_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N0_h4N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N0_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N1_h4N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N1_h3N1_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N0_h4N0 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N0_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N1_h4N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N0_h3N1_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N0_h4N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N0_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N1_h4N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N1_h2N1_h3N1_h4N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=8 | child_digest=41fe41a8af79bad6c472aec513d6fd3b0a764fc84d988f123310e899c0060d23
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N1_h3N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N1_h3N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N0_h3N0 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N0_h3N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N1_h3N0 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N1_h2N1_h3N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=4 | child_digest=0efd34b181867ed234a2f36e5a92154a627a79006e7651f88538f6a32da99b02
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N1_h2N0 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N1_h2N1 | status=empty | cert=S_23_all_bernstein_nonpositive
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0 | status=subdivided | cert=SD3_strict_coordinate_halving | children=2 | child_digest=bd01dc67da1d29a1fbc78a7b5ef9d95eef1ef41d32fa6acc1c2171eb0538d340
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N1 | status=empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD2 children | selected-leaf empty | Hurwitz empty | certified | subdivided | SD3 children |
|---|---:|---:|---:|---:|---:|---:|
| `AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N` | 16 | 14 | 1 | 0 | 1 | 16 |
| `AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N` | 8 | 6 | 1 | 0 | 1 | 8 |
| `AX_12__StrictStrictLoLoLo__SD1__h1N_h2N` | 4 | 2 | 1 | 0 | 1 | 4 |
| `AX_1__StrictLoLoLoLo__SD1__h1N` | 2 | 0 | 1 | 0 | 1 | 2 |
| total | 30 | 22 | 4 | 0 | 4 | 30 |

### Selector And Open-Face Status
- Fixed `(s+1)^5`, rank-114, and adaptive cell-constant selector evidence is
  not accepted in this packet.
- The attempted finite row replay was not completed to an exact certificate;
  no numerical or partial solver status is used.
- The absence of an accepted selector is only a certificate-routing fact. It is
  not a no-common-`P^5` claim and not obstruction evidence.
- Open-face Shape C was not needed for a local PASS result because the four
  unclosed SD2 children are replaced by finite SD3 subchildren.

### SD3 Restart List
For each subdivided all-`N0` SD2 child, every strict coordinate interval
`q_j in [0,1/4]` was split once at `q_j=1/8`. The internal face `q_j=1/8` is
assigned to the lower child:

```text
N00_j: closed q_j in [0,1/8], raw 0 < q_j <= 1/8
N01_j: closed q_j in [1/8,1/4], raw 1/8 < q_j <= 1/4
```

Canonical SD3 lines are newline-terminated. The aggregate digest is:

```text
sd3_children_expected: 30
sd3_aggregate_digest_sha256: d89c0945642a8c5e4f6810862fdef90cc1fb75844d072a19198482d9bd745353
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N01_h4N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N01_h4N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N00_h4N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N00_h4N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N01_h4N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N01_h3N01_h4N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N00_h4N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N00_h4N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N01_h4N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N00_h3N01_h4N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N00_h4N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N00_h4N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[0,1/8]; h4:q=[1/8,1/4]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N01_h4N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[0,1/8]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N01_h2N01_h3N01_h4N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]; h4:q=[1/8,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[0,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N01 | h1:q=[0,1/8]; h2:q=[0,1/8]; h3:q=[1/8,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N01_h3N00 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[0,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N01_h3N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N00_h3N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[0,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N00_h3N01 | h1:q=[1/8,1/4]; h2:q=[0,1/8]; h3:q=[1/8,1/4]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N01_h3N00 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[0,1/8]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N01_h2N01_h3N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]; h3:q=[1/8,1/4]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00 | h1:q=[0,1/8]; h2:q=[0,1/8]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N01 | h1:q=[0,1/8]; h2:q=[1/8,1/4]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N01_h2N00 | h1:q=[1/8,1/4]; h2:q=[0,1/8]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N01_h2N01 | h1:q=[1/8,1/4]; h2:q=[1/8,1/4]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00 | h1:q=[0,1/8]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N01 | h1:q=[1/8,1/4]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1
rank_or_sidecar: 348
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 346
input_sd2_children_expected: 30
input_sd2_children_processed: 30
input_sd2_digest_sha256: 986a810f9c202b513f55009160ea3022c8cd2d2f620e42230aec8b98358116f6
selected_leaf_empty_children: 22
Hurwitz_empty_children: 4
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 4
declared_sd2_children_still_pending: 0
new_sd3_children_expected: 30
new_sd3_children_pending: 30
new_sd3_aggregate_digest_sha256: d89c0945642a8c5e4f6810862fdef90cc1fb75844d072a19198482d9bd745353
selector_replay_status: no_accepted_selector_certificate
open_face_shape_C_status: not_needed_for_subdivision_replacement
status_table_digest_sha256: f4bf0504e68cff72cf9a847e198ee7cb32b88626fb689f2ada05cd3e9cdca490
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK346_SD2_BATCH_PROCESSED = 30
  SELECTED_LEAF_EMPTY = 22
  HURWITZ_EMPTY = 4
  CERTIFIED_BY_SELECTOR = 0
  SUBDIVIDED = 4
  NEW_SD3_RESTARTABLE_CHILDREN = 30
  DECLARED_SD2_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 30 SD2
    subchildren from rank 346.
  - The 22 selected-leaf empty SD2 children are locally empty for selected
    `BND_(2,4)` by the sufficient certificate `S_23<=0` on their closed SD2
    boxes.
  - The four Hurwitz-empty SD2 children are locally empty by `k2,Delta4<=0` on
    their closed SD2 boxes.
  - The remaining four SD2 children have no accepted selector certificate in
    this packet and are replaced by finite restartable SD3 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 30 new SD3 children.
  - Continue the larger strict alpha-exterior lane outside this 30-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-346 30 SD2 subchild batch only: every declared
SD2 subchild was either selected-leaf empty, Hurwitz empty, or replaced by a
finite restartable SD3 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md
