# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/routes/qe_endpoint_cell_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/positive_seed_sturm_1.md`
- `/home/gdk/data/RSPR/workspace/sketch/hb_slot_to_numerator_bridge_plan_1.md`
- `/home/gdk/data/RSPR/workspace/sketch/segment_gluing_bridge_plan_1.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_2.md`

No subagents were spawned. No proof text, `proof.tex`, or `STATUS.md` was
edited. No local `memory.md` was present in
`/home/gdk/data/RSPR/workspace`; the project-level memory file listed above
was read instead. The companion replay log is
`/home/gdk/data/RSPR/workspace/logs/wspr_algorithm_failure_1.md`.

## Finite Universe
- Parameters:
  - One exact endpoint-cell parameter `r` with `0 <= r <= 1/40`.
  - Center polynomial `(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1`.
  - Endpoint box
    ```text
    a_i^-(r)=(1-r)c_i,  a_i^+(r)=(1+r)c_i,
    c=(5,10,10,5,1).
    ```
  - Arbitrary denominator coefficients
    ```text
    a_i in [a_i^-(r),a_i^+(r)],  i=1,...,5.
    ```
  - Common monic quartic WSPR numerator
    ```text
    c(s)=(s+1)^4=s^4+4s^3+6s^2+4s+1.
    ```
- Constraints:
  - The subcell is contained in the exact feasible local cell
    `0 <= r <= 1/10` certified in
    `routes/qe_endpoint_cell_search_1.md`.
  - Robust Hurwitz stability on the larger cell was certified there by exact
    Sturm checks on the four accepted Kharitonov vertices, together with the
    accepted Kharitonov stability reduction.
  - For a fixed Hurwitz denominator
    `a(s)=s^5+a1s^4+a2s^3+a3s^2+a4s+a5`, WSPR in the audited monic quartic
    chart is checked by strict positivity of `F_WSPR5(t)` on `t>=0`.
- Boundary cases:
  - `r=0` and `r=1/40` are included.
  - `t=0` is included through the constant coefficient.
  - `t=infinity` is included through the leading coefficient.
  - Since the denominator box is robustly Hurwitz, `|a(j omega)|^2>0` for all
    real `omega`, so the sign of the real part is the sign of the audited
    numerator polynomial.

This is a small exact local diagnostic, not a search over all fifth-order
robustly Hurwitz interval families.

## Exhaustiveness
- Argument:
  - The diagnostic covers every coefficient vector in the declared endpoint
    box for every `r` in `0 <= r <= 1/40`.
  - The audited even-frequency reduction `t=omega^2` covers every real
    frequency.
  - The exact coefficient lower-bound certificate proves
    ```text
    F_WSPR5(t) - (1/4)(1+t)^4 >= 0
    ```
    coefficientwise for all denominators in the box and all `0<=r<=1/40`.
    Since `(1+t)^4>0` for every `t>=0`, this certifies
    `F_WSPR5(t)>0` for all frequencies.
- Symmetry or quotient reductions:
  - Only the audited quotient `omega -> t=omega^2>=0` is used.
  - No sampled-frequency, floating root, SDP, LP, CAD, or solver-status
    evidence is used.
- Missing cases:
  - NONE inside the declared local endpoint box.
  - Endpoint boxes outside `0 <= r <= 1/40` are not covered.
  - No simultaneous WSPR-to-SPR lift is audited here.

## Evidence

### Audited WSPR Chart Used
For

```text
c(s)=s^4+x1s^3+x2s^2+x3s+x4
```

the audited monic quartic WSPR numerator for a fixed quintic denominator is

```text
F_WSPR5(t)
  = (a1 - x1) t^4
    + (x3 - a1 x2 + a2 x1 - a3) t^3
    + (a1 x4 - a2 x3 + a3 x2 - a4 x1 + a5) t^2
    + (-a3 x4 + a4 x3 - a5 x2) t
    + a5 x4.
```

Substituting `x1=4`, `x2=6`, `x3=4`, `x4=1` gives

```text
F_WSPR5(t)
  = A4 t^4 + A3 t^3 + A2 t^2 + A1 t + A0
```

with

```text
A4 = a1 - 4
A3 = 4 - 6a1 + 4a2 - a3
A2 = a1 - 4a2 + 6a3 - 4a4 + a5
A1 = -a3 + 4a4 - 6a5
A0 = a5.
```

### Exact Box Lower Bounds
Over
`a_i in [(1-r)c_i,(1+r)c_i]`, `c=(5,10,10,5,1)`, the affine coefficient
minima are attained at endpoints determined by coefficient signs:

| coefficient | exact lower bound on the box |
|---|---:|
| `A4` | `1 - 5r` |
| `A3` | `4 - 80r` |
| `A2` | `6 - 126r` |
| `A1` | `4 - 36r` |
| `A0` | `1 - r` |

At `0 <= r <= 1/40`, these give the exact endpoint lower bounds

```text
A4 >= 7/8
A3 >= 2
A2 >= 57/20
A1 >= 31/10
A0 >= 39/40.
```

### All-Frequency Strict Positivity Certificate
The coefficient vector of `(1/4)(1+t)^4` in powers `t^4,t^3,t^2,t,1` is

```text
1/4, 1, 3/2, 1, 1/4.
```

Subtracting these from the box lower bounds gives

```text
A4 - 1/4 >= 5/8
A3 - 1   >= 1
A2 - 3/2 >= 27/20
A1 - 1   >= 21/10
A0 - 1/4 >= 29/40.
```

Therefore, for every denominator in the declared endpoint box and every
`0<=r<=1/40`,

```text
F_WSPR5(t) - (1/4)(1+t)^4
```

has nonnegative coefficients as a polynomial in `t`. For every `t>=0`,

```text
F_WSPR5(t) >= (1/4)(1+t)^4 > 0.
```

This is an exact all-frequency WSPR certificate for the common monic quartic
`c(s)=(s+1)^4` on the declared local endpoint box.

### Reproducibility Notes
- Exact arithmetic used only Python standard-library `fractions.Fraction`.
- The replay consists of affine endpoint minimization and rational
  coefficient comparisons.
- No numerical optimization, sampled frequencies, floating root finding, CAD,
  SDP, LP, or external algebra package is used.
- The replay output and script are recorded in
  `logs/wspr_algorithm_failure_1.md`.

## Conclusion Mapping
- Computation result:
  - `WSPR_CERT_FOUND`.
  - The exact local endpoint box `0 <= r <= 1/40` near `(s+1)^5` admits the
    common monic quartic WSPR numerator `c(s)=(s+1)^4` for every denominator
    in the box.
- Mathematical claim supported:
  - The WSPR intersection is nonempty on this controlled local cell, with a
    uniform exact all-frequency margin
    `F_WSPR5(t) >= (1/4)(1+t)^4`.
  - This supports the viability of the WSPR encoding and shows that the
    WSPR-only intersection algorithm does not fail locally near the root-center
    cell.
- Remaining proof obligations:
  - This is not a proof of the universal fifth-order interval-family SPR
    target.
  - This is not a counterexample or obstruction.
  - WSPR is not terminal for the accepted target, whose numerator must be an
    exact `P^5` SPR numerator under Definition 11.1.
  - No audited simultaneous WSPR-to-SPR lift is supplied in this packet.
  - The still-open next proof obligation is either a universal WSPR-to-SPR
    bridge with exact finite-family perturbation bounds, a universal direct
    `P^5` SPR construction, or an exact no-common-`P^5` SPR obstruction for a
    robustly Hurwitz endpoint box.

## Recommendation
PASS_AUDIT for the declared local WSPR feasibility diagnostic. Continue with
NEEDS_MORE_EVIDENCE for the original accepted SPR target.

COMPUTATION_AUDITOR_DONE output=routes/wspr_algorithm_failure_1.md
