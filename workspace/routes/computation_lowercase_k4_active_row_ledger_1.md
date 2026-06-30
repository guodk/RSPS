# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_kstar_candidate_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/kstar_anonymous_special_vertex_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/k4_boundary_only_pattern_split_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_kstar_candidate_boundary_only_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_k4_boundary_active_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/counterexample_k4_interior_active_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/counterexample_after_synthesis_4_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/counterexample_after_synthesis_4_replay_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_sd1_subchildren_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_transition_collar_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/positive_basis_spr5_cell_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/sector_center_midpoint_spr5_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`

## Finite Universe
- Scope: `STD/SOURCE` local vertex only,
  `k4=(l1,l2,u3,u4,l5)`.
- Evidence universe: the files listed above and only the rows already recorded
  in those files.
- No fresh enumeration, full-workspace search, proof writing, counterexample
  writing, three-vertex reduction, or final assembly is part of this audit.
- Reproducibility commands used before writing this minimal ledger:
  ```sh
  wc -l <listed input files>
  sha256sum <listed input files>
  rg -n 'local `k4`|lowercase `k4`|heuristic one-pole|active-row|first-failure witness|strict interior witness' <listed route/plan files>
  rg -n 'Dense heuristic one-pole|best sampled value|NO_CANDIDATE_CERT|rho = 2393/5000' routes/counterexample_after_synthesis_4_1.md routes/counterexample_after_synthesis_4_replay_1.md
  ```

## Local k4 Ledger

| Category | Local `k4` classification in this finite scope | Status |
|---|---|---|
| Boundary bookkeeping | Present on closed auxiliary/coefficient-bound faces. Recorded examples include `h1=U1` giving `a1(k1)=a1(k4)=0`, `h2=U2` giving `a2(k2)=a2(k4)=0`, and `h5=U5` giving `a5(k1)=a5(k4)=0`. These are OUT/Hurwitz-boundary bookkeeping factors, not open-interior ownership. | accepted scoped bookkeeping |
| Ordinary four-vertex check | Present. Local `k4` is included with `k1,k2,k3` in the accepted fixed four-vertex Hurwitz and SPR/all-frequency checks, including transition-collar and one-parameter cell certificates. | accepted ordinary check |
| Active row | No accepted lowercase-`k4` active-row certificate is recorded in the finite scope. Existing active-row replay attempts found failed selector candidates, with representative first failed active rows at `k1` or `k2`, not accepted `k4` active-row evidence. | not found / not accepted |
| Structural row | No accepted lowercase-`k4` structural row is recorded. The accepted directed rows in the read strict-alpha factor ledger are `S_23=2 Delta3(k2)-Delta2(k2)`, coordinate-5 `S_15=2 Delta5(k1)-Delta4(k1)`, and `k2,Delta4`; none is a local-`k4` structural row. | not found / not accepted |
| First-failure witness | No accepted lowercase-`k4` first-failure witness is recorded. Recorded first-failure and deterministic-rule failures in the audited packets involve other local vertices or failed selector policies. | not found / not accepted |
| Selector first-blocker | No accepted lowercase-`k4` selector first-blocker is recorded. The representative active-row and selector replay blockers listed in the read packets are at `k1`, `k2`, or `k3` depending on the lane. | not found / not accepted |
| Strict interior witness | No accepted lowercase-`k4` strict interior witness is recorded. The Counterexample Hunter text-indexed probe found no accepted local-`k4` active-row, structural-witness, interior-witness, or first-blocker evidence in its searched scope. | not found / not accepted |
| Heuristic stress hit | Present only as Synthesis-4 one-pole stress hits for Candidates 1, 2, and 3. These are sampled stress locators, not exact accepted ledger rows. | present heuristic only |

## k4 One-Pole Stress Hit Audit
- Candidate 1 in `routes/counterexample_after_synthesis_4_1.md`: best sampled
  one-pole value at local `k4`, finite frequency approximately
  `59.56621435290109`, `rho` approximately `3.801893963205613`.
- Candidate 2: best sampled one-pole value at local `k4`, finite frequency
  approximately `13.33521432163324`, `rho` approximately
  `1.9952623149688797`.
- Candidate 3: best sampled one-pole value at local `k4`, finite frequency
  approximately `21.134890398366476`, `rho` approximately
  `1.9952623149688797`.
- Accepted active-row evidence: NO.
- Accepted structural-row evidence: NO.
- Accepted first-failure evidence under the local ledger terms: NO.
- Accepted selector first-blocker evidence: NO.
- Accepted strict interior witness evidence: NO.
- Accepted obstruction evidence: NO.
- Replay status: `routes/counterexample_after_synthesis_4_replay_1.md`
  records `NO_CANDIDATE_CERT` for Candidates 1-3 under attempted exact
  LSIP/SOS/KYP replay; Candidate 4 has an exact positive one-pole witness and
  is not part of the negative local-`k4` stress-hit set.

## Exhaustiveness
- Exhaustive only over the finite file list above and the rows already
  recorded there.
- No claim is made about files, lanes, raw logs, or computations outside this
  finite scope.
- Missing cases:
  - no global active-row ledger for every route lane;
  - no fresh exact enumeration for all strict-alpha descendants;
  - no expert uppercase sign-table use.

## Conclusion Mapping
- Computation result:
  `SCOPED_LOCAL_K4_LEDGER_ONLY`.
- Supported scoped statement: in the finite `STD/SOURCE` local scope read here,
  local `k4=(l1,l2,u3,u4,l5)` appears as boundary bookkeeping and ordinary
  four-vertex checking, while no accepted local-`k4` active row, structural row,
  first-failure witness, selector first-blocker, or strict interior witness is
  recorded. The Synthesis-4 local-`k4` one-pole stress hits remain heuristic
  stress locators only.
- Remaining obligations:
  - any future use of this as route guidance must preserve all four accepted
    local vertices in fixed-`b` Hurwitz/SPR checks;
  - any stronger global statement needs a separate finite universe and fresh
    specialist-owned audit.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_lowercase_k4_active_row_ledger_1.md
