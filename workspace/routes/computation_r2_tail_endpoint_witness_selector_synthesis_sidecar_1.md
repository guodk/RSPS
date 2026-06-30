# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/memory/index.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_alternative_positivity_certificate_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py`

This is a non-bisection endpoint-witness and active-row selector-synthesis sidecar. It does not spawn agents, does not edit `proof.tex`, `STATUS.md`, problem/sketch/lemma/verifier files, and does not claim proof, counterexample, no-common-`P^5`, full R2 closure, or branch exhaustion.

## Finite Universe
- Parameters: exactly the `4096` ledger rows in the depth42 iter2 report with `kind=frequency_residual`, `direction=q2`, `side=1`, `upstream_direction=q2`, and `upstream_side=1`.
- Source path: `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`.
- Source checksum: `sha256=8db0340504b5a38d4d5cfb088f99b76a1e0197b53e61e25ea6203bcad11ac92f`.
- Source line count: `41065`.
- Row count checks: extracted rows `4096`; report line span `16483..41051`; source line span `16483..41051`; prefix serials match row serials `True`.
- Assumptions: the runner's residual `B` is the least-bad failure returned by `first_frequency_certificate`, i.e. the failed `CheckResult` with maximal `value` among the current selector list when no selector passes. The report omits that selector name; this sidecar recovers it by exact endpoint equality because every selected row has top index `(1,1,1,1,1,1,5)`.

Auxiliary artifacts:

```text
rows_jsonl=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl
rows_jsonl_sha256=fcee8b88083b7235a5697bb99c49a0886136d757f6dc4deaefd2fa37b6d068c9
rows_jsonl_lines=4096
rows_jsonl_bytes=22785323
summary_json=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json
summary_json_sha256=2b0081eff8c5f68ceaf696878d25dbb159784408b16e770b9020a0e0ea84183c
summary_json_lines=7177
summary_json_bytes=259742
```

## Exhaustiveness
- Argument: the parser scans every ledger row in the depth42 report and keeps only rows satisfying all five filter fields above. It found exactly `4096` rows. Each row is represented once in the JSONL ledger by serial, report line, original source field, label, stable base label, exact box intervals, `H`, `B`, recovered selector, endpoint coefficient, and active linear form.
- Symmetry or quotient reductions: none. This is a direct finite extraction over the listed rows.
- Missing cases: NONE for extraction of the declared 4096-row universe. Missing for proof use: no new selector atlas passed full local replay.

Coverage checks:

```text
all_H_ok=True
all_B_ok_false=True
all_H_vertex_row_k2_Delta4=True
all_H_index_4_2_2_2_2_2_0=True
all_B_vertex_row_k2_hatF=True
all_B_index_top=True
all_B_depth_42=True
all_endpoint_coefficients_match_report_B=True
ambiguous_selector_matches=0
selector_exact_match_failures=0
row_serial_ledger_sha256=ddba19000ac74bd7d9f1fa9ce40f900c00458e9104da34bef13887b76a4cd6b3
```

## Evidence
- Scripts/tables: the extraction uses the iter2 runner selector list and helper conventions for `k2/hatF`, with exact rational arithmetic. The complete row table is the JSONL artifact cited above.
- Representative checks:

```text
first: serial 1, line 16483, base `tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384`, selector `r2_mixed_d_1_50000`, B.value `-137542912624113004865712987148938661847367613216595233762408223554207564329929/1766847064778384329583297500742918515827483896875618958121606201292619776000000000000000000000`, slab `['2161129920039/4398046511104', '270141240005/549755813888']`, coeff_sha `d22b4116a734bc3c5ae290a75303948e3f63bc6addc139f207fa5a9a0f9c47da`
median_order: serial 2049, line 28769, base `tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf14336_of_16384`, selector `r2_boundary_new`, B.value `-341839151941139144206554630919739292092470638773299036544231407779821792046455934313/144740111546645244279463731260859884816587480832050705049321980009891412049920000000000000000000000`, slab `['2161127008041/4398046511104', '1080563504021/2199023255552']`, coeff_sha `ae42d22b43082772564b28fb72e329a87177987b4634f64927d39ecd42908b5c`
last: serial 4096, line 41051, base `tail04:frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10:q1leaf16383_of_16384`, selector `r2_boundary_new`, B.value `-66043203762018381318917923330607484612306157677065056066150519481582498853748499/22085588309729804119791218759286481447843548710945236976520077516157747200000000000000000000000`, slab `['2161126073065/4398046511104', '1080563036533/2199023255552']`, coeff_sha `749783a0f7f521465e535e60c2a4c7b1daa8abe799387b7524b75df95641b7a4`
```

Selector recovery counts under the runner's current selector list:

```text
b_0001: 313
b_001: 269
b_7299: 191
r2_boundary_new: 923
r2_mixed_d_1_50000: 2400
```

`B.stats` strata:

```text
(67,24,42,42): 702
(68,25,42,42): 663
(66,23,42,42): 603
(69,26,42,42): 548
(65,22,42,42): 393
(70,27,42,42): 388
(64,21,42,42): 259
(71,28,42,42): 226
(63,20,42,42): 113
(72,29,42,42): 95
(62,19,42,42): 45
(73,30,42,42): 31
(61,18,42,42): 21
(74,31,42,42): 4
(59,16,42,42): 2
(60,17,42,42): 1
(75,32,42,42): 1
(76,33,42,42): 1
```

Source/base family strata:

```text
tail01:frequency001: 370
tail02:frequency054: 661
tail03:frequency055: 698
tail04:frequency056: 2367
```

q2 endpoint interval strata:

```text
[12845039/8589934592,802815/536870912]: 370
[12845047/8589934592,1605631/1073741824]: 661
[12845055/8589934592,49/32768]: 698
[25690103/17179869184,3211263/2147483648]: 2367
```

Current selector active-endpoint sign counts for the extracted 4096 inequalities:

```text
b_7299: positive=0, nonpositive=4096
b_001: positive=191, nonpositive=3905
b_0001: positive=460, nonpositive=3636
r2_boundary_new: positive=773, nonpositive=3323
r2_mixed_d_1_50000: positive=1696, nonpositive=2400
common current selectors positive on all 4096 active endpoint inequalities: []
```

One-dimensional exact active-endpoint p5 repair attempts with fixed `p0..p4` from current selector families:

```text
b_7299: feasible_active_endpoint_p5_interval=False, lower=0, upper=-485251419831101127484624749084429207821145161721312308025370420759864058754394610/4020180002432058989790837534014639554052610242246003724496468430160265466111128941, candidate=None, active_min=None
b_001: feasible_active_endpoint_p5_interval=False, lower=0, upper=-485251419831101127484624749084429207821145161721312308025370420759864058754394610/4020180002432058989790837534014639554052610242246003724496468430160265466111128941, candidate=None, active_min=None
b_0001: feasible_active_endpoint_p5_interval=False, lower=0, upper=-485251419831101127484624749084429207821145161721312308025370420759864058754394610/4020180002432058989790837534014639554052610242246003724496468430160265466111128941, candidate=None, active_min=None
r2_boundary_new: feasible_active_endpoint_p5_interval=True, lower=0, upper=575622686015888366215240947952500040131464712898496333556500704834411706580774641687/8040360004864117979581675068029279108105220484492007448992936860320530932222257882000, candidate=575622686015888366215240947952500040131464712898496333556500704834411706580774641687/16080720009728235959163350136058558216210440968984014897985873720641061864444515764000, active_min=575622686015888366215240947952500040131464712898496333556500704834411706580774641687/45231284858326638837332416019018714005183587760015845327913118753091066265600000000000000000
r2_mixed_d_1_50000: feasible_active_endpoint_p5_interval=True, lower=0, upper=2276430932984849946862218924305568163067477941995107827982227252463152081440684731/25238100468140868205778222075562727676061479244758918471177183866873752520389615000, candidate=2276430932984849946862218924305568163067477941995107827982227252463152081440684731/50476200936281736411556444151125455352122958489517836942354367733747505040779230000, active_min=3050554842822186502402647102181873462417606742669281063524441992077760968540173194523398690893476944930605572377558939048386150835235847838989239217858327520995381/190258618592924417880063726983446856830876636164794395393111233026204089870808305965344130680270544707027663781540429578925248982934772918606760849178624000000000000000000
```

These p5 attempts are active-endpoint diagnostics only. They are not full `frequency_positive` replay certificates and do not close any row.

### Active Linear Form Convention
For each row, the active inequality is stored as

```text
c0*p0 + c1*p1 + c2*p2 + c3*p3 + c4*p4 + c5*p5 > 0
```

where `p=(p0,p1,p2,p3,p4,p5)` is the selector tuple passed to `RSPRContext.frequency_poly`, corresponding to a degree-5 numerator coefficient vector. The endpoint is `alpha_hi,q1_hi,q2_hi,q3_hi,q5_hi,h4_hi,u_slab_hi`; the vertex and row are `k2/hatF`; and the Bernstein index is `(1,1,1,1,1,1,5)`. The JSONL row ledger stores all six exact rational coefficients, their coefficient-vector checksum, and the resulting value for every current selector.

Exact q2/slab and coefficient-vector strata were too large to print in Markdown. They are complete in the row ledger:

```text
exact_q2_slab_bucket_count=4096
exact_q2_slab_buckets_all_singletons=True
q2_slab_bucket_ledger_sha256=a62e4a1c20063c75d1e4ea89fa7e84de3f55429229691b0c76282deb16543674
active_coefficient_vector_count=4096
active_coefficient_vectors_all_singletons=True
active_coefficient_vector_ledger_sha256=dfd1c4c26acca51beebf8c66aa2f295acdf10844aa5ce75ce56c5831a3c062da
```

### Strata Tables

By recovered selector:

| Key | Count | Member sha256 | First blocker |
|---|---:|---|---|
| `r2_mixed_d_1_50000` | 2400 | `27b517d674605d5d88a2b39327603484ef5b6351f0084e46ac75fe27160942f4` | serial 1, line 16483, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `r2_boundary_new` | 923 | `43873c3437c6a696a8811d1b8ec4e60bd435bcc8a1b35c41f16532f1723e3a54` | serial 5, line 16507, selector `r2_boundary_new`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `b_0001` | 313 | `28d8190369c5c6e1f40cecb2cf5a4acccf0688ffe6e90c950ebf5d8c2fa11b8b` | serial 68, line 16885, selector `b_0001`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `b_001` | 269 | `a633451046067e69d867f76da9b0fd6dede60054a625de69508505ae6d9e3b79` | serial 31, line 16663, selector `b_001`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `b_7299` | 191 | `df4ce45af0e3faea88e4e408d906800ca3cb5763c835108bef0b7dc45888a8b6` | serial 33, line 16675, selector `b_7299`, B.index `[1, 1, 1, 1, 1, 1, 5]` |

By source/base family:

| Key | Count | Member sha256 | First blocker |
|---|---:|---|---|
| `tail04:frequency056` | 2367 | `f4f1bd6df7ff5110eff493ac9afb2be7fc385699bc6cd361a9cf37094d6c4a4f` | serial 1730, line 26855, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `tail03:frequency055` | 698 | `6c21d1a8c029f0a8c1d2998d990c6beb15ed11e7753e67841883e48c34a2621d` | serial 1032, line 22668, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `tail02:frequency054` | 661 | `922e038f785bed9f67b6b00befcd934648bb9cb6af19ce5d9c063ba5e6c9a655` | serial 371, line 18702, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `tail01:frequency001` | 370 | `5765dc9dfe58b42552f4dc6768a2e89cf966922390cfc0704259d841eb96edb1` | serial 1, line 16483, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |

By active inequality shape:

| Key | Count | Member sha256 | First blocker |
|---|---:|---|---|
| `k2_hatF_top_endpoint_linear_in_p0_p1_p2_p3_p4_p5` | 4096 | `ddba19000ac74bd7d9f1fa9ce40f900c00458e9104da34bef13887b76a4cd6b3` | serial 1, line 16483, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |

By `B.stats` bucket:

| Key | Count | Member sha256 | First blocker |
|---|---:|---|---|
| `(67,24,42,42)` | 702 | `65cfcc15a9367fccffad6367846deec4639dc4ed7ea6256cd0b95c35746da3b9` | serial 1, line 16483, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(68,25,42,42)` | 663 | `60094359a1fb6c04391e12d9c96bdcc005ae9216736ae0ce9e34fd592872aadc` | serial 2, line 16489, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(66,23,42,42)` | 603 | `6c2f7a157a1b9131605c2144eebdfdd6dd18d817015b8a9c4a49671b84fb81de` | serial 13, line 16555, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(69,26,42,42)` | 548 | `f8c507554d86ba759f6a5dbf9cc2da84c1788cfb95cb7da13cc026cddc8e39a5` | serial 7, line 16519, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(65,22,42,42)` | 393 | `237453cb9f95ec8f706ba9e6c13798e5d45ec8682e759442f2cee24c098dc9f3` | serial 4, line 16501, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(70,27,42,42)` | 388 | `dfb2d92314909c476761596edcaece1f6022ccf369c2a3c9780f1c3808e018d2` | serial 5, line 16507, selector `r2_boundary_new`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(64,21,42,42)` | 259 | `2a1275469bf66297e1817afc8957e0504470164ec8dcec17e5c6c1d744556cee` | serial 105, line 17107, selector `r2_boundary_new`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(71,28,42,42)` | 226 | `2dfeec0b4c297b5cfbbbcbf63bfe16890465a382e97d28721e91c9093768ccdd` | serial 12, line 16549, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(63,20,42,42)` | 113 | `572d39b6a12e387a26156274f685c107c9c392cc9e1461f5173112aac701a6b5` | serial 33, line 16675, selector `b_7299`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(72,29,42,42)` | 95 | `ddef68b906eaeab39daf75fa61c9a2d2c291205096d193388d750f15ef58b16a` | serial 6, line 16513, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(62,19,42,42)` | 45 | `8255b6f0e3846d662a6efe8008145ed531fad6d9f6b96d340fbcfb61546a56d5` | serial 221, line 17803, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(73,30,42,42)` | 31 | `e6baeb10d4c0e3354768cc8dbbc54aaa1544e66872caa33a2771ecd883459e98` | serial 285, line 18187, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(61,18,42,42)` | 21 | `45d66dd7baa580ad6e8f6fb8648ceb7818c602a6f22360de143d9ae0c5b27318` | serial 622, line 20208, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(74,31,42,42)` | 4 | `eea34ce4c8dd98a456e77aeada8dba8f9ade1f5dd439e88833c871c7af93c17e` | serial 353, line 18595, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(59,16,42,42)` | 2 | `97caa1441a7213d9cd0155ffd070cf4018a736673a31f0064782020467b57e19` | serial 288, line 18205, selector `b_001`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(60,17,42,42)` | 1 | `801f8522550bb91046be645c095a7559888de63b4b49079dc3c400b6c004e588` | serial 3414, line 36959, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(75,32,42,42)` | 1 | `678f2f24525785e9460d8f8599e6006f0187765f6285842f4e8ff74f772ea803` | serial 3893, line 39833, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `(76,33,42,42)` | 1 | `432d5fe6d67c66875e3746c661577a2ab9c607b91004e9b9ee8f8c7ae7b8e48b` | serial 3760, line 39035, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |

By q2 endpoint interval:

| Key | Count | Member sha256 | First blocker |
|---|---:|---|---|
| `[25690103/17179869184,3211263/2147483648]` | 2367 | `f4f1bd6df7ff5110eff493ac9afb2be7fc385699bc6cd361a9cf37094d6c4a4f` | serial 1730, line 26855, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `[12845055/8589934592,49/32768]` | 698 | `6c21d1a8c029f0a8c1d2998d990c6beb15ed11e7753e67841883e48c34a2621d` | serial 1032, line 22668, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `[12845047/8589934592,1605631/1073741824]` | 661 | `922e038f785bed9f67b6b00befcd934648bb9cb6af19ce5d9c063ba5e6c9a655` | serial 371, line 18702, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |
| `[12845039/8589934592,802815/536870912]` | 370 | `5765dc9dfe58b42552f4dc6768a2e89cf966922390cfc0704259d841eb96edb1` | serial 1, line 16483, selector `r2_mixed_d_1_50000`, B.index `[1, 1, 1, 1, 1, 1, 5]` |

Combined source/selector/stats/q2 strata are in `summary_json` under `source_family_selector_stats_q2_interval`; count `215`.

## Conclusion Mapping
- Computation result: complete exact extraction and stratification of the declared 4096 latest q2 side-1 residual rows. Every row has `H.ok=True`, `B.ok=False`, common `k2/hatF` top endpoint index `(1,1,1,1,1,1,5)`, recovered current selector identity, exact active linear inequality coefficients, and an exact top endpoint coefficient equal to the report `B.value`.
- Mathematical claim supported: local finite diagnostic evidence only. The sidecar shows that the omitted selector identities are recoverable and that the residual blocker is an exact negative active endpoint value for the recovered current selector on every one of the 4096 rows.
- Remaining proof obligations: a new selector or selector atlas must still be constructed and then checked by full exact local replay or another accepted exact positivity certificate. The active inequalities alone are necessary endpoint tests, not sufficient all-frequency SPR certificates.

Active-row selector synthesis status:
- A full exact rational LP/QE/CAD solve was not feasible in this local task: no exact LP/CAD package is available in the environment, implementing a new rational polyhedral solver would be unaudited infrastructure, and no generated selector atlas was available for full 4096-row replay.
- I did run exact active-endpoint diagnostics for the current selector list and exact one-dimensional p5 repair intervals with fixed `p0..p4` from each current family. These do not certify closure. Some fixed-family p5 intervals may satisfy the active endpoint inequalities, but full `frequency_positive` replay was not run, so they are only candidate-search data.
- Next owner/action: ComputationAuditor with an exact rational selector-atlas solver or a server-side full replay packet for rationalized candidate selectors per stratum. If that cannot be supplied, route to Sketcher/Brainstormer for a structural endpoint-collar or selector-atlas plan using this complete finite extraction. Do not route this packet to Verifier as terminal evidence.

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_endpoint_witness_selector_synthesis_sidecar_1.md
