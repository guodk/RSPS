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
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/exact_sos_moment_dual_spr5_ansatz_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/synthesis_6.md`, rank-67 separate-storage KYP margin-dual exact certificate branch
- Computation artifacts: the route packets listed above and exact replay notes in `logs/exact_kyp_margin_dual_spr5_certificate_1.md`
- Output file: `routes/exact_kyp_margin_dual_spr5_certificate_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical decomposition, `STATUS.md`, problem file, or sketch file was edited.

## Finite Universe
- Parameters:
  - Rational endpoint boxes `l_j <= u_j`, `j=1,...,5`, for monic quintic interval families.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator
    ```text
    b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5.
    ```
    The `b0=1` chart is valid only because strict `SPR5` forces `b0>0`, and positive scaling preserves all strict SPR inequalities.
  - For each vertex, the complete separate-storage KYP formulation from `routes/source_theorem_kyp_order5_1.md`:
    ```text
    A_i =
    [ 0       1       0       0       0  ]
    [ 0       0       1       0       0  ]
    [ 0       0       0       1       0  ]
    [ 0       0       0       0       1  ]
    [-a_i5  -a_i4  -a_i3  -a_i2  -a_i1],

    B=[0,0,0,0,1]^T,
    C_i(b)=[b5-a_i5,b4-a_i4,b3-a_i3,b2-a_i2,b1-a_i1].
    ```
  - Independent symmetric storage matrices `P_i in S^5`, one for each vertex. No common-`P` or common-storage restriction is imposed.
  - Margin variable `rho`, with
    ```text
    G_i(P_i,rho)=P_i-rho I_5,
    H_i(b,P_i,rho)=-M_i(b,P_i)-rho I_6.
    ```
- Constraints:
  - A complete KYP margin-dual obstruction must give exact PSD matrices
    `U_i in S^5_+`, `V_i in S^6_+` such that
    ```text
    sum_i <U_i,G_i> + sum_i <V_i,H_i>
      = gamma0 - gamma1 rho
    ```
    after exact cancellation of every entry of every independent `P_i` and all five numerator variables `b1,...,b5`, with `gamma0 <= 0` and `gamma1 > 0`.
  - PSD status must be replayable by principal minors, Gram factors, or another exact method.
- Endpoint/search boxes used:

| label | endpoint box | minimum exact Hurwitz determinant used from prior exact tables |
|---|---|---|
| `C1` | `l=(243/10,253,7154/5,15153/10,349/2)`, `u=(328/5,3761/5,24257/10,15077/5,1206/5)` | `243/10` |
| `C2` | `l=(16479/1000,146601/1000,523753/1000,330261/1000,55171/1000)`, `u=(34517/1000,192069/500,344391/250,675979/1000,11232/125)` | `16479/1000` |
| `C3` | `l=(733/50,10411/100,2858/25,5287/50,2119/50)`, `u=(1099/50,14071/100,953/2,29579/100,2677/50)` | `733/50` |
| `MF_stress` | `l=(17/8,7/4,7/8,17/64,17/640)`, `u=(23/8,13/4,13/8,23/64,23/640)` | `7690073/4194304000` |
| `Positive_A` | `l=(47/10,49/5,99/10,24/5,19/20)`, `u=(51/10,51/5,101/10,26/5,21/20)` | `47/10` |
| `Positive_B` | `l=(9/2,39/4,19/2,19/4,9/10)`, `u=(11/2,41/4,21/2,21/4,11/10)` | `9/2` |

- Boundary cases:
  - Candidate 4 from `routes/counterexample_after_synthesis_4_1.md` was excluded from obstruction use because `routes/counterexample_after_synthesis_4_replay_1.md` gives an exact common one-pole witness with `rho=2393/5000`.
  - WSPR-only evidence, lower-order numerator evidence, one-pole failure, sampled frequencies, floating SDP status, weak-only boundary infeasibility, common-`P`/common-storage KYP evidence, tool absence, and local positive boxes are not terminal target evidence.

## Exhaustiveness
- Argument:
  - For an exact rank-one KYP dual atom at vertex `i`, write
    ```text
    V_i = z z^T, z=(x,y), x in Q^5, y in Q.
    ```
    Let `A=A_i`. The contribution of `<V_i,H_i>` to the storage-variable coefficient is the symmetric matrix
    ```text
    L_i(z)= -x(Ax)^T -(Ax)x^T - y(xB^T+Bx^T).
    ```
    Therefore a finite nonnegative combination of atoms has exact storage cancellation iff
    ```text
    U_i = - sum_j lambda_j L_i(z_j)
    ```
    is PSD for each vertex.
  - The same atom contributes the numerator-coefficient row
    ```text
    2y(x5,x4,x3,x2,x1)
    ```
    for `(b1,b2,b3,b4,b5)`, and the constant
    ```text
    2y^2 - 2y(a_i5 x1+a_i4 x2+a_i3 x3+a_i2 x4+a_i1 x5).
    ```
  - Thus any finite atom set with nonnegative weights that cancels all five numerator rows, has `U_i >= 0`, and has total constant `gamma0 <= 0` gives a replayable KYP margin-dual certificate. The margin coefficient is positive for any nonzero atom set because the `V_i` Gram trace contribution is positive, and `U_i` is PSD.
  - Exact PSD checks for the induced `U_i` matrices were made by all principal minors over rational arithmetic.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the `b0=1` positive-scaling chart are used.
  - The four storage matrices remain independent throughout the search.
  - No frequency sampling is promoted to an all-frequency result. The rank-one KYP atoms below are only a declared finite exact ansatz inside the full separate-storage KYP dual cone.
- Exact ansatz/search universe closed in this audit:
  - `vertex-local balanced one-state atoms`: for each numerator coordinate `j`, use the pair `z=(e_j,1)` and `z=(-e_j,1)` at one selected vertex, with equal weights; `4^5=1024` candidates per box.
  - `single antipodal sign-pair atoms`: choose two vertices and a sign vector `s in {+-1}^5`; use `z=(s,1)` at the first vertex and `z=(-s,1)` at the second, with equal weights; `4*4*32=512` candidates per box.
  - `two antipodal sign-pair atoms`: choose two single antipodal sign-pairs with replacement and average them; `C(512+1,2)=131328` candidates per box.
- Missing cases:
  - The interrupted broad six-atom search over all one-state atoms `z=(+-e_j,1)` across all vertices is not counted as a closed result.
  - The search is not exhaustive over all rational rank-one KYP atoms, higher-rank exact PSD matrices, algebraic dual matrices, all endpoint boxes, exact SDP rationalizations, or CAD/QE certificates.
  - No exact complete separate-storage KYP margin-dual obstruction certificate was found.

## Evidence
- Scripts/tables:
  - Commands were run from `/home/gdk/data/RSPR/workspace` as `uv run python -B -u -`.
  - Exact arithmetic used Python standard-library `fractions.Fraction`.
  - Exact PSD checks used all principal minors for the induced `5 by 5` matrices `U_i`.
  - Durable command notes and representative output are recorded in `logs/exact_kyp_margin_dual_spr5_certificate_1.md`.
- Tooling check:
  - `uv` and Python were available.
  - `sympy` and `numpy` were not available in the local `uv run` environment.
  - No numerical SDP status or floating dual ray was used.
- Closed search results:

| search universe | boxes checked | candidates per box | obstruction certificates |
|---|---:|---:|---:|
| vertex-local balanced one-state atoms | 6 | 1024 | 0 |
| single antipodal sign-pair atoms | 6 | 512 | 0 |
| two antipodal sign-pair atoms | 6 | 131328 | 0 |

- Representative exact failures:
  - In the vertex-local balanced one-state universe, every box had `const<=0` count `0`; the exact minimum constant was `2`.
  - In the single antipodal sign-pair universe, several stress boxes had negative constants, but no induced `U_i` matrices were PSD. The best constant pattern for `C1`, `C2`, `C3`, and `MF_stress` was vertices `(1,2)` with sign vector `(-1,-1,1,1,-1)`; the minimum principal minors for the induced `U_i` were `(-1,-1,0,0)`.
  - In the two antipodal sign-pair universe, the same best negative-constant patterns remained PSD-blocked:
    ```text
    C1: const<=0 59872, psd_ok 0, min_const -15501/5
    C2: const<=0 59744, psd_ok 0, min_const -1487789/1000
    C3: const<=0 59616, psd_ok 0, min_const -60531/100
    MF_stress: const<=0 2184, psd_ok 0, min_const -353/320
    Positive_A: const<=0 0, psd_ok 0, min_const 1/2
    Positive_B: const<=0 1568, psd_ok 0, min_const -6/5
    ```
- Reproducibility notes for a future successful packet:
  - Give the rational or algebraic endpoint box and the four accepted Kharitonov vertices.
  - Give exact Hurwitz determinant tables/margins for all four vertices.
  - Write the four exact companion matrices `A_i`, shared `B`, and affine rows `C_i(b)`.
  - Give exact `U_i,V_i` matrices, PSD certificates, and the coefficient-cancellation table for every storage variable and every normalized numerator variable.
  - Record exact `gamma0 <= 0`, `gamma1 > 0`, and the `b0=1`/strictness ledger.
  - Route any complete obstruction packet to proof-review and then fresh Verifier before terminal use.

## Conclusion Mapping
- Computation result:
  - `EXACT_KYP_MARGIN_DUAL_NO_CERT` for the declared finite rank-one atom universes.
  - No rational or algebraic endpoint box plus exact separate-storage KYP margin-dual PSD matrices was produced.
  - No coefficient-cancellation table for a successful certificate exists in this packet.
- Mathematical claim supported:
  - This packet supports only a restartable no-cert audit for the active rank-67 branch.
  - It does not prove the universal fifth-order interval-family SPR target.
  - It does not prove that no obstruction exists.
  - It does not supply an obstruction-ready packet for ProofReview or Verifier.
- Remaining proof obligations:
  - A terminal obstruction still needs a complete exact separate-storage KYP margin-dual certificate, not common-storage evidence and not numerical SDP status.
  - If KYP remains the desired branch, the next attempt needs materially stronger exact conic tooling: exact SDP rationalization, algebraic Gram/minor data, CAD/QE over the KYP dual equations, or inverse-designed exact PSD matrices beyond the finite rank-one atom universes closed here.
  - Otherwise Regulator/Synthesis should reclassify after Synthesis 6 rather than treating this no-cert packet as target evidence.

## Recommendation
NEEDS_MORE_EVIDENCE.

Classify this branch as nonterminal no-cert. The next owner should be Regulator/Synthesis unless genuinely new exact semidefinite or algebraic KYP-dual data is available. Do not route this packet to Generator, ProofReview, or Verifier as a target obstruction.

COMPUTATION_AUDITOR_DONE output=routes/exact_kyp_margin_dual_spr5_certificate_1.md
