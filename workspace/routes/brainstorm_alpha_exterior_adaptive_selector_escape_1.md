# Brainstorm Routes

## Constraint
adaptive-selector / selector-family escape routes for the 780 pending strict-exterior children; non-duplicative relative to the fixed `(s+1)^5` and rank-114 `b_alpha` closed-box tests; preserve exact `P^5` numerator, local alpha-exterior scope, and non-terminal status.

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/brainstormer.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/routh_bnd24_adaptive_p5_after_fixed_selector_failure_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`

## Candidate Routes

### Route 1: Active-Row Exact LP Selector Per Child
- Summary: For each pending refined child, solve a finite exact linear feasibility problem in the normalized selector variables `b1,...,b5` with `b0=1`, using the same compactified frequency slabs and height-corner Bernstein rows that produced the observed failures.
- Key idea: Every fixed height corner and frequency Bernstein row gives an affine inequality in `b1,...,b5` over `Q(alpha)`. Start with the recorded first-failing rows from ranks 334-337, solve for a strict margin, then replay all rows on the child. This is not a new theorem route; it is a stronger selector search within the existing certificate format.
- Candidate lemmas:
  - Certificate obligation: strict `P^5` normalization is valid because any accepted selector has `b0=1>0`, with monicity only a search chart.
  - Certificate obligation: for a proposed selector, the existing corner/slab Bernstein replay proves full-box `F_SPR5(t)>0` on the declared closed subbox after required upper-face handling.
- Required sources or definitions:
  - `F_SPR5(t)` row from `routes/computation_spr5_encoding_1.md`.
  - Coefficient field `Q(alpha)=Q[h]/(256h^4+4608h^3+65696h^2+251440h-11975)`.
  - Fixed-b Kharitonov bridge packet only after a selector has exact local ledgers.
- Likely blockers:
  - Some children include auxiliary upper faces `h_m=U_m`; a uniform closed-box margin may be impossible there even when the raw open cell is certifiable.
  - Exact LP over `Q(alpha)` may produce algebraic selectors outside `Q(alpha)` unless the solver is constrained to rational or `Q(alpha)` output.
- Counterexample or obstruction risks:
  - An infeasible finite row set is only a blocker for this finite certificate attempt unless it is upgraded to a valid LSIP dual on the intended child.
  - Failure on auxiliary upper faces must not be reported as no-common-`P^5` evidence.
- Difference from current route:
  - Current packets only tested two fixed selectors. This route lets each child choose a new exact selector but keeps the same exact order-five formula and replay ledger.
- Verifier checkability: high
- Next owner: Computation Auditor.

### Route 2: Finite Selector Library From Failure Signatures
- Summary: Build a small finite library of selectors indexed by strict mask, complement-band pattern, and first-failure signature, then assign each of the 780 children to the first selector that replays exactly.
- Key idea: The failure rows concentrate in a few types: low-frequency `k1` rows near upper `h5=U5`, mid-frequency `k2` rows, high-frequency `k1` rows for singleton strict masks, and all-high auxiliary alpha-boundary rows. Use these rows to choose correction directions from the known anchors
  ```text
  b_fixed=(5,10,10,10,5,1),
  b_high=(255,1000,1000,1000,326,8),
  b_alpha=(255,1000,1000,1000,beta,963/125),
  ```
  with finite rational or `Q(alpha)` parameters.
- Candidate lemmas:
  - Certificate obligation: every accepted library member is an exact `P^5` numerator with `b0=1`.
  - Certificate obligation: assignment of a selector id to a child is only bookkeeping; each child still needs its own selected/Hurwitz/frequency/endpoints/infinity replay.
- Required sources or definitions:
  - Failure tables from ranks 334-337.
  - `b_high` from `routes/routh_bnd24_adaptive_p5_after_fixed_selector_failure_1.md`.
  - `b_alpha` from `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`.
- Likely blockers:
  - A grid too close to the known anchors may repeat the rank-114 failure.
  - A very large grid can become less auditable than per-child LP.
- Counterexample or obstruction risks:
  - A selector library miss is only a library miss, not a no-selector certificate.
- Difference from current route:
  - It does not merely retry `(s+1)^5` or rank-114 `b_alpha`; it uses their failures to form a finite menu of adjusted exact selectors.
- Verifier checkability: high
- Next owner: Computation Auditor, with Regulator only if the library policy must be authorized before computation.

### Route 3: Open-Upper-Face Selector Certificates
- Summary: Split the positive-certification problem from the auxiliary upper faces `h_m=U_m`, then search adaptive selectors on the raw open strict cell using explicit endpoint ledgers rather than closed-box uniform margins.
- Key idea: Many size-1 and size-2 failures are zeros or negatives first detected on upper strict faces, especially `h5=U5`, which are local coefficient/Hurwitz boundary faces and not raw strict-exterior ownership. For such cells, certify either a closed truncation `h_m<=U_m-epsilon` with an adaptive selector, plus a separate exact top-collar/open-face certificate, or use a factor ledger that records the positive raw factors such as `U_m-h_m`.
- Candidate lemmas:
  - Certificate obligation: upper `OUT_m` faces are auxiliary and are not counted as raw strict-exterior coverage.
  - Certificate obligation: any top-collar certificate must keep strict inequalities strict on the open raw cell and must not use a boundary zero as a positive margin.
- Required sources or definitions:
  - Upper-bound ledger in `sketch/routh_bnd24_alpha_exterior_plan_1.md`.
  - Endpoint `t=0` and infinity conventions from `routes/computation_spr5_encoding_1.md`.
- Likely blockers:
  - Open semialgebraic certificates are harder to verify than closed-box Bernstein certificates.
  - Factor certificates can accidentally hide a nonuniform margin unless every positive factor is named in the ledger.
- Counterexample or obstruction risks:
  - Boundary zeros at `h_m=U_m` are expected auxiliary phenomena and must not be treated as target obstruction evidence.
- Difference from current route:
  - Current packets reject selectors on the full closed boxes. This route changes the certificate domain to match raw ownership before searching or rejecting adaptive selectors.
- Verifier checkability: medium
- Next owner: Computation Auditor; Definition Auditor only if the open-face certificate convention needs a formal accepted reading.

### Route 4: Active-Interpolation Selector Family
- Summary: For each failure class, choose five exact active rows and solve the five linear equalities that place a selector on a prescribed positive margin pattern; then replay all inequalities exactly.
- Key idea: Instead of an LP solver, use deterministic active sets from the recorded failing coefficients. For example, include low-frequency `k1` rows for `h5` upper-face failures, mid-frequency `k2` rows for size-4 and size-2 failures, and one high-frequency row to control the `b1,b2` side. The selector lies in `Q(alpha)` if the active matrix is invertible over `Q(alpha)`.
- Candidate lemmas:
  - Certificate obligation: active matrix determinant is nonzero with an exact sign or nonzero ledger.
  - Certificate obligation: solved selector coefficients and all replayed Bernstein rows have exact sign certificates.
- Required sources or definitions:
  - First-failure rows in ranks 334-337.
  - `Q(alpha)` arithmetic and sign isolation method from the strict-mask packets.
- Likely blockers:
  - A bad active set may solve to a selector with `b5<=0` or with poor high-frequency behavior.
  - Degenerate active matrices can introduce avoidable algebraic extensions.
- Counterexample or obstruction risks:
  - Failure of a chosen active interpolation pattern is not evidence against other selectors.
- Difference from current route:
  - It reuses observed failing coefficients constructively, rather than only reporting them as blockers.
- Verifier checkability: high if successful, medium during active-set search
- Next owner: Computation Auditor.

### Route 5: Mask-Level Semi-Infinite Feasibility With Finite-Support Gates
- Summary: Treat each refined child or grouped child family as a normalized affine LSIP in `b1,...,b5`, using height corners and compactified frequency `u in [0,1]`, and use finite-support certificates as routing gates.
- Key idea: For full-box selector certification, fixed height corners reduce the height dependence to finitely many affine row curves in the selector variables. The source-theorem LSIP packet supplies a finite-support alternative for a compact row family. A primal exact selector gives a replayable positive certificate; a dual finite-support failure only routes the child to subdivision or open-face handling unless it covers the exact intended row family.
- Candidate lemmas:
  - Certificate obligation: normalized `b0=1` and compactified rows match the exact `P^5` target.
  - Certificate obligation: any finite-support dual must state precisely whether it applies to the closed child, a truncated subbox, or the raw open semialgebraic contribution.
- Required sources or definitions:
  - `routes/source_theorem_lsip_farkas_spr5_1.md`.
  - `routes/computation_spr5_encoding_1.md`.
- Likely blockers:
  - Exact algebraic support frequencies may be hard to solve.
  - A closed-box LSIP dual may mostly rediscover auxiliary upper-face blockers.
- Counterexample or obstruction risks:
  - A local dual for a certificate domain is not a theorem counterexample or branch exhaustion.
- Difference from current route:
  - It upgrades selector search from a finite fixed-selector replay to an exact feasibility/certificate framework for the whole selector chart.
- Verifier checkability: medium
- Next owner: Computation Auditor; Source Theorem Scout only if a new LSIP variant beyond the existing packet is invoked.

### Route 6: Two-Stage Selector Normalization And Rationalization
- Summary: Permit exact selectors first in `Q(alpha)`, then try to rationalize them to nearby rational selectors with certified sign intervals, so later packets stay easier to verify.
- Key idea: Exact LP or active interpolation may return `Q(alpha)` coefficients. If all replayed rows have an explicit positive margin in `Q(alpha)`, compute rational intervals for `b1,...,b5` inside the feasible sign chamber and choose a rational point when possible. If rationalization fails, keep the `Q(alpha)` selector with its defining field ledger.
- Candidate lemmas:
  - Certificate obligation: selector normalization remains `b0=1`; rationalization changes only `b1,...,b5`.
  - Certificate obligation: every row sign is stable on the declared rational selector box before selecting a rational point.
- Required sources or definitions:
  - Existing `Q(alpha)` sign method from ranks 334-337.
  - Exact row formula from `routes/computation_spr5_encoding_1.md`.
- Likely blockers:
  - Some selectors may lie near a true sign boundary and resist rationalization.
  - Rationalizing too early may lose feasible selectors that exist cleanly in `Q(alpha)`.
- Counterexample or obstruction risks:
  - A failed rationalization is not a failed adaptive selector.
- Difference from current route:
  - Current rank-114 selector is one fixed `Q(alpha)` point. This route makes the field choice part of the certificate policy and prefers rational output only when exact margins allow it.
- Verifier checkability: high
- Next owner: Computation Auditor.

## Ranked Recommendation
1. Route 1, Active-Row Exact LP Selector Per Child: highest expected payoff because it directly addresses the 780 pending children, keeps the existing full replay format, and can use the recorded failing rows immediately.
2. Route 3, Open-Upper-Face Selector Certificates: necessary companion for singleton and `h5`-involving failures where the current closed-box domain includes non-raw boundary zeros.
3. Route 2, Finite Selector Library From Failure Signatures: good amortization if Route 1 finds repeated selector patterns; especially useful before producing 780 unrelated selector ledgers.
4. Route 4, Active-Interpolation Selector Family: strong exact fallback when LP tooling is awkward; best used after clustering failure signatures.
5. Route 6, Two-Stage Selector Normalization And Rationalization: use as a certificate-quality layer after selectors are found, not as the first search step.
6. Route 5, Mask-Level Semi-Infinite Feasibility With Finite-Support Gates: conceptually clean and useful for blockers, but likely heavier than needed before per-child finite LP and open-face splitting are tried.

## Search or Audit Needs
- Computation Auditor: finite exact LP/active-row selector search over `Q(alpha)` for the 780 child ledgers.
- Computation Auditor: open-upper-face or strict-coordinate subdivision certificate policy for failures occurring only on `h_m=U_m`.
- Regulator or Synthesis: authorize adaptive selectors if the active route policy still restricts computation to `(s+1)^5` and rank-114 `b_alpha`.
- Source Theorem Scout: only needed if a new semi-infinite alternative beyond `routes/source_theorem_lsip_farkas_spr5_1.md` is used.

BRAINSTORMER_DONE output=routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md
