# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; workspace-local `memory.md` was requested but is absent under `/home/gdk/guodk/RSPR/workspace`.
- `STATUS.md`, especially rows 307--331 and the current alpha-exterior sidecar split.
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md`
- All 20 source sidecars
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N*_certificate_1.md`
  for labels `N12,N13,N14,N15,N21,N23,N24,N25,N31,N32,N34,N35,N41,N42,N43,N45,N51,N52,N53,N54`.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: rank-331 local mixed alpha-face harvest for selected `BND_(2,4)`.
- Computation artifacts: rank-329 plan, rank-307--326 sidecar certificates, rank-327 summary, `SPR5` encoding packet, and fixed-`b` Kharitonov bridge packet.
- Output file: `routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, existing route certificate,
or sidecar output was edited. This file is the only assigned output artifact.

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  coefficient_field = Q(alpha)
  local_chart = selected BND_(2,4) alpha-exterior bookkeeping
  ```
- Exact band notation used below:
  ```text
  Lo    = [0,H]
  Mid   = [H,G]
  Hi    = [G,alpha]
  NotLo = [H,alpha]
  NotHi = [0,G]
  Free  = [0,alpha]
  ```
- Selected `BND_(2,4)` convention inherited from the plan and source packets:
  ```text
  Delta_0=1,
  S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
  S_11,...,S_15,S_21,S_22,S_23 > 0,
  S_24 <= 0.
  ```
- Mixed alpha-face definition:
  ```text
  AF_Npq = C_Npq cap {max(h1,h2,h3,h4,h5)=alpha},
  ```
  where `C_Npq` is the closed rank-307--326 algebraic mixed-collar cell with
  `H=23/1000`, `G=4817457/102400000`, and upper endpoint `alpha`. The raw
  alpha-face ownership uses the same deterministic first-high/first-low rule:
  first index `p` with `h_p>G`, first index `q` with `h_q<H`; closed threshold
  faces at `G` or `H` remain auxiliary certificate faces assigned by the prior
  lower-window/rational-shell/all-large priority. Faces with additional
  `h_j=alpha` are alpha-exterior bookkeeping and are counted here exactly once
  for their declared `AF_Npq` source label.
- Boundary cases:
  - Rank-307--326 raw ownership remains below `alpha`; their `h_j=alpha`
    faces were auxiliary closed evidence only.
  - This packet harvests only the 20 mixed alpha-boundary faces. It does not
    process `AF_ALL_HIGH_POINT`, proper all-large alpha faces `AF_ALG_E`,
    strict masks `AX_J`, out-bound cells, off-chart regions, other top-level
    leaves, or final assembly.

## Exhaustiveness
- Argument:
  - The rank-329 plan declares exactly the 20 deterministic mixed labels
    `N12,N13,N14,N15,N21,N23,N24,N25,N31,N32,N34,N35,N41,N42,N43,N45,N51,N52,N53,N54`
    for the mixed alpha-face layer.
  - `ls` and `sha256sum` found exactly one matching source certificate for
    each declared label under
    `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N*_certificate_1.md`.
  - `rg` marker checks found 20 `PASS_AUDIT` markers, 20
    `COMPUTATION_AUDITOR_DONE` markers, 20 fixed-selector `(s+1)^5` markers,
    20 `rank_114_algebraic_selector_used: 0` markers, and 20
    `alpha-exterior bookkeeping` ownership markers.
  - Each harvested face is a restriction of its source closed cell, so strict
    Hurwitz and strict all-frequency ledgers on the full closed cell restrict
    to the alpha face without weakening `>` to `>=`.
- Symmetry or quotient reductions: NONE. Each of the 20 labels was checked by
  its own source artifact checksum and fields.
- Missing cases: NONE within this declared mixed alpha-face layer. All-large
  alpha faces, `AF_ALL_HIGH_POINT`, strict exterior masks, the full
  alpha-exterior chart, the full top-level `BND_(2,4)` lane, the 46-leaf atlas,
  and the original theorem remain open.

## Evidence
- Scripts/tables:
  - `sha256sum` was run over the 20 source sidecars and source context files.
  - `sha256sum ... | sha256sum` over the ordered 20-sidecar listing produced
    the same manifest digest recorded by rank 327:
    `bc1dc885c5eefebd9bbd2f9cf33964cd27312bb4133071069dd63e31db423c44`.
  - `rg` was used for marker extraction; this is a mechanical audit of existing
    exact certificate artifacts, not a fresh mathematical proof verification.
- Context checksums:
  ```text
  alpha_exterior_plan: b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf
  prior_empty_or_certificate_packet: 07e482ef5ace2da00248538f6bdb0255d3fc5779220a6d69219e6af420139b6f
  spr5_encoding_packet: 1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4
  fixed_b_kharitonov_bridge_packet: 308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145
  rank327_mixed_alpha_summary: ea095ccc1302dd3aa9ff54c404d30e1e5006666380eaaf738ddc36dfd68c43a9
  ordered_20_source_manifest_digest: bc1dc885c5eefebd9bbd2f9cf33964cd27312bb4133071069dd63e31db423c44
  ```
- Common inherited certificate facts for every row below:
  ```text
  selector_tested_fixed_s_plus_1: 1
  fixed_selector_first_test_passed: 1
  selector_formula: (s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1
  selector_field: Q
  rank114_selector_tested: 0
  rank114_selector_used: 0
  adaptive_selector_count: 0
  exact_subdivision_used: 0
  pending_or_blocked_cells_in_source_packet: 0
  frequency_slab_count: 9
  frequency_certificate_status: strict, inherited from full closed cell
  t0_endpoint_status: strict
  infinity_status: strict, b0=1
  hurwitz_status: strict Delta1,...,Delta5 for k1,k2,k3,k4 on full closed cell
  fixed_b_bridge_status: source packet usable; checksum above
  ```

Face and source ownership ledger:

| Label | Rank | Exact closed cell `C_Npq` | Source raw ownership below alpha | Alpha face harvested |
|---|---:|---|---|---|
| `N12` | 307 | `(Hi,Lo,Free,Free,Free)` | `h1>G, h2<H, all h_j<alpha` | `C_N12 cap {max h=alpha}` |
| `N13` | 308 | `(Hi,NotLo,Lo,Free,Free)` | `h1>G, h2>H, h3<H, all h_j<alpha` | `C_N13 cap {max h=alpha}` |
| `N14` | 309 | `(Hi,NotLo,NotLo,Lo,Free)` | `h1>G, h2>H, h3>H, h4<H, all h_j<alpha` | `C_N14 cap {max h=alpha}` |
| `N15` | 310 | `(Hi,NotLo,NotLo,NotLo,Lo)` | `h1>G, h2,h3,h4>H, h5<H, all h_j<alpha` | `C_N15 cap {max h=alpha}` |
| `N21` | 311 | `(Lo,Hi,Free,Free,Free)` | `h1<H, h2>G, all h_j<alpha` | `C_N21 cap {max h=alpha}` |
| `N23` | 312 | `(Mid,Hi,Lo,Free,Free)` | `H<h1<G, h2>G, h3<H, all h_j<alpha` | `C_N23 cap {max h=alpha}` |
| `N24` | 313 | `(Mid,Hi,NotLo,Lo,Free)` | `H<h1<G, h2>G, h3>H, h4<H, all h_j<alpha` | `C_N24 cap {max h=alpha}` |
| `N25` | 314 | `(Mid,Hi,NotLo,NotLo,Lo)` | `H<h1<G, h2>G, h3>H, h4>H, h5<H, all h_j<alpha` | `C_N25 cap {max h=alpha}` |
| `N31` | 315 | `(Lo,NotHi,Hi,Free,Free)` | `h1<H, h2<G, h3>G, all h_j<alpha` | `C_N31 cap {max h=alpha}` |
| `N32` | 316 | `(Mid,Lo,Hi,Free,Free)` | `H<h1<G, h2<H, h3>G, all h_j<alpha` | `C_N32 cap {max h=alpha}` |
| `N34` | 317 | `(Mid,Mid,Hi,Lo,Free)` | `H<h1,h2<G, h3>G, h4<H, all h_j<alpha` | `C_N34 cap {max h=alpha}` |
| `N35` | 318 | `(Mid,Mid,Hi,NotLo,Lo)` | `H<h1,h2<G, h3>G, h4>H, h5<H, all h_j<alpha` | `C_N35 cap {max h=alpha}` |
| `N41` | 319 | `(Lo,NotHi,NotHi,Hi,Free)` | `h1<H, h2<G, h3<G, h4>G, all h_j<alpha` | `C_N41 cap {max h=alpha}` |
| `N42` | 320 | `(Mid,Lo,NotHi,Hi,Free)` | `H<h1<G, h2<H, h3<G, h4>G, all h_j<alpha` | `C_N42 cap {max h=alpha}` |
| `N43` | 321 | `(Mid,Mid,Lo,Hi,Free)` | `H<h1,h2<G, h3<H, h4>G, all h_j<alpha` | `C_N43 cap {max h=alpha}` |
| `N45` | 322 | `(Mid,Mid,Mid,Hi,Lo)` | `H<h1,h2,h3<G, h4>G, h5<H, all h_j<alpha` | `C_N45 cap {max h=alpha}` |
| `N51` | 323 | `(Lo,NotHi,NotHi,NotHi,Hi)` | `h1<H, h2,h3,h4<G, h5>G, all h_j<alpha` | `C_N51 cap {max h=alpha}` |
| `N52` | 324 | `(Mid,Lo,NotHi,NotHi,Hi)` | `H<h1<G, h2<H, h3,h4<G, h5>G, all h_j<alpha` | `C_N52 cap {max h=alpha}` |
| `N53` | 325 | `(Mid,Mid,Lo,NotHi,Hi)` | `H<h1,h2<G, h3<H, h4<G, h5>G, all h_j<alpha` | `C_N53 cap {max h=alpha}` |
| `N54` | 326 | `(Mid,Mid,Mid,Lo,Hi)` | `H<h1,h2,h3<G, h4<H, h5>G, all h_j<alpha` | `C_N54 cap {max h=alpha}` |

Per-label harvest status and checksum deltas:

| Label | Source SHA-256 | Selected-leaf status | Hurwitz status | Endpoint/infinity/frequency status | Alpha-face ownership | Deltas |
|---|---|---|---|---|---|---|
| `N12` | `29ed08c65934751246aa3962c16eee05057808cc8ec51c2a16b3cc078847c1e1` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N13` | `1060f73f67abcb7619d473a1cc3a0c9eef276a270f01df73e673769849a3d843` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N14` | `3436d7e5e5f2fd64775d5623bfdbdac3b637827fbe72e93170d79a6cc0f1c1bf` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N15` | `7ff1a2829e9448b83d630720c19067c95f16039fc0c754b08493aa126b085c45` | whole closed cell selected; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N21` | `74313c6579f8632f43f1dbe5279207a62c42ca53a66f1f60896b9f770ba1d228` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N23` | `7c7c0f040c0e403203eedfc49064cafa62849d305ce5e0a4dc16461ae9b3c516` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N24` | `e7a8a02e929a69c2a59225f487a2c690c71c1c30183d1acc227757387e3d685f` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N25` | `2d51ecfdf0a864e4ffaae60b653102daf8dc9be234a10b297bb8f7b13ffb1b9a` | whole closed cell selected; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N31` | `126f484b5c4b75aee55bd5e830a120d472b669fe42f97f95db9200b218ada7c2` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N32` | `d0f11881959cf74244137e2bf91d8fdc5284332da703c1ab493f25f421424d0c` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N34` | `82b49068cace5f8e056e07e81b5e6add6cbb1e9ff1ae203dbccd7cd4731836e3` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N35` | `48a798f814f1239c5623f9c62b270e31f50dd9608596740b0a59c4107d27822f` | whole closed cell selected; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N41` | `86895e7e29db87c765de7a8d716dbef7c16590d12d5827e870cb658f89ca085d` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N42` | `2afe8dad8b8aa5ab6d6202f0519c0679b539c195d54902cc9224a50576f236d1` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N43` | `0381eaae939c320881fd457790f635127a884569ea21c68a384582671b8d801b` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N45` | `e7c275bf4f696c564137a1b01b4c4b9cc10f24ed05f963089950ff61776d174e` | whole closed cell selected; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N51` | `b1a964ec9f98f537d56874cb591afbeba7214aabac37eb23c01f69e1a8e1a07a` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N52` | `ab1b4ea51ce638f809c9eddc6e2e09eb43f1445317b8cb0dd13ae6d28d36f639` | certified selected contribution; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N53` | `a4a5045c556ecda9b0c33de34ef80833646c99d11b0211fd4cb53a0e7a9701e0` | whole closed cell selected; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |
| `N54` | `2a8c785e0ed5543292ef0c265b1e73b3435d4fabc99265431d30d10f40420a4e` | whole closed cell selected; no empty/subdivision/blocker | strict inherited | strict inherited | alpha-exterior bookkeeping, source face harvested | `cert_AF +1, empty_AF 0, strict_ext 0, empty_ext 0, global46 0, pending 0` |

Machine-readable local summary:

```text
packet_id: routh_bnd24_alpha_exterior_mixed_faces_harvest_1
rank_or_sidecar: 331
local_chart: r=1/4 selected BND_(2,4) alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
coefficient_field: Q(alpha)
cell_layer: boundary
boundary_cells_expected_this_packet: 20
boundary_cells_certified_this_packet: 20
boundary_cells_empty_this_packet: 0
boundary_cells_pending_this_packet: 0
duplicate_or_overlap_faces: NONE within the 20 AF_Npq labels
excluded_boundary_cells: not owned here; AF_ALL_HIGH_POINT belongs to rank-332/all-large bookkeeping
strict_masks_expected_by_plan: 31
strict_masks_certified_delta: 0
strict_masks_empty_delta: 0
strict_masks_subdivided_delta: 0
strict_masks_pending_delta: 0
certified_alpha_boundary_face_count_delta: 20
empty_alpha_boundary_face_count_delta: 0
certified_strict_exterior_cell_count_delta: 0
empty_strict_exterior_cell_count_delta: 0
pending_alpha_exterior_cell_count_delta: 0
local_alpha_exterior_status: partial
mixed_alpha_face_layer_status: checksum_closed
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  MIXED_ALPHA_FACE_LAYER_AF_NPQ_HARVEST_CHECKSUM_CLOSED
  ```
- Mathematical claim supported:
  - For each of the 20 mixed alpha faces `AF_Npq`, the source closed-cell
    sidecar gives strict Hurwitz ledgers and strict fixed-selector
    all-frequency `SPR5` ledgers on the full closed cell. Restricting to
    `max_j h_j=alpha` preserves those strict inequalities.
  - The fixed selector for every harvested face is exactly
    `(s+1)^5`; no rank-114 algebraic selector, adaptive selector, subdivision,
    blocker, or pending cell is inherited.
  - The selected contribution of each `AF_Npq` is certified by the source
    selected-leaf ledgers and first-high/first-low ownership convention.
- Remaining proof obligations:
  - `AF_ALL_HIGH_POINT`, proper all-large alpha faces `AF_ALG_E`, and strict
    exterior masks `AX_J` are not processed here.
  - The full alpha-exterior chart, full top-level `BND_(2,4)`, off-chart
    regions, other 46-leaf atlas leaves, final assembly, theorem proof,
    counterexample, obstruction, and branch exhaustion remain open.

No cell-level blocker was found in the 20 harvested mixed alpha faces. The next
owners remain the active alpha-exterior sidecars already assigned by `STATUS.md`
for all-large/high-corner bookkeeping and strict-exterior masks.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_mixed_faces_harvest_1.md
