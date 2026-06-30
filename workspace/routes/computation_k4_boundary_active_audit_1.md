# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_transition_collar_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_routh_s4k2_residual_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/positive_basis_spr5_cell_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/sector_center_midpoint_spr5_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_1_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md`
- Boundary/shell context from:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_47_1000_corner_frequency_replay_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_6021821_128000000_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/logs/orchestrator_2026-06-03.md`.

Filled computation-audit paths:
- Problem file: local RSPR fifth-order interval-family workspace.
- Claim file: existing local-experiment claim that the special/k4 vertex appears only as boundary-active, while `k1`, `k2`, and `k3` occur as structural cut rows or failure witnesses on some boxes.
- Computation artifacts: local route/log packets listed above.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/computation_k4_boundary_active_audit_1.md`

No subagents were spawned. No proof file, status file, problem file, or prior
route artifact was edited.

## Finite Universe
- Kharitonov vertices in the audited packets:
  ```text
  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5)
  ```
- Local charts audited:
  - `T_pq` transition collar in selected `BND_(2,4)`.
  - Strict alpha-exterior selected `BND_(2,4)` at `r=1/4`.
  - All-large and boundary-adjacent local `BND_(2,4)` shells near the high-corner `k2,Delta4` Hurwitz boundary.
  - Sector-center and positive-basis diagnostic stress boxes.
- Classification used in this audit:
  - Exact certificate: a replayable local certificate with exact selected-leaf, Hurwitz, endpoint/infinity, and all-frequency ledgers for its declared cell.
  - First-failure witness: an exact negative row or point showing the first failure of a proposed selector or certificate format.
  - Selector failure: failure of a named numerator or selector policy, not evidence that no other `P^5` numerator exists.
  - Hurwitz boundary: endpoint or high-corner failure of robust Hurwitz admissibility, not target obstruction evidence.

## Exhaustiveness
- Argument:
  - This audit searched the named local packets and the immediately adjacent strict alpha-exterior and boundary-shell packets.
  - The audit did not recompute all finite certificates. It checked the recorded exact ledgers, local outcome summaries, and lightweight `rg` statistics.
  - No literal accepted field named `special vertex`, `active vertex`, or `vertex active` was found in the audited route/log corpus under the bounded search below.
- Symmetry or quotient reductions: NONE.
- Missing cases:
  - No accepted exact active-row selector ledger is present in the audited rank-353/strict-alpha packets. Active-row appears as a proposed or blocked next computation mode, not as an accepted certificate.
  - The evidence remains local to selected `BND_(2,4)` subregions and diagnostic stress boxes. It is not a full `BND_(2,4)` cover, not a 46-leaf atlas cover, and not a proof or obstruction for the original target.

## Evidence

### Reproducible Lightweight Commands
Commands were run from `/home/gdk/guodk/project/InformalProver`.

```sh
rg --no-filename -o "status=(selected_empty|hurwitz_empty|subdivided)" \
  /home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md \
  /home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md \
  /home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md \
  | sort | uniq -c
```

Observed output:
```text
47 status=hurwitz_empty
54 status=selected_empty
23 status=subdivided
```

```sh
rg -n "S_23_SELECTED_LEAF_EMPTY = [0-9]+|S_15_SELECTED_LEAF_EMPTY = [0-9]+|HURWITZ_EMPTY = [0-9]+|SELECTOR_CERTIFIED = [0-9]+|OPEN_FACE_CERTIFIED = [0-9]+|SUBDIVIDED = [0-9]+|NEW_SD[0-9]+_RESTARTABLE_CHILDREN = [0-9]+" \
  /home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md \
  /home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd3_batch_1.md \
  /home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd4_batch_1.md \
  /home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_1_batch_1.md
```

Key observed rows:
```text
seed2 SD2: S_23_SELECTED_LEAF_EMPTY = 29, HURWITZ_EMPTY = 7,
           SELECTOR_CERTIFIED = 0, OPEN_FACE_CERTIFIED = 0, SUBDIVIDED = 6
seed SD3:  HURWITZ_EMPTY = 12, SELECTOR_CERTIFIED = 0,
           OPEN_FACE_CERTIFIED = 0, SUBDIVIDED = 7
seed SD4:  S_23_SELECTED_LEAF_EMPTY = 4, S_15_SELECTED_LEAF_EMPTY = 0,
           HURWITZ_EMPTY = 28, SELECTOR_CERTIFIED = 0,
           OPEN_FACE_CERTIFIED = 0, SUBDIVIDED = 10
seed2 SD12 shard 1: HURWITZ_EMPTY = 244870,
                    SELECTOR_CERTIFIED = 0, OPEN_FACE_CERTIFIED = 0,
                    SUBDIVIDED = 755130
```

```sh
rg -n -i "special vertex|special vertices|\bvertex active\b|\bactive vertex\b|\bactive vertices\b" \
  /home/gdk/guodk/RSPR/workspace/routes \
  /home/gdk/guodk/RSPR/workspace/logs \
  --glob '*.md' \
  --glob '!routh_bnd24_alpha_exterior_strict_sd12_subchildren_batch_1.md' \
  --glob '!routh_bnd24_alpha_exterior_strict_sd13_subchildren_batch_1.md' \
  --glob '!routh_bnd24_alpha_exterior_strict_sd14_shard_manifest_1.md'
```

Observed output: no matches.

### Exact Certificates
- `routh_s4k2_transition_collar_certificate_1.md` is an exact local transition-collar certificate. It classifies the nonempty ambient transition cells `T11,T12,T13,T14,T15,T21,T31,T41,T51`; `T41` and `T51` are selected-`BND_(2,4)` empty because `S_24>0`, while `T42,T43,T44,T45` are structurally empty by the `H0<L` rule. The seven nonempty selected intersections certify all four accepted Kharitonov vertices and fixed `(s+1)^5` all-frequency positivity. This is exact local certificate evidence, not a special-vertex active-row statement.
- The rank-353 directed-row packets support a reusable local certificate policy:
  first `S_23=2 Delta3(k2)-Delta2(k2)`, then coordinate-5 `S_15=2 Delta5(k1)-Delta4(k1)` where applicable, then `k2,Delta4` Hurwitz emptiness.
- `routh_bnd24_alpha_exterior_strict_factor_ledger_1.md` records processed-subchild totals: `94` `S_23<=0` selected-empty rows, `7` coordinate-5 `S_15<=0` selected-empty rows, and `11` `k2,Delta4<=0` Hurwitz-empty rows in its processed scope. This is exact local row-use evidence for `k1` and `k2`; it does not certify a family-level closure.

### First-Failure Witnesses
- `sector_center_midpoint_spr5_probe_1.md` exactly refutes several deterministic center rules on robustly Hurwitz stress boxes. The first exact failures include:
  - coefficient midpoint: `k3` on `stress1`, `k2` on `stress2` and `stress3`;
  - phasor radius drifts: `k1` and `k2` rows;
  - binomial scale rules: `k2`, `k3`, and `k1` rows.
  These are first-failure witnesses for proposed construction rules only.
- `positive_basis_spr5_cell_audit_1.md` contains an exact local one-pole cell for `0<=r<=2/19` with `rho=1`, plus exact endpoint-derived one-pole rule refutations on stress boxes. The refutation table uses `k2`, `k3`, and `k1` vertices. These failures refute those simple endpoint rules, not the original target.
- `routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md` records a raw selected/Hurwitz rank-114 selector failure on `AX_5__LoLoLoLoStrict` at `h=(0,0,0,0,1/10)`, vertex `k3`, and `t=1/15`. The packet explicitly says this is local selector evidence only, not no-common-`P^5` evidence.

### Selector Failures
- The audited strict-alpha packets repeatedly record `selector_certified = 0` and `open_face_certified = 0` for the declared batches. They replace survivors by restartable subchildren rather than claiming infeasibility.
- `routh_bnd24_alpha_exterior_strict_factor_ledger_1.md` records fixed `(s+1)^5` upper-face first-bad rows such as:
  - `AX_5__LoLoLoLoStrict`, row `bits=00001,k2,[5/16,3/8],B_5`, negative;
  - `AX_125__StrictStrictLoLoStrict`, same `k2` row, negative;
  - `AX_234__LoStrictStrictStrictLo`, row `bits=00010,k1,[0,1/16],B_4`, negative;
  - `AX_2__LoStrictLoLoLo`, row `bits=01000,k2,[3/8,7/16],B_1`, negative.
  The ledger rejects the shortcut of treating these as removable Shape-C boundary zeros.
- Boundary-shell packets record several exact fixed-selector failures near the high-corner all-large lane. Examples include the fixed `(s+1)^5` failure at high corner `h_j=47/1000`, vertex `k2`, `t=31/33`, and later adaptive-selector failures before new selectors repair the local shells. These are selector failures, not target obstructions.

### Hurwitz Boundary
- The audited alpha-exterior packets treat strict upper faces `h_j=U_j` as auxiliary out-bound/coefficient or Hurwitz-boundary faces, not raw strict-exterior ownership.
- `routh_bnd24_alpha_exterior_strict_factor_ledger_1.md` records the all-high point as excluded because `k2,Delta4=0`. It also records
  ```text
  k2_Delta4(alpha,alpha,alpha,alpha,alpha) = -P(alpha)/256 = 0.
  ```
  This is a high-corner Hurwitz boundary fact.
- The boundary-shell packets repeatedly distinguish local high-corner `k2` Hurwitz failures from target obstruction evidence. Examples include the endpoints/probes `19/400`, `941/20000`, `94091/2000000`, and `12043643/256000000`, all classified as local Hurwitz failures or boundary brackets, not no-common-`P^5` evidence.

### Special/k4 Boundary-Active Reading
- No audited file contains an accepted phrase `special vertex active`, `active vertex`, or `vertex active`.
- The evidence supporting the weaker reading is:
  - `k4` appears in exact four-vertex Hurwitz/all-frequency certificates, where it is checked symmetrically with the other vertices.
  - In the alpha-exterior boundary ledger, `k4` occurs in coefficient-bound factors, e.g. `h1=U1` gives `a1(k1)=a1(k4)=0`, `h2=U2` gives `a2(k2)=a2(k4)=0`, and `h5=U5` gives `a5(k1)=a5(k4)=0`. The same packet states these are only OUT/Hurwitz-boundary bookkeeping factors.
  - The semialgebraic pilot records `h5=U5` endpoint zeros for `k1` and `k4` through `F_SPR5(0)=a5 b5`; this is a boundary artifact on the closed face, not raw strict-exterior positive evidence.
- Therefore the local files support only this cautious statement: in the audited packets, `k4` is seen as a checked vertex or boundary bookkeeping participant, but not as an accepted raw first-failure witness or accepted active-row selector row. They do not support a stronger theorem-level assertion that a special vertex is only boundary-active in all relevant charts.

## Conclusion Mapping
- Computation result:
  ```text
  LOCAL_EXPERIMENTAL_SUPPORT_WITH_SCOPE_LIMITS
  ```
- Mathematical claim supported:
  - The local experiments support the working taxonomy that `k1`, `k2`, and `k3` have appeared as structural rows or exact failure witnesses:
    `S_15` uses `k1`, `S_23` and `k2,Delta4` use `k2`, fixed-selector first-bad rows include `k1` and `k2`, and the raw rank-114 selector refutation uses `k3`.
  - The local experiments support the weaker observation that `k4` is not seen as an accepted raw active-row or first-failure witness in the audited packets; its explicit alpha-exterior role is boundary bookkeeping or ordinary four-vertex checking.
  - The transition-collar `T4` evidence is exact local selected-leaf/Hurwitz/all-frequency certificate evidence, not an active-vertex certificate.
- Remaining proof obligations:
  - Produce accepted exact active-row or adaptive selector ledgers if future text wants to say `active row` rather than `observed first-failure row`.
  - Provide a formal definition of the "special vertex" phrase before using it in a proof route.
  - Keep exact certificates, selector failures, first-failure witnesses, and Hurwitz-boundary exclusions separate in any downstream route packet.
  - Full alpha-exterior closure, full `BND_(2,4)` closure, off-chart regions, the 46-leaf atlas, final assembly, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
NEEDS_MORE_EVIDENCE

Use the audited statement only as local route guidance. Do not hand it to
Generator or Verifier as a mathematical proof, global certificate, target
obstruction, or no-common-`P^5` certificate.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_k4_boundary_active_audit_1.md
