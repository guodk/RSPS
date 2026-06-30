# Brainstorm Routes

## Constraint
`known-theorem/minimal-lemma`.

Filled problem-specific inputs:
- Problem file: `problem_5th_interval_family.md`
- Target contract: `sketch/target_contract.md`
- Current decomposition: no canonical decomposition supplied; use `sketch/target_contract.md`, `STATUS.md`, and the route packets below as the active target-state inputs.
- Route history: `STATUS.md`, `routes/regulator_after_recovery_1.md`, `recovery/branch_recovery_after_synthesis_2.md`, `routes/synthesis_3.md`, and completed source/computation/brainstorm packets listed below.
- Diversity constraint: `known-theorem/minimal-lemma`, with the assignment's additional ban on already failed source shapes.
- Output file: `routes/brainstorm_after_recovery_known_theorem_1.md`

Additional assignment constraints preserved:
- Exact target remains one fixed real exact-order-five numerator `b(s) in P^5` for every denominator in a robustly Hurwitz stable monic quintic interval family.
- Avoided failed source shapes: generic Helly/KKM gluing, pairwise segment synthesis alone, fixed-family KYP as a universal theorem, common-`P` completeness, and the refuted HB WSPR slot template
  `C(t)=(t-r1)(t-r3)`, `L(t)=lambda(r2-t)`.
- The routes below are theorem shapes or minimal bridge-lemma shapes. They are not proof text, not a canonical lemma DAG, and not verification packets.

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/regulator_after_recovery_1.md`
- `recovery/branch_recovery_after_synthesis_2.md`
- `routes/synthesis_3.md`
- `routes/source_theorem_packet_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/brainstorm_after_recovery_direct_constructive_1.md`
- `routes/brainstorm_after_recovery_obstruction_1.md`

## Candidate Routes

### Route 1: Semi-Infinite Farkas Alternative For Common `SPR5`
- Summary:
  Source or formulate a linear semi-infinite programming alternative saying that, for a fixed rational/algebraic four-vertex quintic instance, failure of a normalized common exact `P^5` SPR numerator has a finite-support exact dual certificate.
- Key idea:
  After the audited normalization `b0=1`, every vertex-frequency condition is an affine strict inequality in `b1,...,b5`:
  ```text
  F_i(t;1,b1,...,b5)>0,  t>=0,  i=1,...,4.
  ```
  Compactify `t in [0,infty]` by dividing by `(1+t)^5` and adding a margin variable. A Gordan-Stiemke/Farkas theorem for linear semi-infinite systems should imply that infeasibility has a positive measure dual, and Caratheodory-type reduction should give a finite support of bounded size.
- Candidate theorem/lemma statement shape:
  ```text
  Let f_alpha(x) = q_alpha + v_alpha . x be continuous affine functions of
  x in R^5 indexed by a compact semialgebraic set A. Exactly one of the
  following holds:
  (1) there are x in R^5 and delta>0 such that f_alpha(x)>=delta for all alpha;
  (2) there are alpha_0,...,alpha_m in A and lambda_j>=0, with m<=6,
      such that sum_j lambda_j v_alpha_j=0 and
      sum_j lambda_j q_alpha_j <= 0.
  ```
  Here `alpha=(i,u)` is the vertex and compactified frequency, and the displayed finite alternative becomes a Motzkin/Farkas obstruction certificate.
- Candidate lemmas:
  - Strict-to-margin compactification lemma for `F_i(t)>0` on `[0,infty)`.
  - Finite-support semi-infinite Farkas lemma with support bound at most `6` or `7`, depending on whether the margin variable is included.
  - Exact rational/algebraic specialization lemma for replayable certificates.
- Why not the original target in disguise:
  This is not an existence theorem for all robustly stable quintic interval families. It is a certificate-completeness theorem for any fixed candidate instance. It can carry an obstruction route if a bad box exists, and it can also explain what a complete finite-frequency obstruction search must output.
- Dependencies/preconditions:
  Definition 11.1; exact `F_SPR5` encoding; `b0>0` scaling bridge; compactification of `[0,infty]`; continuity at infinity; exact Kharitonov vertex pattern; robust Hurwitz certificate for any proposed box.
- How it connects to the final SPR target:
  If Computation Auditor produces one rational endpoint box plus the finite dual certificate, then every common exact `P^5` SPR numerator is ruled out for the four vertices. With Lemma 11.4 and robust Hurwitz checks, this becomes a terminal obstruction candidate for later Verifier review.
- Risk/circularity audit:
  The theorem is independently plausible from linear semi-infinite programming, not from SPR-specific existence. The strict inequality and open-feasibility handling is the main risk. A finite LP solver failure without exact multipliers remains non-terminal.
- Difference from current route:
  Prior direct obstruction searches used finite rows as search evidence. This route asks Source Theorem Scout to certify when finite rows are complete evidence and what exact dual format is sufficient.
- Smallest next owner/file target:
  Source Theorem Scout to `routes/source_theorem_lsip_farkas_spr5_1.md`; then Computation Auditor to a finite-support certificate search only after the theorem packet fixes the strictness and support requirements.
- Verifier checkability: high.

### Route 2: HB Slot-Separated Quadratic Pair Positive-Product Lemma
- Summary:
  Replace the failed quartic WSPR slot template with a direct exact `P^5` lemma about two quadratic numerator pieces against globally slot-separated denominator even/odd quadratics.
- Key idea:
  For a quintic numerator,
  ```text
  b(j omega)=B_e(t)+j omega B_o(t),  t=omega^2,
  B_e(t)=b1 t^2-b3 t+b5,
  B_o(t)=b0 t^2-b2 t+b4.
  ```
  For each vertex denominator,
  ```text
  F_i(t)=B_e(t)E_i(t)+t B_o(t)O_i(t).
  ```
  Robust Hurwitz stability supplies global HB slot separation for the denominator quadratic families. The minimal bridge would say that such slot separation alone, or slot separation plus a small explicitly stated gap-ratio condition forced by the interval-family geometry, yields common `B_e,B_o` with `F_i(t)>0` for all four vertices.
- Candidate theorem/lemma statement shape:
  ```text
  Let E be a compact family of positive-leading quadratics with two positive
  simple roots in slots I_E1<I_E2, and let O be a compact family of monic
  quadratics with roots in slots I_O1<I_O2, with
  0<I_E1<I_O1<I_E2<I_O2 in the strong global sense. Then there exist real
  quadratics B_e and B_o, with lead(B_o)>0, and mu>0 such that
  B_e(t)E(t)+t B_o(t)O(t) >= mu(1+t)^5
  for every endpoint pair needed by the Kharitonov vertices and every t>=0.
  ```
- Candidate lemmas:
  - HB global-slot extraction lemma, reusing `routes/source_theorem_hb_interlacer_1.md`.
  - Slot-separated quadratic positive-product lemma in the displayed lower-dimensional form.
  - Coefficient bridge from `B_e,B_o` to one exact fifth-order numerator `b(s)`.
- Why not the original target in disguise:
  The lemma is a one-variable, two-quadratic-family positivity statement, not an interval-polynomial statement. However, if stated for every slot-separated quadratic family with no extra hypotheses, it is close to target-equivalent after the HB and Kharitonov reductions. Mark this as high-circularity unless the source theorem has independent warrant or the lemma includes additional checkable hypotheses that are separately forced by robust stability.
- Dependencies/preconditions:
  Hermite-Biehler theorem in the accepted quintic convention; global slot separation; exact `F_SPR5` split; strict margin handling at `0` and infinity; fixed-numerator vertex-to-interval reduction.
- How it connects to the final SPR target:
  A successful lemma gives `B_e,B_o`, hence `b0,...,b5`, with direct `F_SPR5_i>0` for all four vertices. Lemma 11.4 then transfers the same fixed numerator from vertices to the whole interval family.
- Risk/circularity audit:
  The refuted WSPR template shows that denominator slots alone do not justify arbitrary simple numerator templates. The full two-quadratic statement may be false or may hide the target core. It should be audited through total positivity, oscillatory kernels, or exact symbolic inequality testing before Sketcher uses it.
- Difference from current route:
  This is not the refuted `C,L` WSPR template and not a direct construction packet. It asks for a narrow theorem or bridge lemma using the full direct `P^5` numerator split.
- Smallest next owner/file target:
  Source Theorem Scout to `routes/source_theorem_hb_quadratic_product_1.md` for total-positivity/Obreschkoff/oscillatory-kernel sources; if no source is found but the statement remains plausible, Computation Auditor to `routes/hb_quadratic_product_lemma_audit_1.md`.
- Verifier checkability: medium.

### Route 3: Obreschkoff Common-WSPR Intersection Plus Explicit Simultaneous Lift
- Summary:
  Source a theorem narrower than the target: global common interlacing of the denominator even/odd quadratics forces a common quartic WSPR numerator, and an exact finite-family perturbation lifts that seed to one common exact `P^5` SPR numerator.
- Key idea:
  `routes/source_theorem_hb_interlacer_1.md` already gives denominator common-interlacing structure. The failed HB template refuted only one formula for the WSPR numerator. A sharper theorem shape would seek nonemptiness of the entire common WSPR intersection from Obreschkoff/common-interlacing data, not from a fixed slot-template.
- Candidate theorem/lemma statement shape:
  ```text
  Let k_1,...,k_4 be Hurwitz monic quintics whose even and odd HB pieces have
  the global common-interlacing slots forced by a robust quintic interval
  family. Then the monic WSPR regions
  Omega^W_{1,k_i} in R^4 have a common point c(s).

  Moreover, if c is common WSPR with exact margins for the four vertices, then
  there are an explicit monic quintic direction h(s) and an exact epsilon>0
  such that b(s)=c(s)+epsilon h(s) is in P^5 and b(s)/k_i(s) is SPR for
  i=1,...,4.
  ```
- Candidate lemmas:
  - Common-WSPR-from-common-interlacing theorem for four quintic vertices.
  - Exact simultaneous WSPR-to-SPR lift lemma, making source Theorem 11.4 finite-family and certificate-ready.
  - Final vertex-to-interval bridge using Lemma 11.4 only after the lifted `P^5` numerator is produced.
- Why not the original target in disguise:
  The common-WSPR theorem is stronger and more restrictive than the accepted SPR target, because common SPR can exist even when a chosen WSPR route fails. The lift lemma is conditional and already plausible from the source's WSPR-to-SPR perturbation theorem. The risky part is only the common-WSPR existence theorem.
- Dependencies/preconditions:
  Definition 11.2 for WSPR; Definition 11.1 for final SPR; exact `F_WSPR5` and `F_SPR5` encodings; Hermite-Biehler/common-interlacing source audit; Theorem 11.4 perturbation preconditions; strict margins for simultaneous epsilon.
- How it connects to the final SPR target:
  The route first gives a common quartic WSPR seed for the four vertices, then produces a single exact-order-five `b`. Only after that does the fixed-numerator vertex reduction settle the whole interval family.
- Risk/circularity audit:
  WSPR evidence is non-terminal. Empty WSPR would not refute the target. The common-WSPR theorem may be absent or false, and the local source's open-problem warning means it must not be cited broadly without an exact statement.
- Difference from current route:
  It avoids the refuted HB slot formula and avoids generic convex gluing. It asks for a specific Obreschkoff/interlacing-to-WSPR theorem plus a separate, explicit lift.
- Smallest next owner/file target:
  Source Theorem Scout to `routes/source_theorem_obreschkoff_wspr_lift_1.md`; Computation Auditor only after the source packet fixes the exact WSPR intersection statement or asks for finite-degree counterchecks.
- Verifier checkability: medium to high, depending on whether the WSPR theorem is sourced or locally certified.

### Route 4: Positive-Real Interpolation At HB Critical Frequencies
- Summary:
  Look for a finite positive-real interpolation theorem that converts HB root-slot data into a common numerator by satisfying inequalities or interpolation signs at critical frequencies, then guarantees all-frequency positivity.
- Key idea:
  At roots of `E_i` and `O_i`, the exact `SPR5` inequality samples only one numerator piece:
  roots of `E_i` constrain `B_o`, while roots of `O_i` constrain `B_e`. This suggests a Nevanlinna-Pick, Caratheodory-Fejer, Cauer/Stieltjes, or Hermite interpolation theorem for positive-real rational functions with prescribed denominator and finite critical-frequency sign data.
- Candidate theorem/lemma statement shape:
  ```text
  For a finite set of Hurwitz quintic denominators with globally separated HB
  roots, a common exact-order-five SPR numerator exists if a finite positive
  real interpolation problem at the union of the HB critical frequencies and
  infinity has a positive Pick/Hermite matrix. In the interval-family HB slot
  pattern, that matrix is positive by a total-positivity or Stieltjes
  interlacing criterion.
  ```
- Candidate lemmas:
  - Denominator-critical-frequency interpolation reduction for quintic SPR.
  - Positive-real Pick/Hermite matrix criterion in the real-rational polynomial numerator setting.
  - Slot-order positivity lemma for the resulting finite matrix.
- Why not the original target in disguise:
  The interpolation theorem would be a standard finite-data positive-real result if sourced. The automatic positivity of the matrix under the quintic slot pattern is the only target-bearing bridge; if stated without a finite matrix or source family, it would become target-equivalent and should be rejected.
- Dependencies/preconditions:
  Exact HB root conventions; all roots real, positive, simple, and globally separated; positive-real interpolation theorem matching the source Definition 11.1; exact degree-five numerator and no monicity requirement; strictness margins for the half-line, including infinity.
- How it connects to the final SPR target:
  The theorem would produce coefficients of one numerator `b(s)`. The finite matrix positivity and all-frequency interpolation theorem would certify `F_SPR5_i(t)>0` for each vertex, and Lemma 11.4 then gives all denominators in `K`.
- Risk/circularity audit:
  The finite interpolation theorem may only handle one denominator, degree-at-most numerators, or non-strict positive-real functions. A theorem that simply says the four-vertex common numerator exists under HB slots is target-equivalent unless the interpolation matrix and source preconditions are explicit.
- Difference from current route:
  This is not pairwise segment synthesis and not Helly/KKM. It tries to replace a four-way set-intersection argument by a sourced finite positive-real interpolation criterion.
- Smallest next owner/file target:
  Source Theorem Scout to `routes/source_theorem_pr_interpolation_hb_slots_1.md`; if a usable theorem is found, Sketcher to `sketch/pr_interpolation_hb_bridge_plan_1.md`.
- Verifier checkability: medium.

### Route 5: Bezoutian/Oscillatory Matrix Completion For Four Vertex Cones
- Summary:
  Audit a Bezoutian or Hermite-matrix characterization of fixed-denominator SPR and ask for a special matrix-completion theorem for the four Kharitonov vertex cones.
- Key idea:
  For a fixed Hurwitz denominator, positive-realness of `b/a` has known algebraic matrix characterizations, often through Bezoutians, Hermite forms, or positive-real/KYP matrices. Unlike the failed common-`P` route, this route allows the certificate matrix to depend on the vertex. The desired theorem would exploit the special oscillatory/sign-regular structure of quintic Kharitonov vertices rather than impose a single common storage matrix.
- Candidate theorem/lemma statement shape:
  ```text
  Let k_1,...,k_4 be the Kharitonov vertices of a robustly Hurwitz monic
  quintic interval family. Let H_i(b) be a Bezoutian/Hermite matrix, affine in
  b, such that H_i(b)>0 is equivalent to b(s)/k_i(s) being SPR. Then the four
  affine positive-definite cones H_i(b)>0 have a common b in P^5 because the
  associated denominator Bezoutians form an oscillatory or strictly
  sign-regular matrix family.
  ```
- Candidate lemmas:
  - Exact Bezoutian/Hermite criterion for Definition 11.1 SPR with degree-five numerator.
  - Kharitonov/HB sign-regularity lemma for the denominator Bezoutian data.
  - Four-cone affine matrix completion lemma producing one common `b`, with separate vertex matrices allowed.
- Why not the original target in disguise:
  The fixed-denominator Bezoutian criterion is independent and narrower. The four-cone completion statement is potentially target-equivalent if it is stated exactly for all robust quintic interval vertices, so it needs an independent source in oscillatory matrices, total positivity, or Bezoutian theory. It must not be replaced by common-`P` KYP completeness.
- Dependencies/preconditions:
  Definition 11.1; exact order and scaling audit; sourced Bezoutian/Hermite SPR criterion; vertex Hurwitz stability; accepted Lemma 11.4; no common storage matrix assumption.
- How it connects to the final SPR target:
  A common `b` satisfying all four matrix positivity tests is a direct common vertex numerator. Lemma 11.4 then transfers it to the interval family.
- Risk/circularity audit:
  Matrix positivity may be just another encoding unless the oscillatory completion theorem supplies new content. Common-`P` infeasibility or feasibility is irrelevant to completeness. Numerical SDP evidence is not source support.
- Difference from current route:
  This is not the fixed-family KYP formulation as a universal theorem. It searches for a more algebraic, degree-specific theorem about Bezoutians and sign-regular matrix families.
- Smallest next owner/file target:
  Source Theorem Scout to `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`; if only the fixed-denominator criterion is found, stop this route as an encoding unless Computation Auditor can test a specific matrix-completion lemma at `routes/bezoutian_completion_spr5_audit_1.md`.
- Verifier checkability: medium.

## Ranked Recommendation
1. Route 1, Semi-Infinite Farkas Alternative For Common `SPR5`: most independently sourceable and immediately useful for obstruction completeness; it does not try to prove the conjecture by restating it.
2. Route 2, HB Slot-Separated Quadratic Pair Positive-Product Lemma: best minimal positive bridge if the project wants a proof route, but it needs a strict circularity audit because a too-general version is close to the reduced target.
3. Route 3, Obreschkoff Common-WSPR Intersection Plus Explicit Simultaneous Lift: plausible source-theorem branch that uses existing HB common-interlacing work while avoiding the refuted template; must keep WSPR non-terminal until lifted.
4. Route 5, Bezoutian/Oscillatory Matrix Completion For Four Vertex Cones: valuable source search because it is degree-specific and avoids common-`P`, but it may collapse to another encoding.
5. Route 4, Positive-Real Interpolation At HB Critical Frequencies: conceptually distinct and sourceable through positive-real interpolation, but highest risk of definition mismatch or target-equivalent phrasing.

## Search or Audit Needs
- Source Theorem Scout:
  - Linear semi-infinite programming alternatives: Gordan-Stiemke, Motzkin, Farkas for strict affine inequalities over compact index sets, finite-support measure duals, and Caratheodory support bounds.
  - Total positivity, Obreschkoff, oscillatory-kernel, and common-interlacing results for slot-separated quadratic families.
  - Positive-real interpolation theorems: Nevanlinna-Pick, Caratheodory-Fejer, Cauer/Stieltjes formulations with fixed polynomial denominator and strict real-rational numerator conventions.
  - Bezoutian/Hermite positive-real criteria and sign-regular matrix completion theorems.
- Computation Auditor:
  - Reuse `routes/computation_spr5_encoding_1.md` for exact `F_SPR5`, `F_WSPR5`, Hurwitz determinants, positivity certificates, and the `b0=1` scaling bridge.
  - If Route 1 is sourced, search only for exact finite-support dual certificates, not solver-status evidence.
  - If Routes 2 or 3 are pursued, test the proposed theorem shape against the exact HB template counterexample to ensure it is not the refuted formula in new notation.
- Sketcher:
  - Wait until a source packet supplies an exact theorem statement or a computation packet supplies a minimal local bridge statement with exact hypotheses. A broad `common_P5_four_vertices` lemma would be target-equivalent and not generator-ready.
- Definition Auditor:
  - Needed only if a source theorem uses degree-at-most numerators, non-strict positive realness, WSPR as terminal, monic numerator normalization, or a positive-real convention different from Definition 11.1.

BRAINSTORM_DONE output=routes/brainstorm_after_recovery_known_theorem_1.md
