# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_2.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_4.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent814_boundary_audit_1.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent57_boundary_audit_1.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent57_boundary_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent4_boundary_audit_1.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent4_boundary_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_4.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_5.py`

## Finite Universe
- Parameters: batch9 parents 8-14, using `residual_inputs_from_batch9()[7:14]` from the 28-input batch9 provider. The runner fixes `PARENT_START = 8`, `PARENT_STOP = 14`, and asserts exactly 51 mixed rows.
- Parameters: the full Hurwitz split for this shard is 7 parents times 16 seventh-level children, hence 112 children. Rank 1 classified them as Hurwitz-positive=61, Hurwitz-empty=0, Hurwitz-mixed=51.
- Parameters: the carried transition-band intervals include `alpha=[47045479961/1000000000000,23522739981/500000000000]` and `h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]`.
- Parameters: the first selector is fixed `b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100`, imported as `SEL = selector(7520, 10010, 10010, 7299, F(9, 100))`.
- Parameters: the fallback selector is the R2 perturbation
  `(1, 37599629/5000, 200199547/20000, 100100999/10000, 729900183/100000, 89999101/1000000000)`.
- Constraints: the script recomputes the mixed set by running `hurwitz_empty_delta4(box6, "k2")` first, then `hurwitz_positive_delta4(box6)`. A row enters this audit only when it is neither Hurwitz-empty nor Hurwitz-positive on the ambient rectangle.
- Constraints: each mixed row is tested by `ctx.frequency_positive(box6, selector, max_depth=18)`. If ordinary frequency positivity fails, the runner audits the active `k2` slab with Bernstein coefficients of `hatF - lambda*Delta4(k2)` at common degree `(4, 2, 2, 2, 2, 2, 5)`.
- Boundary cases: these certificates are selected-leaf certificates using the downstream condition `Delta4(k2)>0`. They are not rectangular Hurwitz-positive closures for the ambient mixed boxes.

## Exhaustiveness
- Argument: the runner enumerates all labels in `{L,H}^4` for each parent in the seven-parent slice and recomputes the Hurwitz gate before selecting mixed rows. Its internal assertion would raise unless the selected mixed set has size 51.
- Argument: the recomputed mixed lane matches the Rank 1 constrained-boundary lane:
  - parent8 `LLLH/HHHH/HHHH/HHHL/HHHL/HHLL`: `LHHL, LHHH, HHHL, HHHH`
  - parent9 `LLLH/HHHH/HHHH/HHHL/HHHL/HHLH`: `LHHL, LHHH, HLHL, HLHH, HHHL, HHHH`
  - parent10 `LLLH/HHHH/HHHH/HHHL/HHHL/HHHL`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent11 `LLLH/HHHH/HHHH/HHHL/HHHL/HHHH`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent12 `LLLH/HHHH/HHHH/HHHL/HHHH/LLHL`: `LHHH, HHHL, HHHH`
  - parent13 `LLLH/HHHH/HHHH/HHHL/HHHH/LLHH`: `LHHL, LHHH, HHHL, HHHH`
  - parent14 `LLLH/HHHH/HHHH/HHHL/HHHH/LHLL`: `HHHL, HHHH`
- Argument: exact classification counts for the 51 mixed rows:

```text
b_7299 ordinary frequency positives: 0
b_7299 constrained closures: 51
R2-perturb ordinary frequency positives: 0
R2-perturb constrained closures: 0
blocked rows: 0
```

- Symmetry or quotient reductions: none. The runner uses direct child enumeration and no symmetry representatives.
- Missing cases: NONE for this Rank 3 constrained-boundary lane. No blocked rows remain in parents 8-14.

## Evidence
- Scripts/tables: audited script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_parent814_boundary_audit_1.py`.
- Scripts/tables: successful command from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary uv run python research_outputs/run_r3a_lllh_batch9_parent814_boundary_audit_1.py
```

- Scripts/tables: the successful run printed:

```text
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent814_boundary_audit_1.md
SUMMARY {'b_7299_constrained_positive': 51}
```

- Scripts/tables: before this audit packet rewrote the assigned output path, the raw runner ledger contained 51 rows matching `^- .*: b_7299_constrained_positive`; zero rows matched `b_7299_frequency_positive`, `r2_perturb`, or `blocked`.
- Representative checks: first parent8 mixed row:

```text
LLLH/HHHH/HHHH/HHHL/HHHL/HHLL/LHHL: b_7299_constrained_positive;
H=CheckResult(ok=False, row='Delta4', vertex='k2', index=(4, 2, 2, 2, 2, 2, 0));
F=CheckResult(ok=False, row='hatF', vertex='k2', slab=(128805/262144, 64403/131072), depth=18);
lambda interval feasible, chosen lambda recorded, min_residual > 0 at index (4, 2, 2, 2, 2, 2, 5), f_negative=5.
```

- Representative checks: a parent10 all-mixed row:

```text
LLLH/HHHH/HHHH/HHHL/HHHL/HHHL/LLLL: b_7299_constrained_positive;
H=CheckResult(ok=False, row='Delta4', vertex='k2', index=(4, 2, 2, 2, 2, 2, 0));
F=CheckResult(ok=False, row='hatF', vertex='k2', depth=18);
lambda interval feasible, chosen lambda recorded, min_residual > 0.
```

- Representative checks: final parent14 mixed row:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHLL/HHHH: b_7299_constrained_positive;
H=CheckResult(ok=False, row='Delta4', vertex='k2', index=(4, 2, 2, 2, 2, 2, 0));
F=CheckResult(ok=False, row='hatF', vertex='k2', slab=(128805/262144, 64403/131072), depth=18);
lambda interval feasible, chosen lambda recorded, min_residual > 0 at index (4, 2, 2, 2, 2, 2, 5), f_negative=5.
```

- Reproducibility notes: the first sandboxed run completed all 51 row classifications but failed at `OUT.write_text(...)` with `OSError: [Errno 30] Read-only file system` for the assigned RSPR output path. The same command was rerun with workspace write permission and completed. This was a runtime write-permission issue, not a mathematical or finite-universe blocker.
- Reproducibility notes: `PYTHONDONTWRITEBYTECODE=1` was used to avoid bytecode writes; `UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary` was used as a temporary runtime cache. The output path written and then audited is the assigned Rank 3 path.

## Conclusion Mapping
- Computation result: the constrained boundary lane for batch9 parents 8-14 has 51 rows, matching the Rank 1 Hurwitz-mixed lane. All 51 rows close by the selected-leaf `b_7299` certificate `hatF - lambda*Delta4(k2)>0`. There are no ordinary-positive rows in this lane, no R2-perturb closures, and no blocked rows.
- Mathematical claim supported: local finite-computation evidence for the selected-leaf constrained closure of the Hurwitz-mixed children from parents 8-14, conditional on the downstream leaf constraint `Delta4(k2)>0`.
- Remaining proof obligations: downstream work must still connect the finite selected-leaf evidence to the intended analytic statement and continue the queue beyond parents 8-14. The next queued local computation is the same two-lane pipeline for batch9 parents 15-21. This packet does not claim a global proof, a counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent814_boundary_audit_1.md
