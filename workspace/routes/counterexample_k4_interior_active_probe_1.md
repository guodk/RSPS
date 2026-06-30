# Counterexample / Obstruction Search

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/counterexample-hunter.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/counterexample_hunter.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/recovery/k4_boundary_only_route_update_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/definition_k4_taxonomy_mapping_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- Existing text artifacts under `/home/gdk/guodk/RSPR/workspace/{logs,routes,recovery,sketch}`.

No external search was run. In particular, no search was made for an original
fifth-order SPR counterexample outside the current workspace.

## Accepted Reading Used
- Definitions:
  - The target is the fifth-order interval-family robust SPR synthesis problem
    in `problem_5th_interval_family.md`.
  - The authoritative local lowercase Kharitonov vertices are those in
    `sketch/target_contract.md`:
    `k1=(l1,u2,u3,l4,l5)`, `k2=(u1,l2,l3,u4,u5)`,
    `k3=(u1,u2,l3,l4,u5)`, and `k4=(l1,l2,u3,u4,l5)`.
  - The tested observation is local and non-terminal: whether existing
    workspace artifacts already contradict the claim that the special vertex
    appears only as boundary-active and not as an interior structural witness.
- Conventions:
  - I distinguish local lowercase `k4` from the expert uppercase `K4`.
  - `routes/definition_k4_taxonomy_mapping_1.md:73-85` records material
    ambiguity: source/standard `K4` means local `k4`, while the
    high-corner/Delta4-critical expert `K4` would mean local `k2`.
  - A fixed-selector failure, active-row replay failure, or heuristic stress
    row is not no-common-`P^5` evidence.
- Ambiguity remaining: YES. The special vertex label is not fixed without the
  expert endpoint-sign table or an explicit adoption of the conditional
  `K4_ANCHOR` reading.

## Search Scope and Negative Evidence
- Scope searched: 502 existing text files under
  `/home/gdk/guodk/RSPR/workspace/{logs,routes,recovery,sketch}`, plus
  `STATUS.md`, `problem_5th_interval_family.md`, and `sketch/target_contract.md`.
- Lowercase `k4` coverage: `rg` found `k4`/`k_4` in 295 files, mostly vertex
  definitions, four-vertex Hurwitz ledgers, and certificate bookkeeping.
- Proximity hits for lowercase `k4` near
  `first|active-row|interior|structural|witness|non-boundary|obstruction|blocker`
  reduced to three substantive lines, all in
  `routes/counterexample_after_synthesis_4_1.md:55`,
  `routes/counterexample_after_synthesis_4_1.md:93`, and
  `routes/counterexample_after_synthesis_4_1.md:131`.
- Exact searches for lowercase `k4` with `active-row`/`active row` returned no
  hits in the searched scope.
- Exact searches for lowercase `k4` with `structural witness` or
  `interior witness` returned no accepted evidence hits in the searched scope.
  The only matching structural-witness language outside this artifact was the
  recovery dispatch itself, not evidence.
- Negative evidence strength: moderate-high for current text-indexed
  workspace logs/routes/recovery/sketch. It is not a mathematical proof of the
  observation and does not cover PDFs, PNG pages, raw source text outside the
  route/log corpus, missing sidecar artifacts, or unrun computations.

## Candidates

### Candidate 1: lower-case `k4` heuristic one-pole stress in Synthesis-4 boxes
- Object or obstruction:
  - `routes/counterexample_after_synthesis_4_1.md` contains three non-terminal
    rational endpoint-box candidates where a dense heuristic one-pole probe
    found its best sampled negative value at local lowercase `k4`:
    - Candidate 1: line 55, vertex `k4`, finite frequency
      `t approximately 59.56621435290109`, and
      `rho approximately 3.801893963205613`.
    - Candidate 2: line 93, vertex `k4`, finite frequency
      `t approximately 13.33521432163324`, and
      `rho approximately 1.9952623149688797`.
    - Candidate 3: line 131, vertex `k4`, finite frequency
      `t approximately 21.134890398366476`, and
      `rho approximately 1.9952623149688797`.
- Hypotheses audit:
  - The same candidate packet states that the boxes are rational and pass exact
    Kharitonov Hurwitz determinant checks.
  - `routes/counterexample_after_synthesis_4_replay_1.md:112-115` records exact
    determinant replay for Candidates 1-4, all positive.
- Claimed conclusion failure:
  - This is not an accepted conclusion failure. The packet itself calls these
    "non-terminal candidate only" lines.
  - The evidence may pressure the local observation only in a weak sense:
    local `k4` appears as the sampled worst vertex for interior finite
    frequency one-pole stress, not merely as a named boundary-active endpoint.
- Boundary/degenerate dependence:
  - These three hits are not described as Hurwitz-boundary hits; they are
    finite-frequency, positive-`rho` heuristic stress rows.
  - They are also not active-row certificates and not structural cutpoint
    witnesses.
- Confidence: low.
- Required verifier audit:
  - No Verifier audit is appropriate from this data alone.
  - `routes/counterexample_after_synthesis_4_replay_1.md:100` records that no
    exact obstruction certificate was found, and lines 132-149 record LSIP
    replay failures for Candidates 1-3. Any renewed use would require a
    Computation Auditor to produce exact replayable data first.

### Candidate 2: conditional special-vertex hit if expert `K4` means local `k2`
- Object or obstruction:
  - This is not a lowercase `k4` hit. It is a conditional pressure hit under
    the Definition Auditor's `K4_ANCHOR` reading:
    `routes/definition_k4_taxonomy_mapping_1.md:48-50` says expert `K4`
    maps to local `k2` if the expert means the high-corner `Delta4` event or
    endpoint pattern `(u1,l2,l3,u4,u5)`.
  - Under that conditional reading, existing files contain first-blocker and
    interior-witness evidence for the special vertex:
    - `routes/routh_centered_ray_height_frontier_1.md:8-10` records exact
      first blockers `S4(k2)=2Delta4-Delta3<0` or `S4(k2)<0` at
      `H=1/50`, `1/40`, and `1/25`.
    - `STATUS.md:129` says the algebraic boundary sign-ledger completed
      selected/Hurwitz ledgers and that the current selector fails at an exact
      interior witness.
    - `routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md:148-161`
      identifies the failing vertex as `k2` at an interior point and proves
      the fixed selector's compactified all-frequency numerator is negative.
    - `routes/routh_bnd24_mixed_collar_3010897_64000000_301091_6400000_N35_certificate_1.md:204-211`
      records a strict raw-selected interior witness with `S_24(k2)<0`.
    - `routes/routh_bnd24_mixed_collar_3010897_64000000_301091_6400000_N53_certificate_1.md:218-229`
      records another strict raw-selected interior witness with `S_24(k2)<0`.
- Hypotheses audit:
  - These packets are local certificate/selector packets. They are not target
    counterexamples and do not prove no common `P^5` numerator.
  - `routes/definition_k4_taxonomy_mapping_1.md:73-85` says the mapping from
    expert uppercase `K4` to local lowercase vertices remains materially
    ambiguous.
- Claimed conclusion failure:
  - If, and only if, the "special vertex" in the observation is the
    high-corner/Delta4-critical expert `K4`, this existing local `k2` evidence
    may contradict "only boundary active" because it records first blockers
    and strict raw-selected interior witnesses.
  - If the observation uses source/standard numbering, this evidence is about
    local `k2`, not local `k4`, and does not contradict the lowercase `k4`
    version.
- Boundary/degenerate dependence:
  - Mixed: the high-corner `k2,Delta4=0` is boundary-only in
    `routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md:74`
    and `:115`, but the fixed-selector failure and selected-slot witnesses
    listed above are stated at interior points.
- Confidence: medium as conditional pressure against the expert-label
  observation; low as evidence about local lowercase `k4`.
- Required verifier audit:
  - No Verifier audit for a counterexample is appropriate. A Regulator or
    human clarification should first fix the expert-to-local vertex mapping.

## No-Go or Risk Notes
- The Computation Auditor sidecar named in
  `/home/gdk/guodk/RSPR/workspace/recovery/k4_boundary_only_route_update_1.md:60`
  was not present in the workspace during this probe. This limits the strength
  of the active-row/first-blocker audit.
- Existing active-row replay packets do not show lowercase `k4` as active.
  Representative active-row tables instead show `k1` or `k2` replay failures:
  `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md:225-238`
  and
  `routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md:210-215`.
- Existing accepted Hurwitz-boundary packets tend to isolate the critical
  high-corner event at local `k2,Delta4`, while recording strict positivity for
  local `k1,k3,k4`; see
  `routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md:115-136`.
- The lower-case `k4` heuristic stress hits are not active-row data, not
  structural cutpoint data, not no-common-`P^5` evidence, and not terminal
  obstruction candidates.
- A future bridge lemma must not cite "K4" without a sign pattern or an
  explicit adoption of the Definition Auditor mapping.

## Recommendation
HUMAN_CLARIFICATION

Reason: no accepted lowercase `k4` first-blocker, active-row, interior
structural-witness, or non-boundary obstruction evidence was found in the
searched workspace scope. However, if the special vertex in the observation is
the expert high-corner `K4` rather than source/standard lowercase `k4`, then
existing local `k2` first-blocker and interior-witness packets are conditional
contrary evidence and must be resolved before a boundary-only bridge is used.

COUNTEREXAMPLE_HUNTER_DONE output=/home/gdk/guodk/RSPR/workspace/routes/counterexample_k4_interior_active_probe_1.md
