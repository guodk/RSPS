# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`
- `routes/qe_cad_common_spr5_decision_atlas_1.md`
- `routes/bernstein_cell_spr5_certificate_1.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- `routes/computation_spr5_encoding_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`
- Computation artifacts: the route packets listed above and exact replay in
  `logs/one_parameter_spr5_continuation_certificate_1.md`
- Output file: `routes/one_parameter_spr5_continuation_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, `problem*.md`,
`sketch/*`, proof candidate, or canonical decomposition file was edited. The
companion activity log is
`logs/one_parameter_spr5_continuation_certificate_1.md`.

## Finite Universe
- Parameters:
  - One centered-ray parameter `r`.
  - Exact extension interval
    ```text
    0 <= r <= R,  R=1/4.
    ```
    Since `1/4 - 2/19 = 11/76 > 0`, this strictly extends the known
    coefficient-nonnegative cell beyond `2/19`; the continuation subinterval
    is `[2/19,1/4]`.
  - Center vector `c=(5,10,10,5,1)`.
  - Endpoint intervals
    ```text
    a_j^-(r)=(1-r)c_j,  a_j^+(r)=(1+r)c_j.
    ```
  - Accepted centered Kharitonov vertices:
    ```text
    k1=(5-5r, 10+10r, 10+10r, 5-5r, 1-r),
    k2=(5+5r, 10-10r, 10-10r, 5+5r, 1+r),
    k3=(5+5r, 10+10r, 10-10r, 5-5r, 1+r),
    k4=(5-5r, 10-10r, 10+10r, 5+5r, 1-r).
    ```
  - One fixed numerator for the whole ray:
    ```text
    b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
    ```
- Constraints:
  - Hurwitz checks use the exact quintic Hurwitz determinants from
    `routes/computation_spr5_encoding_1.md`.
  - SPR checks use the exact polynomial `F_SPR5(t)` from
    `routes/computation_spr5_encoding_1.md`.
  - Frequency is compactified by
    ```text
    u=t/(1+t),  hat F_i(u;r)=(1-u)^5 F_{k_i(r),b}(u/(1-u)).
    ```
- Boundary cases:
  - `r=0`, `r=1/4`, `t=0`, and the compactified value `u=1`
    (`t=infinity`) are included.
  - `b0=1>0`, so the numerator has exact order five and lies in the accepted
    `P^5` convention.
  - No WSPR or lower-order numerator replacement is used.

This is an endpoint-cell certificate for the local centered ray only. It is
not a global cover and not an obstruction.

## Exhaustiveness
- Argument:
  - The declared finite universe is the full rectangle
    `0 <= r <= 1/4`, `0 <= u <= 1`, for the four displayed vertices.
  - For every Hurwitz determinant polynomial in `r`, exact Sturm counts give
    zero roots in `(0,1/4)` and the endpoint values at `0` and `1/4` are
    positive. Therefore all four vertices are Hurwitz throughout the interval.
  - For positivity, the compactified polynomials are affine in `r`.
    Writing `P_i(u)=hat F_i(u;1/4)`, one has
    ```text
    hat F_i(u;r)=(1-4r)*1 + 4r*P_i(u).
    ```
    Exact Sturm counts show each `P_i(u)` has no root in `(0,1)` and has
    positive endpoint values. Since `1-4r>=0` and `4r>=0` on `[0,1/4]`,
    this proves `hat F_i(u;r)>0` on the full rectangle.
- Symmetry or quotient reductions:
  - Only the audited even-frequency quotient `omega -> t=omega^2` and the
    compactification `t -> u=t/(1+t)` are used.
  - The fixed-numerator Kharitonov vertex-to-interval SPR bridge is not proved
    here. It remains the separate source-audit obligation recorded in
    `sketch/target_contract.md`.
- Missing cases:
  - No endpoint ray outside `0 <= r <= 1/4` is covered.
  - No arbitrary robust-Hurwitz fifth-order interval family is covered.
  - No no-common-`P^5` obstruction is supplied.

## Evidence
- Scripts/tables:
  - Exact replay used `uv run python -B -u -` with Python standard-library
    `fractions.Fraction`.
  - The replay implemented exact polynomial arithmetic and Sturm root counts
    over `Q[r]` and `Q[u]`.
  - The exact replay output is recorded in
    `logs/one_parameter_spr5_continuation_certificate_1.md`.
- Representative checks:
  - All twenty Hurwitz determinant rows have positive endpoints and zero
    roots in the open interval.
  - All four compactified endpoint polynomials at `r=1/4` have positive
    endpoints and zero roots in `(0,1)`.
- Reproducibility notes:
  - No floating root finder, sampled-frequency grid, numerical optimizer, SDP,
    CAD black box, or solver status is used as evidence.
  - Sturm variation counts use the standard convention of skipping zero signs.

### Hurwitz Sturm Table

For each determinant polynomial `Delta_j(r)`, the table gives
`Delta_j(0)`, `Delta_j(1/4)`, the Sturm variation counts `V0,V1/4`, and the
root count `V0-V1/4` in `(0,1/4)`.

| vertex | det | `Delta(0)` | `Delta(1/4)` | `V0` | `V1/4` | roots |
|---|---:|---:|---:|---:|---:|---:|
| `k1` | `Delta1` | `5` | `15/4` | `1` | `1` | `0` |
| `k1` | `Delta2` | `40` | `275/8` | `1` | `1` | `0` |
| `k1` | `Delta3` | `280` | `24305/64` | `1` | `1` | `0` |
| `k1` | `Delta4` | `1024` | `284631/256` | `2` | `2` | `0` |
| `k1` | `Delta5` | `1024` | `853893/1024` | `2` | `2` | `0` |
| `k2` | `Delta1` | `5` | `25/4` | `0` | `0` | `0` |
| `k2` | `Delta2` | `40` | `315/8` | `1` | `1` | `0` |
| `k2` | `Delta3` | `280` | `3775/64` | `2` | `2` | `0` |
| `k2` | `Delta4` | `1024` | `11975/256` | `2` | `2` | `0` |
| `k2` | `Delta5` | `1024` | `59875/1024` | `2` | `2` | `0` |
| `k3` | `Delta1` | `5` | `25/4` | `0` | `0` | `0` |
| `k3` | `Delta2` | `40` | `565/8` | `0` | `0` | `0` |
| `k3` | `Delta3` | `280` | `25025/64` | `1` | `1` | `0` |
| `k3` | `Delta4` | `1024` | `99975/256` | `2` | `2` | `0` |
| `k3` | `Delta5` | `1024` | `499875/1024` | `2` | `2` | `0` |
| `k4` | `Delta1` | `5` | `15/4` | `1` | `1` | `0` |
| `k4` | `Delta2` | `40` | `125/8` | `2` | `2` | `0` |
| `k4` | `Delta3` | `280` | `7055/64` | `2` | `2` | `0` |
| `k4` | `Delta4` | `1024` | `158231/256` | `2` | `2` | `0` |
| `k4` | `Delta5` | `1024` | `474693/1024` | `3` | `3` | `0` |

Since every listed endpoint value is positive and every listed open-interval
root count is zero, all four `k_i(r)` are Hurwitz on `[0,1/4]`.

### All-Frequency Positivity

Substituting `b=(s+1)^5`, the compactified polynomials are

```text
hat F_1 = 1-r -20r u +180r u^2 -315r u^3 +140r u^4 +16r u^5,
hat F_2 = 1+r +20r u -180r u^2 +315r u^3 -140r u^4 -16r u^5,
hat F_3 = 1+r -30r u +20r u^2 +205r u^3 -340r u^4 +144r u^5,
hat F_4 = 1-r +30r u -20r u^2 -205r u^3 +340r u^4 -144r u^5.
```

At `R=1/4`, the endpoint polynomials `P_i(u)=hat F_i(u;1/4)` are:

```text
P1 = 3/4 - 5u + 45u^2 - (315/4)u^3 + 35u^4 + 4u^5,
P2 = 5/4 + 5u - 45u^2 + (315/4)u^3 - 35u^4 - 4u^5,
P3 = 5/4 - (15/2)u + 5u^2 + (205/4)u^3 - 85u^4 + 36u^5,
P4 = 3/4 + (15/2)u - 5u^2 - (205/4)u^3 + 85u^4 - 36u^5.
```

The following Sturm data certify positivity on `0 <= u <= 1`. The sign
strings list the signs of the exact Sturm sequence evaluations after skipping
zeros.

| poly | `P(0)` | `P(1)` | signs at `0` | signs at `1` | `V0` | `V1` | roots |
|---|---:|---:|---|---|---:|---:|---:|
| `P1` | `3/4` | `1` | `+---++` | `++++-+` | `2` | `2` | `0` |
| `P2` | `5/4` | `1` | `+++-++` | `+----+` | `2` | `2` | `0` |
| `P3` | `5/4` | `1` | `+--+++` | `+----+` | `2` | `2` | `0` |
| `P4` | `3/4` | `1` | `++-+++` | `++--++` | `2` | `2` | `0` |

Thus `P_i(u)>0` for all `u in [0,1]`. Because

```text
hat F_i(u;r)=(1-4r)*1 + 4r*P_i(u),
```

and both coefficients in this affine interpolation are nonnegative on
`0 <= r <= 1/4`, every `hat F_i(u;r)` is strictly positive on
`[0,1] x [0,1/4]`. For `u<1`, this is exactly
`F_{k_i(r),(s+1)^5}(t)>0` with `t=u/(1-u)`. At `u=1`, the compactified value
is the leading coefficient `b0=1`.

### Strictness Ledger

- `b0=1>0`.
- `b(s)=(s+1)^5` is one fixed exact `P^5` numerator for the whole cell.
- The numerator does not depend on the selected denominator or on `r`.
- `F_i(0;r)=1-r` for `k1,k4` and `F_i(0;r)=1+r` for `k2,k3`; hence
  `F_i(0;r) >= 3/4` on `[0,1/4]`.
- The compactified infinity value is `hat F_i(1;r)=1` for all four vertices.
- The proof uses full `SPR5` data for the exact-order-five numerator. It does
  not use WSPR, a lower-order numerator, coefficient nonnegativity beyond
  `2/19`, or sampled frequencies.

## Conclusion Mapping
- Computation result:
  - `CENTERED_RAY_EXTENSION_CERT_FOUND_LOCAL`.
  - The exact centered-ray interval `[0,1/4]` is certified for the fixed
    numerator `b(s)=(s+1)^5`.
  - The exact continuation beyond the previous cell is `[2/19,1/4]`.
- Mathematical claim supported:
  - For every `r in [0,1/4]`, all four accepted centered Kharitonov vertices
    are Hurwitz and `b(s)/k_i(r)(s)` satisfies Definition 11.1 SPR for
    `i=1,2,3,4`.
  - Conditional on the separate fixed-numerator Kharitonov vertex-to-interval
    SPR bridge, the centered interval family with
    `a_j^\pm(r)=(1 +/- r)c_j` is locally certified on `[0,1/4]`.
  - This is only a local centered-ray result for the fixed numerator
    `(s+1)^5`. It is nonterminal for the original universal fifth-order
    interval-family problem and says nothing against other `P^5` numerators.
- Remaining proof obligations:
  - Source-audit or otherwise discharge the fixed-numerator Kharitonov
    vertex-to-interval SPR bridge before using this as an interval-family
    lemma.
  - A universal positive proof still needs a global endpoint-domain cover or
    a nonlocal theorem producing a common exact `P^5` numerator.
  - An obstruction route still needs an explicit robust-Hurwitz interval
    family and an exact no-common-`P^5` certificate; this local success is not
    obstruction evidence.

## Recommendation
PASS_AUDIT for the declared local centered-ray continuation sidecar.

NEEDS_MORE_EVIDENCE remains for the original universal problem. After this
local certificate is recorded, the next owner should be Regulator/Synthesis
unless there is a materially new exact local-certificate method that can push
the centered ray farther or turn local cells into a global cover.

COMPUTATION_AUDITOR_DONE output=routes/one_parameter_spr5_continuation_certificate_1.md
