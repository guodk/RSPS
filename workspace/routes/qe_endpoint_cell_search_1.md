# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/routes/counterexample_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/direct_spr_farkas_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_2.md`

No subagents were spawned. No proof text, `proof.tex`, or `STATUS.md` was
edited. The companion activity log is
`/home/gdk/data/RSPR/workspace/logs/qe_endpoint_cell_search_1.md`.

## Finite Universe
- Parameters:
  - One exact endpoint-cell parameter `r` with `0 <= r <= 1/10`.
  - Center polynomial `(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1`.
  - Endpoints
    ```text
    a_i^-(r)=(1-r)c_i,  a_i^+(r)=(1+r)c_i,
    c=(5,10,10,5,1).
    ```
  - Four accepted fifth-order Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Common normalized SPR numerator
    ```text
    b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
    ```
- Constraints:
  - Robust Hurwitz constraints are the exact fifth-order Hurwitz determinant
    inequalities `Delta_j(k_i(r))>0`, `i=1,...,4`, `j=1,...,5`, on the cell.
  - Common `P^5` SPR feasibility in the normalized chart is
    ```text
    exists b1,...,b5 such that
    F_{k_i(r)}(t;1,b1,...,b5)>0
    for every i=1,...,4 and every t>=0.
    ```
  - Common `P^5` SPR infeasibility for a fixed `r` would be the exact negation
    of that formula:
    ```text
    for every b1,...,b5, there exist i in {1,2,3,4} and t>=0
    such that F_{k_i(r)}(t;1,b1,...,b5)<=0.
    ```
    A universal infeasible-cell certificate would have to prove this negated
    formula for every `r` in the declared endpoint cell.
  - The search certificate exhibits the specific point
    `(b1,b2,b3,b4,b5)=(5,10,10,5,1)` and proves the inequalities uniformly
    for all `0<=r<=1/10`.
- Boundary cases:
  - `r=0` is the degenerate endpoint family and is included.
  - `r=1/10` is included.
  - `t=0` is included through the positive constant coefficient of each
    certified `F_{k_i(r)}`.
  - The `t=infinity` boundary is included through the positive leading
    coefficient `b0=1`.

The normalization is exactly the one audited in
`routes/computation_spr5_encoding_1.md`: strict SPR forces `b0>0` from the
leading term of `F_SPR5(t)`, and multiplication of `b` by a positive scalar
preserves all strict inequalities. Thus `b0=1` is a valid chart for exact
`P^5` SPR feasibility or obstruction search. It is not a monicity assumption
beyond positive scaling.

## Exhaustiveness
- Argument:
  - This is a reduced one-parameter endpoint-cell search, not a search over all
    fifth-order interval families.
  - The cell is exactly replayable because every endpoint, Hurwitz determinant,
    and SPR coefficient is a rational polynomial in `r`.
  - Robust Hurwitz stability on the cell was certified by exact Sturm root
    counts for every Hurwitz determinant polynomial on `(0,1/10)`, together
    with positive endpoint values.
  - Common SPR feasibility on the cell was certified by substituting the
    displayed `b(s)` into the audited `F_SPR5(t)` formula. Every coefficient
    of each resulting polynomial in `t` is positive for all `0<=r<=1/10`;
    hence each `F_{k_i(r)}(t)>0` for every `t>=0`.
- Symmetry or quotient reductions:
  - The only frequency quotient is the audited even-frequency reduction
    `t=omega^2>=0`.
  - The endpoint reduction uses the accepted four Kharitonov vertices. The
    source bridge from four fixed-numerator vertex checks to the full interval
    family remains a terminal-use source obligation recorded in
    `sketch/target_contract.md`.
- Missing cases:
  - All cases inside the declared one-parameter cell are covered.
  - The reduction does not cover endpoint boxes outside this cell, nor does it
    prove the universal fifth-order target.

## Evidence

### Exact Conditions Used
For
`a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5` and
`b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`, the audited exact SPR numerator is

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

The fifth-order Hurwitz determinant constraints used for each vertex are

```text
Delta1 = a1
Delta2 = a1 a2 - a3
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5
Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
         - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2
Delta5 = a5 Delta4.
```

WSPR was not used. The WSPR quartic chart has `b0=0` after embedding and is
not a terminal substitute for the accepted `P^5` SPR target.

### Endpoint Cell
The four vertices are

```text
k1 = (5-5r, 10+10r, 10+10r, 5-5r, 1-r)
k2 = (5+5r, 10-10r, 10-10r, 5+5r, 1+r)
k3 = (5+5r, 10+10r, 10-10r, 5-5r, 1+r)
k4 = (5-5r, 10-10r, 10+10r, 5+5r, 1-r).
```

### Hurwitz Certificate
For each displayed determinant polynomial `Delta_j(r)`, the replay script
computed an exact Sturm sequence over `Q[r]`. The table records positive
endpoint values and zero roots in `(0,1/10)`, which certifies positivity on
the closed cell.

| vertex | determinant polynomial | value at `0` | value at `1/10` | roots in `(0,1/10)` |
|---|---:|---:|---:|---:|
| k1 | `5 - 5r` | `5` | `9/2` | `0` |
| k1 | `40 - 10r - 50r^2` | `40` | `77/2` | `0` |
| k1 | `280 + 665r - 970r^2 - 375r^3` | `280` | `13457/40` | `0` |
| k1 | `1024 + 1952r - 7201r^2 + 2850r^3 + 1375r^4` | `1024` | `460071/400` | `0` |
| k1 | `1024 + 928r - 9153r^2 + 10051r^3 - 1475r^4 - 1375r^5` | `1024` | `4140639/4000` | `0` |
| k2 | `5 + 5r` | `5` | `11/2` | `0` |
| k2 | `40 + 10r - 50r^2` | `40` | `81/2` | `0` |
| k2 | `280 - 665r - 970r^2 + 375r^3` | `280` | `8167/40` | `0` |
| k2 | `1024 - 1952r - 7201r^2 - 2850r^3 + 1375r^4` | `1024` | `301631/400` | `0` |
| k2 | `1024 - 928r - 9153r^2 - 10051r^3 - 1475r^4 + 1375r^5` | `1024` | `3317941/4000` | `0` |
| k3 | `5 + 5r` | `5` | `11/2` | `0` |
| k3 | `40 + 110r + 50r^2` | `40` | `103/2` | `0` |
| k3 | `280 + 585r - 470r^2 - 375r^3` | `280` | `13337/40` | `0` |
| k3 | `1024 - 352r - 8401r^2 - 1650r^3 + 1375r^4` | `1024` | `361311/400` | `0` |
| k3 | `1024 + 672r - 8753r^2 - 10051r^3 - 275r^4 + 1375r^5` | `1024` | `3974421/4000` | `0` |
| k4 | `5 - 5r` | `5` | `9/2` | `0` |
| k4 | `40 - 110r + 50r^2` | `40` | `59/2` | `0` |
| k4 | `280 - 585r - 470r^2 + 375r^3` | `280` | `8687/40` | `0` |
| k4 | `1024 + 352r - 8401r^2 + 1650r^3 + 1375r^4` | `1024` | `390791/400` | `0` |
| k4 | `1024 - 672r - 8753r^2 + 10051r^3 - 275r^4 - 1375r^5` | `1024` | `3517119/4000` | `0` |

### Common SPR Certificate
Substituting `b(s)=(s+1)^5` gives the following exact coefficients of
`F_{k_i(r)}(t)` in powers `t^5,t^4,...,t^0`:

```text
k1: 1, 5-35r, 10+95r, 10+90r, 5-25r, 1-r
k2: 1, 5+35r, 10-95r, 10-90r, 5+25r, 1+r
k3: 1, 5+15r, 10+95r, 10-90r, 5-25r, 1+r
k4: 1, 5-15r, 10-95r, 10+90r, 5+25r, 1-r.
```

On `0<=r<=1/10`, the endpoint checks give positive lower bounds for every
coefficient. The smallest listed lower bounds are `1/2` for the `10-95r`
coefficients, `1` for the `10-90r` coefficients, and `9/10` for the `1-r`
constant coefficients. Therefore all coefficients of each `F_{k_i(r)}(t)` are
strictly positive on the cell, so

```text
F_{k_i(r)}(t)>0 for every i=1,...,4, every 0<=r<=1/10, and every t>=0.
```

Since the Hurwitz determinant certificate gives `k_i(r) in H^5`, the audited
frequency-domain encoding certifies `b/k_i(r)` is SPR for all four vertices
throughout the cell.

### Reproducibility Notes
- Exact arithmetic used only Python standard-library `fractions.Fraction`.
- No CAD/QE, LP, SDP, root-finding, floating-point optimization, or sampled
  frequency inference was used.
- `qepcad`, `sage`, `wolframscript`, and `sympy` were unavailable in this
  environment; the cell certificate was therefore replayed by direct exact
  polynomial arithmetic and Sturm root counts.
- The detailed replay code and representative exact Sturm sequences are in
  `logs/qe_endpoint_cell_search_1.md`.

## Conclusion Mapping
- Computation result:
  - `QE_CERT_FOUND`.
  - An exact feasible endpoint-cell certificate was found for the reduced
    one-parameter family `a_i^\pm(r)=(1\pm r)c_i`, `0<=r<=1/10`.
- Mathematical claim supported:
  - For every `r` in this cell, all four accepted Kharitonov vertices are
    Hurwitz stable and admit the common exact-order-five numerator
    `b(s)=(s+1)^5` in the normalized `b0=1` SPR chart.
  - This is positive evidence for the certificate pipeline and for local
    feasibility near a root-center box.
- Remaining proof obligations:
  - This is not a proof of the universal fifth-order interval-family target.
  - This is not a counterexample or obstruction.
  - Terminal use for the full interval family still depends on the accepted
    fixed-numerator Kharitonov vertex-to-interval SPR bridge recorded as a
    source obligation in `sketch/target_contract.md`.
  - A terminal branch still needs either a universal proof, a universal cell
    decomposition covering all robustly Hurwitz endpoint boxes, or an explicit
    robustly stable endpoint box with an exact no-common-`P^5` SPR certificate.

## Recommendation
PASS_AUDIT for the reduced feasible-cell certificate. Continue with
NEEDS_MORE_EVIDENCE for the original target because this exact certificate is
non-terminal for the universal fifth-order question.

COMPUTATION_AUDITOR_DONE output=routes/qe_endpoint_cell_search_1.md
