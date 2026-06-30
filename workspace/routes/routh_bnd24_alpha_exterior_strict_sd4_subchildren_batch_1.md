# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 30 rank-350 SD4 subchildren with aggregate digest
  `62c8053969778500532142ce9421f1abf437a81d91c64487e0f6d7616db84756`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` Bernstein replays described here.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md`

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
d4ac72234f309d4187fed94b70bcc12d278f4ac06c2d795d1b32ce947e0dac1d  routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md
ffcc2c63311452023f69d409391c84a7b1fd35e19a3bf2663626a2a160d77b19  routes/routh_bnd24_alpha_exterior_strict_sd2_subchildren_batch_1.md
744e02b49e16a1d8fb2849eb54a63c203dc107e0d67f4690ebf8485916e4c86c  routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 354
  input_source_rank = 350
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD4 subchildren: exactly the rank-350 finite list consisting of
  `16+8+4+2=30` children under the four all-lower SD3 survivors.
- Input digest check:
  ```text
  sd4_children_expected: 30
  sd4_aggregate_digest_sha256: 62c8053969778500532142ce9421f1abf437a81d91c64487e0f6d7616db84756
  sd4_aggregate_digest_status: matched_rank350
  ```
- Raw SD4 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  N000_j: closed q_j in [0,1/16], raw 0 < q_j <= 1/16
  N001_j: closed q_j in [1/16,1/8], raw 1/16 < q_j <= 1/8
  Lo_j: 0 <= h_j <= H
  Hi0_j: G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD4 internal faces `q_j=1/16` are assigned to the lower `N000_j` child.
  - Complement band faces retain the prior closed-face priority convention.

## Exhaustiveness
- Argument:
  - The 30 SD4 child rows were read from
    `routes/routh_bnd24_alpha_exterior_strict_sd3_subchildren_batch_1.md`,
    and their newline-terminated SHA-256 digest matched the expected digest
    before outcome counts were made.
  - Each SD4 child was processed once.
  - Selected-leaf emptiness was tested first using the exact selected
    predicates for `BND_(2,4)`:
    `S_11,S_12,S_13,S_14,S_15,S_21,S_22,S_23>0` and `S_24<=0`, with
    `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`.
  - Hurwitz emptiness was tested only after selected-leaf emptiness failed,
    using the fifth-order determinant formulas recorded in
    `routes/computation_spr5_encoding_1.md`.
  - No symmetry or quotient reduction was used.
  - The four cells not emptied by selected-leaf or Hurwitz tests have no
    accepted positive selector certificate in this packet. Closed-box Shape B
    is blocked before frequency rows by selected/Hurwitz positivity gates, and
    no exact open-face Shape C zero-locus or weighted-strictness ledger is
    accepted here. Those four cells are therefore replaced by finite SD5
    strict-coordinate subchildren.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 30 SD4 subchildren.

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
interval for `alpha`. Zero was accepted only for the exact zero
representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Selected-empty certificates use `S_23` with Bernstein degree `(2,1,2,1,1)`
and coefficient count `72`, all strictly negative. Hurwitz-empty certificates
use `k2,Delta4` with Bernstein degree `(2,2,2,2,2)` and coefficient count
`243`, all strictly negative.

### Local Outcomes
The status table below is canonical newline-terminated data. Its checksums are

```text
status_table_digest_sha256: 5eb99a65fc193d872810a3cde5f56a3bb898a0be15f1d93066eb52216dba9989
empty_status_digest_sha256: 65f9518990732d2cf49c34cadec9e1a5b22b7135694c2265e1cdd467ad24f90c
subdivided_status_digest_sha256: 1bf9ee5b8fac7c1b8a313dc2d2b4f45ec5caeebe54cc099793103fca93b5293e
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=16 | child_digest=3cab5db686123bf94d36d256bc6bdc0065254ff29bf9a0405f55a3a59f6f14d6
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N001_h4N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N001_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N000_h4N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N000_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N001_h4N000 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N001_h3N001_h4N001 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N000_h4N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N000_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N001_h4N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N000_h3N001_h4N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N000_h4N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N000_h4N001 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N001_h4N000 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N001_h2N001_h3N001_h4N001 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=8 | child_digest=7bd1ddfd3e9e130d6864c663de8026b6d36ca35f93bf8490d6f07c7ca9a68a4a
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N001_h3N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N001_h3N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N000_h3N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N000_h3N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N001_h3N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N001_h2N001_h3N001 | status=selected_empty | cert=S_23_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=4 | child_digest=6e3de9db196d894a537c58055f976a70843bebebeefda6432d8844e62f5bd5be
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N001_h2N000 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N001_h2N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=2 | child_digest=f8112ff98948624f7f84a0e0bec5586dfeba24e9326287df5587bf4150f87eaa
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N001 | status=hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD4 children | selected-leaf empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD5 children |
|---|---:|---:|---:|---:|---:|---:|---:|
| `AX_1234__...__SD3__h1N00_h2N00_h3N00_h4N00` | 16 | 5 | 10 | 0 | 0 | 1 | 16 |
| `AX_123__...__SD3__h1N00_h2N00_h3N00` | 8 | 1 | 6 | 0 | 0 | 1 | 8 |
| `AX_12__...__SD3__h1N00_h2N00` | 4 | 0 | 3 | 0 | 0 | 1 | 4 |
| `AX_1__...__SD3__h1N00` | 2 | 0 | 1 | 0 | 0 | 1 | 2 |
| total | 30 | 6 | 20 | 0 | 0 | 4 | 30 |

### Selector And Shape C Status
No selector certificate is accepted in this packet. For the four surviving
SD4 cells, the closed-box positivity gates already fail:

```text
AX_1234 survivor: selected S_23>0 blocker; Hurwitz k2_Delta3>0 blocker.
AX_123 survivor:  selected S_23>0 blocker; Hurwitz k2_Delta4>0 blocker.
AX_12 survivor:   selected S_24<=0 blocker; Hurwitz k2_Delta4>0 blocker.
AX_1 survivor:    selected S_24<=0 blocker; Hurwitz k2_Delta4>0 blocker.
```

Thus a closed-box Shape B cell-constant selector LP or active-row replay is
not an accepted certificate route for these four cells in this packet. No
open-face Shape C certificate is accepted, because no exact zero-locus,
normal-derivative, weighted strictness, CAD/QE, or SOS/Positivstellensatz
ledger is produced here. This is only a certificate-routing fact; it is not
no-common-`P^5` evidence and not obstruction evidence.

### SD5 Restart List
For each subdivided all-`N000` SD4 child, every strict coordinate interval
`q_j in [0,1/16]` was split once at `q_j=1/32`. The internal face
`q_j=1/32` is assigned to the lower child:

```text
N0000_j: closed q_j in [0,1/32], raw 0 < q_j <= 1/32
N0001_j: closed q_j in [1/32,1/16], raw 1/32 < q_j <= 1/16
```

Canonical SD5 lines are newline-terminated. The aggregate digest is:

```text
new_sd5_children_expected: 30
new_sd5_aggregate_digest_sha256: dbeb6454b00005879855883868fe7abed11077c59319a44f435d9a2861f9a4de
```

```text
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0001_h4N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0001_h4N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0000_h4N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0000_h4N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0001_h4N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0001_h3N0001_h4N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0000_h4N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0000_h4N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0001_h4N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0000_h3N0001_h4N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0000_h4N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0000_h4N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0001_h4N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0001_h2N0001_h3N0001_h4N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[0,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0000_h3N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h3:q=[1/32,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0001_h3N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[0,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0000_h2N0001_h3N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0000_h3N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[0,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0000_h3N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h3:q=[1/32,1/16]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0001_h3N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[0,1/32]
AX_123__StrictStrictStrictLoHi0__SD1__h1N_h2N_h3N__SD2__h1N0_h2N0_h3N0__SD3__h1N00_h2N00_h3N00__SD4__h1N000_h2N000_h3N000__SD5__h1N0001_h2N0001_h3N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h3:q=[1/32,1/16]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0000_h2N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]
AX_12__StrictStrictLoLoLo__SD1__h1N_h2N__SD2__h1N0_h2N0__SD3__h1N00_h2N00__SD4__h1N000_h2N000__SD5__h1N0001_h2N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0000 | h1:q=[0,1/32]
AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001 | h1:q=[1/32,1/16]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1
rank_or_sidecar: 354
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 350
input_sd4_children_expected: 30
input_sd4_children_processed: 30
input_sd4_digest_sha256: 62c8053969778500532142ce9421f1abf437a81d91c64487e0f6d7616db84756
selected_leaf_empty_children: 6
Hurwitz_empty_children: 20
selector_certified_children: 0
open_face_certified_children: 0
certified_by_fixed_selector: 0
certified_by_rank114_selector: 0
certified_by_cell_constant_selector: 0
certified_by_open_face_shape_C: 0
subdivided_children: 4
declared_sd4_children_still_pending: 0
new_sd5_children_expected: 30
new_sd5_children_pending: 30
new_sd5_aggregate_digest_sha256: dbeb6454b00005879855883868fe7abed11077c59319a44f435d9a2861f9a4de
selector_replay_status: no_accepted_selector_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
status_table_digest_sha256: 5eb99a65fc193d872810a3cde5f56a3bb898a0be15f1d93066eb52216dba9989
empty_status_digest_sha256: 65f9518990732d2cf49c34cadec9e1a5b22b7135694c2265e1cdd467ad24f90c
subdivided_status_digest_sha256: 1bf9ee5b8fac7c1b8a313dc2d2b4f45ec5caeebe54cc099793103fca93b5293e
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK350_SD4_BATCH_PROCESSED = 30
  SELECTED_LEAF_EMPTY = 6
  HURWITZ_EMPTY = 20
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 4
  NEW_SD5_RESTARTABLE_CHILDREN = 30
  DECLARED_SD4_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 30 rank-350
    SD4 subchildren.
  - The six selected-leaf empty children are locally empty for selected
    `BND_(2,4)` by the sufficient closed-box certificate `S_23<=0`.
  - The 20 Hurwitz-empty children are locally empty by `k2,Delta4<=0` on
    their closed SD4 boxes.
  - The remaining four SD4 children have no accepted selector or Shape C
    certificate in this packet and are replaced by finite restartable SD5
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 30 new SD5 children.
  - Continue the larger strict alpha-exterior lane outside this 30-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-350 30 SD4 subchild batch only: every
declared SD4 subchild was selected-leaf empty, Hurwitz empty, or replaced by a
finite restartable SD5 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd4_subchildren_batch_1.md
