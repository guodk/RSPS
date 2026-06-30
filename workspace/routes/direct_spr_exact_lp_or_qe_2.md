# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `routes/synthesis_3.md`
- `recovery/branch_recovery_after_synthesis_2.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/direct_spr_farkas_search_1.md`
- `routes/counterexample_search_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `routes/qe_endpoint_cell_search_1.md`
- `routes/positive_seed_sturm_1.md`

No subagents were spawned. No proof text, `proof.tex`, proof candidates, or
`STATUS.md` were edited. The companion activity log is
`logs/direct_spr_exact_lp_or_qe_2.md`.

## Finite Universe
- Parameters:
  - Rational fifth-order endpoint boxes
    `a_i^- <= a_i^+`, `i=1,...,5`.
  - Four accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator
    ```text
    b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5.
    ```
  - Frequency variable `t=omega^2 >= 0`.
- Constraints:
  - Robust Hurwitz stability was checked on the four vertices using the exact
    fifth-order Hurwitz determinants from `routes/computation_spr5_encoding_1.md`.
  - For each Hurwitz vertex `a`, common SPR feasibility in the normalization
    chart is
    ```text
    F_a(t;1,b1,...,b5)>0 for every t>=0.
    ```
  - Finite-frequency necessary systems used exact affine rows
    `q_a(t)+v_a(t).(b1,...,b5)>0` at rational `t`.
  - A finite-frequency obstruction would require rational nonnegative Farkas
    multipliers canceling the five numerator variables and leaving a
    nonpositive constant.
- Boundary cases:
  - `t=0` was included in all finite grids and in every Sturm certificate
    through `F_a(0)>0`.
  - The boundary at infinity was included through the leading coefficient
    `b0=1>0`.
  - The normalization `b0=1` is the audited positive-scaling chart: strict SPR
    forces `b0>0`, and positive scaling preserves SPR.
  - WSPR or lower-order `b0=0` evidence was not used.

## Exhaustiveness
- Argument:
  - For each declared finite rational frequency grid, an explicit strict
    rational primal numerator proves exact feasibility of that finite row
    system. Such a system cannot have a finite-frequency Farkas contradiction
    on the same rows.
  - For each declared positive candidate endpoint box, all frequencies were
    covered by exact Sturm root counts for each substituted quintic
    `F_{k_i}(t)` on `[0,infty)`.
  - The broader search tried structured root-derived boxes, asymmetric
    root-center boxes, and direct random coefficient boxes filtered by exact
    Kharitonov Hurwitz determinants.
- Symmetry or quotient reductions:
  - Only the accepted frequency quotient `omega -> t=omega^2` was used.
  - No WSPR reduction, sampled-to-continuum inference, monic-only obstruction,
    or pairwise/segment substitution was used.
- Missing cases:
  - The search was not exhaustive over all rational endpoint boxes or all
    robustly Hurwitz stable fifth-order interval families.
  - No CAD/QE cover, Positivstellensatz/SOS infeasibility identity, or exact
    all-box LP-dual certificate was produced.
  - Therefore no exact no-common-`P^5` SPR certificate was found.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` via
    `uv run python -B -u -`.
  - Detailed command outputs, search families, and representative certificates
    are recorded in `logs/direct_spr_exact_lp_or_qe_2.md`.
  - Local checks found no available `sympy`, `scipy`, `numpy`, `sage`,
    `qepcad`, `glpsol`, `cdd`, `lrs`, `qsopt_ex`, or comparable exact
    CAD/QE/LP command-line tool.
- Representative checks:
  - The eighteen previous row-growth finite systems from
    `routes/direct_spr_farkas_search_1.md` were rechecked with the rational
    coefficient-center numerator. Every one had a strict positive exact
    finite-grid minimum; examples include
    ```text
    roots0_w3 small9      2722501/3200000
    roots1_w5 dyadic9     9144576/1953125
    roots3_w4 small9      2587823943/320000000
    roots5_w5 dyadic9     4/5
    ```
    Hence those exact grids cannot yield finite-frequency Farkas certificates.
  - A wider deterministic structured scan over eleven rational real-root
    centers and eleven coefficient-width patterns produced
    ```text
    stable_boxes 115
    center_numerator_sturm_certified 115
    center_numerator_sturm_failures 0
    ```
  - An asymmetric rational root-center scan with seed `20260602` produced
    ```text
    stable_boxes 240
    root_center_or_midpoint_sturm_certified 240
    positive_candidate_failures 0
    ```
  - A direct random rational coefficient scan with seed `987654321` produced
    thirteen exact robustly Hurwitz boxes. Ten were certified by the midpoint
    numerator. The other three became stress cases; adaptive finite-grid
    search followed by exact Sturm found rational common SPR numerators for
    all three.
- Stress-case certificates:
  - Stress 1 endpoints:
    ```text
    l=(331/100,1241/100,1583/100,487/50,479/100)
    u=(47/10,841/50,949/50,1797/100,383/50)
    ```
    A first sampled numerator failed exactly at `t=33/50`, but after adding
    that frequency the search found a rational numerator whose four Sturm
    root counts were all zero.
  - Stress 2 endpoints:
    ```text
    l=(1369/100,372/25,639/50,657/100,29/100)
    u=(1459/100,1717/100,1333/100,1143/100,63/100)
    ```
    The rationalized sampled numerator passed exact Sturm checks at all four
    vertices.
  - Stress 3 endpoints:
    ```text
    l=(589/100,357/20,1157/100,543/50,7/5)
    u=(139/20,484/25,1699/100,477/25,89/25)
    ```
    The rationalized sampled numerator passed exact Sturm checks at all four
    vertices.
- Reproducibility notes:
  - Hurwitz stability was checked only by exact determinant signs.
  - All all-frequency positive claims in this packet use exact Sturm root
    counts. Floating optimization was used only to propose candidate
    numerators or valley frequencies and was not used as evidence.
  - No WSPR intersection, empty WSPR result, pairwise failure, or segment-only
    result was treated as target evidence.

## Conclusion Mapping
- Computation result:
  - `NO_EXACT_OBSTRUCTION_CERT`.
  - No explicit rational endpoint box was found with an exact certificate that
    no common exact-order-five numerator `b(s) in P^5` makes all four vertex
    ratios SPR.
  - No exact LP dual/Farkas certificate, CAD/QE certificate, or
    Positivstellensatz/SOS infeasibility certificate was produced.
- Mathematical claim supported:
  - This packet supports only a non-terminal search result: the tested exact
    finite grids and rational endpoint families did not yield a target
    obstruction.
  - Several plausible obstruction leads were instead converted into exact
    positive common-SPR certificates for their four Kharitonov vertices.
- Remaining proof obligations:
  - A terminal negative result still needs one explicit robustly Hurwitz
    rational endpoint box plus a replayable exact no-common-`P^5` SPR
    certificate for all four vertices.
  - A complete exact obstruction route should use a true certificate-producing
    polyhedral/CAD/QE/SOS implementation, or a hand-checkable finite-frequency
    Farkas multiplier set, not row limits or floating infeasibility.
  - If the obstruction route is paused, the next owner should not be
    ProofReview or Verifier. Following `routes/synthesis_3.md`, Orchestrator
    should pop to the queued Source Theorem Scout branch for strict
    KYP/robust LMI completeness, or to Regulator if that queue is being
    reclassified.

## Recommendation
NEEDS_MORE_EVIDENCE.

COMPUTATION_AUDITOR_DONE output=routes/direct_spr_exact_lp_or_qe_2.md
