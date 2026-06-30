# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_6.md`
- `routes/brainstorm_after_synthesis_5_exact_computation_1.md`
- `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/bernstein_cell_spr5_certificate_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- Additional context: `recovery/branch_recovery_after_synthesis_5.md`,
  `routes/regulator_after_synthesis_5_1.md`, and
  `routes/brainstorm_after_synthesis_5_local_derivation_1.md`.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/synthesis_6.md`, rank-64 algebraic extreme-support or
  exact-cell `SPR5` certificate branch
- Computation artifacts: the route files listed above and exact replay
  recorded in `logs/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- Output file: `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, proof candidate, or canonical decomposition file was edited. The
companion activity log is
`logs/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`.

## Finite Universe
- Parameters:
  - Rational endpoint boxes `l_j <= u_j`, `j=1,...,5`, for monic quintic
    interval families.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator chart
    ```text
    b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5.
    ```
  - The LSIP/Farkas row at vertex `a=(a1,...,a5)` and frequency `t>=0`:
    ```text
    q_a(t)=t^5-a2 t^4+a4 t^3,

    v_a(t)=(
      a1 t^4-a3 t^3+a5 t^2,
      -t^4+a2 t^3-a4 t^2,
      -a1 t^3+a3 t^2-a5 t,
      t^3-a2 t^2+a4 t,
      a1 t^2-a3 t+a5).
    ```
  - Algebraic support frequencies in `Q(sqrt(5))`, with exact isolating data:
    ```text
    sqrt(5): z^2-5=0, interval (2,3)
    (1+sqrt(5))/2: z^2-z-1=0, interval (3/2,2)
    (3+sqrt(5))/2: z^2-3z+1=0, interval (5/2,3)
    (5+sqrt(5))/2: z^2-5z+5=0, interval (7/2,4)
    3+sqrt(5): z^2-6z+4=0, interval (5,6)
    5+2sqrt(5): z^2-10z+5=0, interval (9,10)
    ```
  - For local positive endpoint-box checks, the fixed numerator
    ```text
    b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
    ```
- Constraints:
  - Robust Hurwitz stability is checked on the four accepted vertices using
    the exact quintic Hurwitz determinant list from
    `routes/computation_spr5_encoding_1.md`.
  - A finite LSIP obstruction certificate must supply exact nonnegative
    multipliers, not all zero, with
    ```text
    sum_j lambda_j v_{i_j}(t_j)=0 in Q(sqrt(5))^5,
    sum_j lambda_j q_{i_j}(t_j)<=0.
    ```
  - The exact algebraic replay normalized `sum_j lambda_j=1` and checked all
    six-row supports in the declared row pools by exact Gaussian elimination
    over `Q(sqrt(5))`.
  - A positive local endpoint-box certificate uses
    `hat F_i(u)=(1-u)^5 F_i(u/(1-u))` and degree-five Bernstein coefficients
    on `u in [0,1]`.
- Boundary cases:
  - `t=0` was included in the algebraic row pools.
  - The compactified `t=infinity` row is handled by the normalized chart
    `b0=1`; it has positive constant and zero `v`, so it is not needed in a
    nonpositive LSIP dual obstruction.
  - Strict `SPR5` forces `b0>0`, so positive scaling justifies the `b0=1`
    obstruction chart. The positive local boxes use `b0=1` directly.
  - Candidate 4 was not used as an obstruction candidate. Prior replay gives
    it an exact common one-pole witness.
  - No WSPR, lower-order numerator, one-pole failure, common-`P` KYP failure,
    sampled phasor span, floating solver status, or tool-absence evidence is
    used as terminal target evidence.

## Exhaustiveness
- Argument:
  - For each declared finite algebraic row pool, every six-row support was
    checked exactly by solving
    ```text
    sum_j lambda_j=1,
    sum_j lambda_j v_{i_j}(t_j)=0.
    ```
    Exact sign tests in `Q(sqrt(5))` decided whether the multipliers were
    nonnegative and whether the constant sum was nonpositive.
  - Candidate 1 was checked against the larger six-frequency algebraic pool,
    giving `C(24,6)=134596` six-row supports. No nonnegative multiplier
    vector occurred.
  - Candidates 2 and 3 and two new centered anisotropic boxes were checked
    against the narrowed four-frequency algebraic pool, giving
    `C(16,6)=8008` six-row supports per box. No nonnegative multiplier vector
    occurred.
  - The two new centered anisotropic boxes were then checked positively with
    exact Hurwitz determinant tables and exact compactified Bernstein
    coefficient margins for `b(s)=(s+1)^5`.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` and
    compactification `u=t/(1+t)` are used.
  - The accepted Kharitonov vertex pattern is used as branch input. The
    fixed-numerator interval-to-vertex SPR bridge remains a final source
    obligation before terminal interval-family use.
- Missing cases:
  - The algebraic LSIP search is not exhaustive over all rational or
    algebraic endpoint boxes, all algebraic frequencies, all support
    skeletons, or support size seven.
  - No algebraic finite-support obstruction certificate was found.
  - No exact SOS, KYP, CAD, Positivstellensatz, or full decision-atlas
    obstruction was produced.
  - The positive endpoint-box certificates below are local examples only; no
    finite cover of the robust-Hurwitz endpoint domain is supplied.

## Evidence
- Scripts/tables:
  - Exact replay used `uv run python -B -u -` with Python standard-library
    `fractions.Fraction` and a custom exact `Q(sqrt(5))` arithmetic class.
  - Algebraic signs were decided exactly by rational-square comparisons, not
    by floating approximations.
  - Durable command notes and representative output are recorded in
    `logs/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`.
- Representative algebraic LSIP search checks:
  ```text
  Candidate 1:
    min Hurwitz determinant = 243/10
    algebraic rows = 4 vertices x 6 frequencies in Q(sqrt(5))
    supports checked = 134596
    singular supports = 16908
    nonnegative multiplier solutions = 0
    obstruction certificates = 0

  Candidate 2:
    min Hurwitz determinant = 16479/1000
    algebraic rows = 4 vertices x 4 frequencies in Q(sqrt(5))
    supports checked = 8008
    singular supports = 2568
    nonnegative multiplier solutions = 0
    obstruction certificates = 0

  Candidate 3:
    min Hurwitz determinant = 733/50
    algebraic rows = 4 vertices x 4 frequencies in Q(sqrt(5))
    supports checked = 8008
    singular supports = 2568
    nonnegative multiplier solutions = 0
    obstruction certificates = 0
  ```
- New positive local endpoint box `A`:
  ```text
  l=(47/10,49/5,99/10,24/5,19/20)
  u=(51/10,51/5,101/10,26/5,21/20)
  b(s)=(s+1)^5
  ```
  Hurwitz determinant and compactified Bernstein tables:
  | vertex | coefficients `(a1,a2,a3,a4,a5)` | `Delta1,...,Delta5` | Bernstein `beta0,...,beta5` |
  |---|---|---|---|
  | `k1` | `(47/10,51/5,101/10,24/5,19/20)` | `(47/10,946/25,280617/1000,2001643/2000,38031217/40000)` | `(19/20,22/25,229/200,143/100,33/50,1)` |
  | `k2` | `(51/10,49/5,99/10,26/5,21/20)` | `(51/10,1002/25,53379/200,10021743/10000,210456603/200000)` | `(21/20,28/25,167/200,77/100,57/50,1)` |
  | `k3` | `(51/10,51/5,99/10,24/5,21/20)` | `(51/10,1053/25,59499/200,10014723/10000,210309183/200000)` | `(21/20,18/25,207/200,113/100,53/50,1)` |
  | `k4` | `(47/10,49/5,101/10,26/5,19/20)` | `(47/10,899/25,252793/1000,2004103/2000,38077957/40000)` | `(19/20,32/25,189/200,107/100,37/50,1)` |

  The minimum Hurwitz determinant is `47/10`. The minimum Bernstein
  coefficient is `33/50`. Therefore for each vertex,
  `hat F_i(u) >= 33/50` on `[0,1]`, and equivalently
  `F_i(t) >= (33/50)(1+t)^5` on `[0,infty)`.
- New positive local endpoint box `B`:
  ```text
  l=(9/2,39/4,19/2,19/4,9/10)
  u=(11/2,41/4,21/2,21/4,11/10)
  b(s)=(s+1)^5
  ```
  Hurwitz determinant and compactified Bernstein tables:
  | vertex | coefficients `(a1,a2,a3,a4,a5)` | `Delta1,...,Delta5` | Bernstein `beta0,...,beta5` |
  |---|---|---|---|
  | `k1` | `(9/2,41/4,21/2,19/4,9/10)` | `(9/2,285/8,11277/40,1646289/1600,14816601/16000)` | `(9/10,17/20,61/40,59/40,9/20,1)` |
  | `k2` | `(11/2,39/4,19/2,21/4,11/10)` | `(11/2,353/8,10657/40,1529669/1600,16826359/16000)` | `(11/10,23/20,19/40,21/40,31/20,1)` |
  | `k3` | `(11/2,41/4,19/2,19/4,11/10)` | `(11/2,375/8,12307/40,1536749/1600,16904239/16000)` | `(11/10,13/20,29/40,39/40,29/20,1)` |
  | `k4` | `(9/2,39/4,21/2,21/4,9/10)` | `(9/2,267/8,9927/40,1648809/1600,14839281/16000)` | `(9/10,27/20,51/40,41/40,11/20,1)` |

  The minimum Hurwitz determinant is `9/2`. The minimum Bernstein coefficient
  is `9/20`. Therefore for each vertex,
  `hat F_i(u) >= 9/20` on `[0,1]`, and equivalently
  `F_i(t) >= (9/20)(1+t)^5` on `[0,infty)`.

## Conclusion Mapping
- Computation result:
  - `ALGEBRAIC_LSIP_NO_CERT` for the declared `Q(sqrt(5))` row pools.
  - `LOCAL_POSITIVE_ENDPOINT_BOX_CERT_FOUND` for the two new centered
    anisotropic endpoint boxes `A` and `B`.
  - No algebraic finite-support obstruction certificate was produced.
  - No complete positive or negative global cell cover was produced.
- Mathematical claim supported:
  - Boxes `A` and `B` are exact robust-Hurwitz four-vertex local examples, and
    the fixed exact-order-five numerator `b(s)=(s+1)^5` is certified by
    replayable all-frequency Bernstein positivity data for all four vertices.
  - Conditional on the fixed-numerator Kharitonov vertex-to-interval bridge,
    each box gives a local positive interval-family certificate.
  - These local positive boxes do not prove the universal fifth-order target.
  - The failed algebraic row searches do not prove feasibility and do not
    rule out an obstruction elsewhere.
- Remaining proof obligations:
  - A terminal obstruction still needs one explicit endpoint box, exact robust
    Hurwitz table, algebraic or rational support rows with isolating data,
    exact nonnegative multipliers, five exact cancellations, strictness and
    `b0` normalization, and a nonpositive constant.
  - Any obstruction-ready packet must go through proof-review and then fresh
    Verifier before terminal use.
  - A terminal positive proof still needs a finite global cover of the full
    robust-Hurwitz endpoint domain, with exact cells, per-cell numerator
    selectors, all-frequency positivity certificates, endpoint/Hurwitz tables,
    strictness margins, degenerate interval handling, and the fixed-numerator
    Kharitonov bridge ledger.
  - The local Bernstein/one-pole style evidence here and in prior packets is
    nonterminal unless such a full cover and bridge ledger are supplied.

## Recommendation
NEEDS_MORE_EVIDENCE.

This branch produced useful new exact local positive data but did not produce
an obstruction-ready packet and did not produce a global positive/negative
cell certificate. Generator and Verifier remain blocked for the original
target.

COMPUTATION_AUDITOR_DONE output=routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md
