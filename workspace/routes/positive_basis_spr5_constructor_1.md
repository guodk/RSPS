# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_4.md`
- `routes/brainstorm_after_recovery_direct_constructive_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/qe_endpoint_cell_search_1.md`
- `routes/positive_seed_sturm_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `logs/direct_spr_exact_lp_or_qe_2.md`
- `logs/positive_seed_sturm_1.md`
- `logs/qe_endpoint_cell_search_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical lemma DAG,
or `STATUS.md` was edited. The companion activity log is
`logs/positive_basis_spr5_constructor_1.md`.

## Finite Universe
- Parameters:
  - The normalized exact-order-five numerator chart
    `b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`.
  - Four accepted Kharitonov vertices
    `k1=(l1,u2,u3,l4,l5)`, `k2=(u1,l2,l3,u4,u5)`,
    `k3=(u1,u2,l3,l4,u5)`, `k4=(l1,l2,u3,u4,l5)`.
  - Frequency variable `t=omega^2 >= 0`.
  - Positive-basis first subfamily: one-term binomial real-pole atoms
    `b_rho(s)=(s+rho)^5`, `rho in Q_{>0}`. These are one-term conic
    combinations of the allowed atoms.
- Constraints:
  - For a Hurwitz vertex `a=(a1,...,a5)`, the exact SPR condition is the
    audited identity
    ```text
    F_a,b(t)
      = b0 t^5
        + (a1 b1 - a2 b0 - b2)t^4
        + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
        + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
        + (-a3 b5 + a4 b4 - a5 b3)t
        + a5 b5 > 0
    ```
    for all `t>=0`.
  - For `b_rho(s)=(s+rho)^5`,
    ```text
    F_a,rho(t)
      = E_a(t)(rho^5 - 10t rho^3 + 5t^2 rho)
        + O_a(t)(5t rho^4 - 10t^2 rho^2 + t^3),
    E_a(t)=a1 t^2-a3 t+a5,  O_a(t)=t^2-a2 t+a4.
    ```
- Boundary cases:
  - `t=0` is included by `F_a,b(0)=a5 b5>0`.
  - `t=infinity` is included by the normalized leading coefficient `b0=1`.
  - Exact-order-five is preserved for every tested atom because `b0=1`.
  - WSPR and `b0=0` evidence were not used.

The tested endpoint boxes were the exact one-parameter cell endpoint
`r=1/10`, the rationalized positive seed, and the three stress boxes recorded
in `routes/direct_spr_exact_lp_or_qe_2.md`.

## Exhaustiveness
- Argument:
  - For each displayed endpoint box and each displayed numerator, all four
    vertices were checked by exact rational Hurwitz determinants inherited
    from the earlier packets or replayed directly.
  - For each selected numerator, all frequencies were covered by an exact
    Sturm sequence for each substituted quintic `F_{k_i,b}(t)` on
    `[0,infty)`: `F(0)>0`, leading coefficient `1>0`, and zero roots in
    `(0,infty)`.
  - The denominator-200 anchor scan was exhaustive only for the finite grid
    `rho=m/200`, `1<=m<=500`.
- Symmetry or quotient reductions:
  - Only the audited even-frequency quotient `omega -> t=omega^2` was used.
- Missing cases:
  - No proof was found that every robustly Hurwitz fifth-order interval box
    admits a real-pole atom.
  - No endpoint-defined anchor rule was found.
  - No finite positive-basis menu was proved to cover all robust boxes.
  - No exact refutation of the full binomial cone or of general small conic
    combinations was obtained.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` through
    `uv run python -B -u -`.
  - `sympy` was not available in the local `uv` environment.
  - Detailed activity and replay tables are in
    `logs/positive_basis_spr5_constructor_1.md`.

### Coefficient-Midpoint Rule
The coefficient midpoint numerator worked for the endpoint cell and for the
positive seed, but failed exactly on all three direct stress boxes. The first
failing vertex in each case had two positive roots of `F(t)`.

| box | midpoint result | first exact failure |
|---|---|---|
| `stress1` | fail | `k3`, roots in `(0,infty)`: `2`, `F(0)=95367/2000` |
| `stress2` | fail | `k2`, roots in `(0,infty)`: `2`, `F(0)=1449/5000` |
| `stress3` | fail | `k2`, roots in `(0,infty)`: `2`, `F(0)=5518/625` |

Thus the deterministic coefficient-center rule is exactly refuted on the
stress boxes, but this is only a rule failure and is non-terminal for the
original target.

### Binomial Atom Certificates
The following one-atom real-pole numerators passed exact Sturm certification
on all four vertices of each tested box.

| box | certified `rho` | numerator coefficients `(b0,...,b5)` | Sturm variation pairs `(V(0),V(infty))` for `k1,k2,k3,k4` |
|---|---:|---|---|
| endpoint cell `r=1/10` | `1` | `(1,5,10,10,5,1)` | `(2,2),(1,1),(2,2),(2,2)` |
| positive seed | `91/200` | `(1,91/40,8281/4000,753571/800000,68574961/320000000,6240321451/320000000000)` | `(2,2),(1,1),(2,2),(1,1)` |
| `stress1` | `3/2` | `(1,15/2,45/2,135/4,405/16,243/32)` | `(2,2),(2,2),(2,2),(2,2)` |
| `stress2` | `87/100` | `(1,87/20,7569/1000,658503/100000,57289761/20000000,4984209207/10000000000)` | `(1,1),(1,1),(1,1),(1,1)` |
| `stress3` | `69/50` | `(1,69/10,4761/250,328509/12500,22667121/1250000,1564031349/312500000)` | `(2,2),(2,2),(2,2),(2,2)` |

In each row, the variation difference is zero for every vertex. Since
`F(0)=a5 rho^5>0` and the leading coefficient is `1`, the certified
`F_{k_i,rho}(t)` is strictly positive on `[0,infty)`.

### Finite Anchor Scan
The exact scan over `rho=m/200`, `1<=m<=500`, gave these certified grid
bands:

```text
cell_r_1_10:    208 anchors, 61/100 .. 329/200
positive_seed:    1 anchor,  91/200
stress1:         51 anchors, 133/100 .. 79/50
stress2:         24 anchors, 43/50 .. 39/40
stress3:         54 anchors, 231/200 .. 71/50
```

A denominator-1000 zoom near the positive seed found `227/500` and `91/200`.
These scans are useful restart data, but they are not continuum interval
certificates and do not define an endpoint rule.

## Conclusion Mapping
- Computation result:
  - `CONSTRUCTOR_NO_CERT`.
  - The first concrete positive-basis subfamily, one-term binomial real-pole
    atoms `(s+rho)^5`, produced exact common `P^5` SPR numerators for every
    accumulated stress box tested.
  - The coefficient-midpoint rule was exactly refuted on the three direct
    stress boxes.
  - No uniform anchor rule, bounded cellwise rule, or universal finite menu was
    recovered.
- Mathematical claim supported:
  - The binomial real-pole constructor is not vacuous in the hard examples
    accumulated so far. It is a credible positive branch to continue.
  - The exact certificates are only local/test-box evidence; they do not prove
    the universal fifth-order target.
- Remaining proof obligations:
  - Produce an endpoint-defined rule for `rho`, or a finite cell decomposition
    with exact anchor choices and all-frequency certificates.
  - Prove that the rule covers every robustly Hurwitz quintic interval family,
    not just the tested boxes.
  - Before terminal interval-family use, discharge the fixed-numerator
    Kharitonov vertex-to-interval SPR source obligation recorded in
    `sketch/target_contract.md`.
  - If multi-atom conic combinations are used, give exact weights or an exact
    feasibility certificate; sampled success or an interrupted enumeration is
    not evidence.

## Recommendation
NEEDS_MORE_EVIDENCE.

Recommended next owner: Computation Auditor continuation for a single-atom
`rho`-existence cell audit or exact endpoint anchor search. Sketcher should
wait for either an endpoint-defined anchor lemma or a bounded cellwise
certificate table before writing `sketch/positive_basis_spr5_bridge_plan_1.md`.

COMPUTATION_AUDITOR_DONE output=routes/positive_basis_spr5_constructor_1.md
