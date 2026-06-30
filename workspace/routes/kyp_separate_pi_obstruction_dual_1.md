# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_4.md`
- `/home/gdk/data/RSPR/workspace/routes/source_theorem_kyp_order5_1.md`
- `/home/gdk/data/RSPR/workspace/routes/sos_dual_common_spr5_obstruction_1.md`
- `/home/gdk/data/RSPR/workspace/routes/lsip_farkas_spr5_certificate_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/direct_spr_exact_lp_or_qe_2.md`
- `/home/gdk/data/RSPR/workspace/routes/brainstorm_after_recovery_obstruction_1.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- Companion activity log: `/home/gdk/data/RSPR/workspace/logs/kyp_separate_pi_obstruction_dual_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical
decomposition, or `STATUS.md` file was edited.

## Finite Universe
- Parameters:
  - One rational or algebraic endpoint box
    `l_j <= u_j`, `j=1,...,5`, for a monic quintic interval family.
  - The accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - One common normalized exact-order-five numerator
    ```text
    b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5.
    ```
    The normalization is target-preserving because strict `SPR5` forces
    `b0>0`, and positive scaling preserves the SPR inequalities.
  - Four separate symmetric storage matrices
    `P_i in S^5`, one for each vertex. These matrices are not identified with
    each other.
- Constraints:
  - Robust Hurwitz stability must be certified by exact quintic Hurwitz
    determinant checks on the four accepted Kharitonov vertices.
  - For vertex coefficients
    `a_i=(a_i1,a_i2,a_i3,a_i4,a_i5)`, use the complete companion realization
    from `routes/source_theorem_kyp_order5_1.md`:
    ```text
    A_i =
    [ 0       1       0       0       0  ]
    [ 0       0       1       0       0  ]
    [ 0       0       0       1       0  ]
    [ 0       0       0       0       1  ]
    [-a_i5  -a_i4  -a_i3  -a_i2  -a_i1],

    B = [0,0,0,0,1]^T,
    C_i(b) =
    [b5-a_i5, b4-a_i4, b3-a_i3, b2-a_i2, b1-a_i1].
    ```
  - The strict separate-`P_i` KYP system is
    ```text
    P_i >_PD 0,

    M_i(b,P_i) =
    [ A_i^T P_i + P_i A_i      P_i B - C_i(b)^T ]
    [ B^T P_i - C_i(b)                 -2       ] <_PD 0
    ```
    for all `i=1,...,4`.
- Boundary cases:
  - This formulation uses the accepted exact `P^5` target, not WSPR and not a
    lower-order numerator.
  - A common-`P` infeasibility certificate is not target evidence. The complete
    fixed-family formulation allows separate `P_i`.
  - Numerical SDP infeasibility, floating dual rays, weak-only boundary failure
    without a strictness bridge, and finite-grid evidence are non-terminal.
  - The KYP theorem is used only as a fixed-vertex equivalence. It is not a
    universal robust interval-family theorem.

This is not a finite enumeration. It is an exact certificate-format audit for
the complete fixed-family separate-`P_i` KYP formulation.

## Exhaustiveness
- Argument:
  - By `routes/source_theorem_kyp_order5_1.md`, for fixed Hurwitz vertices the
    existence of one common exact-order-five SPR numerator is equivalent to
    strict feasibility of the four KYP LMIs above with separate matrices
    `P_i`.
  - A replayable weak-infeasibility certificate may be given as exact positive
    semidefinite dual matrices
    ```text
    U_i in S^5_+,  V_i in S^6_+
    ```
    such that the affine identity
    ```text
    sum_i <U_i, P_i> + sum_i <V_i, -M_i(b,P_i)> = gamma
    ```
    holds after canceling every coefficient of every independent storage
    variable in each `P_i` and every coefficient of the common numerator
    variables `b1,...,b5`, with `gamma < 0`.
    For any weak feasible point the left side is nonnegative, giving a
    contradiction. Since strict feasibility implies weak feasibility, this
    certificate would rule out the target SPR numerator for that box.
  - The weak certificate is sufficient but not complete for strict
    infeasibility: the weak system may be feasible while the strict system has
    no interior point. A sharper target-preserving certificate is the margin
    dual. Introduce a scalar margin `rho` and define
    ```text
    G_i(P_i,rho) = P_i - rho I_5,
    H_i(b,P_i,rho) = -M_i(b,P_i) - rho I_6.
    ```
    The strict KYP system is feasible if and only if there is a feasible point
    with `rho > 0`, because the four matrix inequalities are finite.
  - A replayable strict-infeasibility certificate is exact PSD data
    `U_i in S^5_+`, `V_i in S^6_+` satisfying
    ```text
    sum_i <U_i, G_i(P_i,rho)> + sum_i <V_i, H_i(b,P_i,rho)>
      = gamma0 - gamma1 rho
    ```
    after canceling all `P_i` entries and all `b1,...,b5` coefficients, with
    `gamma1 > 0` and `gamma0 <= 0`. For any point with `rho > 0`, the right
    side is negative while the left side is a sum of PSD inner products with
    PSD matrices. This directly rules out strict feasibility, including
    boundary-only weak feasibility.
  - Exact replay requires the PSD status of every `U_i,V_i` to be certified by
    exact principal minors, exact Gram decompositions, or another exact PSD
    certificate over the declared coefficient field.
- Symmetry or quotient reductions:
  - No quotient reduction beyond the accepted four Kharitonov vertices is used.
  - The four storage matrices are independent variables. Cancellations for
    entries of `P_i` must be checked vertex by vertex, not after imposing a
    common storage matrix.
  - The normalized numerator chart is a positive-scaling chart for the
    original exact `P^5` problem; it is not a monic-numerator restriction from
    the source statement.
- Missing cases:
  - No explicit endpoint box was found whose complete separate-`P_i` KYP
    system is exactly certified infeasible.
  - No exact weak SDP/Farkas dual data and no exact margin-dual data were
    produced.
  - No local exact SDP, CAD/QE, or SDP-dual rationalization engine was
    available. Therefore this packet is non-terminal.

## Evidence
- Scripts/tables:
  - Commands were run from `/home/gdk/data/RSPR/workspace`.
  - Environment checks used `uv run python -B -u -` and shell `command -v`.
  - Local Python modules checked and missing:
    `sympy`, `numpy`, `scipy`, `cvxpy`, `sageall`, `pulp`, `z3`,
    `pycddlib`, `ncpol2sdpa`, and `cvxopt`.
  - Command-line tools checked and missing:
    `qepcad`, `sage`, `singular`, `glpsol`, `cdd`, `lrs`, `qsopt_ex`,
    `maple`, `wolframscript`, `julia`, `R`, `sdpa`, and `csdp`.
  - Durable command notes are in
    `logs/kyp_separate_pi_obstruction_dual_1.md`.
- Representative checks:
  - `routes/direct_spr_exact_lp_or_qe_2.md` records exact common normalized
    `SPR5` numerators for the three stress boxes, with exact Sturm positivity
    checks. Those boxes cannot serve as KYP obstruction candidates.
  - `routes/lsip_farkas_spr5_certificate_search_1.md` searched an atomic
    finite-support subcase of all-frequency dual obstruction and found no
    exact certificate.
  - `routes/sos_dual_common_spr5_obstruction_1.md` recorded a complete
    Markov-Lukacs/SOS dual format but found no bad endpoint box or exact dual
    identity.
  - The KYP branch adds a separate-storage LMI dual format, not new endpoint
    data.
- Reproducibility notes for a future exact KYP obstruction:
  - List the endpoint box and the four Kharitonov vertices.
  - Give exact Hurwitz determinant tables for the four vertices.
  - Write the four exact matrices `A_i`, the shared `B`, and the four affine
    rows `C_i(b)`.
  - Declare whether the certificate is the weak dual or the margin dual.
  - Provide exact entries of `U_i,V_i`, exact PSD certificates for them, and
    an exact coefficient-cancellation table for all entries of all `P_i` and
    all five common numerator variables.
  - If the certificate uses the margin dual, record exact `gamma0 <= 0` and
    `gamma1 > 0`. If it uses only weak infeasibility, record exact
    `gamma < 0`.
  - Floating SDP dual rays may be used only to guide a search. They become
    audit-grade evidence only after the exact replay data above is written.

## Conclusion Mapping
- Computation result:
  - `KYP_DUAL_FORMAT_FOUND`.
  - The branch now has an exact target-preserving certificate format for
    infeasibility of the complete separate-`P_i` KYP formulation for a fixed
    robust endpoint box.
  - No `KYP_OBSTRUCTION_FOUND` result was obtained: this packet contains no
    explicit bad endpoint box, no exact robust Hurwitz obstruction data, and no
    exact KYP dual certificate.
- Mathematical claim supported:
  - For any future rational or algebraic robust endpoint box, the displayed
    weak SDP/Farkas dual or margin SDP/Farkas dual would be replayable evidence
    ruling out one common exact-order-five numerator for the four accepted
    vertices, provided all exact PSD and coefficient-cancellation checks are
    supplied.
  - The margin-dual format addresses the strict-to-weak issue directly. The
    weak-dual format is also valid when it proves infeasibility of the weak
    relaxation, but weak boundary feasibility alone is not an obstruction.
- Remaining proof obligations:
  - Find one explicit rational or algebraic robustly Hurwitz endpoint box not
    already certified positive.
  - Produce exact separate-`P_i` KYP dual data in one of the two formats above.
  - Route any numerical SDP output through exact rationalization or algebraic
    certification before treating it as evidence.
  - Do not send this packet to ProofReview or Verifier as a counterexample; it
    is a restartable certificate-format packet.

## Recommendation
PASS_AUDIT for the exact separate-`P_i` KYP dual certificate format;
NEEDS_MORE_EVIDENCE for an actual target obstruction.

Next owner/action: Computation Auditor with stronger exact SDP or algebraic
semidefinite-dual tooling, or Counterexample Hunter only to propose endpoint
boxes before returning to Computation Auditor for exact separate-`P_i` KYP
dual replay. Common-`P` infeasibility should remain rejected as target
evidence.

COMPUTATION_AUDITOR_DONE output=routes/kyp_separate_pi_obstruction_dual_1.md
