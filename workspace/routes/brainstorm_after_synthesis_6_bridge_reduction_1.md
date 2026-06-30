# Brainstorm Routes

## Constraint
bridge/source-reduction, with emphasis on fixed-numerator Kharitonov
vertex-to-interval `SPR5` use, exact fifth-order vertex signs, strict
Definition 11.1 compatibility, local-to-global cover reductions, and minimal
non-target-equivalent bridge lemmas.

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_6.md`
- `routes/regulator_after_synthesis_6_1.md`
- `routes/synthesis_6.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/one_parameter_spr5_continuation_bridge_plan_1.md`
- `routes/one_parameter_spr5_continuation_certificate_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `routes/source_theorem_kyp_order5_1.md`
- `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`
- `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- `routes/source_theorem_tsystem_spr5_row_cone_1.md`
- `routes/source_theorem_cauer_routh_spr5_completion_1.md`
- `routes/source_theorem_proper_position_spr5_1.md`
- `routes/source_theorem_herglotz_moment_spr5_completion_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, only local snippets around Definition 11.1, Theorem 11.5, Lemma 11.3, and Lemma 11.4

No local `memory.md` exists in this workspace; the project-level memory file
was read. This packet proposes routes only. It does not prove lemmas, verify
mathematics, write proof text, or edit `proof.tex`.

## Candidate Routes

### Route 1: Fixed-`b` Kharitonov `SPR5` Source Audit
- Summary: Turn the existing terminal-use caveat around source Lemma 11.4 into
  a precise, auditable fixed-numerator vertex-to-interval bridge.
- Key idea: A Source Theorem Scout should record the exact Dasgupta-Bhagwat
  statement in the source convention and decide whether it can be used as:
  for a supplied fixed real `b`, `b/a` is Definition 11.1 SPR for every
  denominator in the interval family if and only if the same `b` works for the
  four accepted Kharitonov vertices.
- Candidate lemmas:
  - `bridge:fixed_b_vertices_to_interval_spr5`: if one exact `P^5` numerator
    works for all four accepted quintic vertices, then it works for all
    denominators in `K`.
  - `bridge:fixed_b_interval_to_vertices_spr5`: the converse direction,
    needed for any no-common-`P^5` obstruction reduced to the four vertices.
- Required sources or definitions:
  - source Lemma 11.4 exact wording and quantifier order;
  - source Definition 11.1 exact `P^5` convention;
  - exact fifth-order vertex pattern from Lemma 11.3/source Kharitonov
    convention;
  - confirmation that the lemma uses the same strict `Re p(j omega)>0`
    convention and does not impose numerator monicity.
- Next owner/file target: Source Theorem Scout,
  `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`; include a
  Definition Auditor sidecar only if the source's `P^n` or strictness
  convention is ambiguous.
- Statement-drift risk: low-medium. Main risks are the source wording
  "there exists a fixed polynomial" versus a genuinely fixed supplied `b`, the
  source ellipsis in the vertex display, and accidental WSPR/lower-order use.
- Likely blockers:
  - source theorem may require a convention not identical to Definition 11.1;
  - the exact quintic signs may need a separate vertex-pattern ledger;
  - strictness and endpoint `t=0`, infinity behavior must not be weakened.
- Counterexample or obstruction risks: none directly. This route is a
  reduction. It can support future obstructions only after an exact no-common
  four-vertex certificate exists.
- Difference from current route: prior packets repeatedly mark this as a
  terminal-use obligation but have not isolated the fixed-`b` source audit as
  the next executable bridge.
- Generator/Verifier gates:
  - Generator remains blocked for the original target after this audit alone.
  - Verifier can later check uses of the bridge only in a complete proof or
    obstruction packet; a PASS_SOURCE packet is not terminal.
- Verifier checkability: high.

### Route 2: Exact Quintic Kharitonov Vertex Pattern Ledger
- Summary: Separate the fifth-order vertex-sign audit from the broader
  fixed-`b` SPR bridge so every computation and source packet uses the same
  four denominators.
- Key idea: Produce a short Definition Auditor or Source Theorem Scout packet
  deriving the exact quintic signs in coefficient order
  `(a1,a2,a3,a4,a5)` for
  `s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`.
- Candidate lemmas:
  - `def:quintic_kharitonov_vertices`: the four vertices are exactly
    `(-,+,+,-,-)`, `(+,-,-,+,+)`, `(+,+,-,-,+)`, and `(-,-,+,+,-)` in the
    accepted coefficient order.
  - `bridge:scaling_and_degeneracy_commute_with_vertices`: degenerate
    intervals and positive coefficient scalings do not change the sign
    convention, only collapse or rescale vertices.
- Required sources or definitions:
  - source Kharitonov display around Lemma 11.3, including how the ellipsis
    determines the omitted `a1` sign for `n=5`;
  - standard Kharitonov alternation if the local display is insufficient;
  - target contract's provisional vertex pattern;
  - endpoint order `a_i^- <= a_i^+` and coefficient order.
- Next owner/file target: Source Theorem Scout or Definition Auditor,
  `routes/source_theorem_quintic_kharitonov_pattern_1.md`.
- Statement-drift risk: medium if bundled into a proof without audit, low once
  the sign ledger is accepted.
- Likely blockers:
  - the local source display suppresses earlier coefficients by ellipsis;
  - different sources order Kharitonov vertices differently;
  - computations may label vertices by row number rather than by sign pattern.
- Counterexample or obstruction risks: a wrong sign pattern could create a
  false obstruction or a false local certificate; this is why the route is a
  high-priority bridge rather than a presentation detail.
- Difference from current route: previous packets use the accepted pattern,
  but no compact standalone audit has been recorded for fifth order.
- Generator/Verifier gates:
  - Generator should not use vertex data in a proof DAG until this ledger or
    Route 1's bundled audit is accepted.
  - Verifier should require exact sign labels in any endpoint/certificate
    packet.
- Verifier checkability: high.

### Route 3: Definition 11.1 Strictness And Normalization Bridge
- Summary: Isolate a reusable definition packet for exact `P^5`, strict
  half-line positivity, and legal normalizations.
- Key idea: A Definition Auditor records that Definition 11.1 requires an
  exact fifth-order real numerator, imposes no monicity condition, and is
  equivalent for fixed Hurwitz quintics to `F_SPR5(t)>0` for all `t>=0`.
  Positive scaling may set `b0=1` only after strict SPR forces `b0>0`.
- Candidate lemmas:
  - `def:spr5_exact_p5`: accepted SPR target is exact `b in P^5`, not WSPR
    and not degree at most four.
  - `bridge:b0_positive_scaling_chart`: strict `SPR5` implies `b0>0`, and
    positive scaling preserves the fixed-numerator property.
  - `bridge:strict_external_source_margin`: any KYP, proper-position,
    Herglotz, Brune, or Pick source stated in weak/open/non-strict form needs
    an explicit strict margin bridge before Definition 11.1 use.
- Required sources or definitions:
  - source Definition 11.1 and Definition 11.2;
  - source Theorem 11.5 and `routes/computation_spr5_encoding_1.md`;
  - endpoint conditions `F(0)>0` and high-frequency `b0>0`;
  - list of rejected terminal substitutions: WSPR-only, lower-order, common-P,
    weak PR closure, sampled-frequency evidence.
- Next owner/file target: Definition Auditor,
  `routes/definition_audit_spr5_strict_p5_1.md`.
- Statement-drift risk: medium. Most prior broad source routes become unsafe
  exactly when they silently switch to weak PR, monic-only `b`, WSPR, common
  storage, or open half-plane conventions.
- Likely blockers:
  - `P^n` exact-order reading should be confirmed once rather than inferred;
  - external source theorems often use non-strict positive realness;
  - proper-position sources require half-plane convention choices.
- Counterexample or obstruction risks: an obstruction in a normalized or weak
  chart is not target-preserving unless this bridge is included.
- Difference from current route: prior packets contain many local warnings,
  but no single reusable Definition Auditor packet that later Synthesis and
  Verifier can cite as a convention gate.
- Generator/Verifier gates:
  - Generator remains blocked for the original target.
  - Verifier should require this bridge before accepting any proof using
    `b0=1`, WSPR perturbation, KYP, proper-position, Herglotz, or external PR
    sources.
- Verifier checkability: high.

### Route 4: `s`-Dilation Normalized Cover Bridge
- Summary: Reduce positive global-cover attempts by one scale parameter using
  the invariance of Definition 11.1 SPR under positive frequency dilation.
- Key idea: For `tau>0`, define
  `a_tau(s)=tau^-5 a(tau s)` and `b_tau(s)=tau^-5 b(tau s)`. Then
  `b_tau(s)/a_tau(s)=b(tau s)/a(tau s)`, so strict positivity on the imaginary
  axis is transported by `omega -> tau omega`. For interval families, the
  coefficient intervals transform as `a_i^\pm -> tau^-i a_i^\pm`. A Sketcher
  can state this as a local-to-global reduction for normalized endpoint-cover
  packets.
- Candidate lemmas:
  - `bridge:s_dilation_interval_spr5_equiv`: robust Hurwitz stability,
    exact `P^5`, fixed numerator, Kharitonov vertices, and Definition 11.1 SPR
    are preserved by positive `s`-dilation with the displayed coefficient
    transform.
  - `bridge:normalized_cover_lift`: a finite cover of a chosen scaling slice
    lifts to all scale-equivalent interval families by transporting the
    numerator.
- Required sources or definitions:
  - Definition 11.1 strict frequency convention;
  - exact coefficient transform for monic quintics and intervals;
  - proof that Kharitonov vertex signs commute with the transform;
  - positive scaling of numerator coefficients preserves `P^5`;
  - a declared normalization choice, for example a center constant term,
    product scale, or Routh-ratio scale, plus degeneracy handling.
- Next owner/file target: Sketcher with Definition Auditor support,
  `sketch/s_dilation_normalized_cover_bridge_plan_1.md`; Computation Auditor
  only after a normalized cover sidecar is specified.
- Statement-drift risk: medium. The bridge is safe only for positive
  dilations and does not by itself make the robust-Hurwitz shape domain
  compact.
- Likely blockers:
  - a single scale normalization may leave an unbounded shape domain;
  - endpoint boxes near the robust-Hurwitz boundary need strict-margin
    handling;
  - `a5^- > 0` follows from robust Hurwitz but should be stated before any
    constant-term normalization.
- Counterexample or obstruction risks: failure of a normalized cover is not an
  obstruction unless the normalization bridge and coverage ledger are exact.
- Difference from current route: prior global-cover work tries cells in raw or
  Routh-type coordinates; this route isolates the scale-invariance bridge
  needed to avoid covering redundant rays.
- Generator/Verifier gates:
  - Generator remains blocked until a normalized cover plus lifted certificate
    ledger is complete.
  - Verifier should check the dilation transform, normalization domain, and
    coverage checksum before accepting any cover proof.
- Verifier checkability: medium-high.

### Route 5: Finite Certificate Atlas Assembly Bridge
- Summary: State a minimal local-to-global assembly lemma: exact finite cell
  certificates plus coverage imply the original interval-family conclusion
  after the fixed-`b` Kharitonov bridge.
- Key idea: Instead of asking for a new universal theorem, ask Sketcher to
  specify the exact ledger a Computation Auditor must fill: a finite cover of
  the robust-Hurwitz endpoint domain or a normalized slice, a fixed exact
  `P^5` numerator selector on each cell, Hurwitz determinant certificates for
  the four vertices, all-frequency `F_SPR5` positivity certificates, and a
  coverage checksum.
- Candidate lemmas:
  - `bridge:cell_vertex_certificate_to_family_spr5`: for any endpoint cell
    with one declared numerator, exact vertex Hurwitz plus four vertex
    `F_SPR5>0` certificates imply Definition 11.1 SPR for every denominator
    in every interval family in the cell, conditional on Route 1.
  - `bridge:finite_atlas_to_universal_target`: if the cells cover the whole
    accepted endpoint domain, then each interval family chooses the numerator
    attached to one covering cell.
- Required sources or definitions:
  - Routes 1, 2, and 3;
  - exact cell parameterization and coverage proof;
  - exact selector rule for `b` on each cell, with `b` fixed for the interval
    family and not varying with the denominator inside `K`;
  - strict margins for Hurwitz determinants and compactified positivity;
  - overlap and degenerate-interval handling.
- Next owner/file target: Sketcher,
  `sketch/certificate_atlas_assembly_bridge_plan_1.md`; Computation Auditor
  sidecar target to be named by Synthesis 7 if selected.
- Statement-drift risk: medium. A local centered ray, box `A/B`, or partial
  CAD atlas cannot be promoted to a universal proof without a coverage ledger.
- Likely blockers:
  - endpoint domain or normalized slice may be too large for finite cover
    data;
  - per-cell fixed numerators may require many selectors;
  - strict inequalities near the Hurwitz boundary may defeat uniform margins.
- Counterexample or obstruction risks: none directly. A failed atlas is only a
  route diagnostic unless it yields an exact no-common certificate.
- Difference from current route: Synthesis 6 selected local Bernstein
  certificates, but the post-Synthesis-6 state still lacks a reusable assembly
  lemma stating exactly what cover data would be sufficient.
- Generator/Verifier gates:
  - Generator remains blocked until both the assembly bridge and complete
    cover/certificate data exist.
  - Verifier should reject local certificates as terminal unless this atlas
    bridge and all coverage rows are present.
- Verifier checkability: high for the assembly lemma; medium for a large atlas.

### Route 6: Local Margin Tube From Existing Exact Positives
- Summary: Convert the existing centered-ray and local-box certificates into
  exact rational neighborhoods, as a small cover-building block rather than a
  universal claim.
- Key idea: For fixed `b=(s+1)^5`, the compactified `F_SPR5` Bernstein
  coefficients and quintic Hurwitz determinants are explicit polynomials in
  endpoint data. Given an exact margin at a certified point or path, bound the
  coefficient perturbation by rational derivative or row-sum estimates to get
  a verified polydisc/tube where all inequalities persist.
- Candidate lemmas:
  - `bridge:margin_tube_from_vertex_certificate`: if every required Hurwitz
    determinant and compactified positivity coefficient has margin `m`, and
    endpoint perturbations change each row by less than `m`, then the same
    fixed numerator remains valid on the whole tube.
  - `bridge:path_tube_certificate`: apply the same perturbation ledger along
    the centered ray `[0,1/4]` using the exact endpoint-polynomial margins
    from `routes/one_parameter_spr5_continuation_certificate_1.md`.
- Required sources or definitions:
  - exact local margins from `routes/one_parameter_spr5_continuation_certificate_1.md`
    and boxes `A/B` as recorded in recovery;
  - exact formulas from `routes/computation_spr5_encoding_1.md`;
  - declared endpoint metric and rational derivative/variation bounds;
  - fixed `b=(s+1)^5` exact `P^5` ledger;
  - Routes 1 and 3 before any interval-family conclusion.
- Next owner/file target: Sketcher first,
  `sketch/local_margin_tube_bridge_plan_1.md`; then Computation Auditor,
  `routes/local_margin_tube_spr5_certificate_1.md`, if Synthesis 7 wants
  exact tube data.
- Statement-drift risk: low-medium while local, medium if presented as global.
- Likely blockers:
  - tubes may be too small to matter for global cover;
  - derivative bounds for `Delta4` can be conservative;
  - strict margins shrink near the robust-Hurwitz boundary;
  - centered ray and boxes `A/B` may not sample enough endpoint shapes.
- Counterexample or obstruction risks: none. Failure to thicken a local
  certificate is not evidence against the target.
- Difference from current route: existing local positives certify individual
  cells or a one-parameter ray. This route extracts a reusable persistence
  bridge that can feed a future atlas without inventing a broad theorem.
- Generator/Verifier gates:
  - Generator remains blocked for the original theorem.
  - Verifier can check a local tube lemma and certificate, but it remains
    nonterminal unless Route 5 supplies global coverage.
- Verifier checkability: high for each tube; medium for accumulated coverage.

## Ranked Recommendation
1. Route 1, bundled with Route 2 if possible. Best next owner for Synthesis 7:
   Source Theorem Scout at
   `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`. This is a
   narrow, necessary, low-risk bridge that supports both positive local
   certificates and future four-vertex obstructions without restating the
   target.
2. Route 3. A Definition Auditor packet should be queued immediately after or
   bundled only if Synthesis 7 selects a route using normalization, WSPR
   perturbation, KYP, proper position, Herglotz, Pick, or weak/open PR sources.
3. Route 5. Once the fixed-`b` bridge is accepted, a Sketcher-owned certificate
   atlas assembly lemma is the cleanest way to connect local positives to a
   global-cover branch without letting local data become terminal language.
4. Route 6. Use this as the first Computation Auditor sidecar if Synthesis 7
   wants more positive local data from the existing centered ray and boxes.
5. Route 4. Keep as a scale-normalization bridge for any future cover; it is
   useful but should not be first because it does not itself supply compactness
   or certificate data.

## Search or Audit Needs
- Source Theorem Scout: fixed-`b` Lemma 11.4 source audit and exact quintic
  Kharitonov signs.
- Definition Auditor: strict Definition 11.1 `P^5`/normalization/weak-source
  compatibility packet.
- Sketcher: finite certificate atlas assembly bridge; optional `s`-dilation
  normalized-cover bridge; optional local margin tube bridge.
- Computation Auditor: only after Sketcher fixes a tube or atlas data format.
- Generator: NONE for the original target at this stage.
- Verifier: NONE for the original target at this stage.

BRAINSTORM_DONE output=routes/brainstorm_after_synthesis_6_bridge_reduction_1.md
