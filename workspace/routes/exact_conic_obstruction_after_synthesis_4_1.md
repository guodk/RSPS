# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/regulator_after_synthesis_4_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/direct_hb_two_quadratic_cell_audit_1.md`
- `routes/brainstorm_after_recovery_obstruction_1.md`
- Additional context: `routes/computation_spr5_encoding_1.md`,
  `routes/source_theorem_kyp_order5_1.md`
- Companion activity log:
  `logs/exact_conic_obstruction_after_synthesis_4_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/regulator_after_synthesis_4_1.md`
- Computation artifacts: the route packets and activity log listed above
- Output file: `routes/exact_conic_obstruction_after_synthesis_4_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical lemma
DAG, or `STATUS.md` was edited.

## Finite Universe
- Parameters:
  - Rational endpoint boxes `l_j <= u_j`, `j=1,...,5`, for monic quintic
    interval families.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator
    ```text
    b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5.
    ```
  - Frequency variable `t=omega^2 >= 0`.
- Constraints:
  - Robust Hurwitz stability was checked exactly on the four accepted
    Kharitonov vertices using the quintic Hurwitz determinant checklist from
    `routes/computation_spr5_encoding_1.md`.
  - The normalized common `SPR5` row at vertex
    `a=(a1,a2,a3,a4,a5)` is
    ```text
    q_a(t)+v_a(t).(b1,b2,b3,b4,b5)>0,

    q_a(t)=t^5-a2 t^4+a4 t^3,
    v_a(t)=(
      a1 t^4-a3 t^3+a5 t^2,
      -t^4+a2 t^3-a4 t^2,
      -a1 t^3+a3 t^2-a5 t,
      t^3-a2 t^2+a4 t,
      a1 t^2-a3 t+a5).
    ```
  - The exact LSIP/Farkas obstruction target was a finite support with
    `lambda_j >= 0`, not all zero, such that
    ```text
    sum_j lambda_j v_{a_j}(t_j)=0 in Q^5,
    sum_j lambda_j q_{a_j}(t_j)<=0.
    ```
  - The exact SOS and KYP formats were the audited formats in
    `routes/sos_dual_common_spr5_obstruction_1.md` and
    `routes/kyp_separate_pi_obstruction_dual_1.md`: Markov-Lukacs moment dual
    PSD Hankel/localizing matrices, or complete separate-`P_i` KYP SDP/Farkas
    dual data. Common-`P` KYP evidence was not used.
- Boundary cases:
  - `t=0` was included in row sets and in Sturm positivity checks.
  - The endpoint `t=infinity` is handled by the normalized leading coefficient
    `b0=1`; the compactified LSIP row at infinity has positive constant and
    zero numerator-variable row, so it is not useful for a nonpositive dual
    obstruction.
  - The normalization is target-preserving only after the audited bridge:
    strict `SPR5` forces `b0>0`, and positive scaling preserves the SPR
    inequalities.
  - WSPR failure, lower-order numerator evidence, floating solver status,
    sampled-grid infeasibility, common-`P` KYP, and failed search were not
    treated as terminal evidence.

## Exhaustiveness
- Argument:
  - For every fixed rational box and finite rational row set in the completed
    LSIP search, each six-row support was replayed over `Q` by solving
    ```text
    [1;v(row_j)] lambda = (1,0,0,0,0,0).
    ```
    A nonnegative solution with nonpositive `q`-sum would have been an exact
    target-preserving finite-frequency obstruction.
  - Exact one-pole positive diagnostics were replayed by substituting
    `b(s)=(s+rho)^5` and using exact Sturm root counts for each of the four
    `F_{k_i,b}(t)` polynomials on `(0,infty)`, with `F_{k_i,b}(0)>0`.
  - The SOS and separate-`P_i` KYP packets were used as exact certificate
    formats. No exact PSD moment matrices, PSD KYP dual matrices, cancellation
    table, normalization, and nonpositive constant data were produced for
    replay in this branch.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` was used.
  - No interval-to-vertex proof was authored here; the accepted vertex pattern
    was used as branch input.
  - No common storage matrix, WSPR reduction, pairwise segment reduction, or
    sampled-to-continuum inference was used.
- Missing cases:
  - The search was not exhaustive over all rational or algebraic endpoint
    boxes, all rational or algebraic frequencies, all LSIP supports, all SOS
    moment duals, or all separate-`P_i` KYP duals.
  - No exact CAD/QE, exact LP, or exact SDP/SOS engine was available locally.
  - Therefore this packet is non-terminal and cannot support proof-review or
    Verifier as an obstruction candidate.

## Evidence
- Scripts/tables:
  - Commands were run from `/home/gdk/data/RSPR/workspace` as
    `uv run python -B -u -`.
  - Exact arithmetic used Python standard-library `fractions.Fraction`.
  - Activity details and counts are in
    `logs/exact_conic_obstruction_after_synthesis_4_1.md`.
- Tool limits:
  - Missing Python modules:
    `sympy`, `numpy`, `scipy`, `cvxpy`, `sageall`, `z3`, `pulp`, `cvxopt`.
  - Missing commands:
    `qepcad`, `sage`, `singular`, `glpsol`, `lrs`, `qsopt_ex`, `sdpa`, `csdp`.

### Endpoint Families Tested
- Centered radial family
  ```text
  a_i^-(r)=(1-r)(5,10,10,5,1)_i,
  a_i^+(r)=(1+r)(5,10,10,5,1)_i
  ```
  for
  ```text
  r in {0,1/20,1/10,2/19,1/8,3/20,1/6,1/5,1/4}.
  ```
  All nine boxes passed exact Kharitonov Hurwitz determinant checks.
- Prior robust boxes from earlier route packets:
  `stress1`, `stress2`, `stress3`, and `restart`.
  All four passed exact Kharitonov Hurwitz determinant checks.
- Random rational real-root-center boxes:
  60 tested, 60 robust, and all 60 had exact one-pole witnesses on the
  searched rational `rho` grid. These boxes were positive diagnostics, not
  obstruction candidates.

### Positive Diagnostics
The following exact common `P^5` witnesses were found or replayed. They rule
out using these boxes as obstruction candidates, but they do not prove the
universal target.

```text
center_r_0 through center_r_1/4: rho=1, b(s)=(s+1)^5
stress1: rho=3/2
stress2: rho=87/100
stress3: rho=69/50
```

Representative exact endpoint data:
```text
center_r_2/19:
l=(85/19, 170/19, 170/19, 85/19, 17/19)
u=(105/19, 210/19, 210/19, 105/19, 21/19)
min Hurwitz determinant over four vertices = 85/19
rho=1

center_r_1/4:
l=(15/4, 15/2, 15/2, 15/4, 3/4)
u=(25/4, 25/2, 25/2, 25/4, 5/4)
min Hurwitz determinant over four vertices = 15/4
rho=1

rand_root_0:
l=(102617/10000, 3968673/125000, 21358237/625000,
   83735619/6250000, 1350501/781250)
u=(123371/10000, 1898061/50000, 10214809/250000,
   99942513/6250000, 8031927/3906250)
min Hurwitz determinant over four vertices = 102617/10000
rho=33/50
```

The Sturm variation pairs for the representative one-pole witnesses were
recorded in the activity log. Each listed witness had zero positive roots in
all four substituted `F_{k_i,b}(t)` polynomials.

### LSIP/Farkas Attempts
- Reduced exact enumeration:
  - Boxes checked: 10.
  - Row set size: 20 rows per box, five rows per vertex.
  - Rows with `q<0`: 16 per row set.
  - Supports checked:
    ```text
    10 * C(20,6) = 387600.
    ```
  - Result: no exact six-row nonnegative dual certificate.
- Larger-row randomized exact replay:
  - Boxes checked: 13.
  - Row set size: 40 rows per box, ten rows per vertex.
  - Rows with `q<0`: 36 per row set.
  - Supports checked:
    ```text
    13 * 1500 = 19500.
    ```
  - Result: no exact six-row nonnegative dual certificate.

### SOS And KYP Attempts
- Markov-Lukacs/SOS:
  - The exact all-frequency moment-dual format from
    `routes/sos_dual_common_spr5_obstruction_1.md` remains usable.
  - No exact PSD Hankel/localizing moment vectors satisfying cancellation,
    normalization, and nonpositive constant conditions were generated.
  - Atomic finite-support rows are a special case of the moment-dual format;
    the exact LSIP searches above found no atomic certificate on the tested
    row sets.
- Separate-`P_i` KYP:
  - The exact complete separate-storage KYP dual format from
    `routes/kyp_separate_pi_obstruction_dual_1.md` remains usable.
  - No exact weak SDP/Farkas dual or margin SDP/Farkas dual data were
    generated.
  - No common-`P` evidence was used or accepted as target evidence.

## Conclusion Mapping
- Computation result:
  - `NO_EXACT_CONIC_OBSTRUCTION_CERT`.
  - No explicit rational or algebraic robustly Hurwitz endpoint box plus exact
    no-common normalized `P^5` certificate was found in LSIP finite-support,
    Markov-Lukacs/SOS moment-dual, or separate-`P_i` KYP dual format.
  - Several tested robust boxes instead had exact common one-pole `P^5`
    witnesses and are recorded only as positive diagnostics.
- Mathematical claim supported:
  - This supports only a restartable negative search statement: the endpoint
    families and exact finite-support row sets tested here did not produce a
    target-preserving obstruction certificate.
  - It does not prove the universal fifth-order interval-family target.
  - It does not prove nonexistence of an obstruction.
- Remaining proof obligations:
  - A terminal obstruction still needs one explicit rational or algebraic
    endpoint box, exact Kharitonov vertices, exact Hurwitz determinant checks,
    and one complete exact no-common normalized `P^5` certificate in LSIP,
    Markov-Lukacs/SOS moment-dual, or complete separate-`P_i` KYP format.
  - Any future SOS or KYP search must produce exact PSD certificates and exact
    cancellation tables, not floating SDP status.
  - Any future finite-support search should use stronger exact polyhedral
    tooling, targeted algebraic-frequency support generation, or a
    Counterexample Hunter endpoint proposal engineered for exact dual replay.

## Recommendation
NEEDS_MORE_EVIDENCE.

Next owner recommendation: Counterexample Hunter if the workflow wants new
endpoint boxes engineered for one of the exact dual formats; otherwise
Computation Auditor with actual exact LP/CAD/SDP tooling or a narrower
algebraic-frequency certificate construction. Do not route this packet to
ProofReview or Verifier as terminal obstruction evidence.

COMPUTATION_AUDITOR_DONE output=routes/exact_conic_obstruction_after_synthesis_4_1.md
