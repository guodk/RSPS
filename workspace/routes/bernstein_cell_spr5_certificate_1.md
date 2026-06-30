# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_6.md`
- `sketch/bernstein_cell_certificate_bridge_plan_1.md`
- `routes/brainstorm_after_synthesis_5_local_derivation_1.md`
- `routes/brainstorm_after_synthesis_5_exact_computation_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/positive_seed_sturm_1.md`
- `routes/qe_endpoint_cell_search_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `sketch/bernstein_cell_certificate_bridge_plan_1.md`, with active rank-2 sidecar from `routes/synthesis_6.md`
- Computation artifacts: the route packets listed above and exact replay recorded in `logs/bernstein_cell_spr5_certificate_1.md`
- Output file: `routes/bernstein_cell_spr5_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, `problem*.md`,
`sketch/*`, proof candidate, or canonical decomposition file was edited. The
companion activity log is `logs/bernstein_cell_spr5_certificate_1.md`.

## Finite Universe
- Parameters:
  - One endpoint-cell parameter `r` with `0 <= r <= 1/10`.
  - Center coefficients `c=(5,10,10,5,1)`.
  - Endpoint intervals
    ```text
    a_j^-(r)=(1-r)c_j,  a_j^+(r)=(1+r)c_j.
    ```
  - The four accepted Kharitonov vertices:
    ```text
    k1=(5-5r, 10+10r, 10+10r, 5-5r, 1-r),
    k2=(5+5r, 10-10r, 10-10r, 5+5r, 1+r),
    k3=(5+5r, 10+10r, 10-10r, 5-5r, 1+r),
    k4=(5-5r, 10-10r, 10+10r, 5+5r, 1-r).
    ```
  - One constant numerator datum, fixed for the whole endpoint cell:
    ```text
    b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
    ```
- Constraints:
  - Hurwitz persistence is checked by the fifth-order determinant list from
    `routes/computation_spr5_encoding_1.md`.
  - SPR is checked through the exact fixed-denominator polynomial
    `F_SPR5(t)` from `routes/computation_spr5_encoding_1.md`.
  - Compactification uses
    ```text
    u=t/(1+t),  hat F_i(u;r)=(1-u)^5 F_i(u/(1-u);r).
    ```
  - If `F_i(t;r)=sum_{m=0}^5 f_{i,m}(r)t^m`, then
    ```text
    hat F_i(u;r)=sum_{m=0}^5 beta_{i,m}(r) binom(5,m) u^m(1-u)^(5-m),
    beta_{i,m}(r)=f_{i,m}(r)/binom(5,m).
    ```
- Boundary cases:
  - `r=0` is the degenerate interval family centered at `(s+1)^5` and is
    included.
  - `r=1/10` is included.
  - `t=0` is included by the Bernstein coefficient `beta_{i,0}`.
  - `t=infinity` is included by `beta_{i,5}=b0=1`.
  - Exact `P^5` status is explicit: `b0=1>0`, so the numerator has exact
    order five. WSPR and `b0=0` evidence are not used.

This is an endpoint-cell certificate, not a global cover.

## Exhaustiveness
- Argument:
  - The declared finite universe is the whole one-parameter cell
    `0 <= r <= 1/10` and the four accepted Kharitonov vertices above.
  - The Hurwitz determinant polynomials in `r` have exact positive Bernstein
    lower bounds on this closed interval, so all four vertices remain Hurwitz
    throughout the cell.
  - For the fixed numerator `b=(s+1)^5`, every compactified degree-five
    Bernstein coefficient `beta_{i,m}(r)` has an exact positive lower bound
    on `0 <= r <= 1/10`.
  - Since Bernstein basis functions on `[0,1]` are nonnegative and sum to
    one, these lower bounds certify `hat F_i(u;r)>0` for all
    `u in [0,1]`, hence `F_i(t;r)>0` for all `t>=0`.
- Symmetry or quotient reductions:
  - Only the audited frequency quotient `omega -> t=omega^2` and the
    compactification `t -> u=t/(1+t)` are used.
  - The vertex-to-full-interval SPR bridge is not reproved here. It remains
    the fixed-numerator Kharitonov source obligation recorded in
    `sketch/target_contract.md`.
- Missing cases:
  - No endpoint boxes outside the centered cell `0 <= r <= 1/10` are covered.
  - No finite global cell cover of the robust-Hurwitz endpoint domain is
    supplied.
  - No obstruction or no-common-`P^5` certificate is supplied.

## Evidence
- Scripts/tables:
  - Exact replay used `uv run python -B -u -` with Python standard-library
    `fractions.Fraction`.
  - The replay expanded the compactified polynomials, converted power
    coefficients to degree-five Bernstein coefficients, and computed exact
    Bernstein lower bounds on `r in [0,1/10]`.
  - Activity and representative output are recorded in
    `logs/bernstein_cell_spr5_certificate_1.md`.
- Reproducibility notes:
  - No numerical optimizer, sampled-frequency grid, floating root finder,
    CAD, LP, SDP, or external algebra package is used.
  - All displayed inequalities are rational affine inequalities or exact
    Bernstein lower-bound checks.

### Hurwitz Persistence

For each determinant polynomial, the table gives an exact lower bound obtained
from its Bernstein coefficients on `r in [0,1/10]`. Therefore each determinant
is strictly positive on the whole cell.

| vertex | determinant | exact polynomial in `r` | Bernstein lower bound |
|---|---|---:|---:|
| `k1` | `Delta1` | `5 - 5r` | `9/2` |
| `k1` | `Delta2` | `40 - 10r - 50r^2` | `77/2` |
| `k1` | `Delta3` | `280 + 665r - 970r^2 - 375r^3` | `280` |
| `k1` | `Delta4` | `1024 + 1952r - 7201r^2 + 2850r^3 + 1375r^4` | `1024` |
| `k1` | `Delta5` | `1024 + 928r - 9153r^2 + 10051r^3 - 1475r^4 - 1375r^5` | `1024` |
| `k2` | `Delta1` | `5 + 5r` | `5` |
| `k2` | `Delta2` | `40 + 10r - 50r^2` | `40` |
| `k2` | `Delta3` | `280 - 665r - 970r^2 + 375r^3` | `8167/40` |
| `k2` | `Delta4` | `1024 - 1952r - 7201r^2 - 2850r^3 + 1375r^4` | `301631/400` |
| `k2` | `Delta5` | `1024 - 928r - 9153r^2 - 10051r^3 - 1475r^4 + 1375r^5` | `3317941/4000` |
| `k3` | `Delta1` | `5 + 5r` | `5` |
| `k3` | `Delta2` | `40 + 110r + 50r^2` | `40` |
| `k3` | `Delta3` | `280 + 585r - 470r^2 - 375r^3` | `280` |
| `k3` | `Delta4` | `1024 - 352r - 8401r^2 - 1650r^3 + 1375r^4` | `361311/400` |
| `k3` | `Delta5` | `1024 + 672r - 8753r^2 - 10051r^3 - 275r^4 + 1375r^5` | `3974421/4000` |
| `k4` | `Delta1` | `5 - 5r` | `9/2` |
| `k4` | `Delta2` | `40 - 110r + 50r^2` | `59/2` |
| `k4` | `Delta3` | `280 - 585r - 470r^2 + 375r^3` | `8687/40` |
| `k4` | `Delta4` | `1024 + 352r - 8401r^2 + 1650r^3 + 1375r^4` | `390791/400` |
| `k4` | `Delta5` | `1024 - 672r - 8753r^2 + 10051r^3 - 275r^4 - 1375r^5` | `3517119/4000` |

### Substituted `F_SPR5` Coefficients

Substituting `b=(s+1)^5`, the coefficients of `F_i(t;r)` in descending powers
`t^5,t^4,...,t^0` are:

```text
k1: 1, 5-35r, 10+95r, 10+90r, 5-25r, 1-r
k2: 1, 5+35r, 10-95r, 10-90r, 5+25r, 1+r
k3: 1, 5+15r, 10+95r, 10-90r, 5-25r, 1+r
k4: 1, 5-15r, 10-95r, 10+90r, 5+25r, 1-r
```

Thus the ascending coefficient lists `f_{i,0},...,f_{i,5}` are the reversals
of these rows.

### Compactified Polynomials

The compactified ordinary power-basis coefficients of
`hat F_i(u;r)=sum_{j=0}^5 h_{i,j}(r)u^j` are:

```text
k1: 1-r, -20r, 180r, -315r, 140r, 16r
k2: 1+r, 20r, -180r, 315r, -140r, -16r
k3: 1+r, -30r, 20r, 205r, -340r, 144r
k4: 1-r, 30r, -20r, -205r, 340r, -144r
```

The ordinary coefficients are not used as sign certificates. The certificate
uses the degree-five Bernstein coefficients below.

### Bernstein Coefficient Tables

For
```text
hat F_i(u;r)=sum_{m=0}^5 beta_{i,m}(r) binom(5,m) u^m(1-u)^(5-m),
```
the exact degree-five Bernstein coefficients are:

| vertex | `beta_0` | `beta_1` | `beta_2` | `beta_3` | `beta_4` | `beta_5` |
|---|---:|---:|---:|---:|---:|---:|
| `k1` | `1-r` | `1-5r` | `1+9r` | `1+(19/2)r` | `1-7r` | `1` |
| `k2` | `1+r` | `1+5r` | `1-9r` | `1-(19/2)r` | `1+7r` | `1` |
| `k3` | `1+r` | `1-5r` | `1-9r` | `1+(19/2)r` | `1+3r` | `1` |
| `k4` | `1-r` | `1+5r` | `1+9r` | `1-(19/2)r` | `1-3r` | `1` |

Exact lower bounds on `0 <= r <= 1/10` are:

| vertex | lower bounds for `beta_0,...,beta_5` | minimum |
|---|---:|---:|
| `k1` | `9/10, 1/2, 1, 1, 3/10, 1` | `3/10` |
| `k2` | `1, 1, 1/10, 1/20, 1, 1` | `1/20` |
| `k3` | `1, 1/2, 1/10, 1, 1, 1` | `1/10` |
| `k4` | `9/10, 1, 1, 1/20, 7/10, 1` | `1/20` |

All final Bernstein coefficients have strict rational margins. Hence
`hat F_i(u;r)>0` for every `u in [0,1]`, every `0 <= r <= 1/10`, and every
`i=1,2,3,4`.

### Fixed-Numerator Ledger

- The numerator is constant on the cell:
  ```text
  b(s)=(s+1)^5.
  ```
- It depends neither on the selected denominator inside the interval family
  nor on the endpoint parameter `r`.
- It has exact order five because `b0=1>0`.
- The endpoint values are included:
  - `t=infinity`: `beta_{i,5}=b0=1`.
  - `t=0`: `beta_{i,0}=a_{5,i}b5`, equal to `1-r` for `k1,k4` and `1+r`
    for `k2,k3`; the exact lower bound is at least `9/10`.

## Conclusion Mapping
- Computation result:
  - `BERNSTEIN_CELL_CERT_FOUND_LOCAL`.
  - The declared endpoint cell
    `a_j^\pm(r)=(1 +/- r)(5,10,10,5,1)_j`, `0 <= r <= 1/10`, has exact
    Hurwitz persistence for the four accepted Kharitonov vertices.
  - The single fixed exact-order-five numerator `b(s)=(s+1)^5` has strict
    compactified Bernstein positivity margins for all four vertices on the
    whole cell.
- Mathematical claim supported:
  - For every `r in [0,1/10]`, all four accepted vertices are Hurwitz and
    `b/k_i(r)` is Definition 11.1 SPR for `i=1,2,3,4`.
  - Conditional on the still-open source-audited fixed-numerator Kharitonov
    interval bridge, this is a local interval-family certificate on this
    centered cell.
  - This is not a proof of the universal fifth-order interval-family target.
- Remaining proof obligations:
  - Source-audit the exact fifth-order Kharitonov vertex pattern and the
    fixed-numerator vertex-to-interval SPR reduction before terminal interval
    use.
  - Produce a finite global cover of the full robust-Hurwitz endpoint domain
    if this Bernstein route is to support a universal positive proof.
  - The global cover must include a finite cover tree/checksum, per-cell
    numerator selectors, per-cell Hurwitz and Bernstein positivity
    certificates, degenerate interval handling, and a final bridge ledger.
  - Failure to find Bernstein margins on other cells is not an obstruction to
    the accepted target.

## Recommendation
PASS_AUDIT for this declared local endpoint-cell Bernstein certificate.
NEEDS_MORE_EVIDENCE remains for the original universal fifth-order target,
because no global cover or obstruction certificate is supplied.

COMPUTATION_AUDITOR_DONE output=routes/bernstein_cell_spr5_certificate_1.md
