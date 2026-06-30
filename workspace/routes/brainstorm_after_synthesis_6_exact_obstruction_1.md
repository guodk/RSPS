# Brainstorm Routes

## Constraint
Exact no-common-`P^5` obstruction inverse design only.

The successful future branch must produce a rational or algebraic robustly
Hurwitz monic quintic endpoint box and an exact certificate ruling out every
normalized common exact-order-five numerator

```text
b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5.
```

This packet deliberately excludes old rational finite-support row replays,
old finite support pools, Candidate 4, WSPR-only evidence, lower-order
numerators, one-pole failure, common-`P` or common-storage restrictions,
sampled/floating/tool-absence evidence, same-frequency rectangle evidence,
projective closure-only evidence, and boundary or degenerate terminal
language.

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/brainstormer.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `recovery/branch_recovery_after_synthesis_6.md`
- `routes/regulator_after_synthesis_6_1.md`
- `routes/synthesis_6.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`
- `routes/exact_sos_moment_dual_spr5_ansatz_1.md`
- `routes/exact_kyp_margin_dual_spr5_certificate_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/qe_cad_common_spr5_decision_atlas_1.md`

`memory.md` was searched for under the workspace and immediate parent
directories; no file was present there.

## Shared Exact Row Notation
For a Kharitonov vertex `a=(a1,...,a5)` and normalized numerator variable
`x=(b1,...,b5)`, use the audited row

```text
F_a(t;x)=q_a(t)+v_a(t).x,   t>=0,

q_a(t)=t^5-a2 t^4+a4 t^3,

v_a(t)=(
  a1 t^4-a3 t^3+a5 t^2,
  -t^4+a2 t^3-a4 t^2,
  -a1 t^3+a3 t^2-a5 t,
  t^3-a2 t^2+a4 t,
  a1 t^2-a3 t+a5).
```

Endpoint boxes must use the accepted vertex pattern

```text
k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
```

Every terminal obstruction must include exact Hurwitz determinant tables for
these four vertices and the normalization ledger `b0>0 -> b0=1`.

## Candidate Routes

### Route 1: Inverse Row-Geometry LSIP Circuit
- Summary: build the finite-support dual certificate first, then solve
  backwards for an endpoint box whose Kharitonov rows realize that certificate.
- Key idea: prescribe a new algebraic support skeleton
  `(i_m,t_m,lambda_m)`, with support size `6` or `7`, and solve the exact
  inverse equations
  ```text
  sum_m lambda_m v_{k_{i_m}}(t_m)=0 in K^5,
  sum_m lambda_m q_{k_{i_m}}(t_m)=-eta,  eta>0,
  lambda_m>0,  t_m>=0,
  ```
  where `K` is an explicitly recorded rational or algebraic field. The
  endpoint unknowns enter only through the Kharitonov vertices. This should
  use new algebraic supports obtained as unknowns or as roots of the inverse
  system, not old rational rows, fixed `Q(sqrt(5))` pools, or Candidate 4.
- Endpoint generation mechanism: choose balanced multi-vertex skeletons such
  as `2+2+1+1` or `2+2+2+1` rows across the four vertices; impose endpoint
  compatibility through `l_j,u_j`; add interior constraints
  `u_j-l_j=delta_j^2>0`, `Delta_r(k_i)>h_r^2>0`, and `eta=e^2>0`.
  Solve by elimination or rational-univariate representation; rationalize
  only after exact sign margins survive.
- Candidate lemmas: no new target lemma. Uses the already sourced compact
  strict LSIP/Farkas alternative for fixed normalized common `SPR5`.
- Required sources or definitions: audited `F_SPR5`; LSIP/Farkas certificate
  theorem; fixed-numerator Kharitonov bridge before terminal interval use.
- Exact certificate format: endpoint box; four exact vertices; exact
  support frequencies with minimal polynomials and isolating intervals;
  nonnegative multipliers with exact positivity signs; five cancellation
  identities; exact negative constant `-eta`; Hurwitz determinant table;
  strictness and `b0=1` ledger.
- Next owner/file target: Counterexample Hunter at
  `routes/counterexample_general_algebraic_active_set_spr5_1.md`, then
  Computation Auditor replay at
  `routes/lsip_general_algebraic_active_set_replay_spr5_1.md`.
- Statement-drift risk: medium-high. The route must not report a locator,
  rounded active set, finite-pool no-cert, boundary circuit, or one-pole
  failure as an obstruction.
- Likely blockers: high-dimensional elimination, ensuring all `lambda_m`
  are positive, keeping the endpoint box robustly Hurwitz, and avoiding
  same-frequency or nearly degenerate support geometry.
- Counterexample or obstruction risks: if the inverse equations force
  `u_j=l_j`, `eta=0`, `lambda_m=0`, or a failed Hurwitz determinant, the
  packet is nonterminal recovery data only.
- Difference from current route: previous LSIP work replayed fixed rational
  or small algebraic row pools and a decoupled quadratic-root circuit. This
  route solves for the row geometry and endpoints jointly.
- Verifier checkability: high after exact data exist.
- Proof-review/Verifier gates: ProofReview must first check target
  preservation, exact positivity of multipliers, negative constant,
  robust-Hurwitz hypotheses, and exclusion of old rows/Candidate 4. Fresh
  structural and detailed Verifier review follows only after that packet is
  complete.

### Route 2: Binomial-Center Anisotropic Dual-Margin Box
- Summary: inverse-design a robust Hurwitz box near a stable binomial center,
  but make the obstruction certificate full-`P^5` LSIP data rather than a
  one-pole or local-positive statement.
- Key idea: set a stable center
  ```text
  c(R)=(5R,10R^2,10R^3,5R^4,R^5),  R>0,
  l_j=c_j(R)-w_j^-,  u_j=c_j(R)+w_j^+,
  ```
  with independent anisotropic widths. Use exact dual rows from Route 1, but
  solve the cancellation equations in the smaller variables
  `(R,w^-_j,w^+_j,t_m,lambda_m)`. Robust Hurwitz can be pursued by requiring
  width bounds `0<w_j^\pm<theta_j c_j(R)` plus exact determinant margins.
- Endpoint generation mechanism: choose new rational/algebraic anisotropy
  patterns, not the centered positive cells as terminal evidence and not old
  Candidates 1-4. First solve the LSIP inverse equations over the binomial
  template; then pick an interior algebraic sample with strict determinant
  margins and strict dual margin.
- Candidate lemmas: a local determinant-margin persistence lemma may be
  requested only after a concrete algebraic sample exists; it must remain a
  check of the supplied box, not a universal theorem.
- Required sources or definitions: audited Hurwitz determinant checklist;
  LSIP/Farkas certificate theorem; exact `P^5` normalization.
- Exact certificate format: algebraic `R`, widths, endpoints, vertices,
  determinant table, dual support rows, exact multipliers, cancellations,
  and negative constant. The fact that the center is binomial is not part of
  the certificate except as endpoint provenance.
- Next owner/file target: Counterexample Hunter at
  `routes/counterexample_binomial_anisotropic_dual_margin_spr5_1.md`; replay
  by Computation Auditor if an exact packet is found.
- Statement-drift risk: medium. The route must not become a one-pole
  numerator failure route or a centered-ray positive continuation route.
- Likely blockers: binomial neighborhoods may be too positive; large
  anisotropy may break Hurwitz determinants before the dual margin becomes
  negative.
- Counterexample or obstruction risks: near-boundary determinant stress is
  insufficient; the selected sample must be strictly interior and certified by
  a full no-common normalized `P^5` dual.
- Difference from current route: prior centered cells certified positivity
  for `(s+1)^5`. This route uses a binomial denominator center only as a
  robust-Hurwitz coordinate system for inverse-designing a full LSIP
  obstruction.
- Verifier checkability: high if exact LSIP data are supplied.
- Proof-review/Verifier gates: same as Route 1, with an extra check that no
  one-pole or local-positive conclusion is being used as negative evidence.

### Route 3: Non-Atomic Markov-Lukacs Moment-Dual Inverse Design
- Summary: choose exact moment-cone data first and solve the linear endpoint
  equations they impose, avoiding the already closed atomic support pools.
- Key idea: for each vertex `i`, choose a moment vector
  `y_i=(y_i0,...,y_i5)` in the `[0,infty)` moment cone by exact Gram factors
  for
  ```text
  M0(y_i)=[y_{p+q}]_{p,q=0}^2 >=0,
  M1(y_i)=[y_{p+q+1}]_{p,q=0}^2 >=0.
  ```
  The cancellation equations are linear in the vertex coefficients:
  ```text
  sum_i (a_i1 y_i4 - a_i3 y_i3 + a_i5 y_i2)=0,
  sum_i (-y_i4 + a_i2 y_i3 - a_i4 y_i2)=0,
  sum_i (-a_i1 y_i3 + a_i3 y_i2 - a_i5 y_i1)=0,
  sum_i (y_i3 - a_i2 y_i2 + a_i4 y_i1)=0,
  sum_i (a_i1 y_i2 - a_i3 y_i1 + a_i5 y_i0)=0,
  ```
  and the contradiction constant is
  ```text
  sum_i (y_i5 - a_i2 y_i4 + a_i4 y_i3) < 0.
  ```
- Endpoint generation mechanism: pick low-rank or full-rank rational/algebraic
  Gram templates for `M0,M1`, solve the above linear equations plus
  Kharitonov endpoint compatibility for `l_j,u_j`, then require
  `u_j-l_j>0`, exact Hurwitz determinant margins, and negative constant.
- Candidate lemmas: none beyond the Markov-Lukacs moment-cone dual
  certificate already scoped by computation packets; if a non-atomic dual is
  used, the moment-to-nonnegative-functional bridge must be recorded.
- Required sources or definitions: exact positivity-on-half-line dual pairing;
  audited `F_SPR5`; exact `P^5` normalization.
- Exact certificate format: endpoint box; vertices; four moment vectors;
  exact PSD certificates for `M0(y_i)` and `M1(y_i)` by Gram factors or
  principal minors; the five cancellation equations; exact negative
  contradiction constant; Hurwitz table.
- Next owner/file target: Computation Auditor at
  `routes/sos_moment_inverse_design_spr5_obstruction_1.md`.
- Statement-drift risk: medium. The packet must not return an atomic
  finite-pool no-cert, floating SDP ray, or weak `>=0` boundary-only
  infeasibility.
- Likely blockers: finding moment vectors that solve endpoint compatibility
  while keeping all endpoints ordered and Hurwitz; exact PSD rationalization.
- Counterexample or obstruction risks: if the negative constant depends on
  noncertified PSD signs or a limiting weak functional, the route is not
  proof-review-ready.
- Difference from current route: the previous SOS branch used declared atomic
  support pools. This route designs non-atomic Hankel moment data and derives
  the endpoint box from those data.
- Verifier checkability: high if the Gram and cancellation tables are small.
- Proof-review/Verifier gates: ProofReview must audit the moment functional
  as a necessary-condition contradiction for all normalized `P^5`
  numerators, then fresh Verifier checks exact PSD signs, cancellations, and
  target hypotheses.

### Route 4: Separate-Storage KYP Dual Matrix Inverse Design
- Summary: construct exact separate-storage KYP dual matrices directly, then
  solve for endpoint coefficients making their cancellation table hold.
- Key idea: keep independent storage for the four vertices. Choose exact PSD
  Gram factors for `U_i in S^5_+` and `V_i in S^6_+` and impose the dual
  identity
  ```text
  sum_i <U_i, P_i-rho I>
    + sum_i <V_i, -M_i(b,P_i)-rho I>
    = gamma0 - gamma1 rho,
  ```
  with exact cancellation of every independent storage entry and all
  `b1,...,b5`, `gamma0<0`, and `gamma1>0`.
- Endpoint generation mechanism: use low-rank algebraic Gram templates for
  `U_i,V_i`; solve the resulting linear/polynomial cancellation equations for
  the vertex coefficients under Kharitonov compatibility; then certify
  `l_j<u_j`, exact Hurwitz determinants, and the strict margin contradiction.
- Candidate lemmas: no common-storage or common-`P` lemma is allowed. The only
  KYP bridge needed is the fixed-denominator strict positive-real/KYP
  equivalence with separate `P_i`.
- Required sources or definitions: exact KYP formulation for Definition 11.1;
  strictness and normalization ledger from the computation encoding.
- Exact certificate format: endpoints; vertices; companion matrices `A_i`,
  shared `B`, affine `C_i(b)` rows; PSD matrices `U_i,V_i` with Gram factors;
  full storage and numerator cancellation table; exact `gamma0<0`,
  `gamma1>0`; Hurwitz determinant table.
- Next owner/file target: Computation Auditor at
  `routes/kyp_dual_inverse_design_spr5_obstruction_1.md`.
- Statement-drift risk: medium-high. The route must not use common-`P`,
  common-storage infeasibility, numerical SDP status, or weak boundary KYP
  failure.
- Likely blockers: large cancellation table, PSD template rigidity, and
  exact rational/algebraic Gram construction.
- Counterexample or obstruction risks: a failed finite rank-one atom search is
  not evidence; only the actual exact dual matrices can support an
  obstruction.
- Difference from current route: prior KYP work closed small rank-one atom
  universes. This route chooses full matrix dual data and endpoints jointly.
- Verifier checkability: medium-high; high if matrices are sparse and the
  cancellation table is explicit.
- Proof-review/Verifier gates: ProofReview must check separate-storage
  nonconservatism and strict margin semantics. Fresh Verifier must then check
  PSD certificates, all cancellations, Hurwitz, and interval-family bridge
  obligations.

### Route 5: Low-Parameter Endpoint-Cell CAD Obstruction
- Summary: search for one exact endpoint cell with a complete
  Sturm-Habicht/CAD certificate of no normalized common numerator, rather
  than a full global atlas.
- Key idea: define a small endpoint template
  ```text
  l_j=p_j(r,s),  u_j=q_j(r,s)
  ```
  with rational polynomial functions, strict interior inequalities
  `l_j<u_j`, and exact Hurwitz margins on a small algebraic parameter cell.
  For one algebraic sample or cell, prove the formula
  ```text
  forall x in R^5, exists i in {1,2,3,4}, exists t>=0:
      F_{k_i}(t;x) <= 0
  ```
  by projection polynomials, sign-invariant cells in numerator space, and
  Sturm witnesses in `t`.
- Endpoint generation mechanism: inverse-design the template around a
  prospective active-set or moment-dual stress pattern, then shrink to a
  rational/algebraic parameter cell whose Hurwitz determinants have explicit
  positive lower signs. Do not use projective closure contact or a boundary
  crossing as the terminal statement.
- Candidate lemmas: a local CAD-cell soundness lemma may be needed after the
  actual projection data exist; it should only say that the finite sign-cell
  ledger proves the displayed quantified formula for the supplied box/cell.
- Required sources or definitions: audited `F_SPR5`; exact real-root/Sturm
  sign machinery; fixed-numerator Kharitonov bridge before interval-family
  terminal use.
- Exact certificate format: endpoint cell or algebraic sample; projection
  polynomial list; cell tree over `x=(b1,...,b5)`; for every numerator cell,
  a vertex index and exact `t`-cell or Sturm-Habicht sign proof showing
  `F_i<=0`; Hurwitz table and strictness/normalization ledger.
- Next owner/file target: Computation Auditor at
  `routes/cad_sturm_habicht_inverse_cell_spr5_obstruction_1.md`.
- Statement-drift risk: high. Partial CAD, uncovered cells, closure-only
  tangency, tool absence, or local positive cells must remain nonterminal.
- Likely blockers: CAD size even in a low-parameter template; keeping the
  certificate replayable and not tool-transcript-only.
- Counterexample or obstruction risks: any uncovered numerator cell or
  witness depending on a boundary denominator invalidates terminal use.
- Difference from current route: the prior CAD packet tried an atlas direction
  and produced local positives only. This route asks for one deliberately
  inverse-designed obstruction cell with full coverage of numerator variables.
- Verifier checkability: medium if the cell ledger is small; low if the CAD
  transcript is too large to replay independently.
- Proof-review/Verifier gates: ProofReview must audit coverage of all
  normalized numerator space and all target hypotheses before any Verifier
  check. Verifier should require independently replayable projection/Sturm
  data, not solver output alone.

## Ranked Recommendation
1. Route 1, Inverse Row-Geometry LSIP Circuit. It has the cleanest terminal
   certificate if it succeeds: exact endpoints plus finite algebraic rows,
   positive multipliers, cancellations, and a negative constant. It is also
   materially different from old row-pool replay because the row geometry and
   endpoint box are solved jointly.
2. Route 3, Non-Atomic Markov-Lukacs Moment-Dual Inverse Design. It moves
   beyond finite atomic support pools while retaining exact, verifier-readable
   PSD and cancellation data.
3. Route 4, Separate-Storage KYP Dual Matrix Inverse Design. This is a strong
   alternate if exact Gram templates can be kept sparse; it must remain
   separate-storage.
4. Route 2, Binomial-Center Anisotropic Dual-Margin Box. This is useful as a
   constrained candidate generator, but it may stay in the positive local
   region too long.
5. Route 5, Low-Parameter Endpoint-Cell CAD Obstruction. It is conceptually
   decisive but has the highest replay burden.

Best next owner for Synthesis 7: Counterexample Hunter for Route 1 at
`routes/counterexample_general_algebraic_active_set_spr5_1.md`, with an
explicit handoff condition to Computation Auditor only after exact algebraic
endpoint/support data are recorded. Generator and Verifier should remain
blocked until proof-review accepts a complete obstruction packet.

## Search or Audit Needs
- Computation Auditor replay is mandatory for any exact candidate produced by
  Routes 1 or 2.
- Routes 3 and 4 need exact PSD/Gram data, not floating SDP rays.
- Route 5 needs replayable CAD/Sturm-Habicht projection and cell data, not a
  tool-status report.
- Any terminal obstruction still needs the fixed-numerator Kharitonov
  vertex-to-interval `SPR5` bridge and exact fifth-order vertex pattern
  source-audited before final interval-family use.
- ProofReview is required before Verifier for any obstruction-ready packet.

BRAINSTORM_DONE output=routes/brainstorm_after_synthesis_6_exact_obstruction_1.md
