# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/regulator_after_synthesis_4_1.md`
- `routes/synthesis_4.md`
- `routes/positive_basis_spr5_constructor_1.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- `routes/sector_center_midpoint_spr5_probe_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/qe_endpoint_cell_search_1.md`
- `routes/positive_seed_sturm_1.md`
- Supporting logs: `logs/positive_basis_spr5_constructor_1.md`,
  `logs/direct_spr_exact_lp_or_qe_2.md`,
  `logs/qe_endpoint_cell_search_1.md`,
  `logs/positive_seed_sturm_1.md`.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/regulator_after_synthesis_4_1.md`
- Computation artifacts: the route and log files listed above
- Output file: `routes/positive_basis_spr5_cell_audit_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical lemma
DAG, or `STATUS.md` was edited. The companion activity log is
`logs/positive_basis_spr5_cell_audit_1.md`.

## Finite Universe
- Parameters:
  - Rational interval endpoints `l_i <= a_i <= u_i`, `i=1,...,5`.
  - Four accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - One-pole exact-order-five numerator
    ```text
    b_rho(s)=(s+rho)^5
    ```
    with `rho>0`.
  - Frequency variable `t=omega^2 >= 0`.
  - Local one-parameter endpoint cell
    ```text
    a_i^-(r)=(1-r)c_i, a_i^+(r)=(1+r)c_i,
    c=(5,10,10,5,1).
    ```
- Constraints:
  - The exact fixed-vertex SPR polynomial from
    `routes/computation_spr5_encoding_1.md` is
    ```text
    F_a,b(t)
      = b0 t^5
        + (a1 b1 - a2 b0 - b2)t^4
        + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
        + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
        + (-a3 b5 + a4 b4 - a5 b3)t
        + a5 b5.
    ```
  - For `b_rho(s)=(s+rho)^5`,
    ```text
    F_a,rho(t)
      = E_a(t)(rho^5 - 10t rho^3 + 5t^2 rho)
        + O_a(t)(5t rho^4 - 10t^2 rho^2 + t^3),
    E_a(t)=a1 t^2-a3 t+a5,  O_a(t)=t^2-a2 t+a4.
    ```
  - Robust Hurwitz checks use the exact quintic Hurwitz determinants recorded
    in `routes/computation_spr5_encoding_1.md`.
- Boundary cases:
  - `t=0` is included by `F_a,rho(0)=a5 rho^5>0` when the vertex is Hurwitz
    and `rho>0`.
  - `t=infinity` is included by the leading coefficient `1`.
  - `rho=0` is excluded because it would not give a strict positive constant
    term and would not support the exact `b in P^5` SPR target.
  - WSPR and `b0=0` evidence were not used.

## Exhaustiveness
- Argument:
  - The local cell certificate below is exact and covers every
    `0 <= r <= 2/19` in the displayed one-parameter family.
  - The simple endpoint-defined `rho` rules listed below are exactly refuted
    on rational robustly Hurwitz stress boxes by explicit rational
    vertex-frequency witnesses with `F_a,rho(t0)<0`.
  - The finite denominator-200 anchor bands from
    `routes/positive_basis_spr5_constructor_1.md` are exact finite-grid data
    only; they are not continuum cell certificates.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` was used.
- Missing cases:
  - No endpoint-defined one-pole rule was found for every robustly Hurwitz
    monic quintic interval family.
  - No finite semialgebraic cell decomposition covering the full
    robust-Hurwitz endpoint domain was produced.
  - No exact CAD/QE, Sturm-over-CAD, or Markov-Lukacs/SOS global cell tooling
    was available in the local project environment.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` through
    `uv run python -B -u -`.
  - Local exact polynomial arithmetic, Sturm root counts, candidate-rule
    evaluations, and tooling checks are recorded in
    `logs/positive_basis_spr5_cell_audit_1.md`.

### Exact Local One-Pole Cell
For
```text
a_i^-(r)=(1-r)c_i, a_i^+(r)=(1+r)c_i,
c=(5,10,10,5,1), 0 <= r <= 2/19,
```
the one-pole rule
```text
rho=1,  b(s)=(s+1)^5
```
gives exact common vertex SPR certificates.

The four Kharitonov vertices have all five Hurwitz determinant polynomials
positive on `[0,2/19]`: exact Sturm counts found zero roots in `(0,2/19)`,
and all endpoint values at `0` and `2/19` are positive. Representative
endpoint values for the fifth Hurwitz determinant are:
```text
k1: Delta5(0)=1024, Delta5(2/19)=2554814332/2476099
k2: Delta5(0)=1024, Delta5(2/19)=2013096204/2476099
k3: Delta5(0)=1024, Delta5(2/19)=2441462604/2476099
k4: Delta5(0)=1024, Delta5(2/19)=2149126332/2476099
```

Substituting `b=(s+1)^5`, the coefficients of
`F_{k_i(r),b}(t)` in powers `t^5,t^4,...,t^0` are:
```text
k1: 1, 5-35r, 10+95r, 10+90r, 5-25r, 1-r
k2: 1, 5+35r, 10-95r, 10-90r, 5+25r, 1+r
k3: 1, 5+15r, 10+95r, 10-90r, 5-25r, 1+r
k4: 1, 5-15r, 10-95r, 10+90r, 5+25r, 1-r
```
On `0 <= r <= 2/19`, all listed coefficients are nonnegative, while the
leading and constant coefficients are positive. Therefore
`F_{k_i(r),b}(t)>0` for every `t>=0` and every vertex. This is a valid exact
certificate for this one-parameter cell, but it is non-terminal for the
universal fifth-order target.

### Endpoint-Derived One-Pole Rule Refutations
Let `m_i=(l_i+u_i)/2`. The following deterministic one-pole scale rules were
tested:
```text
rho1=m1/5,
rho2=m2/(2m1),
rho3=m3/m2,
rho4=2m4/m3,
rho5=5m5/m4,
median(rho1,...,rho5),
midrange(rho1,...,rho5).
```
Each row below gives an exact rational stress box from
`routes/direct_spr_exact_lp_or_qe_2.md`, a Kharitonov vertex, a rational
frequency point `t0`, and the exact negative value of `F_a,rho(t0)`.

| rule | stress box | vertex | `rho` | `t0` | exact value |
|---|---|---|---:|---:|---:|
| `rho1=m1/5` | `stress1` | `k2` | `801/1000` | `1` | `-1923526177692908347/100000000000000000` |
| `rho2=m2/(2m1)` | `stress1` | `k3` | `2923/1602` | `1` | `-33391242298121869217/1055146004492803200` |
| `rho3=m3/m2` | `stress1` | `k3` | `3481/2923` | `1/2` | `-28259738337723403251/17070021329506467440` |
| `rho4=2m4/m3` | `stress1` | `k3` | `5542/3481` | `7/10` | `-4587248219918855807881/15972398540645043781250` |
| `rho5=5m5/m4` | `stress1` | `k2` | `6225/2771` | `4` | `-4601748580695158580169/8168694105191142550` |
| `median(rho1,...,rho5)` | `stress1` | `k3` | `5542/3481` | `7/10` | `-4587248219918855807881/15972398540645043781250` |
| `midrange(rho1,...,rho5)` | `stress2` | `k1` | `3469/2250` | `1` | `-75856240698233386463/1153300781250000000` |

These are exact rule refutations. They do not refute the original target,
because the same stress boxes have other exact common `P^5` witnesses,
including one-pole witnesses.

### One-Pole Stress Diagnostics Reused
The prior one-pole audit certified exact anchors for all accumulated stress
boxes:

| box | certified `rho` | status |
|---|---:|---|
| endpoint cell `r=1/10` | `1` | exact Sturm certificate |
| positive seed | `91/200` | exact Sturm certificate |
| `stress1` | `3/2` | exact Sturm certificate |
| `stress2` | `87/100` | exact Sturm certificate |
| `stress3` | `69/50` | exact Sturm certificate |

The denominator-200 anchor scan from
`routes/positive_basis_spr5_constructor_1.md` found exact grid bands:
```text
cell_r_1_10:    208 anchors, 61/100 .. 329/200
positive_seed:    1 anchor,  91/200
stress1:         51 anchors, 133/100 .. 79/50
stress2:         24 anchors, 43/50 .. 39/40
stress3:         54 anchors, 231/200 .. 71/50
```
These bands are useful diagnostics, but they are finite-grid facts and do not
define an endpoint rule or a covering cell decomposition.

### Global Cell Certificate Blocker
The project environment did not provide exact cell or conic-certificate tools:
```text
missing Python modules: sympy, scipy, numpy, sageall, z3
missing commands: qepcad, cad2d, maple, wolframscript, mathematica, sage,
singular, polymake, cdd, lrs, glpsol, cplex, gurobi_cl, lp_solve, qsopt_ex,
normaliz, julia, R
```

A restartable target-preserving certificate format would be:
1. Define the robust-Hurwitz endpoint domain `H` by the exact Kharitonov
   determinant inequalities in the ten endpoint variables.
2. Give finitely many semialgebraic cells `C_j` whose union is `H`, with a CAD
   or QE replay certificate including projection polynomials, sign-invariant
   sample points, and boundary coverage.
3. For each cell `C_j`, give an exact anchor `rho_j` in `Q_{>0}` or as an
   algebraic function with its defining polynomial and isolating data.
4. For every vertex `k_i` and cell `C_j`, certify
   `F_{k_i,rho_j}(t)>0` on `C_j x [0,infty)` by one of:
   - Sturm-over-CAD sign-invariant data proving no nonnegative `t` root and
     positive boundary values;
   - exact Markov-Lukacs/SOS identities with a rational strictness margin;
   - an equivalent exact Positivstellensatz certificate.
5. Record the fixed-numerator Kharitonov vertex-to-interval SPR bridge before
   any terminal interval-family handoff.

No such global cover or certificate was produced in this audit.

## Conclusion Mapping
- Computation result:
  - `ONE_POLE_CELL_NO_CERT`.
  - An exact one-pole local cell was certified for the family
    `a_i^\pm(r)=(1\pm r)(5,10,10,5,1)_i` on `0 <= r <= 2/19` with
    `rho=1`.
  - Several simple endpoint-defined `rho` rules were exactly refuted on robust
    stress boxes.
  - The accumulated hard boxes still all admit exact one-pole witnesses, but
    those witnesses were found by search and not by a universal rule.
- Mathematical claim supported:
  - The one-pole route remains credible as a non-terminal constructive search
    direction.
  - The certified local cell and stress-box anchors do not prove the original
    universal fifth-order interval-family target.
  - The refuted endpoint rules cannot be used for a Sketcher handoff.
- Remaining proof obligations:
  - Produce an endpoint-defined `rho` rule with exact all-frequency
    certificates over every robustly Hurwitz quintic interval family, or a
    finite semialgebraic cell decomposition covering the full robust-Hurwitz
    domain.
  - Supply replayable Sturm, Markov-Lukacs/SOS, or equivalent exact
    certificates for every cell and every Kharitonov vertex.
  - Discharge the fixed-numerator Kharitonov vertex-to-interval SPR source
    obligation before terminal use.
  - Do not treat sampled bands, finite scans, local cells, or solver/tool
    absence as proof or counterexample evidence.

## Recommendation
NEEDS_MORE_EVIDENCE.

Do not hand this packet to Generator or Verifier as terminal target evidence.
If the one-pole route continues, the next computation step needs actual exact
CAD/QE or SOS tooling, or a narrower declared finite cell family with a
complete replay certificate.

COMPUTATION_AUDITOR_DONE output=routes/positive_basis_spr5_cell_audit_1.md
