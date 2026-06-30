# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_5.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`
- `routes/source_theorem_cauer_routh_spr5_completion_1.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- `routes/direct_hb_two_quadratic_cell_audit_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`
- `routes/source_theorem_tsystem_spr5_row_cone_1.md`
- Companion activity logs for Cauer-Routh and direct two-quadratic cell
  context.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/brainstorm_after_synthesis_5_redesign_1.md`, rank-5
  Routh-ratio full-`P^5` cell-cover route, with active status from
  `STATUS.md`
- Computation artifacts: the route and log files listed above, plus the exact
  ratio sanity check and exact-tool availability check recorded in
  `logs/computation_routh_ratio_spr5_cell_cover_1.md`
- Output file: `routes/computation_routh_ratio_spr5_cell_cover_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, proof candidate, or canonical decomposition was edited. The companion
activity log is `logs/computation_routh_ratio_spr5_cell_cover_1.md`.

## Finite Universe
- Parameters:
  - Endpoint variables `l_j <= u_j`, `j=1,...,5`, for the accepted monic
    quintic interval family.
  - Four accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - For one monic quintic
    ```text
    a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5,
    ```
    let `Delta_0=1`, and let `Delta_m` be the leading Hurwitz determinants
    recorded in `routes/computation_spr5_encoding_1.md`. Define the
    Routh/Hurwitz determinant-ratio coordinates
    ```text
    r_m(a)=Delta_m(a)/Delta_{m-1}(a),  m=1,...,5.
    ```
    Since `Delta_5=a5 Delta_4`, `r_5=a5`.
  - On the Hurwitz domain the coordinate image is the positive orthant
    `r_m>0`. The inverse map is obtained from the Routh table. For
    `r=(r1,r2,r3,r4,r5)` put
    ```text
    q = r4 + r2 r5/r3,

    Phi_1(r)=r1,
    Phi_2(r)=r2 + r3/r1 + q/r2,
    Phi_3(r)=r3 + r1 q/r2,
    Phi_4(r)=q + r5/r1,
    Phi_5(r)=r5.
    ```
    Then `Phi(r)=(a1,...,a5)`.
  - For the four vertices, introduce `r_i=(r_{i1},...,r_{i5})` and require
    positive ratios plus endpoint-sharing compatibility:
    ```text
    Phi_1(r1)=Phi_1(r4) <= Phi_1(r2)=Phi_1(r3),
    Phi_2(r2)=Phi_2(r4) <= Phi_2(r1)=Phi_2(r3),
    Phi_3(r2)=Phi_3(r3) <= Phi_3(r1)=Phi_3(r4),
    Phi_4(r1)=Phi_4(r3) <= Phi_4(r2)=Phi_4(r4),
    Phi_5(r1)=Phi_5(r4) <= Phi_5(r2)=Phi_5(r3).
    ```
    After clearing the positive denominators `r_{i1} r_{i2} r_{i3}`, this is
    an exact semialgebraic coordinate description of the full robust-Hurwitz
    endpoint domain in ratio variables.
  - Full exact-order-five numerator template in the normalized chart:
    ```text
    b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
    B_e(t)=b1 t^2-b3 t+b5,
    B_o(t)=t^2-b2 t+b4.
    ```
    The normalization `b0=1` is valid only after the strictness bridge:
    strict SPR forces `b0>0`, so positive scaling may set `b0=1`.
- Constraints:
  - The exact vertex SPR polynomial is
    ```text
    F_i(t)=B_e(t) E_i(t) + t B_o(t) O_i(t),

    E_i(t)=Phi_1(r_i)t^2-Phi_3(r_i)t+Phi_5(r_i),
    O_i(t)=t^2-Phi_2(r_i)t+Phi_4(r_i).
    ```
  - A positive rank-5 certificate would need finitely many exact cells
    `C_j` covering the full ratio-domain image above, one common numerator
    template `b_j(r_1,...,r_4)` per cell using all five normalized numerator
    variables, and exact certificates that
    `F_i(t)>0` on `C_j x [0,infty)` for all four vertices.
  - WSPR, `b0=0`, one-pole-only rules, denominator-anchored scans, local
    cells, and stress-box witnesses are non-terminal for this route unless a
    full-domain bridge and exact certificates are added.
- Boundary cases:
  - Hurwitz boundary ratios `r_{im}=0` are excluded by robust Hurwitz
    stability, but a full cover must handle approach to these boundaries with
    strict margins.
  - Degenerate intervals are allowed. In ratio variables this means some
    vertex branches can coincide; a cell cover cannot assume generic
    distinct vertices.
  - `t=0` is included through `F_i(0)=Phi_5(r_i)b5`.
  - `t=infinity` is included by the normalized leading coefficient `1`.

## Exhaustiveness
- Argument:
  - The Routh-ratio chart above is exact for each fixed Hurwitz quintic and
    was sanity-checked by exact rational replay on representative inputs. The
    chart is a coordinate change, not a positivity certificate.
  - The full `P^5` two-quadratic formula is the same exact `F_SPR5`
    polynomial already audited in `routes/computation_spr5_encoding_1.md`,
    rewritten after substituting the inverse Routh-ratio map.
  - The existing local cells, stress-box witnesses, HB slot/gap tests,
    one-pole scans, projective/tangency reductions, and degenerate-limit
    guide were reviewed against the rank-5 requirements.
  - No packet read supplies a finite cell list in Routh/Hurwitz ratio
    variables, a coverage certificate for the full endpoint domain, exact
    full-`P^5` numerator templates per cell, or parametric half-line
    positivity certificates over every cell.
- Symmetry or quotient reductions:
  - Only the accepted frequency quotient `omega -> t=omega^2>=0` and the
    positive-scaling chart `b0=1` are used.
  - The Routh-ratio map is applied separately to the four Kharitonov vertices;
    endpoint compatibility is retained explicitly and not quotiented away.
- Missing cases:
  - Full robust-Hurwitz endpoint domain coverage is missing.
  - No exact Routh-ratio cells `C_j` were produced.
  - No exact numerator rule in the full five normalized variables was
    produced on any full-domain cell.
  - No CAD/QE, Sturm-over-CAD, Markov-Lukacs/SOS, Positivstellensatz, or
    hand-checkable inequality certificate was produced for the parametric
    inequalities `F_i(t)>0`.
  - No fixed-numerator vertex-to-interval bridge ledger is terminally
    usable, because no common vertex numerator family has been certified.

## Evidence
- Scripts/tables:
  - Exact rational sanity checks used `uv run python -B -u -` and the Python
    standard-library `fractions.Fraction`. They verified the displayed
    inverse formula on representative Hurwitz inputs, including
    `(s+1)^5`, whose ratio coordinates are
    `(5,8,7,128/35,1)`.
  - A fresh tooling check found no local exact CAD/QE/elimination/SOS engine:
    `qepcad`, `cad2d`, `maple`, `wolframscript`, `mathematica`, `sage`,
    `singular`, `polymake`, `cdd`, `lrs`, `glpsol`, `cplex`,
    `gurobi_cl`, `lp_solve`, `qsopt_ex`, `normaliz`, `julia`, and `R` were
    not found. The local `uv` environment also lacked `sympy`, `sageall`,
    `z3`, `numpy`, `scipy`, `cvxpy`, `pulp`, and `cvxopt`.
  - Tool absence is not mathematical evidence. It only explains why no new
    global CAD/QE or conic replay certificate was produced in this packet.

### Routh-Ratio Coordinate Audit
The coordinate definitions are precise and invertible on the single-polynomial
Hurwitz domain. The Routh table has first column
```text
1, r1, r2, r3, r4, r5,
```
and intermediate row entry
```text
q = r4 + r2 r5/r3.
```
Solving the table gives the inverse map `Phi` displayed above. Since all
`r_m` are positive on the Hurwitz domain, clearing denominators in any cell
or certificate step preserves inequality direction.

This is useful for a future cell cover because stability becomes positivity
of ratio coordinates. It does not simplify the full interval-family problem
to a product of positive orthants: the four vertex ratio vectors must satisfy
the endpoint-sharing equations and inequalities listed in the finite-universe
section.

### Full `P^5` Positivity In Ratio Coordinates
Substituting `a=Phi(r_i)` into
```text
F_i(t)=B_e(t)E_i(t)+tB_o(t)O_i(t)
```
gives a rational polynomial in the ratio variables, the five numerator
variables, and `t`. On any proposed cell, a replayable certificate would need
to clear the positive ratio denominators and prove the resulting polynomial is
strictly positive over `C_j x [0,infty)`.

No such cellwise certificate appears in the current workspace. In particular,
the Cauer/Routh source packet supports fixed-function membership and
coordinate use only; it does not source a common Routh-parameter completion
theorem for four Kharitonov denominators.

### Existing Local Cells And Stress-Box Evidence
The following evidence was audited and remains non-terminal:

- `routes/positive_basis_spr5_cell_audit_1.md` certifies the centered local
  one-pole cell
  ```text
  a_m^\pm(r)=(1 +/- r)(5,10,10,5,1)_m, 0<=r<=2/19,
  b(s)=(s+1)^5.
  ```
  This local cell can be translated into ratio coordinates, but it is a
  one-parameter neighborhood and does not cover the robust-Hurwitz endpoint
  domain.
- `routes/direct_hb_two_quadratic_cell_audit_1.md` records exact full
  two-quadratic witnesses for the HB diagnostic pair and exact binomial
  witnesses for accumulated stress boxes. These are local or finite-instance
  certificates, not a finite exact cover.
- The same packet exactly refutes several endpoint midpoint, slot/gap, and
  scale-menu rules. Those refutations prevent reusing these menus as global
  Routh-ratio cells without materially new exact evidence.
- `routes/one_pole_algebraic_cell_theorem_1.md` reduces the one-pole global
  claim to an explicit semialgebraic implication but finds no full-domain
  proof or all-`rho` obstruction.
- `routes/projective_spr_region_tangency_obstruction_1.md` and
  `routes/counterexample_degenerate_limit_spr5_obstruction_1.md` provide no
  endpoint box with an exact no-common-`P^5` certificate. They do not supply
  positive cell-cover data.

### Required Restartable Certificate Format
A future positive packet for this route would need all of the following exact
data:

1. A finite index set `J`.
2. For each `j in J`, a semialgebraic cell `C_j` in the four vertex
   Routh-ratio vectors, with endpoint-compatibility equations included and
   positive ratio denominators declared.
3. A replayable coverage certificate that the union of the `C_j` is the full
   robust-Hurwitz endpoint domain in ratio coordinates, including degenerate
   interval cases and boundary approach inside the open Hurwitz domain.
4. For each cell, one exact full-`P^5` numerator template
   `b_j=(1,b1_j,b2_j,b3_j,b4_j,b5_j)`, with rational or algebraic functions
   and isolating data if algebraic choices are used.
5. For every `j` and every vertex `i`, exact certificates that
   `F_{ij}(t)>0` for all `t>=0` on `C_j`: Sturm-over-CAD,
   Markov-Lukacs/SOS with strict rational margins, Positivstellensatz
   identities, or an equally replayable hand-checkable inequality chain.
6. A final fixed-numerator Kharitonov vertex-to-interval SPR bridge ledger.

None of these six objects is currently available beyond local or
finite-instance diagnostics.

## Conclusion Mapping
- Computation result:
  - `ROUTH_RATIO_FULL_P5_CELL_COVER_NO_CERT`.
  - Precise Routh/Hurwitz determinant-ratio coordinates and their
    invertibility/domain conditions were recorded.
  - The full `P^5` two-quadratic `F_i(t)>0` rule was formulated in those
    coordinates.
  - No finite exact cell cover, no full-domain numerator templates, and no
    parametric half-line positivity certificates were produced.
- Mathematical claim supported:
  - Routh ratios are valid coordinates for future exact cell or certificate
    work.
  - Current evidence does not prove the fifth-order interval-family target.
  - Current evidence does not refute the target.
  - Local cells, stress-box successes, denominator-anchored scans, and tool
    absence remain non-terminal.
- Remaining proof obligations:
  - Produce a finite exact cell cover of the full robust-Hurwitz endpoint
    domain in ratio variables.
  - Give exact full-`P^5` numerator templates on every cell.
  - Certify `F_i(t)>0` on every cell and all `t>=0` for all four vertices.
  - Record the fixed-numerator vertex-to-interval bridge before terminal use.
  - Do not retry deterministic one-pole endpoint rules, refuted HB slot/gap
    menus, or local cells as universal rules without materially new exact
    global evidence.

## Recommendation
NEEDS_MORE_EVIDENCE.

Do not dispatch Generator or Verifier from this packet. The Routh-ratio
coordinate reduction is restartable, but the active rank-5 computation branch
has not supplied the required full-domain cell cover. According to the
ranked redesign queue, the next owner after this inconclusive rank-5 audit is
SourceTheoremScout for the Herglotz-moment positive-real completion route at
`routes/source_theorem_herglotz_moment_spr5_completion_1.md`. If the
workflow instead treats ranks 1-6 as exhausted after that source-theorem
audit, Regulator should write `routes/regulator_after_synthesis_5_1.md`.

COMPUTATION_AUDITOR_DONE output=routes/computation_routh_ratio_spr5_cell_cover_1.md
