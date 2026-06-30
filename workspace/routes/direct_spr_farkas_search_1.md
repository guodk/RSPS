# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/data/RSPR/workspace/routes/counterexample_search_1.md`
- `/home/gdk/data/RSPR/workspace/routes/regulator_after_bridge_hb_1.md`
- `/home/gdk/data/RSPR/workspace/sketch/hb_slot_to_numerator_bridge_plan_1.md`
- `/data/guodk/project/InformalProver/memory.md`

No subagents were spawned. No proof text, `proof.tex`, or `STATUS.md` was
edited. WSPR evidence was not used.

## Finite Universe
- Parameters:
  - Endpoint boxes are rational fifth-order monic interval families.
  - Four Kharitonov vertices use the accepted pattern
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - The numerator is
    `b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`.
  - The finite-frequency variables after normalization are
    `b1,...,b5`.
- Constraints:
  - For each vertex `a=(a1,...,a5)` and rational `t>=0`, the exact SPR
    necessary condition in the normalized chart `b0=1` is
    ```text
    F_a(t)=q_a(t)+v_a(t).(b1,b2,b3,b4,b5)>0,
    ```
    with
    ```text
    q_a(t)=t^5-a2 t^4+a4 t^3,
    v1=a1 t^4-a3 t^3+a5 t^2,
    v2=-t^4+a2 t^3-a4 t^2,
    v3=-a1 t^3+a3 t^2-a5 t,
    v4=t^3-a2 t^2+a4 t,
    v5=a1 t^2-a3 t+a5.
    ```
  - A finite-frequency Motzkin/Farkas contradiction would be rational
    multipliers `lambda_{i,m}>=0`, not all zero, satisfying
    ```text
    sum lambda_{i,m} v_{i,m,r}=0  for r=1,...,5,
    sum lambda_{i,m} q_{i,m} <= 0.
    ```
    Since every selected strict inequality has positive left side, this would
    contradict the nonpositive constant sum.
- Boundary cases:
  - Every frequency grid included `t=0`.
  - The normalization `b0=1` is justified exactly: strict SPR forces
    `b0>0` from the leading term of `F_SPR5(t)` as `t -> infinity`, and
    positive scaling of `b` preserves all strict SPR inequalities.
  - The accepted exact-`P^5` reading excludes `b0=0`; no lower-order or WSPR
    chart was used as evidence.

## Exhaustiveness
- Argument:
  - For each fixed rational endpoint box and finite rational frequency set,
    exact Fourier-Motzkin elimination over `Q` was used on the strict affine
    system in `b1,...,b5`.
  - A final inequality `0>0` with nonpositive constant is exactly the desired
    finite-frequency Farkas/Motzkin contradiction.
  - If elimination finishes without such a row, the sampled finite system is
    feasible. This does not prove all-frequency SPR feasibility.
- Symmetry or quotient reductions:
  - Only the even-frequency reduction already audited in
    `routes/computation_spr5_encoding_1.md` was used.
  - No WSPR reduction, monic numerator restriction beyond `b0=1`, or
    sampled-to-continuum inference was used.
- Missing cases:
  - The search was not exhaustive over endpoint boxes or all rational
    frequencies.
  - Nineteen larger finite systems hit the declared row-growth limit during
    exact Fourier-Motzkin elimination; these are unresolved searches, not
    infeasibility or feasibility certificates.

## Evidence
- Scripts/tables:
  - Commands were run inline with
    `uv run python -u -` using only the Python standard library
    `fractions.Fraction`; `numpy`, `scipy`, and `sympy` were unavailable in
    this workspace.
  - Exact arithmetic was rational throughout. Floating-point output was used
    only in a discarded progress display for approximate timing or readability.
  - Durable run summary: `logs/direct_spr_farkas_search_1.md`.
- Representative checks:
  - Structured rational boxes were generated from exact stable root centers
    `R0=(1,1,1,1,1)`,
    `R1=(3/10,7/10,6/5,12/5,4)`,
    `R2=(1/5,1/4,3/2,7/2,5)`,
    `R3=(1/2,11/20,3/5,4,9/2)`,
    `R4=(1/10,1/3,1,3,8)`,
    `R5=(1/4,1/2,1,2,4)`.
    The coefficient center is the elementary-coefficient vector of
    `prod_j(s+R_j)`. Width patterns were
    ```text
    w0=(1/20,1/20,1/20,1/20,1/20)
    w1=(1/10,1/10,1/10,1/10,1/10)
    w2=(1/5,1/10,1/5,1/10,1/20)
    w3=(1/10,1/4,1/4,1/4,1/10)
    w4=(1/20,1/3,1/3,1/3,1/20)
    w5=(1/5,1/5,1/3,1/3,1/5)
    ```
    Endpoint boxes are `l_i=(1-w_i)c_i`, `u_i=(1+w_i)c_i`.
  - Thirty-four generated boxes passed exact Kharitonov Hurwitz checks. The
    exact minimum among all fifth-order Hurwitz determinants over the four
    vertices was positive for every used box:
    ```text
    roots0_w0 19/4          roots0_w1 9/2          roots0_w2 4
    roots0_w3 9/2           roots1_w0 817/100      roots1_w1 387/50
    roots1_w2 172/25        roots1_w3 387/50       roots1_w4 817/100
    roots1_w5 172/25        roots2_w0 3971/400     roots2_w1 1881/200
    roots2_w2 209/25        roots2_w3 1881/200     roots2_w4 3971/400
    roots2_w5 209/25        roots3_w0 3857/400     roots3_w1 1827/200
    roots3_w2 203/25        roots3_w3 1827/200     roots3_w4 3857/400
    roots3_w5 203/25        roots4_w0 7087/600     roots4_w1 1119/100
    roots4_w2 746/75        roots4_w3 1119/100     roots4_w4 7087/600
    roots4_w5 746/75        roots5_w0 589/80       roots5_w1 279/40
    roots5_w2 31/5          roots5_w3 279/40       roots5_w4 589/80
    roots5_w5 31/5
    ```
  - Frequency grids used on the structured boxes were
    ```text
    tiny6   = {0,1/10,1/2,1,2,10}
    small9  = {0,1/20,1/10,1/5,1/2,1,2,5,20}
    ints0_6 = {0,1,2,3,4,5,6}
    dyadic9 = {0,1/16,1/8,1/4,1/2,1,2,4,16}
    ```
  - Result: 136 structured finite systems were tried. 118 completed exact
    Fourier-Motzkin elimination and were feasible as finite sampled systems.
    The other 18 hit the row-growth limit of 50,000 exact rows. No
    contradiction row was produced.
  - The rationalized restart seed from `routes/counterexample_search_1.md`
    was also checked. The exact endpoint box is
    ```text
    l=(311222907/100000000, 49246083/20000000,
       102265311/100000000, 3887311/20000000,
       1328123/50000000)
    u=(86306369/25000000, 18858479/4000000,
       59427476/25000000, 13384022/25000000,
       1592933/50000000).
    ```
    All four vertices passed exact Hurwitz determinants; the determinant
    fractions are recorded in the log.
  - Restart-seed grids:
    ```text
    tiny6      = {0,1/10,1/2,1,2,10}       feasible
    ints0_6    = {0,1,2,3,4,5,6}           feasible
    near_seed8 = {0,1/500,1/100,1/25,1/10,1/2,1,5}
                 row-growth limit at 30,000 rows
    ```
  - A bounded six-support dual-ray scan was attempted on five row-limit
    systems. It checked the first 50,000 six-constraint supports in each case
    and found no nonnegative rational dual ray. This was only a bounded
    search; it is not an exact nonexistence certificate for those systems.
- Reproducibility notes:
  - The exact Hurwitz determinants used for every vertex were
    ```text
    Delta1 = a1
    Delta2 = a1 a2 - a3
    Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5
    Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
             - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2
    Delta5 = a5 Delta4.
    ```
  - The finite-frequency row construction and the Fourier-Motzkin update are
    recorded in the log. No file outside this route and its log was written.

## Conclusion Mapping
- Computation result:
  - `NO_FARKAS_CERT_FOUND`.
  - No rational finite-frequency multiplier certificate eliminating
    `b1,...,b5` and giving a nonpositive constant was found.
  - No endpoint box is certified as a counterexample or obstruction.
- Mathematical claim supported:
  - This audit supports only the negative search statement that the tested
    rational endpoint boxes and finite frequency grids did not yield the
    requested exact Farkas/Motzkin contradiction.
  - It also certifies, by exact fifth-order Hurwitz determinants, robust
    Hurwitz stability for the endpoint boxes used in the search.
- Remaining proof obligations:
  - A terminal obstruction still needs one explicit rational endpoint box and
    exact nonnegative rational multipliers, or another exact infeasibility
    certificate such as CAD/QE or Positivstellensatz/SOS.
  - Row-limit systems need a stronger exact LP or dual-cone implementation;
    they cannot be reported as feasible or infeasible from this run.
  - Source obligations from the target contract remain: fifth-order vertex
    pattern and fixed-numerator vertex-to-interval bridge before terminal use.

## Recommendation
NEEDS_MORE_EVIDENCE.

Next smallest owner/action: Computation Auditor should either use a
certificate-producing exact rational LP/polyhedral tool for the row-limit
finite systems, or switch to the queued exact QE endpoint-cell search. If that
also fails to produce an exact obstruction candidate, Synthesis should pop the
next branch rather than treating sampled evidence as terminal.

COMPUTATION_AUDITOR_DONE output=routes/direct_spr_farkas_search_1.md
