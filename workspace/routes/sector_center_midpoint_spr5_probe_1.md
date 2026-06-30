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
- `routes/positive_basis_spr5_constructor_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical lemma
DAG, or `STATUS.md` was edited. The companion activity log is
`logs/sector_center_midpoint_spr5_probe_1.md`.

## Finite Universe
- Parameters:
  - Rational endpoint boxes `l_i <= a_i <= u_i`, `i=1,...,5`.
  - Four accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator
    `b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`.
  - Frequency variable `t=omega^2 >= 0`.
- Constraints:
  - For each vertex `a`, the exact SPR test is the audited polynomial
    ```text
    F_a,b(t)
      = b0 t^5
        + (a1 b1 - a2 b0 - b2)t^4
        + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
        + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
        + (-a3 b5 + a4 b4 - a5 b3)t
        + a5 b5.
    ```
  - A deterministic center rule is accepted for this audit only after it gives
    exact rational numerator coefficients from the interval endpoints.
  - A rule passes one stress box only if exact Sturm root counts show
    `F_{k_i,b}(t)>0` on `[0,infty)` for all four vertices.
  - A rule is refuted on a stress box by one exact rational vertex-frequency
    witness `F_{k_i,b}(t0)<0`.
- Boundary cases:
  - `t=0` is included; all tested rules with positive constant coefficient
    have `F(0)=a5 b5>0`.
  - `t=infty` is included by the normalized leading coefficient `b0=1`.
  - WSPR or `b0=0` evidence was not used.

The three stress boxes are the exact rational robustly Hurwitz boxes recorded
in `routes/direct_spr_exact_lp_or_qe_2.md`.

## Exhaustiveness
- Argument:
  - For each stress box, exact fifth-order Hurwitz determinants were replayed
    on the four Kharitonov vertices and were positive.
  - Each declared center rule was converted to exact rational numerator
    coefficients and then substituted into every vertex polynomial
    `F_{k_i,b}(t)`.
  - When a rule failed, the failure table below gives an exact rational
    `t0 >= 0` with `F_{k_i,b}(t0)<0`; this refutes that rule without relying
    on sampling or floating signs.
  - When checking for possible passes during the search, exact Sturm sequences
    were used over `Q[t]`.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` was used.
- Missing cases:
  - This is not an exhaustive search over all possible sector-center rules.
  - No continuum parameter proof was attempted for all width-correction
    factors.
  - No Chebyshev center involving algebraic roots or frequency-dependent
    centers was accepted, because it was not converted to exact endpoint
    numerator coefficients and exact all-frequency certificates.
  - No universal construction rule or obstruction to the original target was
    produced.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` via
    `uv run python -B -u -`.
  - Polynomial division, Sturm sequences, Hurwitz determinants, and evaluations
    were implemented over `Q`; `sympy` was not available in the local `uv`
    environment.
  - Detailed endpoints, Hurwitz determinant signs, and replay table are in
    `logs/sector_center_midpoint_spr5_probe_1.md`.

### Declared Center Rules
Let
```text
m_j=(l_j+u_j)/2,  w_j=(u_j-l_j)/2.
```
The audit tested the following exact deterministic rules.

1. Coefficient midpoint:
   ```text
   b=(1,m1,m2,m3,m4,m5).
   ```
2. Coefficient width drifts:
   ```text
   b=(1,m1+lambda w1,...,m5+lambda w5),
   lambda in {1/2,1,-1/2,-1}.
   ```
3. Frequency-rectangle radius drifts:
   write
   ```text
   E_c=m1 t^2-m3 t+m5,  R_E=w1 t^2+w3 t+w5,
   O_c=t^2-m2 t+m4,    R_O=w2 t+w4.
   ```
   The tested rules were `B_e=E_c +/- lambda R_E`,
   `B_o=O_c +/- lambda R_O`, with matched signs and
   `lambda in {1/4,1/2,1,2}`. In coefficient form this is
   ```text
   b=(1,m1 +/- lambda w1,
        m2 -/+ lambda w2,
        m3 -/+ lambda w3,
        m4 +/- lambda w4,
        m5 +/- lambda w5).
   ```
4. Binomial sector-scale corrections suggested by the successful one-pole
   witnesses in `routes/positive_basis_spr5_constructor_1.md`:
   ```text
   b(s)=(s+rho)^5.
   ```
   From the midpoint coefficients the exact adjacent binomial scale estimates
   were
   ```text
   rho1=m1/5, rho2=m2/(2m1), rho3=m3/m2,
   rho4=2m4/m3, rho5=5m5/m4.
   ```
   The tested deterministic rules used each `rho_j`, the median of the five
   `rho_j`, and the midrange `(min rho_j+max rho_j)/2`.

### Exact Rule Refutations

Each row lists the first exact failure found after checking all four vertices
for the rule on the named robustly Hurwitz stress box.

| rule | stress box | vertex | exact `t0` | exact negative value |
|---|---|---:|---:|---:|
| coefficient midpoint | `stress1` | `k3` | `13/20` | `-66097001/320000000` |
| coefficient midpoint | `stress2` | `k2` | `4/5` | `-142753/781250` |
| coefficient midpoint | `stress3` | `k2` | `1` | `-693/4000` |
| coefficient width drift `lambda=1/2` | `stress1` | `k3` | `4/5` | `-394491/2500000` |
| coefficient width drift `lambda=-1/2` | `stress2` | `k2` | `4/5` | `-3159273/12500000` |
| coefficient width drift `lambda=1` | `stress1` | `k3` | `4/5` | `-1146571/312500` |
| coefficient width drift `lambda=-1` | `stress2` | `k2` | `4/5` | `-2017249/6250000` |
| phasor radius drift `+1/4` | `stress1` | `k3` | `4/5` | `-9150433/5000000` |
| phasor radius drift `-1/4` | `stress2` | `k2` | `4/5` | `-6258781/25000000` |
| phasor radius drift `+1/2` | `stress1` | `k3` | `1` | `-88117/40000` |
| phasor radius drift `-1/2` | `stress2` | `k2` | `4/5` | `-3974733/12500000` |
| phasor radius drift `+1` | `stress1` | `k1` | `1` | `-1332/625` |
| phasor radius drift `-1` | `stress1` | `k2` | `1` | `-1332/625` |
| phasor radius drift `+2` | `stress1` | `k1` | `1` | `-50542/625` |
| phasor radius drift `-2` | `stress1` | `k2` | `1` | `-614681/20000` |
| binomial `rho1=m1/5` | `stress1` | `k2` | `1` | `-1923526177692908347/100000000000000000` |
| binomial `rho2=m2/(2m1)` | `stress1` | `k3` | `1` | `-33391242298121869217/1055146004492803200` |
| binomial `rho3=m3/m2` | `stress1` | `k3` | `1/2` | `-28259738337723403251/17070021329506467440` |
| binomial `rho4=2m4/m3` | `stress1` | `k3` | `7/10` | `-4587248219918855807881/15972398540645043781250` |
| binomial `rho5=5m5/m4` | `stress1` | `k2` | `4` | `-4601748580695158580169/8168694105191142550` |
| binomial median scale | `stress1` | `k3` | `7/10` | `-4587248219918855807881/15972398540645043781250` |
| binomial midrange scale | `stress2` | `k1` | `1` | `-75856240698233386463/1153300781250000000` |

The exact one-pole witnesses found previously, for example
`rho=3/2`, `87/100`, and `69/50` on the three stress boxes, remain valid local
positive certificates. They were found by search, not by a repeatable
frequency-sector center rule from endpoint data, and so do not give a Sketcher
handoff.

## Conclusion Mapping
- Computation result:
  - `SECTOR_CENTER_RULE_REFUTED`.
  - The coefficient midpoint, tested weighted/width-corrected centers,
    phasor-rectangle radius centers, and exact binomial sector-scale center
    rules above are all exactly refuted on robustly Hurwitz stress boxes.
  - No exact repeatable sector/center rule suitable for Sketcher handoff was
    found.
- Mathematical claim supported:
  - These deterministic center rules cannot be used as a universal
    construction of the common exact-order-five numerator.
  - This does not refute the original target. The stress boxes already have
    exact common `P^5` SPR witnesses from other searches.
- Remaining proof obligations:
  - A positive route still needs an endpoint-defined or cellwise rule with
    exact `F_{k_i,b}(t)>0` certificates for all four vertices.
  - A negative route still needs one robustly Hurwitz interval family plus an
    exact no-common-`P^5` SPR certificate.
  - The fixed-numerator Kharitonov vertex-to-interval SPR bridge remains a
    source obligation before any terminal interval-family proof use.

## Recommendation
ROUTE_REPAIR_NEEDED for the declared frequency-sector center numerator branch.
Do not hand this branch to Sketcher. If continued, it should abandon naive
center rules and instead formulate a precise endpoint-defined one-pole or
two-quadratic anchor rule with exact cell certificates.

COMPUTATION_AUDITOR_DONE output=routes/sector_center_midpoint_spr5_probe_1.md
