# Brainstorm Routes

## Constraint
Global-positive-cover after Synthesis 6: propose materially new routes that
could turn exact local `SPR5` certificates into a finite cover of the
robust-Hurwitz endpoint domain or into a nonlocal constructive rule. Reuse
`[0,1/10]`, `[0,2/19]`, `[0,1/4]`, boxes `A/B`, Bernstein/Sturm certificates,
and Routh/Hurwitz coordinates only as local evidence. Do not present them as a
universal proof. Exclude broad theorem-name routes without bridge data,
one-pole-only universal rules already no-certed, WSPR/lower-order/common-`P`
evidence, another local cell without a coverage mechanism, and
obstruction-first ideas except as queued handoff.

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_6.md`
- `routes/regulator_after_synthesis_6_1.md`
- `routes/synthesis_6.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/bernstein_cell_certificate_bridge_plan_1.md`
- `routes/bernstein_cell_spr5_certificate_1.md`
- `routes/qe_cad_common_spr5_decision_atlas_1.md`
- `routes/one_parameter_spr5_continuation_certificate_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`

## Reusable Evidence Boundary
- Accepted target: one fixed real exact-order-five numerator `b(s) in P^5` for
  every denominator in each robustly Hurwitz monic quintic interval family.
- Exact encoding: for each Hurwitz vertex denominator `a`, `SPR5` is
  `F_SPR5(t;b,a)>0` for every `t>=0`, with strict `b0>0` permitting a recorded
  `b0=1` chart.
- Local positives with `b(s)=(s+1)^5`: centered `[0,1/10]` by Bernstein
  margins, centered `[0,2/19]` by exact coefficient/Sturm replay, centered
  `[0,1/4]` by continuation/Sturm endpoint interpolation, and boxes `A/B` by
  exact Hurwitz and Bernstein margins.
- Routh/Hurwitz determinant-ratio coordinates are exact and invertible for a
  single Hurwitz quintic, but endpoint-compatibility and global coverage remain
  open.

## Candidate Routes

### Route 1: Routh-Ratio Bernstein Subdivision Atlas
- Summary: Build a finite exact atlas in Routh/Hurwitz determinant-ratio
  coordinates and certify each cell by cleared-denominator compactified
  Bernstein positivity for a full `P^5` numerator selector.
- Key idea: Stability is encoded by positive Routh ratios. Use the local
  centered ray and boxes `A/B` as seed cells after translating them into ratio
  coordinates, then subdivide the endpoint-compatible ratio domain until each
  cell has one exact full-`P^5` selector and strict Bernstein margins for all
  four vertices.
- Candidate lemmas: ratio-coordinate endpoint-compatibility ledger; exact
  compactification of the ratio domain; per-cell cleared-denominator Bernstein
  positivity; finite coverage checksum including degenerate interval cases.
- Required sources or definitions: accepted `F_SPR5`; quintic Hurwitz
  determinant checklist; fixed-numerator Kharitonov vertex-to-interval bridge
  for terminal use.
- Exact evidence needed:
  - finite cell list `C_j` in endpoint-compatible Routh-ratio variables;
  - replayable proof that the cells cover the full robust-Hurwitz endpoint
    domain after compactification;
  - per-cell exact numerator selector `b_j=(1,b1_j,...,b5_j)`, not restricted
    to one-pole form;
  - per-cell Hurwitz positivity and `F_i(t)>0` certificates for every vertex;
  - strict margin and adjacency/boundary ledger.
- Next owner/file target: Computation Auditor,
  `routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md` or
  `routes/bernstein_subdivision_spr5_positive_cover_1.md`.
- Statement-drift risk: medium. Main risk is replacing endpoint-domain
  coverage by coverage of independent vertex ratio orthants, or ignoring
  unbounded/boundary charts.
- Likely blockers: high-dimensional subdivision, endpoint-sharing equations,
  cell blow-up near Hurwitz boundary, algebraic selector complexity.
- Difference from current route: converts the existing local Bernstein sidecar
  into a declared finite cover architecture in ratio coordinates rather than
  adding another local cell.
- Generator/Verifier gates: Generator stays blocked until the atlas supplies
  a complete cover tree and per-cell certificates. Verifier needs structural
  review of coverage first, then detailed review of representative and
  exceptional cell certificates plus the fixed-`b` interval bridge.
- Counterexample or obstruction risks: a failed subdivision is only route
  diagnostics, not obstruction evidence.
- Verifier checkability: medium-high if the coverage tree is finite and exact.

### Route 2: Exact Margin-Tube Continuation Cover
- Summary: Use certified local positives as starting nodes and produce a
  finite graph of exact continuation tubes that transports a full `P^5`
  numerator through the robust-Hurwitz endpoint domain.
- Key idea: The `[0,1/4]` continuation shows one exact margin tube on the
  centered ray. Generalize the method by choosing exact paths in endpoint or
  compatible Routh coordinates, bounding changes in Hurwitz determinants and
  Bernstein coefficients, and updating the numerator by rational linear
  inequalities at each step.
- Candidate lemmas: local openness with explicit Bernstein/Sturm margin
  radius; exact numerator-update rule preserving `b0=1`; path-cover lemma for
  a finite graph of tubes; tube-overlap handoff lemma.
- Required sources or definitions: `F_SPR5`; compactified Bernstein positivity;
  Routh-ratio coordinate audit if paths use ratio variables.
- Exact evidence needed:
  - finite set of seed certificates, including `[0,1/4]` and boxes `A/B`;
  - declared path family or tube graph covering the endpoint domain;
  - exact Lipschitz/variation bounds for Hurwitz determinants and Bernstein
    coefficients on each tube;
  - exact rational step sizes and updated numerator coefficients;
  - proof that every endpoint family lies in at least one tube.
- Next owner/file target: Sketcher first for a narrow local-to-global tube
  bridge at `sketch/global_margin_tube_continuation_bridge_plan_1.md`, then
  Computation Auditor at `routes/global_continuation_spr5_cover_1.md`.
- Statement-drift risk: medium-high. The route must not turn numerical
  marching or connectedness heuristics into proof, and must keep the numerator
  fixed for each target family after construction.
- Likely blockers: robust-Hurwitz compatible path selection may be nonconvex;
  margins may collapse near boundary; tube overlaps may need algebraic rather
  than rational nodes.
- Difference from current route: uses the `[0,1/4]` local continuation as a
  certificate primitive for a finite graph cover, not as a longer one-parameter
  local statement.
- Generator/Verifier gates: Generator blocked until the tube graph gives full
  coverage and a replayable construction of one final numerator for every
  endpoint point. Verifier must check coverage, strict margins on tubes, and
  no dependence of `b` on the selected denominator inside an interval family.
- Counterexample or obstruction risks: uncovered tubes are queued handoff to
  Synthesis or obstruction inverse design, not terminal.
- Verifier checkability: medium if the graph is modest; low if coverage is
  only algorithmic without exact certificates.

### Route 3: Active-Frequency Primal Feasibility Atlas
- Summary: Partition endpoint space by algebraic active-frequency patterns and
  assign a full `P^5` numerator from exact primal feasibility data on each
  cell.
- Key idea: Common `SPR5` feasibility is linear in numerator coefficients and
  semi-infinite in `t`. Instead of searching for an obstruction dual, enumerate
  positive active patterns: selected vertices/frequencies where minima are
  controlled by equations `F_i(t)=margin` and `dF_i/dt=0`, then certify
  strict positivity on the whole half-line by Sturm or Markov-Lukacs identities.
- Candidate lemmas: finite active-pattern cell specification; algebraic
  selector isolation; strict slack recovery away from active frequencies;
  sign-invariant coverage of endpoint cells.
- Required sources or definitions: exact `F_SPR5`; `b0=1` normalization;
  Sturm/SOS positivity certificates on `[0,infty)`.
- Exact evidence needed:
  - active-pattern list and polynomial systems for selector coefficients and
    critical frequencies;
  - isolating intervals or rational selectors for each cell;
  - sign-invariant projection or equivalent exact coverage data;
  - per-cell all-frequency positivity certificates with strict margin;
  - explicit exclusion of WSPR, monic-only, and common-storage/KYP evidence.
- Next owner/file target: Computation Auditor,
  `routes/active_frequency_primal_spr5_cover_atlas_1.md`.
- Statement-drift risk: medium. It can drift into obstruction CAD or
  finite-row no-cert language unless the artifact is explicitly a positive
  primal atlas.
- Likely blockers: active-pattern explosion; selectors may lie on zero-margin
  boundaries; full projection data may be too large.
- Difference from current route: reuses LSIP structure positively, seeking
  exact primal selector cells rather than another no-common finite-support
  search.
- Generator/Verifier gates: Generator blocked until every cell has a selector
  and exact positivity certificate. Verifier must reject sampled active sets,
  floating minimizers, or cells without coverage proof.
- Counterexample or obstruction risks: if a cell has no positive selector, it
  becomes a queued obstruction handoff only after exact no-common data.
- Verifier checkability: medium.

### Route 4: Boundary-Stratified Routh Cover Plus Interior Core
- Summary: Separate the global problem into exact Routh-ratio boundary sectors
  and a compact interior core, with constructive full-`P^5` numerator templates
  on the sectors and Bernstein subdivision only on the core.
- Key idea: The global domain is difficult partly because ratio coordinates
  are unbounded and approach Hurwitz boundaries. Treat boundary/infinity faces
  as named sectors in compactified ratio variables, prove sector-specific
  dominance inequalities for a full `P^5` template, then use the existing
  local positive cells as calibration inside the remaining compact core.
- Candidate lemmas: compactified ratio-sector decomposition; exact asymptotic
  dominance for `F_SPR5`; sector template strictness; finite interior cover
  after removing certified boundary collars.
- Required sources or definitions: Routh-ratio inverse map; Hurwitz determinant
  strictness; `F_SPR5` strict margins.
- Exact evidence needed:
  - finite list of boundary/infinity sectors and their endpoint-compatibility
    constraints;
  - full `P^5` template on each sector, with positive leading and constant
    terms and no lower-order/WSPR replacement;
  - exact inequalities showing `F_i(t)>0` on sector collars for all vertices;
  - compact interior cover certificate for the remaining domain.
- Next owner/file target: Sketcher,
  `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`, with Computation
  Auditor sidecar `routes/routh_boundary_sector_spr5_cover_1.md`.
- Statement-drift risk: high. Boundary limits can silently become lower-order,
  weakly positive, or one-pole-only claims unless the exact `P^5` strictness
  ledger is enforced.
- Likely blockers: many boundary combinations, compatibility equations across
  four vertices, and maintaining uniform strict margins near but not on the
  Hurwitz boundary.
- Difference from current route: addresses the global/boundary obstruction to
  finite covering before attempting a full interior CAD or subdivision.
- Generator/Verifier gates: Generator blocked until every boundary sector and
  the residual core are covered. Verifier must separately audit sector
  strictness, compact-core coverage, and degenerate intervals.
- Counterexample or obstruction risks: an uncovered boundary sector should be
  sent to the obstruction Brainstormer/Synthesis queue, not stated as falsehood.
- Verifier checkability: medium-low initially; high only if sectors have small
  explicit inequality certificates.

### Route 5: Finite Full-`P^5` Template Library With Coverage Regions
- Summary: Build a finite library of exact full-`P^5` numerator templates and
  prove that their certified positivity regions cover the robust-Hurwitz
  endpoint domain.
- Key idea: Treat `(s+1)^5`, the `[0,1/4]` ray certificate, and boxes `A/B` as
  seed data for a template-discovery process, but enlarge the library with
  full five-parameter numerator templates from exact center-cell solves. Each
  template defines a semialgebraic region by Hurwitz and Bernstein/Sturm
  positivity inequalities; the proof object is the union coverage certificate.
- Candidate lemmas: exact template-region definition; finite-union coverage;
  fixed-template four-vertex certificate; selector fixedness per family.
- Required sources or definitions: `F_SPR5`; compactified Bernstein
  coefficients; fixed-numerator Kharitonov interval bridge.
- Exact evidence needed:
  - finite template list containing full `P^5` numerators, not only
    `(s+rho)^5`;
  - exact certified region for each template;
  - union coverage proof for all robust-Hurwitz endpoints;
  - per-template strict margins and endpoint-boundary handling.
- Next owner/file target: Computation Auditor,
  `routes/template_library_bernstein_spr5_cover_1.md`.
- Statement-drift risk: medium. Main risk is mistaking a broad template menu
  or sampled coverage for a finite exact cover.
- Likely blockers: finite template menu may need many cells; coverage proof is
  as hard as a CAD atlas unless region inequalities have special structure.
- Difference from current route: asks for coverage of certified positivity
  regions from a finite menu, not another isolated positive endpoint box.
- Generator/Verifier gates: Generator blocked until the template-region union
  has exact coverage and strict margins. Verifier must reject one-pole-only,
  sampled, or stress-box-only libraries.
- Counterexample or obstruction risks: template failure is nonterminal because
  the original target permits arbitrary full `P^5` numerators.
- Verifier checkability: medium-high for a small finite library; low for a
  large opaque CAD-generated union.

### Route 6: Hurwitz-Minor Positive-Combination Selector
- Summary: Search for a nonlocal algebraic selector whose compactified
  Bernstein coefficients are explicit positive combinations of Hurwitz
  determinants, interval widths, and positive Routh ratios on finitely many
  sign chambers.
- Key idea: The local centered certificates have simple affine Bernstein
  coefficient patterns, and boxes `A/B` have strong positive margins. Instead
  of covering by many cells, solve for full `P^5` numerator coefficients so
  every vertex Bernstein coefficient decomposes into accepted positive
  building blocks on a chamber. A finite chamber split handles sign choices or
  denominator ordering.
- Candidate lemmas: positive-combination identities for the 24 compactified
  Bernstein coefficients; chamber decomposition for signs/orderings; exact
  selector fixedness and `b0=1` strictness.
- Required sources or definitions: quintic Hurwitz determinants; Routh-ratio
  positivity; Bernstein positivity bridge.
- Exact evidence needed:
  - explicit formula or finite chamber formulas for `b1,...,b5`;
  - identities expressing all vertex Bernstein coefficients as sums of
    nonnegative multiples of certified positive quantities;
  - exact positivity of denominator-side quantities on every chamber;
  - coverage of all endpoint-compatible robust-Hurwitz cases.
- Next owner/file target: Sketcher or Computation Auditor. Best first target:
  `sketch/hurwitz_minor_positive_combination_spr5_bridge_plan_1.md`; if the
  identity search is computational, sidecar
  `routes/hurwitz_minor_positive_combination_spr5_search_1.md`.
- Statement-drift risk: medium-high. A vague "positive combination" claim can
  become target-equivalent unless every identity and chamber inequality is
  recorded.
- Likely blockers: the identities may not exist in simple form; chamber
  conditions may be too numerous; positivity of interval-width terms may not
  align across all four vertices.
- Difference from current route: attempts a nonlocal constructive rule in
  Hurwitz/Routh coordinates rather than a theorem-name bridge, one-pole rule,
  or brute-force local subdivision.
- Generator/Verifier gates: Generator blocked until a complete identity/chamber
  ledger exists. Verifier must check algebraic identities, chamber coverage,
  strict margins, and exact `P^5` normalization.
- Counterexample or obstruction risks: failed identity search is only
  diagnostic and should be queued to Synthesis, not treated as obstruction.
- Verifier checkability: high if identities are short; otherwise medium-low.

## Ranked Recommendation
1. Route 1, Routh-ratio Bernstein subdivision atlas. It is the most direct
   global-cover successor to the exact local positives and already matches the
   `routes/computation_routh_ratio_spr5_cell_cover_1.md` and
   `sketch/bernstein_cell_certificate_bridge_plan_1.md` ledgers.
2. Route 4, boundary-stratified Routh cover plus interior core. It handles the
   main weakness of a naive finite subdivision: unbounded and Hurwitz-boundary
   behavior.
3. Route 6, Hurwitz-minor positive-combination selector. It offers the best
   chance of a nonlocal constructive rule with compact verification if the
   identities exist.
4. Route 3, active-frequency primal feasibility atlas. It is exact and
   target-preserving but likely has heavy projection-pattern burden.
5. Route 2, exact margin-tube continuation cover. It is natural from
   `[0,1/4]`, but path coverage and margin collapse are serious blockers.
6. Route 5, finite full-`P^5` template library. It is useful as a fallback or
   implementation layer for Route 1, but by itself may repeat local-template
   accumulation without coverage.

Recommended best next owner for Synthesis 7: Computation Auditor for Route 1,
with target `routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md` or the
already queued `routes/bernstein_subdivision_spr5_positive_cover_1.md`.
Synthesis should require the first packet to start with compactified
Routh-ratio endpoint-domain definition, coverage certificate format, and a
small exact pilot cover containing the known `[0,1/4]` and `A/B` cells. If
that packet cannot define coverage precisely, reroute to Sketcher for
`sketch/routh_boundary_sector_spr5_bridge_plan_1.md` before further
computation.

## Search or Audit Needs
- Source Theorem Scout or Definition Auditor still needed before terminal use:
  fixed-numerator Kharitonov vertex-to-interval `SPR5` bridge, exact quintic
  vertex signs, exact `P^5` convention, strictness compatibility.
- Computation Auditor needed for any route using Routh-ratio compactification:
  endpoint-compatibility equations, boundary charts, coverage checksums.
- No broad theorem-name search is recommended from this packet.
- Obstruction handoff: only if a proposed cover produces an exact uncovered
  endpoint cell with no-common `P^5` certificate data; otherwise failures are
  nonterminal diagnostics.

BRAINSTORM_DONE output=routes/brainstorm_after_synthesis_6_global_cover_1.md
