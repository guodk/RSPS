# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/memory/index.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_endpoint_witness_selector_synthesis_sidecar_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_alternative_positivity_certificate_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_selector_repair_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/run_r2_tail_selector_replay_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json`

Primary source report:

```text
path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42.md
sha256=bf1f0aecde9de5f8aa19aa1a92f21136bab891b2807f327b2ebd53d299d14024
lines=4212
bytes=5741785
```

Reproducer recorded in the source report:

```text
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_selector_replay_server_parallel.py --selector-set midpoint --workers 120 --max-depth 42 --check-hurwitz --progress-every 100 --rows research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl --summary research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42.md
```

Input artifact checksums:

```text
runner:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/run_r2_tail_selector_replay_server_parallel.py
  sha256=5aef728d973fc9ca11706ef46ad463ed6c5e439682479d885c3a74af331a05ac
  lines=505
  bytes=17763

exact helper:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/tools/rspr_bernstein.py
  sha256=668f5c80a1b41d172f4082ec5b238ae13eed484fe764176d2624947ed8ba8db2
  lines=360
  bytes=13412

sidecar rows JSONL:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl
  sha256=fcee8b88083b7235a5697bb99c49a0886136d757f6dc4deaefd2fa37b6d068c9
  lines=4096
  bytes=22785323

sidecar summary JSON:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_selector_replay_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json
  sha256=2b0081eff8c5f68ceaf696878d25dbb159784408b16e770b9020a0e0ea84183c
  lines=7177
  bytes=259742
```

## Finite Universe
- Parameters: `rows loaded=4096` from the endpoint-witness sidecar JSONL. Independent JSONL scan found `4096` valid serial rows `1..4096`.
- Constraints: `selector_set=midpoint`; selectors tested exactly `r2_boundary_new_p5_active_midpoint` and `r2_mixed_d_1_50000_p5_active_midpoint`; `tasks checked=4096`; `max frequency depth=42`; Hurwitz `Delta4` recompute enabled; `workers=120`.
- Boundary cases: `hurwitz_recompute_failures=0`. The runner code defines the midpoint selector set as exactly the two selector names above, and the report header records the same two-name list.

## Exhaustiveness
- Argument: the report contains `4096` replay ledger rows, with serials `1..4096`. The source sidecar JSONL also contains `4096` rows, serials `1..4096`, with the same source-family strata as the replay report.
- Symmetry or quotient reductions: none. This is a direct finite replay over the `4096` recorded q2-side1 endpoint-witness parent boxes.
- Missing cases: NONE for internal coverage of the declared local replay packet. For mathematical closure, `52` rows remain `frequency_residual`, so this is not full R2 closure.

## Evidence
- Scripts/tables: source report, runner, exact helper, sidecar JSONL, and sidecar summary listed above.
- Representative checks: the audit used exact text/ledger parsing and sidecar JSON parsing. The high-core replay was not rerun.
- Reproducibility notes: the source report ends with `SERVER_R2_TAIL_SELECTOR_REPLAY_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42.md`.

Aggregate replay counts:

```text
selector_positive=4044
frequency_residual=52
hurwitz_recompute_failures=0
closed_children=4044
residual_children=52
```

Selected selector counts:

```text
r2_boundary_new_p5_active_midpoint=3781
r2_mixed_d_1_50000_p5_active_midpoint=315
```

Per-selector ok/fail counts:

```text
r2_boundary_new_p5_active_midpoint: ok=3777 fail=319
r2_mixed_d_1_50000_p5_active_midpoint: ok=4044 fail=52
```

Ledger consistency:

```text
selector_positive ledger rows=4044
frequency_residual ledger rows=52
sentinel present=True
residual rows with H.ok=True=52
residual rows with B.ok=False=52
residual rows with B.index=(1,1,1,1,1,1,5)=52
residual rows with B.depth=42=52
residual rows with H.index=(4,2,2,2,2,2,0)=52
```

All-row strata:

```text
source_base_family counts:
  tail01:frequency001=370
  tail02:frequency054=661
  tail03:frequency055=698
  tail04:frequency056=2367

prior selector counts from the input sidecar:
  r2_mixed_d_1_50000=2400
  r2_boundary_new=923
  b_0001=313
  b_001=269
  b_7299=191
```

Residual-row summary:

```text
serial span=4045..4096
source/report line span=40745..41051
source_base_family=tail04:frequency056 for all 52
base label family=row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10
q1leaf span=16332..16383 of 16384
q2 interval=[25690103/17179869184,3211263/2147483648] for all 52
q3 interval=[4325375/4294967296,33/32768] for all 52
q5 interval=[278523/268435456,69631/67108864] for all 52
h4 interval=[8071189/1280000000,3228477/512000000] for all 52
frequency slabs distinct=52
slab left range=1080565238601/2199023255552 .. 2161131674195/4398046511104
slab right range=2161130477203/4398046511104 .. 540282918549/1099511627776
```

Residual prior-selector and selected-selector strata:

```text
prior_selector among the 52 residual rows:
  r2_boundary_new=21
  r2_mixed_d_1_50000=21
  b_0001=4
  b_001=4
  b_7299=2

selected midpoint selector among the 52 residual rows:
  r2_mixed_d_1_50000_p5_active_midpoint=48
  r2_boundary_new_p5_active_midpoint=4
```

Residual `B.stats` strata:

```text
(70,27,42,42)=10
(71,28,42,42)=10
(69,26,42,42)=8
(68,25,42,42)=7
(67,24,42,42)=6
(66,23,42,42)=3
(73,30,42,42)=3
(65,22,42,42)=2
(64,21,42,42)=1
(72,29,42,42)=1
(75,32,42,42)=1
```

First residual representatives:

```text
serial 4045:
  source_base_family=tail04:frequency056
  prior_selector=r2_boundary_new
  selected=r2_mixed_d_1_50000_p5_active_midpoint
  prior_B_stats=(66,23,42,42)
  B.stats=(69,26,42,42)
  slab=[2161131674195/4398046511104,540282918549/1099511627776]

serial 4051:
  source_base_family=tail04:frequency056
  prior_selector=b_0001
  selected=r2_boundary_new_p5_active_midpoint
  prior_B_stats=(67,24,42,42)
  B.stats=(73,30,42,42)
  slab=[2161130536381/4398046511104,1080565268191/2199023255552]

serial 4096:
  source_base_family=tail04:frequency056
  prior_selector=r2_boundary_new
  selected=r2_mixed_d_1_50000_p5_active_midpoint
  prior_B_stats=(68,25,42,42)
  B.stats=(70,27,42,42)
  slab=[2161131364979/4398046511104,540282841245/1099511627776]
```

## Conclusion Mapping
- Computation result: `PASS_AUDIT` for internal consistency of the declared finite local replay packet. The report, sidecar inputs, ledger counts, selected-selector counts, per-selector replay counts, Hurwitz recompute status, and completion sentinel are mutually consistent.
- Mathematical claim supported: local replay evidence only for the two rationalized active-endpoint midpoint selectors on the `4096` q2-side1 endpoint-witness rows.
- Remaining proof obligations: this is not a proof, not a counterexample, not a no-common-`P^5` obstruction, and not full R2 closure. It would become an R2 closure component only if all `4096` rows closed and all upstream obligations were accepted. Here `52` residual rows remain.

## Recommendation
PASS_AUDIT

Non-terminal next action: the smallest computation owner/action is a focused Computation Auditor packet or small server bundle for the `52` residual rows only, preserving their exact row serials, source spans, selected midpoint selectors, prior selectors, and depth-42 slab data. A full 4096-row replay should not be repeated unless the next packet introduces a new selector/certificate format or a strictly targeted residual repair.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_midpoint_depth42_audit_1.md
