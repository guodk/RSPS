# Counterexample / Obstruction Search

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/counterexample_hunter.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/sketch/initial_plan.md`
- `/home/gdk/data/RSPR/workspace/routes/synthesis_1.md`
- `/home/gdk/data/RSPR/workspace/routes/brainstorm_obstruction_1.md`
- `/home/gdk/data/RSPR/workspace/routes/source_theorem_packet_1.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/sources/design_of_robust_strictly_positive_real_transfer_functions.md`

No local `memory.md` was present under `/home/gdk/data/RSPR/workspace`.

## Accepted Reading Used
- Definitions:
  - Target family:
    `K={s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 : ai in [ai-,ai+]}`.
  - Robustly Hurwitz stable means every member of `K` is Hurwitz stable; under the accepted Kharitonov reading this is checked on the four Kharitonov vertices.
  - SPR means source Definition 11.1: for denominator order 5, `b(s) in P^5`, `a(s) in H^5`, and `Re(b(j omega)/a(j omega))>0` for every real `omega`.
  - WSPR means source Definition 11.2 with a fourth-order numerator; WSPR is not the terminal target.
- Conventions:
  - Fixed numerator means one real polynomial `b(s)` independent of the selected denominator in `K`.
  - Accepted quintic Kharitonov vertices for endpoints `li=ai-`, `ui=ai+` are
    ```text
    k1 = s^5+l1 s^4+u2 s^3+u3 s^2+l4 s+l5
    k2 = s^5+u1 s^4+l2 s^3+l3 s^2+u4 s+u5
    k3 = s^5+u1 s^4+u2 s^3+l3 s^2+l4 s+u5
    k4 = s^5+l1 s^4+l2 s^3+u3 s^2+u4 s+l5
    ```
  - Source Lemma 11.4 is the intended bridge from fixed numerator on the four vertices to fixed numerator on all of `K`; terminal use still needs the source-theorem audit already flagged in the target contract.
- Ambiguity remaining: YES.
  - The accepted reading treats `P^5` as exact fifth order and imposes no monicity on `b`. A terminal obstruction should still point to the Definition 11.1 audit packet or obtain a Definition Auditor signoff if this convention is challenged.
  - The fifth-order vertex sign pattern is accepted provisionally from `sketch/target_contract.md` and `routes/source_theorem_packet_1.md`.

## Target Attacked
This branch attacks the negative terminal route for the accepted fifth-order target:

```text
Find explicit real endpoints ai- <= ai+ such that K is robustly Hurwitz stable,
but no single real quintic b(s) in P^5 makes b(s)/a(s) SPR for every a(s) in K.
```

Using the fixed-numerator vertex reduction, the terminal obstruction would be:

```text
four accepted Kharitonov vertices are Hurwitz stable, and
there is no common real P^5 numerator b(s) that is SPR for all four vertices.
```

This is terminal-capable only for empty common SPR, not empty common WSPR. Empty WSPR intersection would show failure of a fourth-order numerator chart or a source design procedure, but the target allows exact fifth-order `P^5` numerators. The computation sidecar explicitly marks WSPR infeasibility as non-terminal unless an audited theorem upgrades it to SPR infeasibility.

## SPR5 Encoding and Scaling Audit
For a vertex

```text
a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5
```

and a general quintic numerator

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
```

the computation audit gives

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

For a Hurwitz vertex, `b/a` is SPR exactly when `F_SPR5(t)>0` for every `t>=0`.

Normalization used in the numerical search:
- Strict SPR forces `b0>0`, because the leading term of `F_SPR5(t)` is `b0 t^5`.
- Multiplying `b` by a positive scalar preserves the strict SPR inequalities.
- Therefore the search chart `b0=1` is justified for exact `P^5` SPR obstruction search.
- This chart does not cover `b0=0`; under the accepted reading `b0=0` is not an exact `P^5` numerator and belongs to lower-order or WSPR-like evidence.

Unresolved normalization issue:
- No monic condition on `b` is allowed in a terminal obstruction. The only normalization currently justified is positive scaling to `b0=1`.
- If a future route changes the definition from exact order to degree at most 5, then `b0=0` would need a separate Definition Auditor and Computation Auditor treatment. This branch did not use that altered reading.

## Robust Hurwitz Checklist
For a vertex

```text
h(s)=s^5+alpha1 s^4+alpha2 s^3+alpha3 s^2+alpha4 s+alpha5,
```

the computation sidecar gives the fifth-order Hurwitz determinant checklist:

```text
Delta1 = alpha1
Delta2 = alpha1 alpha2 - alpha3
Delta3 = alpha1 alpha2 alpha3 - alpha1^2 alpha4 - alpha3^2 + alpha1 alpha5
Delta4 = alpha1 alpha2 alpha3 alpha4
         - alpha1 alpha2^2 alpha5
         + alpha2 alpha3 alpha5
         - alpha1^2 alpha4^2
         - alpha3^2 alpha4
         + 2 alpha1 alpha4 alpha5
         - alpha5^2
Delta5 = alpha5 Delta4
```

A rational or algebraic candidate must certify `Delta1,...,Delta5>0` for all four accepted vertices.

## Search Setup
The implemented numerical search used:
- Variables `b1,...,b5` in the normalized chart `b0=1`.
- Constraints `F_i(t;1,b1,...,b5)>0` for each of the four vertices and sampled `t>=0`.
- Sample grid: `t=0`, logarithmic points `10^(k/6)` for `-36<=k<=36`, and linear points `0.1,0.2,...,3.0`.
- Candidate generation:
  - structured root boxes from centers with roots `[1,1,1,1,1]`, `[0.3,0.7,1.2,2.4,4.0]`, `[0.2,0.25,1.5,3.5,5.0]`, and `[0.5,0.55,0.6,4,4.5]`;
  - four endpoint-width patterns emphasizing alternating coefficient stress;
  - 40 random stable root-box centers, each widened by binary search to near the Kharitonov stability boundary.
- Optimization:
  - finite-grid nonsmooth ascent from the average denominator, each vertex denominator, and two scaled/shifted starts;
  - continuous diagnostic check by numerical critical-point search for the resulting quintic `F_i(t)`.
- Tools:
  - `uv run python -B -u -` with only Python standard library arithmetic and complex root iteration;
  - no external LP, SDP, CAD, SOS, or Sturm package was available in the local `uv` environment.

This setup can find numerical witnesses or near misses. It cannot certify all-frequency infeasibility.

## Candidates

### Candidate 1: none
- Object or obstruction: no rational or algebraic interval family was found for which the common `P^5` SPR feasibility problem appeared empty.
- Hypotheses audit: no proposed obstruction object passed to exact certification.
- Claimed conclusion failure: none.
- Boundary/degenerate dependence: none.
- Confidence: low for obstruction existence from this branch.
- Required verifier audit: not applicable until a concrete exact candidate and no-common-SPR certificate exist.

## Restart Seed: Lowest-Margin Non-Obstruction Trial
This rationalized numerical seed is included only for restartability. It is not a counterexample candidate because the numerical search found a common sampled SPR numerator with positive sampled margins.

Endpoint box, interpreting displayed decimals as exact rationals:

```text
l = (3.11222907, 2.46230415, 1.02265311, 0.19436555, 0.02656246)
u = (3.45225476, 4.71461975, 2.37709904, 0.53536088, 0.03185866)
```

Four vertices:

```text
k1 = s^5 + 3.11222907 s^4 + 4.71461975 s^3 + 2.37709904 s^2 + 0.19436555 s + 0.02656246
k2 = s^5 + 3.45225476 s^4 + 2.46230415 s^3 + 1.02265311 s^2 + 0.53536088 s + 0.03185866
k3 = s^5 + 3.45225476 s^4 + 4.71461975 s^3 + 1.02265311 s^2 + 0.19436555 s + 0.03185866
k4 = s^5 + 3.11222907 s^4 + 2.46230415 s^3 + 2.37709904 s^2 + 0.53536088 s + 0.02656246
```

Exact-rational Hurwitz determinant signs were checked after rationalizing the decimals. Decimal values:

```text
        Delta1      Delta2       Delta3       Delta4       Delta5
k1   3.11222907  12.29587760  27.42856845  3.80669503  0.10111518
k2   3.45225476   7.47784811   1.37676418  0.20832684  0.00663701
k3   3.45225476  15.25341536  13.39247601  0.33231276  0.01058704
k4   3.11222907   5.28615551   7.46289435  3.69315335  0.09809924
```

Numerical normalized numerator found on the sample grid:

```text
b(s) = s^5
       + 3.28224040 s^4
       + 3.58845641 s^3
       + 1.69990121 s^2
       + 0.36510092 s
       + 0.01430408.
```

Numerical diagnostic minima of `F_i(t)` at critical points:

```text
k1: min approx 0.00037044 at t approx 0.00231564
k2: min approx 0.00045571 at t = 0
k3: min approx 0.00023647 at t approx 0.03952324
k4: min approx 0.00037995 at t = 0
```

This seed is useful for exact feasibility certification practice, not for obstruction. A Computation Auditor could rationalize the displayed `b`, then try Sturm or Markov-Lukacs certificates for all four `F_i(t)`.

## No-Common-SPR Evidence

### Exact or Certified
NONE.

No exact finite-frequency Motzkin/Farkas contradiction, CAD/QE cover, or Positivstellensatz/SOS infeasibility certificate was found. No exact Sturm or SOS positivity certificate was produced for any candidate numerator either.

### Numerical or Heuristic
- 72 robustly stable near-boundary endpoint boxes were checked on the finite grid described above.
- No finite-grid common-SPR infeasibility candidate was found.
- The lowest sampled margin among successful finite-grid searches was approximately `2.621979198583725e-4`.
- Several optimized sampled-grid numerators failed the subsequent numerical all-frequency diagnostic, showing that the finite grid can miss negative valleys. These failures are not no-common-SPR evidence; they only show that sampled-frequency success is not enough.
- No WSPR search result was used as terminal evidence. Empty WSPR remains non-terminal.

## No-Go or Risk Notes
- Empty common WSPR is not a counterexample to the accepted target.
- Monic-only infeasibility is not enough; the valid chart is `b0=1` only after proving strict SPR forces `b0>0` and positive scaling preserves SPR.
- Sampled-frequency infeasibility would be terminal only if converted into an exact finite-frequency Motzkin/Farkas contradiction with rational or algebraic multipliers.
- Floating minima, floating root locations, and floating Hurwitz margins are not verification.
- Source Lemma 11.4 and the fifth-order vertex pattern remain bridge obligations before a four-vertex obstruction becomes a full interval-family obstruction.

## Restartable Search Portfolio
1. Continue direct SPR finite-frequency obstruction search with exact rational data.
   - Owner/action: Computation Auditor.
   - Use `F_SPR5(t)` with `b0=1`.
   - Search exact sample points `t_m in Q_{\ge 0}` and rational endpoint boxes.
   - Try to produce nonnegative rational multipliers cancelling `b1,...,b5` and leaving constant `<=0`.

2. Certify or reject the lowest-margin restart seed.
   - Owner/action: Computation Auditor.
   - First try exact feasibility: rationalize the displayed numerator and certify each `F_i(t)>0` by Sturm or Markov-Lukacs/SOS.
   - If feasibility fails, solve the exact normalized common-SPR problem over `b1,...,b5` using CAD/QE or a cutting-plane LP with exact Farkas certificates.

3. Run a reduced QE endpoint-cell search.
   - Owner/action: Computation Auditor.
   - Fix rational centers from stable real-root products and vary one or two width parameters near Kharitonov Hurwitz boundary.
   - Project numerator variables from the exact `F_SPR5` system only after recording the scaling chart.

4. Audit any change to the numerator degree convention.
   - Owner/action: Definition Auditor only if the run wants to include `b0=0` or degree-at-most-five numerators.
   - Under the currently accepted target, this branch should not use lower-order evidence terminally.

5. Queue decision after this non-terminal search.
   - Owner/action: Synthesis.
   - Since no credible obstruction candidate was found, either dispatch Computation Auditor for the exact direct-SPR portfolio above or pop the next ranked branch.

## Recommendation
NO_CANDIDATE_FOUND

COUNTEREXAMPLE_HUNTER_DONE output=routes/counterexample_search_1.md
