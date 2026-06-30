# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was checked and was absent.
- `/home/gdk/guodk/RSPR/workspace/sketch/kstar_local_k4_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_lowercase_k4_active_row_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_manifest_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_3_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, ranks 391--396.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`, as referenced by the read SD13 shard packets.
- Claim file: scoped taxonomy-seed SD13 shard-status and local `k1/k2/k3/k4` role ledger for rank-386 shard processing.
- Computation artifacts: the read manifest, completed shard packets 2 and 3, rank-353 row-policy ledger, local lowercase-`k4` ledger, and STATUS rows 391--396.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/computation_kstar_taxonomy_seed_sd13_role_ledger_1.md`

No fresh large enumeration, selected-empty replay, Hurwitz replay, selector replay, proof verification, proof writing, or counterexample search was run. No subagents were spawned. No file outside this output sidecar was edited.

## Finite Universe
- Parameters:
  ```text
  assigned_manifest_rank = 386
  source_manifest_rank = 383
  directed_row_policy_source_rank = 353
  local_chart = r=1/4 selected BND_(2,4) strict alpha-exterior
  alpha_polynomial = 256h^4+4608h^3+65696h^2+251440h-11975
  base_field = Q(alpha)
  total_sd13_shards = 6
  total_sd13_children = 11644348
  max_shard_size = 2000000
  ```
- Local vertices tracked from `sketch/kstar_local_k4_bridge_plan_1.md`:
  ```text
  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5)
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, remain auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - Internal subdivision faces are assigned to the lower child by the inherited restart convention.
  - The rank-353 factor ledger records coefficient-bound factors such as `h1=U1`, `h2=U2`, `h3=U3`, `h4=U4`, and `h5=U5` as OUT/Hurwitz-boundary bookkeeping, not strict-exterior ownership.

## Exhaustiveness
- Argument:
  1. The rank-386 manifest partitions the canonical rank-383 SD13 stream into six deterministic shards covering `11644348` children.
  2. STATUS ranks 391--396 were read for the current processing state of those six shards.
  3. File existence was checked for all six shard packet paths named in STATUS. Only shard packets 2 and 3 are present as completed packets; packets 1, 4, 5, and 6 are absent while STATUS marks them active sidecars.
  4. Counts and role evidence for completed shards were copied only from the completed shard packets and their read row-policy source. No new row replay was run.
  5. Local lowercase-`k4` role status was cross-checked against `computation_lowercase_k4_active_row_ledger_1.md` and the exact row names used in completed shards 2 and 3.
- Symmetry or quotient reductions: NONE introduced in this sidecar audit.
- Missing cases:
  - Shard packets `sd13-001`, `sd13-004`, `sd13-005`, and `sd13-006` are not completed packets in the read filesystem and are marked active sidecars in STATUS.
  - The new SD14 children emitted by completed shards 2 and 3 remain pending for later processing.
  - This ledger does not audit shards outside the taxonomy-seed SD13 rank-386 family and does not close the alpha-exterior, `BND_(2,4)`, off-chart regions, global atlas, proof, obstruction, or branch exhaustion.

## Evidence

### Shard Status Ledger

| shard | rank | line range | manifest count | STATUS/file state | completed counts |
|---|---:|---:|---:|---|---|
| `sd13-001` | 391 | `1-2000000` | 2000000 | STATUS `active sidecar`; packet path absent | no completed packet counts available |
| `sd13-002` | 392 | `2000001-4000000` | 2000000 | completed `PASS_AUDIT`; packet present | 407903 Hurwitz-empty by `k2,Delta4`; 1592097 subdivided; 25473552 new SD14 children |
| `sd13-003` | 393 | `4000001-6000000` | 2000000 | completed `PASS_AUDIT`; packet present | 604444 Hurwitz-empty by `k2,Delta4`; 1395556 subdivided; 22328896 new SD14 children |
| `sd13-004` | 394 | `6000001-8000000` | 2000000 | STATUS `active sidecar`; packet path absent | no completed packet counts available |
| `sd13-005` | 395 | `8000001-10000000` | 2000000 | STATUS `active sidecar`; packet path absent | no completed packet counts available |
| `sd13-006` | 396 | `10000001-11644348` | 1644348 | STATUS `active sidecar`; packet path absent | no completed packet counts available |

Completed-shard aggregate over shards 2 and 3 only:

```text
completed_input_count = 4000000
S_23_selected_empty = 0
S_15_selected_empty = 0
selected_empty_total = 0
Hurwitz_empty_by_k2_Delta4 = 1012347
subdivided = 2987653
new_SD14_children_pending = 47802448
declared_SD13_children_still_pending_after_replacement_in_completed_shards = 0
remaining_manifest_SD13_children_without_completed_packets = 7644348
```

### Completed-Shard Row Replay Ledger

Rows tested in both completed shard packets under the rank-353 directed policy:

| row | local vertex role | shard 2 accepted count | shard 3 accepted count | combined accepted count | role classification in this audit |
|---|---|---:|---:|---:|---|
| `S_23=2 Delta3(k2)-Delta2(k2)` | `k2` directed selected-empty row | 0 | 0 | 0 | tested directed row; no accepted active/cut/witness evidence in these shards |
| `S_15=2 Delta5(k1)-Delta4(k1)` | `k1` coordinate-5 directed selected-empty row | 0 | 0 | 0 | tested directed row; no accepted active/cut/witness evidence in these shards |
| `k2,Delta4` | `k2` Hurwitz-empty row | 407903 | 604444 | 1012347 | accepted Hurwitz-empty cut/ordinary row certificate on closed SD13 child boxes |

No selector, adaptive selector, all-frequency, LP, or open-face Shape C certificate was accepted in shard 2 or shard 3. Therefore these completed packets record no accepted selector first-blocker and no accepted strict-interior witness.

### Vertex Role Ledger

| vertex | evidence in completed SD13 shard packets 2--3 | accepted active/cut/first-blocker/strict-interior status | boundary bookkeeping / ordinary-check status |
|---|---|---|---|
| `k1=(l1,u2,u3,l4,l5)` | `S_15=2 Delta5(k1)-Delta4(k1)` was applicable to all `4000000` completed-shard children, but accepted `S_15` selected-empty count is `0`. | No accepted active row, cut row, first-blocker, selector first-blocker, or strict-interior witness is recorded in shards 2--3. | Boundary bookkeeping appears in the rank-353 factor ledger, e.g. `h1=U1` gives `a1(k1)=a1(k4)=0`, `h4=U4` gives `a4(k1)=a4(k3)=0`, and `h5=U5` gives `a5(k1)=a5(k4)=0`; these are not strict-interior ownership. |
| `k2=(u1,l2,l3,u4,u5)` | `S_23=2 Delta3(k2)-Delta2(k2)` accepted count is `0`; `k2,Delta4` accepted Hurwitz-empty count is `1012347` over completed shards 2--3. | Accepted cut evidence is present only as `k2,Delta4` Hurwitz-empty row certificates. No accepted active row, first-blocker, selector first-blocker, or strict-interior witness is recorded in these shard packets. | Boundary bookkeeping appears in the rank-353 factor ledger, e.g. `h2=U2` gives `a2(k2)=a2(k4)=0`, `h3=U3` gives `a3(k2)=a3(k3)=0`, and the all-high `k2,Delta4=0` identity is a boundary identity rather than a strict raw-cell certificate. |
| `k3=(u1,u2,l3,l4,u5)` | No `k3`-named selected or Hurwitz row appears in the completed shard-2/3 directed row order. | No accepted active row, cut row, first-blocker, selector first-blocker, or strict-interior witness is recorded in shards 2--3. | Boundary bookkeeping appears in coefficient-bound factors such as `h3=U3` giving `a3(k2)=a3(k3)=0` and `h4=U4` giving `a4(k1)=a4(k3)=0`. Ordinary four-vertex handback remains required by the local bridge plan. |
| `k4=(l1,l2,u3,u4,l5)` | No completed shard-2/3 accepted row is a local-`k4` row; the accepted row is `k2,Delta4`, while `S_23` and `S_15` have zero accepted count. | No accepted local-`k4` active row, cut row, first-blocker, selector first-blocker, structural row, or strict-interior witness is recorded in completed shards 2--3. | Local `k4` appears only through the prior scoped lowercase-`k4` ledger as boundary bookkeeping and ordinary four-vertex checking. Recorded boundary examples include `h1=U1`, `h2=U2`, and `h5=U5` coefficient-bound factors involving `k4`; these are not accepted interior witnesses. |

### Local k4 Check

The local lowercase vertex under audit is

```text
k4=(l1,l2,u3,u4,l5).
```

In the completed taxonomy-seed SD13 shard packets read here:
- accepted active row at local `k4`: NO;
- accepted cut row at local `k4`: NO;
- accepted structural row at local `k4`: NO;
- accepted first-blocker or selector first-blocker at local `k4`: NO;
- accepted strict-interior witness at local `k4`: NO;
- boundary bookkeeping involving local `k4`: YES, inherited from the prior scoped ledger and rank-353 coefficient-bound factors;
- ordinary four-vertex check status involving local `k4`: YES only as prior scoped ordinary-check bookkeeping from `computation_lowercase_k4_active_row_ledger_1.md`, not as a new accepted shard-2/3 interior row.

Thus, within the completed shard packets 2 and 3, local `k4` is not observed as an accepted active/cut/first-blocker/strict-interior witness. It is observed only through prior boundary bookkeeping and ordinary four-vertex check context.

## Conclusion Mapping
- Computation result:
  ```text
  SCOPED_TAXONOMY_SEED_SD13_ROLE_LEDGER = written
  SD13_SHARDS_TOTAL = 6
  SD13_SHARDS_COMPLETED_WITH_PACKETS = 2
  SD13_SHARDS_ACTIVE_OR_PACKET_ABSENT = 4
  COMPLETED_SHARDS = sd13-002, sd13-003
  ACTIVE_OR_MISSING_PACKETS = sd13-001, sd13-004, sd13-005, sd13-006
  COMPLETED_SHARD_INPUT_COUNT = 4000000
  COMPLETED_SHARD_HURWITZ_EMPTY_BY_K2_DELTA4 = 1012347
  COMPLETED_SHARD_SELECTED_EMPTY_BY_S23 = 0
  COMPLETED_SHARD_SELECTED_EMPTY_BY_S15 = 0
  COMPLETED_SHARD_SUBDIVIDED = 2987653
  COMPLETED_SHARD_NEW_SD14_CHILDREN_PENDING = 47802448
  COMPLETED_SHARD_LOCAL_K4_ACCEPTED_ACTIVE_OR_CUT_OR_FIRST_BLOCKER_OR_STRICT_INTERIOR = 0
  ```
- Mathematical claim supported: only this sidecar status and role classification for the already recorded rank-386 taxonomy-seed SD13 manifest plus completed shard packets 2 and 3.
- Remaining proof obligations:
  - complete or audit shard packets 1, 4, 5, and 6 before making any SD13-wide role conclusion;
  - process the emitted SD14 children from completed shards in later local computation packets;
  - preserve all four local vertices in any future fixed-`b` Hurwitz/SPR handback;
  - route back to Regulator if a future packet records accepted local-`k4` interior activity or if the tentative `K_*` guidance ceases to be useful.

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_kstar_taxonomy_seed_sd13_role_ledger_1.md
