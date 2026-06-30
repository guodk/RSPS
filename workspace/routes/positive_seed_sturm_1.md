# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/routes/counterexample_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/qe_endpoint_cell_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_2.md`

No subagents were spawned. No proof text, `proof.tex`, or `STATUS.md` was
edited. The companion replay log is
`/home/gdk/data/RSPR/workspace/logs/positive_seed_sturm_1.md`.

## Finite Universe
- Parameters:
  - The endpoint box is the rationalized restart seed from
    `routes/counterexample_search_1.md`, interpreting each displayed decimal
    as an exact rational with denominator a power of `10`.
  - The lower endpoints are
    ```text
    l = (311222907/100000000,
         49246083/20000000,
         102265311/100000000,
         3887311/20000000,
         1328123/50000000).
    ```
  - The upper endpoints are
    ```text
    u = (86306369/25000000,
         18858479/4000000,
         14856869/6250000,
         6692011/12500000,
         1592933/50000000).
    ```
  - The four accepted Kharitonov vertices are
    ```text
    k1 = (l1,u2,u3,l4,l5)
    k2 = (u1,l2,l3,u4,u5)
    k3 = (u1,u2,l3,l4,u5)
    k4 = (l1,l2,u3,u4,l5).
    ```
  - The displayed rounded numerator is certified exactly as
    ```text
    b(s) = s^5
           + (8205601/2500000) s^4
           + (358845641/100000000) s^3
           + (169990121/100000000) s^2
           + (9127523/25000000) s
           + 178801/12500000.
    ```
- Constraints:
  - For each vertex
    `a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`, Hurwitz stability is checked by
    the fifth-order determinants from `routes/computation_spr5_encoding_1.md`.
  - For each Hurwitz vertex, strict SPR of `b/a` is checked by substituting
    the exact coefficients into the audited polynomial
    ```text
    F_SPR5(t)
      = b0 t^5
        + (a1 b1 - a2 b0 - b2) t^4
        + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
        + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
        + (-a3 b5 + a4 b4 - a5 b3) t
        + a5 b5.
    ```
  - The exact positivity target is `F_SPR5(t)>0` for every `t>=0`.
- Boundary cases:
  - `t=0` is included by checking the exact constant coefficient
    `a5 b5>0`.
  - `t=infinity` is included by the exact leading coefficient `b0=1>0`.
  - Since each vertex passes the exact Hurwitz determinant checks, the
    denominator has no imaginary-axis zero; hence the sign of the real part is
    the sign of `F_SPR5(t)`.

## Exhaustiveness
- Argument:
  - The finite part is exactly the four accepted vertices listed above.
  - For each vertex, all frequencies are covered by the audited reduction
    `t=omega^2`, so `omega in R` becomes `t in [0,infty)`.
  - For each substituted quintic `F_i(t)`, an exact Sturm sequence over `Q[t]`
    was computed. In every case the Sturm chain ended in a nonzero constant,
    `F_i(0)>0`, and the sign-variation difference between `0` and `+infty`
    was zero. Therefore there are no positive real roots.
  - A continuous polynomial with `F_i(0)>0` and no root on `(0,infty)` is
    strictly positive on `[0,infty)`.
- Symmetry or quotient reductions:
  - Only the audited even-frequency quotient `omega -> t=omega^2` is used.
  - No WSPR chart, sampled-frequency inference, numerical root location, SDP,
    LP, CAD, or floating-point margin is used.
- Missing cases:
  - NONE for the four displayed rational vertices and the displayed rational
    numerator.
  - This computation does not cover all fifth-order robustly Hurwitz interval
    families.

## Evidence

### Exact Hurwitz Determinant Checks
The replay log gives the exact rational value of every determinant. The table
below records the exact-sign check and a decimal image for scale.

| vertex | Delta1 | Delta2 | Delta3 | Delta4 | Delta5 |
|---|---:|---:|---:|---:|---:|
| `k1` | `+` 3.11222907 | `+` 12.295877599946 | `+` 27.428568454592 | `+` 3.806695033972 | `+` 0.10111518457208 |
| `k2` | `+` 3.45225476 | `+` 7.4778481124053 | `+` 1.3767641818923 | `+` 0.20832684362415 | `+` 0.006637014079895 |
| `k3` | `+` 3.45225476 | `+` 15.253415363528 | `+` 13.392476014341 | `+` 0.33231275956956 | `+` 0.010587039220788 |
| `k4` | `+` 3.11222907 | `+` 5.2861555148116 | `+` 7.4628943524346 | `+` 3.6931533456212 | `+` 0.09809923801693 |

Thus all four accepted vertices are Hurwitz stable by the fifth-order
determinant checklist.

### Substituted SPR Polynomials
For the exact displayed numerator, the coefficients of each `F_i(t)` in
descending powers `t^5,t^4,...,t^0` are:

```text
k1:
  1,
  478001956902107/250000000000000,
  10962453667051767/2500000000000000,
  701500470144393/400000000000000,
  -40963658046769/5000000000000000,
  237469720523/625000000000000

k2:
  1,
  330023092772769/62500000000000,
  5112475138571979/10000000000000000,
  -9277503236755109/10000000000000000,
  633380316196711/5000000000000000,
  284818013333/625000000000000

k3:
  1,
  189253367772769/62500000000000,
  82525885360201939/10000000000000000,
  -329016214779561/625000000000000,
  10891772703193/5000000000000000,
  284818013333/625000000000000

k4:
  1,
  1041080856902107/250000000000000,
  -8390898888355723/2500000000000000,
  3381066988331923/2500000000000000,
  581524885446749/5000000000000000,
  237469720523/625000000000000
```

Some middle coefficients are negative, so coefficient positivity is not used.
The all-frequency certificate is the exact Sturm root count below.

### Sturm Root Counts
Signs are listed for the exact Sturm sequence of each `F_i`, with zeros
omitted in the variation count. The endpoint `0` is not a root because
`F_i(0)>0` in every row.

| vertex | `F_i(0)` | degrees in Sturm chain | signs at `0` | `V(0)` | signs at `+infty` | `V(+infty)` | roots in `(0,infty)` |
|---|---:|---|---|---:|---|---:|---:|
| `k1` | `237469720523/625000000000000` | `5,4,3,2,1,0` | `+,-,-,+,+,+` | 2 | `+,+,-,-,-,+` | 2 | 0 |
| `k2` | `284818013333/625000000000000` | `5,4,3,2,1,0` | `+,+,+,-,-,-` | 1 | `+,+,+,+,+,-` | 1 | 0 |
| `k3` | `284818013333/625000000000000` | `5,4,3,2,1,0` | `+,+,-,+,+,+` | 2 | `+,+,-,-,-,+` | 2 | 0 |
| `k4` | `237469720523/625000000000000` | `5,4,3,2,1,0` | `+,+,+,-,-,-` | 1 | `+,+,+,-,-,-` | 1 | 0 |

Since the leading coefficient is `1` and each `F_i(0)>0`, zero positive roots
certifies `F_i(t)>0` for every `t>=0`.

### Reproducibility Notes
- Exact arithmetic used Python standard-library `fractions.Fraction`.
- The replay code performs rational polynomial differentiation, exact
  Euclidean division, and Sturm sign-variation counts.
- No numerical optimizer, floating root finder, sampled-frequency grid, CAD,
  LP, SDP, or external algebra package is used.
- The displayed rounded numerator already passed exact certification, so no
  rational adjustment was attempted.

## Conclusion Mapping
- Computation result: `SEED_CERT_FOUND`.
- Mathematical claim supported:
  - The rationalized restart seed endpoint box has four accepted Kharitonov
    vertices passing exact fifth-order Hurwitz determinant checks.
  - The displayed rounded numerator, interpreted exactly as the rational
    polynomial above, gives `F_SPR5(t)>0` on `[0,infty)` for all four vertices.
  - Therefore the seed is an exact positive four-vertex SPR certificate for
    this particular endpoint box.
- Remaining proof obligations:
  - This is a non-terminal positive example. It is not the universal
    fifth-order proof and does not settle the open target.
  - If this seed is used as an interval-family example rather than a
    four-vertex certificate, the accepted fixed-numerator Kharitonov
    vertex-to-interval SPR bridge remains a source/verifier obligation.
  - The original problem still requires either a universal proof or a verified
    counterexample/obstruction under the accepted reading.

## Recommendation
PASS_AUDIT for this exact seed certificate. This pass is non-terminal for the
original universal fifth-order target, which remains open.

COMPUTATION_AUDITOR_DONE output=routes/positive_seed_sturm_1.md
