# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/regulator_after_synthesis_4_1.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- Supporting context: `routes/sector_center_midpoint_spr5_probe_1.md`,
  `logs/direct_hb_two_quadratic_spr5_audit_1.md`,
  `logs/positive_basis_spr5_cell_audit_1.md`, and
  `logs/direct_spr_exact_lp_or_qe_2.md`.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/regulator_after_synthesis_4_1.md`
- Computation artifacts: the route and log files listed above
- Output file: `routes/direct_hb_two_quadratic_cell_audit_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical lemma
DAG, or `STATUS.md` was edited. The companion activity log is
`logs/direct_hb_two_quadratic_cell_audit_1.md`.

## Finite Universe
- Parameters:
  - Four Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - For each vertex,
    ```text
    E_i(t)=a1_i t^2-a3_i t+a5_i,
    O_i(t)=t^2-a2_i t+a4_i.
    ```
  - Full exact-order-five numerator split
    ```text
    B_e(t)=b1 t^2-b3 t+b5,
    B_o(t)=b0 t^2-b2 t+b4,
    ```
    with normalized chart `b0=1` when searching.
  - Root/scale tests used
    ```text
    B_e(t)=mu(t-r_e1)(t-r_e2),  B_o(t)=(t-r_o1)(t-r_o2),
    ```
    with exact rational roots and `mu>0` on the HB diagnostic pair.
- Constraints:
  - The exact SPR condition for every tested vertex is
    ```text
    F_i(t)=B_e(t)E_i(t)+tB_o(t)O_i(t)>0
    for every t>=0.
    ```
  - Positive scaling justifies `b0=1`, since strict SPR forces `b0>0`.
  - WSPR, the refuted WSPR slot template, floating roots, sampled searches,
    and lower-order evidence are non-terminal.
- Boundary cases:
  - `t=0` is included through `F_i(0)=a5_i b5>0`.
  - `t=infinity` is included through the leading coefficient `b0=1>0`.
  - The local one-pole cell includes the endpoint `r=2/19`; strict positivity
    there follows from positive leading and constant terms plus nonnegative
    remaining coefficients.

## Exhaustiveness
- Argument:
  - For each displayed rational root/scale rule on the HB diagnostic pair,
    the induced numerator `b` was substituted into the exact polynomial
    `F_i(t)` over `Q[t]`.
  - Passing diagnostic rules were checked by exact Sturm variation counts on
    `(0,infty)`. Refuted rules are recorded with exact rational
    vertex-frequency witnesses `F_i(t0)<0`.
  - Endpoint-data rules were not retested as floating heuristics: exact
    refutations and exact positive stress-box witnesses were reused from the
    prior audited route packets.
  - The local one-pole cell is exact for every `0 <= r <= 2/19` in the
    displayed one-parameter endpoint family.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2>=0` was
    used.
- Missing cases:
  - No endpoint-defined or HB-slot-defined root/scale rule was certified over
    the full robust-Hurwitz quintic interval-family domain.
  - No finite CAD/QE, Sturm-over-CAD, exact SOS, or Positivstellensatz cell
    cover was produced for the global domain.
  - The HB diagnostic pair has rational slot endpoints; arbitrary robust
    families require algebraic root-slot handling and exact cell coverage,
    which was not available locally.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` through
    `uv run python -B -u -`.
  - The replay outputs, declared rule tables, and tooling checks are recorded
    in `logs/direct_hb_two_quadratic_cell_audit_1.md`.

### Exact Full Split
For
```text
b(s)=b0s^5+b1s^4+b2s^3+b3s^2+b4s+b5
```
and
```text
a_i(jomega)=E_i(t)+jomega O_i(t),  t=omega^2,
```
one has exactly
```text
Re(b(jomega) overline(a_i(jomega)))
  =B_e(t)E_i(t)+tB_o(t)O_i(t).
```
Since each vertex denominator is Hurwitz in the tested boxes, the denominator
modulus is positive on the imaginary axis, and the sign of this polynomial is
the SPR sign.

### HB WSPR-Template Diagnostic
The diagnostic pair from the refuted WSPR template has
```text
A=s^5+s^4+(411/100)s^3+(11/5)s^2+(3131/1000)s+21/100,
B=s^5+s^4+(22/5)s^3+(39/10)s^2+(96/25)s+29/10.
```
Its rational HB slots are
```text
E1: [1/10,1],       O1: [101/100,6/5],
E2: [21/10,29/10],  O2: [31/10,16/5].
```

The old WSPR template remains refuted, but full `P^5` two-quadratic steering
is not refuted by that diagnostic. Three exact rules pass this pair by Sturm:

| diagnostic rule | roots/scales | Sturm variation pairs |
|---|---|---|
| slot-center matching | `r_e=(11/20,5/2)`, `r_o=(221/200,63/20)`, `mu=1` | A `(2,2)`, B `(2,2)` |
| prior left-third witness | `r_e=(1/10,3/2)`, `r_o=(201/200,31/10)`, `mu=1` | A `(2,2)`, B `(2,2)` |
| endpoint max-min | `r_e=(1,21/10)`, `r_o=(6/5,31/10)`, `mu=1` | A `(2,2)`, B `(2,2)` |

These are local diagnostics only. They do not define a global cell cover.

### Exact Refutations Of Declared Slot/Gap Rules
The following rational slot/gap rules fail exactly on the same HB diagnostic
pair:

| rule | roots/scales | exact failure |
|---|---|---|
| gap-mid 13 / odd 24 | `r_e=(201/200,3)`, `r_o=(33/20,63/20)`, `mu=1` | A at `t=6/5`: `F=-32643/1000000` |
| endpoint min-max | `r_e=(1/10,29/10)`, `r_o=(101/100,16/5)`, `mu=1` | B at `t=3/4`: `F=-359099/1600000` |
| full adjacent gap-mid | `r_e=(201/200,33/20)`, `r_o=(5/2,63/20)`, `mu=1` | A at `t=6/5`: `F=-2022579/2000000` |

For the fixed plausible roots
```text
r_e=(1/10,33/20),  r_o=(201/200,31/10),
```
the finite scale menu is also refuted except at the diagnostic value `mu=1`:

| `mu` | exact failure |
|---:|---|
| `1/5` | B at `t=8/7`: `F=-8147217/840350000` |
| `1/2` | B at `t=13/12`: `F=-128459/1555200000` |
| `2` | B at `t=3/4`: `F=-853569/6400000` |
| `5` | B at `t=1/5`: `F=-1653/10000` |

Thus a finite midpoint/endpoint/gap rule menu cannot be handed to Sketcher as
a universal construction rule.

### Endpoint-Data Rule Refutations
The endpoint midpoint full two-quadratic rule
```text
B_e=m1t^2-m3t+m5,  B_o=t^2-m2t+m4
```
is exactly refuted on the robust stress boxes from
`routes/direct_spr_exact_lp_or_qe_2.md`:

| rule | stress box | vertex | `t0` | exact value |
|---|---|---|---:|---:|
| coefficient midpoint | `stress1` | `k3` | `13/20` | `-66097001/320000000` |
| coefficient midpoint | `stress2` | `k2` | `4/5` | `-142753/781250` |
| coefficient midpoint | `stress3` | `k2` | `1` | `-693/4000` |

The endpoint-derived binomial scale rules
`rho1=m1/5`, `rho2=m2/(2m1)`, `rho3=m3/m2`, `rho4=2m4/m3`,
`rho5=5m5/m4`, the median, and the midrange were exactly refuted in
`routes/positive_basis_spr5_cell_audit_1.md`. These failures do not refute the
target because the same stress boxes have other exact common `P^5` witnesses.

### Stress-Box Binomial Witnesses In Two-Quadratic Form
For `b_rho(s)=(s+rho)^5`,
```text
B_e(t)=rho(5t^2-10rho^2t+rho^4),
B_o(t)=t^2-10rho^2t+5rho^4.
```
The exact witnesses already audited on accumulated boxes remain valid:

| box | exact `rho` | Sturm variation pairs for `k1,k2,k3,k4` |
|---|---:|---|
| endpoint cell `r=1/10` | `1` | `(2,2),(1,1),(2,2),(2,2)` |
| positive seed | `91/200` | `(2,2),(1,1),(2,2),(1,1)` |
| `stress1` | `3/2` | `(2,2),(2,2),(2,2),(2,2)` |
| `stress2` | `87/100` | `(1,1),(1,1),(1,1),(1,1)` |
| `stress3` | `69/50` | `(2,2),(2,2),(2,2),(2,2)` |

These exact witnesses are useful diagnostics for the full two-quadratic split,
but they were found by search and are not a universal rule.

### Exact Local Cell
The one-pole local cell from `routes/positive_basis_spr5_cell_audit_1.md` is
a special two-quadratic cell. For
```text
a_i^-(r)=(1-r)(5,10,10,5,1)_i,
a_i^+(r)=(1+r)(5,10,10,5,1)_i,
0 <= r <= 2/19,
```
choose
```text
b(s)=(s+1)^5,
B_e(t)=5t^2-10t+1,
B_o(t)=t^2-10t+5.
```
The four vertex polynomials have coefficient lists in powers `t^5,...,t^0`
```text
k1: 1, 5-35r, 10+95r, 10+90r, 5-25r, 1-r
k2: 1, 5+35r, 10-95r, 10-90r, 5+25r, 1+r
k3: 1, 5+15r, 10+95r, 10-90r, 5-25r, 1+r
k4: 1, 5-15r, 10-95r, 10+90r, 5+25r, 1-r
```
All coefficients are nonnegative on `0 <= r <= 2/19`, while the leading and
constant coefficients are positive. Hence `F_i(t)>0` for all `t>=0` and all
four vertices on this local cell. This local cell is non-terminal because it
does not cover the original universal target.

### Global Cell Certificate Blocker
The local environment did not provide exact global cell tooling:
```text
missing Python modules: sympy, scipy, numpy, sageall, z3
missing commands: qepcad, cad2d, maple, wolframscript, mathematica, sage,
singular, polymake, cdd, lrs, glpsol, cplex, gurobi_cl, lp_solve, qsopt_ex,
normaliz, julia, R
```

A restartable certificate format for this branch is:
1. Define the robust-Hurwitz endpoint domain `H` by the exact four-vertex
   Hurwitz determinant inequalities in the ten endpoint variables.
2. If HB slots are used, introduce algebraic root variables for the four
   vertex `E_i` and `O_i`, with exact defining equations, ordering
   inequalities, and isolating intervals.
3. Give finitely many semialgebraic cells `C_j` covering `H`, with CAD/QE
   projection data, sign-invariant samples, and boundary coverage.
4. On each cell, specify exact rational or algebraic functions for
   `r_e1,r_e2,r_o1,r_o2,mu`, hence one numerator `b_j`.
5. For every cell and every vertex, certify
   `B_{e,j}E_i+tB_{o,j}O_i>0` on `t>=0` by Sturm-over-CAD,
   exact Markov-Lukacs/SOS with a strict rational margin, or an equivalent
   exact Positivstellensatz certificate.
6. Before terminal use, discharge the fixed-numerator Kharitonov
   vertex-to-interval SPR bridge from `sketch/target_contract.md`.

No such global cover or certificate was produced in this audit.

## Conclusion Mapping
- Computation result:
  - `HB_TWO_QUAD_CELL_NO_CERT`.
  - Several declared HB-slot/gap and endpoint-data rules were exactly refuted.
  - The HB WSPR-template counterexample pair is not a full `P^5`
    two-quadratic refutation; multiple full split witnesses pass it exactly.
  - A local one-parameter two-quadratic cell is certified, and accumulated
    stress boxes have exact binomial two-quadratic witnesses.
  - No endpoint-defined or HB-slot-defined universal rule, finite cell cover,
    or all-domain certificate was found.
- Mathematical claim supported:
  - The refuted WSPR template and the refuted deterministic midpoint/gap
    rules cannot be used as a target proof.
  - Local positive cells and stress-box witnesses support only non-terminal
    constructive evidence for the full `P^5` split.
- Remaining proof obligations:
  - Produce a full-domain endpoint/HB-slot rule or a finite semialgebraic cell
    decomposition covering every robustly Hurwitz fifth-order interval family.
  - Certify all-frequency positivity for every cell and all four vertices by
    exact Sturm-over-CAD, exact SOS/Markov-Lukacs identities, or an equivalent
    replayable certificate.
  - Record the fixed-numerator Kharitonov vertex-to-interval SPR bridge before
    terminal target use.
  - Do not use WSPR evidence, local examples, finite scans, floating roots,
    solver status, or failed searches as terminal evidence.

## Recommendation
NEEDS_MORE_EVIDENCE.

Do not hand this packet to Sketcher as a target-preserving construction. A
future continuation needs actual exact cell-cover tooling or a much sharper
declared root/scale rule with a replayable all-domain certificate.

COMPUTATION_AUDITOR_DONE output=routes/direct_hb_two_quadratic_cell_audit_1.md
