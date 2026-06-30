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
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/synthesis_6.md`, rank-66 exact SOS/Markov-Lukacs moment-dual ansatz branch
- Computation artifacts: the route packets listed above and the exact replay notes in `logs/exact_sos_moment_dual_spr5_ansatz_1.md`
- Output file: `routes/exact_sos_moment_dual_spr5_ansatz_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical decomposition, `STATUS.md`, problem file, or sketch file was edited.

## Finite Universe
- Parameters:
  - Rational endpoint boxes `l_j <= u_j`, `j=1,...,5`, for monic quintic interval families.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator chart
    ```text
    b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5.
    ```
  - The audited affine row
    ```text
    F_a(t;b)=q_a(t)+v_a(t).(b1,b2,b3,b4,b5),  t>=0,
    ```
    with
    ```text
    q_a(t)=t^5-a2 t^4+a4 t^3,
    v_a(t)=(
      a1 t^4-a3 t^3+a5 t^2,
      -t^4+a2 t^3-a4 t^2,
      -a1 t^3+a3 t^2-a5 t,
      t^3-a2 t^2+a4 t,
      a1 t^2-a3 t+a5).
    ```
  - Markov-Lukacs dual moment vectors `y_i=(y_i0,...,y_i5)` for `i=1,...,4`.
- Constraints:
  - Robust Hurwitz stability must be checked on the four accepted vertices using the exact quintic Hurwitz determinant list from `routes/computation_spr5_encoding_1.md`.
  - A complete moment-dual obstruction must satisfy
    ```text
    M0(y_i) =
    [ y0 y1 y2 ]
    [ y1 y2 y3 ] >= 0,
    [ y2 y3 y4 ]

    M1(y_i) =
    [ y1 y2 y3 ]
    [ y2 y3 y4 ] >= 0,
    [ y3 y4 y5 ]

    sum_i <y_i,v_i,r> = 0, r=1,...,5,
    sum_i <y_i,(1+t)^5> = 1,
    sum_i <y_i,q_i> <= 0.
    ```
  - The executed exact ansatz used atomic moment vectors over declared rational support pools:
    ```text
    y_i = sum_{j: i_j=i} lambda_j (1,t_j,t_j^2,t_j^3,t_j^4,t_j^5).
    ```
    For `lambda_j>=0`, PSD has the exact Gram replay
    ```text
    M0(y_i)=sum lambda_j z(t_j)z(t_j)^T,
    M1(y_i)=sum lambda_j t_j z(t_j)z(t_j)^T,
    z(t)=(1,t,t^2)^T.
    ```
  - The exact affine cancellation search normalized `sum_j lambda_j=1`. Any nonzero successful certificate in this normalization could be rescaled to the Markov-Lukacs normalization `sum_i <y_i,(1+t)^5>=1`.
- Boundary cases:
  - `t=0` was included in every declared support pool.
  - `t=infinity` is handled by the normalized leading term `b0=1`; strict `SPR5` forces `b0>0`, and positive scaling preserves the inequalities.
  - Candidate 4 was excluded from obstruction use because `routes/counterexample_after_synthesis_4_replay_1.md` gives an exact common one-pole witness.
  - WSPR-only data, one-pole failure, common-`P` or common-storage KYP evidence, sampled frequencies, floating solver rays, weak-only infeasibility, and tool absence are excluded as terminal evidence.

Endpoint/search boxes used:

| label | source | endpoint box | use | minimum exact Hurwitz determinant in this audit |
|---|---|---|---|---|
| `C1` | `routes/counterexample_after_synthesis_4_1.md` | `l=(243/10,253,7154/5,15153/10,349/2)`, `u=(328/5,3761/5,24257/10,15077/5,1206/5)` | obstruction candidate replay | `243/10` |
| `C2` | `routes/counterexample_after_synthesis_4_1.md` | `l=(16479/1000,146601/1000,523753/1000,330261/1000,55171/1000)`, `u=(34517/1000,192069/500,344391/250,675979/1000,11232/125)` | obstruction candidate replay | `16479/1000` |
| `C3` | `routes/counterexample_after_synthesis_4_1.md` | `l=(733/50,10411/100,2858/25,5287/50,2119/50)`, `u=(1099/50,14071/100,953/2,29579/100,2677/50)` | obstruction candidate replay | `733/50` |
| `MF_stress` | `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md` | `l=(17/8,7/4,7/8,17/64,17/640)`, `u=(23/8,13/4,13/8,23/64,23/640)` | exact stress control from no-candidate branch | `7690073/4194304000` |
| `Positive_A` | `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` | `l=(47/10,49/5,99/10,24/5,19/20)`, `u=(51/10,51/5,101/10,26/5,21/20)` | known local positive control | `47/10` |
| `Positive_B` | `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` | `l=(9/2,39/4,19/2,19/4,9/10)`, `u=(11/2,41/4,21/2,21/4,11/10)` | known local positive control | `9/2` |

## Exhaustiveness
- Argument:
  - For an atomic support row `(i,t)`, exact moment-dual cancellation is exactly the finite affine system
    ```text
    sum_j lambda_j v_{i_j}(t_j)=0 in Q^5.
    ```
  - The search solved the normalized exact systems with `sum_j lambda_j=1`.
  - A successful support would have produced exact nonnegative multipliers and a nonpositive constant `sum_j lambda_j q_{i_j}(t_j)<=0`, hence exact moment vectors `y_i` with PSD Gram certificates as displayed above.
  - Support sizes `1` through `5` were checked for unique exact affine solutions over the declared five-frequency pool.
  - Support size `6` was checked exhaustively over the declared five-frequency pool for all six boxes.
  - A conservative support-size `7` fallback was checked over a coarser four-frequency pool for `C1`, `C2`, `C3`, and `MF_stress`; when the affine solution had one free parameter, the exact rational interval for nonnegative multipliers and nonpositive constant was tested.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` and the accepted four Kharitonov vertices are used.
  - No sampled-to-continuum inference is made. The exact frequencies are only the declared atomic ansatz universe.
- Missing cases:
  - The search is not exhaustive over all rational frequencies, all algebraic frequencies, all endpoint boxes, or all non-atomic PSD moment vectors.
  - The interrupted seven-support pass over `{0,1/16,1/4,1,16,64}` for Candidate 1 is not used as a closed no-cert result.
  - No exact SDP, CAD/QE, Positivstellensatz, or algebraic semidefinite rationalization engine was available locally.
  - No exact Markov-Lukacs moment-dual obstruction certificate was found.

## Evidence
- Scripts/tables:
  - Commands were run from `/home/gdk/data/RSPR/workspace` as `uv run python -B -u -`.
  - Exact arithmetic used Python standard-library `fractions.Fraction`.
  - Durable command notes and representative output are recorded in `logs/exact_sos_moment_dual_spr5_ansatz_1.md`.
- Tooling check:
  - Missing Python modules: `sympy`, `numpy`, `scipy`, `cvxpy`, `sageall`, `pulp`, and `z3`.
  - Missing commands: `sage`, `singular`, `qepcad`, `glpsol`, `lrs`, `cdd`, `qsopt_ex`, `sdpa`, `csdp`, `maple`, `wolframscript`, `julia`, and `R`.
  - This is not mathematical evidence; it only limits exact SDP/CAD replay in this packet.
- Closed six-support search:
  ```text
  support pool T6 = {0, 1/4, 1, 16, 64}
  rows per box = 20
  supports per box = C(20,6)=38760

  C1: checked 38760, singular 7368, nonnegative 0, certificate 0
  C2: checked 38760, singular 7368, nonnegative 0, certificate 0
  C3: checked 38760, singular 7368, nonnegative 0, certificate 0
  MF_stress: checked 38760, singular 7368, nonnegative 0, certificate 0
  Positive_A: checked 38760, singular 7368, nonnegative 0, certificate 0
  Positive_B: checked 38760, singular 7368, nonnegative 0, certificate 0
  ```
- Closed coarse seven-support fallback:
  ```text
  support pool T7 = {0, 1/4, 4, 64}
  rows per box = 16
  supports per tested box = C(16,7)=11440

  C1: checked 11440, rank6 one-free 10656, nonnegative feasible 0, certificate 0
  C2: checked 11440, rank6 one-free 10656, nonnegative feasible 0, certificate 0
  C3: checked 11440, rank6 one-free 10656, nonnegative feasible 0, certificate 0
  MF_stress: checked 11440, rank6 one-free 10656, nonnegative feasible 0, certificate 0
  ```
- Low-support check:
  ```text
  support pool = {0, 1/4, 1, 16, 64}
  support sizes = 1,...,5
  per box: total checked 21699, unique affine solutions 4820,
  nonnegative solutions 0, certificates 0
  boxes checked: C1, C2, C3, MF_stress, Positive_A, Positive_B
  ```
- Larger interrupted diagnostic:
  ```text
  Candidate 1, pool {0,1/16,1/4,1,16,64}:
  six-support checked 134596, singular 16908, nonnegative 0, certificate 0.
  ```
  The associated seven-support fallback over that larger pool was interrupted and is not counted as a completed search result.

## Conclusion Mapping
- Computation result:
  - `EXACT_SOS_MOMENT_DUAL_NO_CERT` for the declared atomic Markov-Lukacs moment-dual ansatz universe.
  - No exact endpoint box plus moment vectors `y_i`, PSD Gram/minor certificates, coefficient cancellations, Markov-Lukacs normalization, and nonpositive contradiction constant was produced.
  - Candidate 4 was not used. `Positive_A` and `Positive_B` remain local positive controls, not obstruction evidence.
- Mathematical claim supported:
  - This packet supports only a restartable no-cert audit for the active rank-66 branch.
  - It does not prove the universal fifth-order interval-family SPR target.
  - It does not prove nonexistence of an obstruction.
  - It does not supply an obstruction-ready packet for ProofReview or Verifier.
- Remaining proof obligations for any future successful obstruction:
  - Produce one rational or algebraic endpoint box and its four accepted Kharitonov vertices.
  - Give exact Hurwitz determinant tables/margins for all four vertices.
  - Give four exact moment vectors `y_i` or equivalent Markov-Lukacs dual data.
  - Certify each `M0(y_i)` and `M1(y_i)` PSD by principal minors, Gram factors, or another replayable exact method.
  - Give a coefficient-pairing/cancellation table for all five normalized numerator variables.
  - Record exact `b0>0` scaling, Markov-Lukacs normalization, strictness, and `b0=1` chart ledger.
  - Give the exact nonpositive contradiction constant.
  - Send any complete obstruction packet to proof-review and then fresh Verifier before terminal use.

## Recommendation
NEEDS_MORE_EVIDENCE.

The branch should be classified as nonterminal no-cert. The next owner should be Regulator/Synthesis unless genuinely new exact semidefinite or algebraic tooling/data is available. A useful next Computation Auditor retry would need materially new exact PSD rationalization, exact CAD/QE, algebraic moment-support inverse design, or a new endpoint packet with replay-ready exact moment data. Do not route this packet to Generator, ProofReview, or Verifier as a target obstruction.

COMPUTATION_AUDITOR_DONE output=routes/exact_sos_moment_dual_spr5_ansatz_1.md
