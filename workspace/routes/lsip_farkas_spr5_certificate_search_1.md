# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_4.md`
- `/home/gdk/data/RSPR/workspace/routes/source_theorem_lsip_farkas_spr5_1.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/routes/direct_spr_farkas_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/direct_spr_exact_lp_or_qe_2.md`
- `/home/gdk/data/RSPR/workspace/routes/counterexample_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/brainstorm_after_recovery_obstruction_1.md`
- Companion activity log: `/home/gdk/data/RSPR/workspace/logs/lsip_farkas_spr5_certificate_search_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical
decomposition, or `STATUS.md` file was edited.

## Finite Universe
- Parameters:
  - Rational endpoint boxes
    `a_i^- <= a_i^+`, `i=1,...,5`, for monic quintic interval families.
  - Accepted Kharitonov vertices:
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator chart
    `b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`.
  - Frequency variable `t=omega^2 >= 0`.
- Constraints:
  - Robust Hurwitz stability was checked on the four accepted vertices using
    the exact quintic Hurwitz determinants from
    `routes/computation_spr5_encoding_1.md`.
  - The row at vertex `a=(a1,...,a5)` and frequency `t` is
    ```text
    q_a(t)+v_a(t).(b1,b2,b3,b4,b5)>0,

    q_a(t)=t^5-a2 t^4+a4 t^3,
    v1=a1 t^4-a3 t^3+a5 t^2,
    v2=-t^4+a2 t^3-a4 t^2,
    v3=-a1 t^3+a3 t^2-a5 t,
    v4=t^3-a2 t^2+a4 t,
    v5=a1 t^2-a3 t+a5.
    ```
  - The certificate target was a finite nonnegative support with
    ```text
    sum lambda_j v_{i_j}(t_j)=0 in Q^5,
    sum lambda_j q_{i_j}(t_j)<=0,
    lambda_j>=0, not all zero.
    ```
  - The primary search used support size `6`, matching the usable `d+1`
    finite-support bound in `routes/source_theorem_lsip_farkas_spr5_1.md`.
    The `7`-support fallback was not separately decisive: on any finite
    rational row set with normalized total mass, an LP extreme certificate has
    support at most six if a certificate exists on that row set.
- Boundary cases:
  - `t=0` was included in all base grids.
  - The endpoint `t=infinity` was handled by the normalized chart `b0=1`;
    the compactified row has `v=0` and positive constant `1`, so it cannot be
    needed in a nonpositive dual obstruction.
  - The scaling bridge is the audited one: strict `SPR5` forces `b0>0`, and
    positive scaling normalizes to `b0=1`.
  - WSPR, lower-order `b0=0`, sampled solver infeasibility, common-`P` KYP
    failure, pairwise failure, and row limits were not used as terminal
    evidence.

## Exhaustiveness
- Argument:
  - For each fixed rational endpoint box and finite rational row set, a
    six-row certificate was checked by solving the exact `6 x 6` rational
    system
    ```text
    [1;v(row_j)] lambda = (1,0,0,0,0,0).
    ```
    Nonnegative exact `lambda` with exact `q`-sum `<=0` would be a replayable
    LSIP/Farkas obstruction for the selected rows.
  - A floating simplex and randomized floating support tests were used only as
    search guides. Every possible candidate from them was replayed with exact
    rational Gaussian elimination before acceptance. No exact candidate
    survived.
  - Direct enumeration was exact for seven reduced row sets: all
    `C(28,6)=376740` six-row supports per row set were checked.
- Symmetry or quotient reductions:
  - Only the audited even-frequency reduction `omega -> t=omega^2` was used.
  - No interval-to-vertex proof was authored here; the accepted Kharitonov
    pattern was used only as branch input.
- Missing cases:
  - The search was not exhaustive over all rational endpoint boxes, all
    rational frequencies, or algebraic frequencies.
  - No CAD/QE, Positivstellensatz, exact SOS dual, or exact all-frequency LP
    dual was produced.
  - Therefore this is a non-terminal search packet, not a proof of common
    `SPR5` existence and not a verified obstruction.

## Evidence
- Scripts/tables:
  - Commands were run from `/home/gdk/data/RSPR/workspace` as
    `uv run python -B -u -`.
  - Exact arithmetic used Python standard-library `fractions.Fraction`.
  - Local module check found no `sympy`, `numpy`, `scipy`, `sageall`, `cvxpy`,
    `pulp`, `z3`, or `pycddlib`.
  - Durable details are in
    `logs/lsip_farkas_spr5_certificate_search_1.md`.
- Search 1, root-informed finite-row LP guide:
  - Tested 280 exact rational endpoint boxes, of which 278 passed exact
    Kharitonov Hurwitz checks.
  - Boxes included the three direct-random stress boxes, the rational restart
    seed from `routes/counterexample_search_1.md`, 56 structured real-root
    coefficient boxes, and 220 random widened real-root boxes.
  - Row sets used the rational base grid
    `{0,1/100,1/50,1/20,1/10,1/5,1/3,1/2,2/3,1,3/2,2,3,5,10,20,50}`
    plus rational approximations to roots and midpoints of each vertex's
    `O(t)=t^2-a2 t+a4` and `E(t)=a1 t^2-a3 t+a5`.
  - No exact dual certificate was produced.
- Search 2, direct exhaustive six-support enumeration:
  - Reduced row set per box: at most seven rows per vertex, prioritizing
    `q<=0` rows and including `t=0`, grid rows, and rationalized `E/O`
    root-derived rows.
  - Exhausted seven robust boxes:
    `stress1`, `stress2`, `stress3`, `restart`, `enum_rand0`,
    `enum_rand1`, and `enum_rand2`.
  - Supports checked:
    ```text
    7 * C(28,6) = 2637180
    ```
  - Result: no exact nonnegative six-row multiplier set with nonpositive
    constant was found.
- Search 3, broad randomized support scan:
  - Generated 304 exact robust boxes: the four prior boxes above plus 300
    random widened real-root boxes.
  - Used the same base grid and rationalized `E/O` root-derived frequencies,
    giving about 106 to 108 rows per box.
  - Checked 230000 randomized six-row supports, biased so half the trials
    included at least one `q<=0` row.
  - Result: no exact rational replay candidate was found.

### Representative Robust Hurwitz Checks

The following boxes were used as representative exact robust boxes in the
support scans. In each table row, `Delta1,...,Delta5` are the exact quintic
Hurwitz determinants for the accepted Kharitonov vertex.

Stress 1:
```text
l=(331/100,1241/100,1583/100,487/50,479/100)
u=(47/10,841/50,949/50,1797/100,383/50)
k1 dets=(331/100,183471/5000,302799201/500000,1200640662/390625,287553438549/19531250)
k2 dets=(47/10,42497/1000,31177221/100000,4302073271/2000000,1647694062793/100000000)
k3 dets=(47/10,7903/125,20542033/25000,37325977/250000,14295849191/12500000)
k4 dets=(331/100,220971/10000,238376741/1000000,2525047411/781250,1209497709869/78125000)
```

Stress 2:
```text
l=(1369/100,372/25,639/50,657/100,29/100)
u=(1459/100,1717/100,1333/100,1143/100,63/100)
k1 dets=(1369/100,2217273/10000,27004238/15625,205533894127/20000000,5960482929683/2000000000)
k2 dets=(1459/100,255399/1250,187308693/1000000,33023268351/100000000,2080465906113/10000000000)
k3 dets=(1459/100,2377303/10000,1648841517/1000000,208033222689/25000000,13106093029407/2500000000)
k4 dets=(1369/100,475943/2500,399532153/1000000,75808619167/20000000,2198449955843/2000000000)
```

Stress 3:
```text
l=(589/100,357/20,1157/100,543/50,7/5)
u=(139/20,484/25,1699/100,477/25,89/25)
k1 dets=(589/100,242601/2500,128020619/100000,56802238909/5000000,397615672363/25000000)
k2 dets=(139/20,8999/80,16184427/40000,257811191/250000,22945195999/6250000)
k3 dets=(139/20,61491/500,92307859/100000,9022708981/5000000,803021099309/125000000)
k4 dets=(589/100,176293/2000,843929767/1000000,43921164373/3125000,307448150611/15625000)
```

Restart seed from `routes/counterexample_search_1.md`:
```text
l=(311222907/100000000,49246083/20000000,102265311/100000000,3887311/20000000,1328123/50000000)
u=(86306369/25000000,18858479/4000000,14856869/6250000,6692011/12500000,1592933/50000000)
minimum determinant over all accepted vertices =
4148133799934394398984851178961726051/625000000000000000000000000000000000000 > 0
```

### Positive Diagnostics

The three direct-random stress boxes are not obstruction candidates. The prior
exact LP/QE route recorded exact common normalized `SPR5` numerators and
Sturm root-count certificates for them:

```text
stress1 b=(1,392241833/100000000,2121266479/100000000,
           652623211/25000000,1926796399/100000000,29159357/4000000)
stress2 b=(1,278643777/12500000,561175561/20000000,
           793954173/25000000,402562633/25000000,136315481/20000000)
stress3 b=(1,842116653/100000000,1689240909/50000000,
           4505596109/100000000,1429621907/50000000,178106231/25000000)
```

For each listed numerator, the four substituted `F_{k_i}(t)` polynomials had
positive value at `t=0` and exact Sturm root count zero on `(0,infty)`, as
recorded in `logs/direct_spr_exact_lp_or_qe_2.md`. These are positive
diagnostics only; they do not prove the universal target.

## Conclusion Mapping
- Computation result:
  - `NO_LSIP_FARKAS_CERT`.
  - No exact endpoint box plus finite-support LSIP/Farkas dual certificate was
    found.
  - No proposed endpoint box is certified as a target obstruction.
- Mathematical claim supported:
  - The computation supports only a restartable negative search statement:
    the declared rational endpoint-box families and rational finite-support
    row sets did not yield the requested exact multiplier certificate.
  - The representative endpoint boxes listed above are exactly robustly
    Hurwitz stable under the accepted Kharitonov pattern.
- Remaining proof obligations:
  - A terminal obstruction still needs one explicit rational or algebraic
    endpoint box, exact robust Hurwitz certificate, and exact finite-support
    nonnegative multipliers canceling all five numerator variables with
    nonpositive constant.
  - If finite-frequency search continues, use a certificate-producing exact
    LP/polyhedral implementation or a targeted algebraic-frequency circuit
    construction. Floating LP infeasibility, row limits, and sampled grids
    remain non-terminal.
  - Since no exact obstruction was found, this packet should not go to
    proof-review or Verifier as target-preserving terminal evidence.

## Recommendation
NEEDS_MORE_EVIDENCE.

Next owner/action: pop the queued obstruction alternatives from
`routes/brainstorm_after_recovery_obstruction_1.md` or continue Computation
Auditor work with a stronger exact certificate engine, such as an exact
polyhedral LP dual, algebraic-frequency HB sign-circuit search, or
Markov-Lukacs/SOS dual identity search.

COMPUTATION_AUDITOR_DONE output=routes/lsip_farkas_spr5_certificate_search_1.md
