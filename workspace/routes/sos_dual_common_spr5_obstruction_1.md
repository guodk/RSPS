# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_4.md`
- `/home/gdk/data/RSPR/workspace/routes/brainstorm_after_recovery_obstruction_1.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/routes/source_theorem_lsip_farkas_spr5_1.md`
- `/home/gdk/data/RSPR/workspace/routes/lsip_farkas_spr5_certificate_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/direct_spr_exact_lp_or_qe_2.md`
- `/home/gdk/data/RSPR/workspace/routes/root_slot_sign_circuit_spr5_obstruction_1.md`
- Companion activity log: `/home/gdk/data/RSPR/workspace/logs/sos_dual_common_spr5_obstruction_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical
decomposition, or `STATUS.md` file was edited.

## Finite Universe
- Parameters:
  - One rational or algebraic endpoint box
    `a_j^- <= a_j^+`, `j=1,...,5`, for a monic quintic interval family.
  - Four accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator
    ```text
    b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
    x=(b1,b2,b3,b4,b5).
    ```
  - Frequency variable `t=omega^2 >= 0`.
  - One common strictness margin `eta>0`. This is equivalent to allowing
    separate positive margins for the four fixed vertices, because the
    compactified four-vertex index set is finite over vertices and compact in
    frequency.
- Constraints:
  - Robust Hurwitz stability must be certified on the four accepted vertices
    by exact quintic Hurwitz determinants from
    `routes/computation_spr5_encoding_1.md`.
  - For vertex `a=(a1,...,a5)`, normalized common `SPR5` uses
    ```text
    F_a(t;x)=q_a(t)+v_a(t).x>0 for every t>=0,
    ```
    with
    ```text
    q_a(t)=t^5-a2 t^4+a4 t^3,

    v1=a1 t^4-a3 t^3+a5 t^2,
    v2=-t^4+a2 t^3-a4 t^2,
    v3=-a1 t^3+a3 t^2-a5 t,
    v4=t^3-a2 t^2+a4 t,
    v5=a1 t^2-a3 t+a5.
    ```
  - The all-frequency Markov-Lukacs primal certificate for strict positivity is
    ```text
    F_i(t;x)-eta(1+t)^5 = sigma_i0(t)+t sigma_i1(t),
    ```
    for `i=1,...,4`, with `sigma_i0` and `sigma_i1` sums of squares of
    polynomials of degree at most `2`.
- Boundary cases:
  - `t=0` is included through the constant coefficient.
  - `t=infinity` is included by the normalized leading coefficient `b0=1`.
  - Strict `SPR5` forces `b0>0`; positive scaling justifies the `b0=1`
    normalization.
  - WSPR evidence, lower-order `b0=0` evidence, common-`P` KYP evidence,
    floating SDP duals, solver status, and finite-grid infeasibility are not
    terminal evidence for this branch.

This is not a finite enumeration. It is an exact conic certificate-format audit
for a fixed four-vertex instance, plus a check that no exact bad box and no
exact dual identity were available from the current local route history.

## Exhaustiveness
- Argument:
  - Let `z=(1,t,t^2)^T`. A degree-five polynomial nonnegative on
    `[0,infty)` has the Markov-Lukacs form
    ```text
    z^T Q z + t z^T R z
    ```
    with symmetric positive semidefinite `3 by 3` matrices `Q,R`, after the
    strict margin `eta(1+t)^5` has been subtracted.
  - The coefficient map for `z^T Q z+t z^T R z` is
    ```text
    p0 = Q00
    p1 = 2 Q01 + R00
    p2 = 2 Q02 + Q11 + 2 R01
    p3 = 2 Q12 + R11 + 2 R02
    p4 = Q22 + 2 R12
    p5 = R22.
    ```
    Hence exact primal replay is finite-dimensional: four pairs of PSD Gram
    matrices plus the linear coefficient identities.
  - The exact conic dual uses one coefficient functional
    `y_i=(y_i0,...,y_i5)` for each vertex. The dual cone condition is
    ```text
    M0(y_i) =
    [ y0 y1 y2 ]
    [ y1 y2 y3 ]  >= 0,
    [ y2 y3 y4 ]

    M1(y_i) =
    [ y1 y2 y3 ]
    [ y2 y3 y4 ]  >= 0.
    [ y3 y4 y5 ]
    ```
    These PSD conditions say that `y_i` is nonnegative on every polynomial
    represented as `z^T Q z+t z^T R z`.
  - A replayable obstruction certificate for a candidate box is therefore:
    find exact `y_i` with the PSD conditions above such that
    ```text
    sum_i <y_i,v_i,r> = 0,             r=1,...,5,
    sum_i <y_i,(1+t)^5> = 1,
    sum_i <y_i,q_i> <= 0.
    ```
    Here `<y,p>` means the coefficient pairing
    `sum_{k=0}^5 y_k p_k`.
  - If such `y_i` exist, then any common numerator with positive margin would
    give
    ```text
    0 <= sum_i <y_i,F_i(t;x)-eta(1+t)^5>
      = sum_i <y_i,q_i> - eta <= -eta < 0,
    ```
    after the five numerator-variable coefficients cancel. This is an exact
    all-frequency dual obstruction.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` is used.
  - The Markov-Lukacs certificate covers the full half-line `[0,infty)`, not a
    sampled grid.
  - Finite-support LSIP/Farkas certificates are a special atomic case of this
    dual format: a row `(i,t_j)` with multiplier `lambda_j` contributes
    `lambda_j(1,t_j,t_j^2,t_j^3,t_j^4,t_j^5)` to `y_i`.
- Missing cases:
  - No exact endpoint box is identified here whose four vertices lack a common
    normalized `SPR5` numerator.
  - No exact `y_i` moment certificate satisfying the displayed PSD, cancellation,
    normalization, and nonpositive constant equations was found.
  - No exact SDP, CAD/QE, or Positivstellensatz engine was available locally.
    Therefore the branch is not terminal.

## Evidence
- Scripts/tables:
  - Environment checks were run from `/home/gdk/data/RSPR/workspace`.
  - No local module was available for `sympy`, `numpy`, `scipy`, `cvxpy`,
    `sageall`, `pulp`, `z3`, `pycddlib`, or `ncpol2sdpa`.
  - No command-line tool was found for `qepcad`, `sage`, `singular`, `glpsol`,
    `cdd`, `lrs`, `qsopt_ex`, `maple`, `wolframscript`, `julia`, or `R`.
  - Durable command notes are in
    `logs/sos_dual_common_spr5_obstruction_1.md`.
- Representative checks:
  - `routes/direct_spr_exact_lp_or_qe_2.md` records exact common normalized
    `SPR5` numerators for the three direct-random stress boxes, verified by
    exact Sturm root counts. Those boxes are positive diagnostics only and
    cannot support an obstruction.
  - `routes/lsip_farkas_spr5_certificate_search_1.md` searched the atomic
    finite-support subcase of the dual format on 278 exact robust boxes in a
    root-informed guide, seven exhaustive reduced row sets with
    `2637180` exact six-support checks, and 304 random widened boxes with
    `230000` randomized support trials. It found no exact finite-support
    certificate.
  - `routes/root_slot_sign_circuit_spr5_obstruction_1.md` refuted the preceding
    root-slot sign-circuit architecture as a non-terminal obstruction route,
    so this SOS branch cannot inherit a bad endpoint box from that packet.
- Reproducibility notes:
  - Exact PSD replay for a future certificate should give either all principal
    minors of `M0(y_i)` and `M1(y_i)` as nonnegative exact numbers, or exact
    Gram decompositions for those matrices.
  - Exact robust Hurwitz replay for a future endpoint box should list the
    determinant table for all four Kharitonov vertices.
  - A floating SDP dual ray may be used only as a search guide. It becomes
    audit-grade evidence only after rational or algebraic `y_i` values are
    written and the displayed equations are checked exactly.

## Conclusion Mapping
- Computation result:
  - `SOS_DUAL_FORMAT_FOUND`.
  - The branch now has a complete exact all-frequency conic-dual certificate
    format for normalized common `P^5` SPR infeasibility.
  - No `SOS_OBSTRUCTION_FOUND` result was obtained: there is no explicit bad
    endpoint box, no exact robust Hurwitz obstruction data, and no exact
    Markov-Lukacs/SOS dual identity in this packet.
- Mathematical claim supported:
  - For any future rational or algebraic endpoint box, the displayed finite
    system of exact linear equations plus PSD Hankel/localizing matrices is a
    replayable certificate format that would rule out all normalized exact
    fifth-order numerators with a positive all-frequency margin.
  - The format is target-preserving for the fixed four-vertex obstruction
    problem, conditional on the accepted Kharitonov vertex pattern and the
    fixed-numerator interval-to-vertex bridge already tracked elsewhere.
- Remaining proof obligations:
  - Find one explicit robustly Hurwitz endpoint box.
  - Produce exact moment vectors `y_i` satisfying PSD, cancellation,
    normalization, and `sum_i <y_i,q_i> <= 0`, or an equivalent exact
    Positivstellensatz identity.
  - If the next search uses a numerical SDP solver, rationalize or otherwise
    certify the dual data exactly before treating it as evidence.
  - If no exact dual is found, do not route this packet to ProofReview or
    Verifier as a counterexample. It is a restartable certificate-format packet.

## Recommendation
PASS_AUDIT for the exact SOS dual certificate format; NEEDS_MORE_EVIDENCE for
an actual target obstruction.

Next owner/action: Computation Auditor with stronger exact conic tooling, or a
Counterexample Hunter only to propose endpoint boxes before returning to
Computation Auditor for exact SOS-dual replay. A useful next computation target
is a rational SDP-dual rationalization attempt on boxes not already certified
positive in `routes/direct_spr_exact_lp_or_qe_2.md`.

COMPUTATION_AUDITOR_DONE output=routes/sos_dual_common_spr5_obstruction_1.md
