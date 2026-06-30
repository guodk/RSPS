# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_3.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_5.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent1521_boundary_audit_1.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent814_boundary_audit_1.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent814_boundary_audit_1.md`
- Raw runner report initially generated at `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1521_boundary_audit_1.md` before this audit rewrite.

## Finite Universe
- Parameters: batch9 parents 15-21, selected by `residual_inputs_from_batch9()[14:21]`. Each of the 7 parent boxes is split into all 16 seventh-level child labels in `{L,H}^4`, giving `7 * 16 = 112` children for the recomputed Hurwitz gate.
- Parameters: the boundary-audit target is the 70-child Hurwitz-mixed lane from the Rank 4 PASS_AUDIT. The script sets `PARENT_START = 15`, `PARENT_STOP = 21`, and asserts exactly 70 mixed rows.
- Parameters: first selector is fixed `b_7299`, imported as `SEL`. Fallback selector is `r2_perturb = (1, 37599629/5000, 200199547/20000, 100100999/10000, 729900183/100000, 89999101/1000000000)`.
- Constraints: for every child, the runner recomputes `hurwitz_empty_delta4(box6, "k2")` and then `hurwitz_positive_delta4(box6)`. A row enters this packet only if it is neither Hurwitz-empty nor Hurwitz-positive on the ambient rectangle.
- Constraints: for each mixed row, the runner first tests ordinary `ctx.frequency_positive(box6, selector, max_depth=18)`. If ordinary frequency fails, it audits the active `k2` slab by Bernstein coefficients of `hatF - lambda*Delta4(k2)` at common degree `(4, 2, 2, 2, 2, 2, 5)`.
- Boundary cases: these are selected-leaf certificates, not ambient rectangular Hurwitz-positive closures. Their intended downstream use requires the leaf condition `Delta4(k2)>0`.

## Exhaustiveness
- Argument: `mixed_children(ctx)` enumerates all seven selected parents and all 16 child labels per parent, recomputes the same Hurwitz gate used in Rank 4, and raises unless exactly 70 mixed rows are selected. The completed run therefore checked all `112/112` children for lane membership and selected `70/70` boundary-lane rows.
- Argument: the raw ledger parent-prefix counts were `2, 14, 15, 10, 12, 8, 9`, matching the Rank 4 constrained-boundary lane distribution:

```text
parent15 LLLH/HHHH/HHHH/HHHL/HHHH/LHLH: 2 mixed rows
parent16 LLLH/HHHH/HHHH/HHHL/HHHH/LHHL: 14 mixed rows
parent17 LLLH/HHHH/HHHH/HHHL/HHHH/LHHH: 15 mixed rows
parent18 LLLH/HHHH/HHHH/HHHL/HHHH/HLHL: 10 mixed rows
parent19 LLLH/HHHH/HHHH/HHHL/HHHH/HLHH: 12 mixed rows
parent20 LLLH/HHHH/HHHH/HHHL/HHHH/HHLL: 8 mixed rows
parent21 LLLH/HHHH/HHHH/HHHL/HHHH/HHLH: 9 mixed rows
```

- Argument: constrained-boundary lane labels matched the Rank 4 PASS_AUDIT:

```text
parent15: HHHL, HHHH
parent16: LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
parent17: LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
parent18: LLHL, LLHH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
parent19: LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
parent20: LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
parent21: LLHH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH
```

- Symmetry or quotient reductions: none. The script uses direct child enumeration and no representatives.
- Missing cases: NONE for this selected-leaf constrained boundary lane. There are no blocked rows.

Exact classification counts for the 70 boundary-lane rows:

```text
b_7299 ordinary frequency positives: 0
b_7299 constrained closures: 70
R2-perturb ordinary frequency positives: 0
R2-perturb constrained closures: 0
blocked rows: 0
```

## Evidence
- Scripts/tables: audited script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent1521_boundary_audit_1.py`.
- Scripts/tables: prior template `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent814_boundary_audit_1.py`; the audited script changes the parent range, expected mixed count, report label, and assigned output path.
- Scripts/tables: successful command from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary uv run python research_outputs/run_r3a_lllh_batch9_parent1521_boundary_audit_1.py
```

- Scripts/tables: terminal result:

```text
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1521_boundary_audit_1.md
SUMMARY {'b_7299_constrained_positive': 70}
```

- Scripts/tables: raw runner report count checks before this audit rewrite:

```text
rows matching b_7299_constrained_positive: 70
rows with lambda interval recorded: 70
rows with min_residual recorded: 70
rows matching b_7299_frequency_positive: 0
rows matching r2_perturb: 0
rows matching blocked: 0
```

- Representative checks: first mixed row:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHLH/HHHL: b_7299_constrained_positive;
selector=b_7299;
H=CheckResult(ok=False, row='Delta4', vertex='k2',
  index=(4, 2, 2, 2, 2, 2, 0));
F=CheckResult(ok=False, row='hatF', vertex='k2',
  slab=(32201/65536, 128805/262144), depth=18,
  index=(1, 1, 1, 1, 1, 1, 5));
lambda interval feasible, chosen lambda recorded,
min_residual > 0 at index (4, 2, 2, 2, 2, 2, 5), f_negative=25.
```

- Representative checks: parent17 all-mixed row:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHHH/LLLH: b_7299_constrained_positive;
selector=b_7299;
H=CheckResult(ok=False, row='Delta4', vertex='k2',
  index=(4, 2, 2, 2, 2, 2, 0));
F=CheckResult(ok=False, row='hatF', vertex='k2',
  depth=18);
lambda interval feasible, chosen lambda recorded,
min_residual > 0.
```

- Representative checks: final mixed row:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/HHLH/HHHH: b_7299_constrained_positive;
selector=b_7299;
H=CheckResult(ok=False, row='Delta4', vertex='k2',
  index=(4, 2, 2, 2, 2, 2, 0));
F=CheckResult(ok=False, row='hatF', vertex='k2',
  slab=(128793/262144, 64397/131072), depth=18,
  index=(1, 1, 1, 1, 1, 1, 5));
lambda interval feasible, chosen lambda recorded,
min_residual > 0 at index (4, 2, 2, 2, 2, 2, 5), f_negative=10.
```

- Reproducibility notes: `PYTHONDONTWRITEBYTECODE=1` avoided bytecode writes, and `UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary` isolated the runtime cache under `/tmp`. The command required workspace write permission only because the assigned output path is under `/home/gdk/guodk/RSPR/workspace/research_outputs`.
- Reproducibility notes: no additional scripts were modified or run for downstream queue work. The only non-temporary file written was the assigned output path.

## Conclusion Mapping
- Computation result: for batch9 parents 15-21, the constrained boundary lane contains exactly the 70 Hurwitz-mixed children recorded in the Rank 4 Hurwitz PASS_AUDIT. All 70 rows close by the selected-leaf fixed-`b_7299` certificate `hatF - lambda*Delta4(k2)>0`. There are 0 ordinary positives in this lane, 0 R2-perturb closures, and 0 blocked rows.
- Mathematical claim supported: local finite-computation evidence for selected-leaf constrained closure of the parents15-21 Hurwitz-mixed lane, conditional on the downstream leaf constraint `Delta4(k2)>0`.
- Remaining proof obligations: downstream proof work must connect this selected-leaf computation evidence to the intended analytic statement and continue any later queue branches under their own audits. This packet does not claim a global proof, a global counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1521_boundary_audit_1.md
