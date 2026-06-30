# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_5.md`
- `recovery/branch_recovery_after_synthesis_4.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/exact_conic_obstruction_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- Additional context read: `routes/brainstorm_after_recovery_obstruction_1.md`,
  `logs/counterexample_after_synthesis_4_replay_1.md`, and
  `logs/one_pole_algebraic_cell_theorem_1.md`.
- Companion activity log:
  `logs/projective_spr_region_tangency_obstruction_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/synthesis_5.md`, rank-3 projective/tangency branch
- Computation artifacts: the route packets and logs listed above
- Output file: `routes/projective_spr_region_tangency_obstruction_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, proof candidate, or canonical decomposition was edited.

## Finite Universe
- Parameters:
  - Rational or algebraic endpoint boxes `l_j <= u_j`, `j=1,...,5`, for the
    accepted monic quintic interval family.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Homogeneous exact-order-five numerator coefficients
    ```text
    b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5.
    ```
  - Normalized chart variables
    ```text
    x=(b1,b2,b3,b4,b5),  b0=1,
    ```
    valid only after the strictness/scaling bridge below.
  - Frequency variable `t=omega^2 >= 0`, with compactification
    `u=t/(1+t) in [0,1]` when a projective closure argument is used.
- Constraints:
  - Robust Hurwitz stability must be certified on the four accepted vertices
    using the exact quintic Hurwitz determinants in
    `routes/computation_spr5_encoding_1.md`.
  - For vertex `a=(a1,...,a5)`, the normalized row is
    ```text
    F_a(t;x)=q_a(t)+v_a(t).x>0,

    q_a(t)=t^5-a2 t^4+a4 t^3,
    v_a(t)=(
      a1 t^4-a3 t^3+a5 t^2,
      -t^4+a2 t^3-a4 t^2,
      -a1 t^3+a3 t^2-a5 t,
      t^3-a2 t^2+a4 t,
      a1 t^2-a3 t+a5).
    ```
  - In homogeneous variables the leading coefficient of `F_a(t;b)` is `b0`.
    Since strict positivity on `[0,infty)` forces `b0>0`, positive scaling
    normalizes every admissible exact `P^5` numerator to `b0=1`. The boundary
    `b0=0` is lower-order/projective-boundary data and is not itself an
    admissible exact-order-five obstruction.
  - A projective/tangency obstruction would have to rule out
    ```text
    exists x in R^5 such that F_{k_i}(t;x)>0
    for all t>=0 and i=1,2,3,4.
    ```
    Equivalently, by the compactified strict affine LSIP alternative, it must
    supply an exact certificate of no uniform positive margin on
    `{1,2,3,4} x [0,1]`.
- Boundary cases:
  - `t=0` gives `F_a(0;x)=a5 b5` in the normalized chart, so weak contact at
    `t=0` corresponds to `b5=0` for Hurwitz vertices with `a5>0`.
  - `t=infinity` is encoded by `b0`; after normalization the compactified row
    has positive constant `1`.
  - A finite interior tangency of a weak feasible polynomial must satisfy
    ```text
    F_a(t;x)=0,  dF_a/dt(t;x)=0,  t>0,
    ```
    plus all remaining weak inequalities. These equations are only candidate
    boundary equations; they are not a no-interior certificate unless combined
    with a complete CAD/resultant/Sturm, LSIP, SOS, KYP, or equivalent exact
    infeasibility certificate.

## Exhaustiveness
- Argument:
  - The audit reduced the rank-3 branch to the exact projective chart above
    and checked all currently available candidate data against the terminal
    obstruction requirements from `routes/synthesis_5.md`.
  - Existing exact certificate formats were reviewed: finite-support
    LSIP/Farkas, Markov-Lukacs/SOS moment dual, and complete separate-`P_i`
    KYP dual. None supplies actual exact no-common-`P^5` data for a candidate
    box.
  - Existing post-Synthesis-4 endpoint candidates were audited. Candidates
    1-3 have exact robust Hurwitz determinant tables, but only heuristic
    near-circuits, sampled one-pole failures, and rational supports already
    replayed without a certificate. Candidate 4 has an exact common one-pole
    witness and is excluded from obstruction use.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` and the
    positive-scaling chart `b0=1` are used.
  - No WSPR reduction, one-pole restriction, common-storage KYP restriction,
    pairwise intersection inference, or sampled-to-continuum inference is
    used as terminal evidence.
- Missing cases:
  - No exact projective closure intersection is computed.
  - No active tangency set is solved over an exact algebraic field.
  - No resultant, signed subresultant, Sturm-over-CAD, or CAD projection table
    is available.
  - No exact proof shows that every weak/projective feasible point lies in
    `b0=0`, `b5=0`, or another forbidden boundary stratum.
  - No exact LSIP/SOS/KYP dual certificate is produced from tangency data.
  - Therefore this audit is not exhaustive over all endpoint boxes, all
    algebraic tangencies, or the full normalized `R^5` numerator chart.

## Evidence
- Scripts/tables:
  - Local artifact search found no pre-existing
    `routes/projective_spr_region_tangency_obstruction_1.md`.
  - Tooling check found no local CAD/QE/elimination commands:
    `qepcad`, `sage`, `singular`, `maple`, `wolframscript`, `magma`,
    `mathematica`, and `cylindricalalgebraicdecompose` were missing.
  - Local Python module check under `uv run python -B -u -` found
    `sympy`, `sageall`, `z3`, `numpy`, `scipy`, `cvxpy`, `pulp`, and
    `cvxopt` missing.
  - These tooling results are not mathematical evidence; they only explain
    why no new CAD/resultant/Sturm replay was produced in this packet.

### Candidate Boxes Audited
- Candidate 1 from `routes/counterexample_after_synthesis_4_1.md`:
  ```text
  l=(243/10, 253, 7154/5, 15153/10, 349/2)
  u=(328/5, 3761/5, 24257/10, 15077/5, 1206/5)
  ```
  Exact Hurwitz replay is positive with minimum determinant `243/10`.
  The listed high-frequency near-circuit has negative multipliers; exact
  rational support replay found no LSIP certificate. No projective tangency
  equations, active algebraic frequencies, or no-interior certificate are
  available.
- Candidate 2:
  ```text
  l=(16479/1000, 146601/1000, 523753/1000, 330261/1000, 55171/1000)
  u=(34517/1000, 192069/500, 344391/250, 675979/1000, 11232/125)
  ```
  Exact Hurwitz replay is positive with minimum determinant `16479/1000`.
  The wide near-circuit remains heuristic; rationalized rows and local
  repairs were replayed with no exact nonnegative multiplier certificate. No
  exact closure or tangency certificate is present.
- Candidate 3:
  ```text
  l=(733/50, 10411/100, 2858/25, 5287/50, 2119/50)
  u=(1099/50, 14071/100, 953/2, 29579/100, 2677/50)
  ```
  Exact Hurwitz replay is positive with minimum determinant `733/50`.
  Its phasor-sector span and rows near `t=7/5`, `17.198546`, and `144` were
  replayed only as finite rational LSIP rows; no certificate survived. Phasor
  span is not a projective/tangency obstruction.
- Candidate 4:
  ```text
  l=(2479/1000, 2511/1000, 61/50, 59/250, 19/1000)
  u=(853/250, 612/125, 1109/500, 497/1000, 19/500)
  ```
  This box is not used as an obstruction candidate. The replay packet gives
  an exact common one-pole witness
  ```text
  rho=2393/5000,  b(s)=(s+2393/5000)^5,
  ```
  with exact Sturm variation pairs showing no positive roots for all four
  substituted `F_{k_i,b}(t)` polynomials.

### Rejected Terminal Evidence
- Closure contact without a no-interior bridge: rejected. No packet proves
  that the weak/projective feasible set has empty strict interior.
- Sampled or floating tangencies: rejected. Decimal frequencies in the
  candidate packet are search locators, not algebraic supports with isolating
  data.
- Phasor spans: rejected. Candidate 3's sector-width diagnostic does not
  cancel the five numerator variables and does not imply all-frequency
  infeasibility.
- One-pole failures: rejected. Candidates 1-3 only failed sampled one-pole
  probes; even an exact all-`rho` one-pole failure would not rule out general
  `P^5` numerators.
- Common-`P` KYP failures: rejected. The accepted target allows separate
  KYP storage matrices for each vertex.
- Already replayed rational supports: rejected as terminal and not replayed
  again here. `routes/counterexample_after_synthesis_4_replay_1.md` found no
  exact nonnegative certificate in those supports.
- Candidate 4: rejected as an obstruction candidate because of the exact
  common one-pole witness `rho=2393/5000`.

## Conclusion Mapping
- Computation result:
  - `PROJECTIVE_TANGENCY_NO_CERT`.
  - The exact normalized common-`P^5` projective chart and boundary/tangency
    equations are recorded, but no endpoint box plus exact no-interior
    certificate was produced.
  - No existing candidate can be upgraded to a terminal projective/tangency
    obstruction using the data currently in the workspace.
- Mathematical claim supported:
  - This supports only a restartable non-terminal audit result: the rank-3
    projective/tangency branch has not produced a target-preserving
    obstruction.
  - It does not prove the universal fifth-order interval-family target.
  - It does not prove that no obstruction exists.
- Remaining proof obligations:
  - Produce one explicit rational or algebraic endpoint box.
  - Give exact Kharitonov vertices and exact robust Hurwitz determinant
    certificates.
  - Provide a complete normalized common-numerator chart with the strictness
    and `b0>0` scaling bridge.
  - Prove empty strict feasibility for every `b in P^5`, not only for
    one-pole, sampled, WSPR, common-`P`, or finite-row subsets.
  - Supply replayable algebraic data: boundary/tangency equations with
    CAD/resultant/Sturm certificate, or exact LSIP/SOS/KYP dual data with
    cancellation and PSD evidence.
  - If such data are later found, proof-review and then fresh Verifier review
    are required before terminal acceptance.

## Recommendation
NEEDS_MORE_EVIDENCE.

According to the Synthesis 5 queue, the literal next owner after this
inconclusive rank-3 branch is Computation Auditor for rank 4,
`routes/exact_conic_replay_stronger_tooling_1.md`. That branch should start
only with materially new exact LP/CAD/SDP/SOS tooling or new algebraic support
data; the current local tooling check did not find such a stronger engine. If
the rank-4 retry condition is not met, the queue should advance to the rank-5
Brainstormer route redesign rather than repeat Candidates 1-3 with the same
rational rows.

COMPUTATION_AUDITOR_DONE output=routes/projective_spr_region_tangency_obstruction_1.md
