# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1521_boundary_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_4.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_3.py`
- Raw runner report initially generated at `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_4.md` before this audit rewrite.

## Finite Universe
- Parameters: batch9 parent indices 22-28, selected by `residual_inputs_from_batch9()[21:28]` from the 28-input batch9 provider.
- Parameters: each of the 7 selected sixth-level parents is split in `q1,q2,q3,q5` by all 16 child labels in `{L,H}^4`, so the finite universe is `7 * 16 = 112` seventh-level children.
- Parameters: the runner reports transition-band intervals `alpha=[47045479961/1000000000000,23522739981/500000000000]` and `h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]`.
- Constraints: each child is classified by `ctx.hurwitz_empty_delta4(box6, "k2")`; if that is not empty, by `ctx.hurwitz_positive_delta4(box6)`.
- Boundary cases: children that are not Hurwitz-empty and not certified Hurwitz-positive on the ambient rectangle are assigned to the selected-leaf constrained-boundary lane for later use with the downstream leaf condition `Delta4(k2)>0`.
- Scope: this packet does not run compactified frequency replay, selected-leaf `hatF - lambda*Delta4(k2)` boundary audit, or any R2 perturbation fallback.

## Exhaustiveness
- Argument: `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_4.py` is the parents15-21 Hurwitz template with `PARENT_START = 22`, `PARENT_STOP = 28`, and the assigned Rank 4 output path changed. It loops over all labels in `product("LH", repeat=4)` for every selected parent.
- Argument: the successful run reported `batch-9 residuals parsed: 28`, `shard residuals probed: 7`, and `children checked: 112`. The raw report contained 45 Hurwitz-positive lane rows and 67 mixed-boundary lane rows; totals add to all 112 children.
- Parent coverage:

```text
parent22 LLLH/HHHH/HHHH/HHHL/HHHH/HHHL: positive=0, empty=0, mixed=16
parent23 LLLH/HHHH/HHHH/HHHL/HHHH/HHHH: positive=0, empty=0, mixed=16
parent24 LLLH/HHHH/HHHH/HHHH/LHHL/LHHL: positive=12, empty=0, mixed=4
parent25 LLLH/HHHH/HHHH/HHHH/LHHL/LHHH: positive=11, empty=0, mixed=5
parent26 LLLH/HHHH/HHHH/HHHH/LHHL/HLHH: positive=14, empty=0, mixed=2
parent27 LLLH/HHHH/HHHH/HHHH/LHHL/HHHL: positive=4, empty=0, mixed=12
parent28 LLLH/HHHH/HHHH/HHHH/LHHL/HHHH: positive=4, empty=0, mixed=12
```

- Child coverage:

```text
parents covered: 7/7
children checked: 112/112
hurwitz_positive: 45
hurwitz_empty: 0
hurwitz_mixed: 67
ordinary-frequency lane size: 45
selected-leaf constrained-boundary lane size: 67
```

- Ordinary-frequency lane labels:
  - parent22 `LLLH/HHHH/HHHH/HHHL/HHHH/HHHL`: NONE
  - parent23 `LLLH/HHHH/HHHH/HHHL/HHHH/HHHH`: NONE
  - parent24 `LLLH/HHHH/HHHH/HHHH/LHHL/LHHL`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH`
  - parent25 `LLLH/HHHH/HHHH/HHHH/LHHL/LHHH`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH, HLHL, HHLL, HHLH`
  - parent26 `LLLH/HHHH/HHHH/HHHH/LHHL/HLHH`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH`
  - parent27 `LLLH/HHHH/HHHH/HHHH/LHHL/HHHL`: `LLLL, LLLH, HLLL, HLLH`
  - parent28 `LLLH/HHHH/HHHH/HHHH/LHHL/HHHH`: `LLLL, LLLH, HLLL, HLLH`
- Selected-leaf constrained-boundary lane labels:
  - parent22 `LLLH/HHHH/HHHH/HHHL/HHHH/HHHL`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent23 `LLLH/HHHH/HHHH/HHHL/HHHH/HHHH`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent24 `LLLH/HHHH/HHHH/HHHH/LHHL/LHHL`: `LHHL, LHHH, HHHL, HHHH`
  - parent25 `LLLH/HHHH/HHHH/HHHH/LHHL/LHHH`: `LHHL, LHHH, HLHH, HHHL, HHHH`
  - parent26 `LLLH/HHHH/HHHH/HHHH/LHHL/HLHH`: `HHHL, HHHH`
  - parent27 `LLLH/HHHH/HHHH/HHHH/LHHL/HHHL`: `LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent28 `LLLH/HHHH/HHHH/HHHH/LHHL/HHHH`: `LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
- Symmetry or quotient reductions: none. Every parent and every length-4 child label is enumerated directly.
- Missing cases: NONE for this finite Hurwitz classification. The 45 ordinary-lane and 67 mixed-boundary-lane children remain downstream closure obligations.

## Evidence
- Scripts/tables: audited script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_4.py`.
- Scripts/tables: template script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_3.py`; the audited script changes the parent range and report labels for parents 22-28.
- Scripts/tables: successful command from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary uv run python research_outputs/run_r3a_lllh_batch9_hurwitz_probe_4.py
```

- Script result:

```text
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_4.md
SUMMARY {'hurwitz_mixed': 67, 'hurwitz_positive': 45}
```

- Raw output count checks before this audit rewrite:

```text
Hurwitz-positive ledger rows: 45
mixed-boundary heading rows: 67
subtotal hurwitz_positive: 45
subtotal hurwitz_empty: 0
subtotal hurwitz_mixed: 67
```

- Representative checks: first mixed child:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/HHHL/LLLL:
lower blocker=CheckResult(ok=False, row='Delta4', vertex='k2',
  index=(4, 2, 2, 2, 2, 2, 0));
empty upper=CheckResult(ok=False, row='Delta4', vertex='k2',
  index=(0, 0, 0, 0, 0, 0, 0)).
```

- Representative checks: first Hurwitz-positive child:

```text
LLLH/HHHH/HHHH/HHHH/LHHL/LHHL/LLLL:
H=CheckResult(ok=True, row='Delta4', vertex='k2',
  index=(4, 2, 2, 2, 2, 2, 0)).
```

- Representative checks: final mixed child:

```text
LLLH/HHHH/HHHH/HHHH/LHHL/HHHH/HHHH:
lower blocker=CheckResult(ok=False, row='Delta4', vertex='k2',
  index=(4, 2, 2, 2, 2, 2, 0));
empty upper=CheckResult(ok=False, row='Delta4', vertex='k2',
  index=(0, 0, 0, 0, 0, 0, 0)).
```

- Reproducibility notes: `PYTHONDONTWRITEBYTECODE=1` avoided bytecode writes, and `UV_CACHE_DIR=/tmp/uv-cache-rspr-boundary` isolated the runtime cache under `/tmp`. The command required workspace write permission because the assigned output path is under the RSPR workspace.
- Reproducibility notes: no downstream frequency replay or boundary-audit runner was invoked for this packet. The only non-temporary file written was the assigned output path.

## Conclusion Mapping
- Computation result: batch9 parents 22-28 are split by the exact Hurwitz gate into 45 Hurwitz-positive children and 67 Hurwitz-mixed children, with no Hurwitz-empty children.
- Mathematical claim supported: local finite classification evidence for the final seven batch9 parents, separating the ordinary fixed-`b_7299` frequency-replay lane from the selected-leaf constrained-boundary lane under downstream `Delta4(k2)>0`.
- Remaining proof obligations: run fixed-`b_7299` compactified frequency replay on the 45 Hurwitz-positive children and run the selected-leaf constrained `hatF - lambda*Delta4(k2)` audit on the 67 Hurwitz-mixed children. This packet does not claim a global proof, a global counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_4.md
