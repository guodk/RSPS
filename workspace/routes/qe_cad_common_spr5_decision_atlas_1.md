# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_6.md`
- `routes/brainstorm_after_synthesis_5_exact_computation_1.md`
- `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/qe_endpoint_cell_search_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- `routes/bernstein_cell_spr5_certificate_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`
- `routes/exact_sos_moment_dual_spr5_ansatz_1.md`
- `routes/exact_kyp_margin_dual_spr5_certificate_1.md`
- Additional exact-context files:
  - `routes/positive_basis_spr5_cell_audit_1.md`
  - `routes/counterexample_after_synthesis_4_1.md`
  - `routes/counterexample_after_synthesis_4_replay_1.md`
  - `routes/source_theorem_lsip_farkas_spr5_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/synthesis_6.md`, rank-68 CAD/Sturm-Habicht common-`SPR5` decision atlas or endpoint-cell obstruction branch
- Computation artifacts: the route packets listed above and exact replay recorded in `logs/qe_cad_common_spr5_decision_atlas_1.md`
- Output file: `routes/qe_cad_common_spr5_decision_atlas_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, `problem*.md`,
`sketch/*`, proof candidate, or canonical decomposition file was edited. The
companion activity log is `logs/qe_cad_common_spr5_decision_atlas_1.md`.

## Finite Universe
- Parameters:
  - Endpoint variables `l_j <= u_j`, `j=1,...,5`, for the accepted monic quintic interval family.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator chart
    ```text
    b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5.
    ```
  - Frequency variable `t=omega^2>=0`, with optional compactification `u=t/(1+t) in [0,1]`.
- Constraints:
  - Robust Hurwitz stability is checked on the four accepted vertices using the exact quintic Hurwitz determinant checklist from `routes/computation_spr5_encoding_1.md`.
  - For a vertex `a=(a1,...,a5)`, normalized common `SPR5` feasibility is
    ```text
    F_a(t;b)=q_a(t)+v_a(t).(b1,b2,b3,b4,b5)>0 for all t>=0,
    ```
    where
    ```text
    q_a(t)=t^5-a2 t^4+a4 t^3,
    v_a(t)=(
      a1 t^4-a3 t^3+a5 t^2,
      -t^4+a2 t^3-a4 t^2,
      -a1 t^3+a3 t^2-a5 t,
      t^3-a2 t^2+a4 t,
      a1 t^2-a3 t+a5).
    ```
  - A positive decision atlas would need finitely many exact endpoint cells covering the full robust-Hurwitz endpoint domain, with an exact common numerator selector and all-frequency positivity certificate on every cell.
  - An endpoint-cell obstruction would need one rational or algebraic endpoint box/cell and an exact CAD/Sturm-Habicht, LSIP, SOS, KYP, or equivalent semialgebraic certificate proving no normalized common `P^5` numerator exists.
- Boundary cases:
  - `t=0` is included through `F_a(0)=a5 b5`.
  - `t=infinity` is represented by the normalized leading term `b0=1`.
  - Strict `SPR5` forces `b0>0`, so positive scaling justifies the `b0=1` chart for obstruction or atlas work.
  - Degenerate intervals `l_j=u_j` are allowed by the target and cannot be dropped from a full cover.
  - Candidate 4 is excluded from obstruction use because prior exact replay gives a common one-pole witness.

The full rank-68 CAD ledger has 10 endpoint variables, 5 numerator variables,
1 frequency variable, 4 vertices, Hurwitz determinant degrees
`1,2,3,4,5`, and degree-five half-line SPR polynomials affine in the numerator
variables. No full projection-polynomial set or sign-invariant CAD was
produced in this packet.

## Exhaustiveness
- Argument:
  - The only closed exact computation in this audit is a partial positive cell replay, not a full atlas and not an obstruction.
  - The centered one-parameter cell
    ```text
    a_j^-(r)=(1-r)(5,10,10,5,1)_j,
    a_j^+(r)=(1+r)(5,10,10,5,1)_j,
    0 <= r <= 2/19
    ```
    was checked exactly with `b(s)=(s+1)^5`. All four vertices have positive Hurwitz determinants on the cell by exact Sturm root counts, and all four `F_i(t;r)` have nonnegative power coefficients, positive constant coefficient, and leading coefficient `1`.
  - Two additional rational endpoint boxes from `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` were rechecked as zero-dimensional positive controls.
  - The local environment did not provide exact CAD/QE/projection tools such as `qepcad`, `sage`, `singular`, `maple`, `mathematica`, `redlog`, or `sympy`. This tooling absence is not mathematical evidence and is not used as a terminal conclusion.
- Symmetry or quotient reductions:
  - Only the audited quotient `omega -> t=omega^2>=0` and positive-scaling chart `b0=1` are used.
  - The accepted four Kharitonov vertices are used as branch inputs. The fixed-numerator Kharitonov vertex-to-interval SPR bridge remains a separate terminal-use obligation.
- Missing cases:
  - No finite cell family covers the full robust-Hurwitz endpoint domain.
  - No CAD projection polynomials, signed-subresultant/Sturm-Habicht projection list, or sign-invariant endpoint/numerator cells were produced for the full formula.
  - No algebraic/rational numerator selector was produced beyond the local fixed numerator `b(s)=(s+1)^5`.
  - No exact no-common-`P^5` endpoint obstruction certificate was produced.
  - No coverage proof handles degenerate intervals, Hurwitz-boundary approach, or arbitrary endpoint boxes.
  - No fixed-numerator vertex-to-interval bridge ledger is discharged for terminal use.

## Evidence
- Scripts/tables:
  - Exact replay used `uv run python -B -u -` with Python standard-library `fractions.Fraction`.
  - The replay implemented exact polynomial arithmetic and Sturm root counts over `Q[r]`.
  - Tooling and exact replay details are recorded in `logs/qe_cad_common_spr5_decision_atlas_1.md`.

### CAD/QE Tooling Status
The local environment check found no available exact CAD/QE/elimination engine:

```text
missing modules: sympy, sageall, z3, numpy, scipy, cvxpy, pulp, cvxopt
missing commands: qepcad, cad2d, sage, singular, maple, wolframscript,
mathematica, magma, redlog, reduce, qe, cylindricalalgebraicdecompose,
glpsol, lrs, cdd, qsopt_ex, sdpa, csdp, normaliz, julia, R
```

This explains why no full projection atlas was computed locally. It does not
prove or refute any mathematical claim.

### Partial Centered Positive Cell
For

```text
c=(5,10,10,5,1),
a_j^-(r)=(1-r)c_j, a_j^+(r)=(1+r)c_j,
0 <= r <= 2/19,
b(s)=(s+1)^5,
```

the four vertices are

```text
k1=(5-5r, 10+10r, 10+10r, 5-5r, 1-r)
k2=(5+5r, 10-10r, 10-10r, 5+5r, 1+r)
k3=(5+5r, 10+10r, 10-10r, 5-5r, 1+r)
k4=(5-5r, 10-10r, 10+10r, 5+5r, 1-r).
```

Exact Sturm replay found zero roots in `(0,2/19)` for all twenty Hurwitz
determinant polynomials. Representative endpoint values for the fifth
determinants are:

| vertex | `Delta5(0)` | `Delta5(2/19)` | roots in `(0,2/19)` |
|---|---:|---:|---:|
| `k1` | `1024` | `2554814332/2476099` | `0` |
| `k2` | `1024` | `2013096204/2476099` | `0` |
| `k3` | `1024` | `2441462604/2476099` | `0` |
| `k4` | `1024` | `2149126332/2476099` | `0` |

The full determinant list and Sturm variation pairs are in the companion log.
Since every determinant has positive endpoint values and zero roots in the
open interval, all four vertices remain Hurwitz on the declared cell.

Substituting `b(s)=(s+1)^5`, the coefficients of `F_i(t;r)` in descending
powers `t^5,...,t^0` are:

```text
k1: 1, 5-35r, 10+95r, 10+90r, 5-25r, 1-r
k2: 1, 5+35r, 10-95r, 10-90r, 5+25r, 1+r
k3: 1, 5+15r, 10+95r, 10-90r, 5-25r, 1+r
k4: 1, 5-15r, 10-95r, 10+90r, 5+25r, 1-r.
```

On `0 <= r <= 2/19`, all listed coefficients are nonnegative. The constant
coefficients are bounded below by `17/19` for `k1,k4` and by `1` for `k2,k3`,
and the leading coefficient is `1`. Therefore `F_i(t;r)>0` for every
`t>=0`, every `r` in the centered cell, and every vertex. This is an exact
all-frequency local positivity certificate.

Strictness/normalization ledger for this cell:

```text
b0=1>0,
b(s)=(s+1)^5 is exact order five,
t=0 is strict by the positive constant coefficient,
t=infinity is strict by b0=1,
t>0 is strict because the leading term t^5 is positive and all other
coefficients are nonnegative.
```

### Static Positive Controls
The two rational endpoint boxes from the prior algebraic sidecar were
rechecked with the same fixed numerator `b(s)=(s+1)^5`:

| box | endpoints | minimum Hurwitz determinant | minimum `F` power coefficient |
|---|---|---:|---:|
| `A` | `l=(47/10,49/5,99/10,24/5,19/20)`, `u=(51/10,51/5,101/10,26/5,21/20)` | `47/10` | `19/20` |
| `B` | `l=(9/2,39/4,19/2,19/4,9/10)`, `u=(11/2,41/4,21/2,21/4,11/10)` | `9/2` | `9/10` |

These are exact positive zero-dimensional endpoint controls. They do not
contribute to a global coverage proof.

## Conclusion Mapping
- Computation result:
  - `QE_CAD_COMMON_SPR5_ATLAS_NO_CERT_RESTARTABLE`.
  - Exact partial positive data were replayed for the centered one-parameter cell `0<=r<=2/19` and for two static rational endpoint boxes.
  - No complete CAD/Sturm-Habicht decision atlas was produced.
  - No exact endpoint-cell obstruction packet was produced.
- Mathematical claim supported:
  - The centered cell and boxes `A`,`B` are exact local positive data for the common numerator `b(s)=(s+1)^5`.
  - The rank-68 branch remains nonterminal for the original universal fifth-order interval-family target.
  - This audit does not prove the universal theorem, does not refute it, and does not prove nonexistence of an obstruction elsewhere.
- Remaining proof obligations:
  - A successful positive atlas still needs a finite exact cover of the full robust-Hurwitz endpoint domain, projection/sign-invariant cells or an equivalent exact decomposition, algebraic/rational samples, exact numerator selectors on every cell, exact all-frequency positivity certificates, Hurwitz determinant margins, strictness and `b0=1` ledger, degenerate interval coverage, and the fixed-numerator Kharitonov vertex-to-interval bridge.
  - A successful obstruction still needs one rational or algebraic endpoint box/cell, accepted Kharitonov vertices, exact Hurwitz determinant table, and an exact no-common-`P^5` certificate by CAD/Sturm-Habicht, finite-support LSIP, SOS, separate-storage KYP, Positivstellensatz, or another replayable semialgebraic certificate.
  - Any complete obstruction packet must go to proof-review and then fresh Verifier before terminal use.

## Recommendation
ROUTE_REPAIR_NEEDED.

The branch should be treated as a restartable nonterminal audit. Continue this
exact CAD/Sturm-Habicht lane only with materially new exact projection/QE
tooling, a smaller declared endpoint cell with a complete projection
certificate, or a replay-ready algebraic endpoint obstruction packet. Otherwise
Regulator/Synthesis should reclassify after Synthesis 6 rather than sending
this packet to Generator, ProofReview, or Verifier.

COMPUTATION_AUDITOR_DONE output=routes/qe_cad_common_spr5_decision_atlas_1.md
