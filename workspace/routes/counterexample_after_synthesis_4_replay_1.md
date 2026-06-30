# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/exact_conic_obstruction_after_synthesis_4_1.md`
- Companion activity log: `logs/counterexample_after_synthesis_4_replay_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/counterexample_after_synthesis_4_1.md`
- Computation artifacts: `routes/source_theorem_lsip_farkas_spr5_1.md`, `routes/sos_dual_common_spr5_obstruction_1.md`, `routes/kyp_separate_pi_obstruction_dual_1.md`, `routes/computation_spr5_encoding_1.md`, `routes/exact_conic_obstruction_after_synthesis_4_1.md`
- Output file: `routes/counterexample_after_synthesis_4_replay_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical lemma DAG,
or `STATUS.md` file was edited.

## Finite Universe
- Parameters:
  - The four rational endpoint boxes from
    `routes/counterexample_after_synthesis_4_1.md`.
  - The accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - The normalized exact-order-five numerator chart
    ```text
    b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5.
    ```
  - Exact finite LSIP support rows `(i,t)` with `t in Q_{\ge 0}` near the
    frequencies listed in the candidate packet.
  - Candidate 4 one-pole numerators `b(s)=(s+rho)^5` with exact
    `rho in Q_{>0}`.
- Constraints:
  - Robust Hurwitz stability is checked by exact quintic Hurwitz determinants
    on the four accepted vertices.
  - A finite LSIP obstruction certificate must have exact nonnegative
    multipliers, not all zero, canceling all five normalized numerator
    variables and leaving nonpositive exact constant:
    ```text
    sum_j lambda_j v(row_j)=0,
    sum_j lambda_j q(row_j)<=0.
    ```
  - Candidate 4 positivity is checked by substituting the exact one-pole
    numerator into the audited `F_SPR5(t)` row and using exact Sturm root
    counts on `[0,infty)`.
  - SOS and separate-`P_i` KYP replay require exact PSD/cancellation data in
    the formats audited by the prior packets.
- Boundary cases:
  - `t=0` is included by the constant term of each `F_SPR5(t)`.
  - The compactified `t=infinity` endpoint is handled by the normalized
    leading coefficient `b0=1`.
  - Floating near-circuits, sampled margins, failed one-pole probes, WSPR
    failure, common-`P` KYP evidence, solver status, and failed replay are not
    terminal target evidence.

## Exhaustiveness
- Argument:
  - Hurwitz determinant tables for Candidates 1-4 were replayed exactly over
    `Q` using the determinant formulas in
    `routes/computation_spr5_encoding_1.md`.
  - For each six-row LSIP support, the replay solved exactly
    `sum lambda_j=1` and `sum lambda_j v(row_j)=0` over `Q`, then checked
    exact signs of all multipliers and of the exact constant sum.
  - Candidate 1 and Candidate 2 were tested first on the exact rationalized
    listed support rows, then on fixed-skeleton local repairs, then on broader
    finite-row pools around the listed high-frequency and near-circuit rows.
  - Candidate 3 was tested on the rationalized listed rows, on a fixed
    phasor-sector skeleton using exact `t=7/5`, and on a finite-row pool
    combining exact `t=7/5` sector rows with rational perturbations of the
    listed rows.
  - Candidate 4 was tested first for an exact one-pole positive witness. The
    exact witness `rho=2393/5000` passed all four vertex Sturm checks, so this
    candidate was removed from obstruction consideration.
  - SOS and separate-`P_i` KYP replay was assessed after LSIP failure. No exact
    PSD moment vectors, exact SDP dual matrices, PSD certificates, or
    cancellation tables were available or generated.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` is used.
  - The accepted four-vertex pattern is used as branch input. No new
    interval-to-vertex theorem is authored here.
  - No WSPR reduction, common-storage KYP reduction, or sampled-to-continuum
    inference is used.
- Missing cases:
  - The LSIP repair is not exhaustive over all rational or algebraic
    frequencies and not exhaustive over all finite supports.
  - The stopped oversized Candidate 3 sector-neighbor pool is not used as
    evidence.
  - No exact CAD/QE, exact LP, exact SDP, or rationalization engine is
    available locally for full SOS/KYP dual search.
  - No exact obstruction certificate was found.

## Evidence
- Scripts/tables:
  - Commands were run from `/home/gdk/data/RSPR/workspace` as
    `uv run python -B -u -`.
  - Exact arithmetic used Python standard-library `fractions.Fraction`.
  - Activity details are recorded in
    `logs/counterexample_after_synthesis_4_replay_1.md`.
- Representative checks:
  - Exact Hurwitz replay:
    ```text
    Candidate 1: all listed determinant rows match; all positive; min = 243/10.
    Candidate 2: all listed determinant rows match; all positive; min = 16479/1000.
    Candidate 3: all listed determinant rows match; all positive; min = 733/50.
    Candidate 4: all listed determinant rows match; all positive; min = 7339183903/195312500000.
    ```
  - Candidate 4 exact positive one-pole witness:
    ```text
    rho = 2393/5000,
    b(s) = (s + 2393/5000)^5.
    ```
    For the four substituted `F_SPR5(t)` polynomials, exact Sturm variation
    pairs at `0` and `+infty` were:
    ```text
    k1: V(0)=2, V(infty)=2, positive roots=0.
    k2: V(0)=1, V(infty)=1, positive roots=0.
    k3: V(0)=2, V(infty)=2, positive roots=0.
    k4: V(0)=1, V(infty)=1, positive roots=0.
    ```
    In every case `F(0)>0` and the leading coefficient is `1`, so this is an
    exact common `P^5` SPR witness for Candidate 4's four vertices.
  - Candidate 1 LSIP replay:
    ```text
    listed rationalized support: no certificate; exact solve has a negative multiplier.
    fixed-skeleton local repair: 12500 supports checked; nonnegative solutions = 0.
    18-row +/-1/1000 pool: 18564 bases checked; singular = 2; nonnegative solutions = 0.
    ```
  - Candidate 2 LSIP replay:
    ```text
    listed rationalized support: no certificate; exact solve has a negative multiplier.
    fixed-skeleton local repair: 15625 supports checked; nonnegative solutions = 0.
    18-row +/-1/1000 pool: 18564 bases checked; singular = 3; nonnegative solutions = 0.
    ```
  - Candidate 3 LSIP replay:
    ```text
    listed rationalized support: no certificate; exact solve has a negative multiplier.
    listed-row fixed-skeleton repair: 15625 supports checked; nonnegative solutions = 0.
    exact t=7/5 sector skeleton: 15625 supports checked; singular = 125; nonnegative solutions = 0.
    22-row sector pool: 74613 bases checked; singular = 363; nonnegative solutions = 0.
    ```
  - SOS/KYP tooling check:
    ```text
    missing Python modules: sympy, numpy, scipy, cvxpy, sageall, pulp, z3,
    cvxopt, ncpol2sdpa.

    missing commands: qepcad, sage, singular, glpsol, cdd, lrs, qsopt_ex,
    sdpa, csdp, maple, wolframscript, julia, R.
    ```
- Reproducibility notes:
  - Candidate rows use the exact LSIP row formula from
    `routes/source_theorem_lsip_farkas_spr5_1.md`.
  - Decimal row locators from `routes/counterexample_after_synthesis_4_1.md`
    were converted to exact rationals before replay.
  - Candidate 4's full substituted polynomial coefficients are in the
    companion activity log.
  - Any future SOS or KYP replay must write exact PSD data and exact
    coefficient-cancellation tables before it can support an obstruction.

## Conclusion Mapping
- Computation result:
  - `NO_CANDIDATE_CERT`.
  - Candidates 1-3 did not yield an exact LSIP finite-support obstruction
    certificate in the replayed rational row sets.
  - Candidate 4 has an exact common one-pole positive witness and should be
    treated only as near-boundary positive stress data.
  - No exact Markov-Lukacs/SOS moment-dual certificate and no exact
    separate-`P_i` KYP dual certificate was produced.
- Mathematical claim supported:
  - This supports only a restartable non-terminal replay result: the listed
    candidates did not produce exact no-common normalized `P^5` evidence under
    the attempted LSIP/SOS/KYP replay.
  - Candidate 4 is certified positive for the four accepted vertices.
  - This does not prove the universal fifth-order interval-family target and
    does not prove nonexistence of a counterexample.
- Remaining proof obligations:
  - A terminal obstruction still requires one explicit rational or algebraic
    robustly Hurwitz endpoint box plus an exact no-common normalized `P^5`
    certificate in LSIP finite-support, Markov-Lukacs/SOS moment-dual, or
    complete separate-`P_i` KYP dual format.
  - For Candidates 1-3, a stronger replay would need targeted algebraic
    support generation, exact LP/CAD tooling, or exact SDP/SOS/KYP
    rationalization data.
  - Failed one-pole probes for Candidates 1-3 and failed finite-row repair
    remain non-terminal.

## Recommendation
NEEDS_MORE_EVIDENCE.

Outcome marker for this replay branch: `NO_CANDIDATE_CERT`.

Recommended next action: do not route this packet to ProofReview or Verifier as
a target obstruction. Candidate 4 can be archived as exact positive stress
data. Candidates 1-3 need stronger exact conic tooling or new engineered
support data before another obstruction replay can become terminal.

COMPUTATION_AUDITOR_DONE output=routes/counterexample_after_synthesis_4_replay_1.md
