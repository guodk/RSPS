# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/InformalCodex/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/synthesis_first_sd14_transition_branch_queue_44.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_2.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_4.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent814_boundary_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_3.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_2.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_4.py`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_sixth_batch_5.py`

## Finite Universe
- Parameters: batch9 parents 15-21, selected by `residual_inputs_from_batch9()[14:21]` from the 28-input batch9 provider.
- Parameters: seven sixth-level parents are split once in `q1,q2,q3,q5`, using all labels in `{L,H}^4`; the finite universe is `7 * 16 = 112` seventh-level children.
- Parameters: the common transition-band intervals are `alpha=[47045479961/1000000000000,23522739981/500000000000]` and `h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]`.
- Constraints: for each child, the runner evaluates `ctx.hurwitz_empty_delta4(box6, "k2")`; if not empty, it evaluates `ctx.hurwitz_positive_delta4(box6)`.
- Boundary cases: children that are not Hurwitz-empty and not certified Hurwitz-positive on the ambient rectangle are assigned to the selected-leaf constrained-boundary lane for later use with the downstream constraint `Delta4(k2)>0`.
- Scope: this packet does not run fixed-`b_7299` frequency replay or the constrained `hatF - lambda*Delta4(k2)` boundary audit.

## Exhaustiveness
- Argument: the prepared script is the parents8-14 Hurwitz-only runner with shard parameters changed to `PARENT_START = 15`, `PARENT_STOP = 21`, and the assigned Rank 4 output path. It iterates over all `product("LH", repeat=4)` child labels for every selected parent.
- Parent coverage:

```text
parent15 LLLH/HHHH/HHHH/HHHL/HHHH/LHLH: positive=14, empty=0, mixed=2
parent16 LLLH/HHHH/HHHH/HHHL/HHHH/LHHL: positive=2, empty=0, mixed=14
parent17 LLLH/HHHH/HHHH/HHHL/HHHH/LHHH: positive=1, empty=0, mixed=15
parent18 LLLH/HHHH/HHHH/HHHL/HHHH/HLHL: positive=6, empty=0, mixed=10
parent19 LLLH/HHHH/HHHH/HHHL/HHHH/HLHH: positive=4, empty=0, mixed=12
parent20 LLLH/HHHH/HHHH/HHHL/HHHH/HHLL: positive=8, empty=0, mixed=8
parent21 LLLH/HHHH/HHHH/HHHL/HHHH/HHLH: positive=7, empty=0, mixed=9
```

- Child coverage:

```text
parents covered: 7/7
children checked: 112/112
hurwitz_positive: 42
hurwitz_empty: 0
hurwitz_mixed: 70
ordinary-frequency lane size: 42
selected-leaf constrained-boundary lane size: 70
```

- Ordinary-frequency lane labels:
  - parent15 `LLLH/HHHH/HHHH/HHHL/HHHH/LHLH`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH`
  - parent16 `LLLH/HHHH/HHHH/HHHL/HHHH/LHHL`: `LLLL, LLLH`
  - parent17 `LLLH/HHHH/HHHH/HHHL/HHHH/LHHH`: `LLLL`
  - parent18 `LLLH/HHHH/HHHH/HHHL/HHHH/HLHL`: `LLLL, LLLH, LHLL, LHLH, HLLL, HLLH`
  - parent19 `LLLH/HHHH/HHHH/HHHL/HHHH/HLHH`: `LLLL, LLLH, HLLL, HLLH`
  - parent20 `LLLH/HHHH/HHHH/HHHL/HHHH/HHLL`: `LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, HLLL, HLLH`
  - parent21 `LLLH/HHHH/HHHH/HHHL/HHHH/HHLH`: `LLLL, LLLH, LLHL, LHLL, LHLH, HLLL, HLLH`
- Selected-leaf constrained-boundary lane labels:
  - parent15 `LLLH/HHHH/HHHH/HHHL/HHHH/LHLH`: `HHHL, HHHH`
  - parent16 `LLLH/HHHH/HHHH/HHHL/HHHH/LHHL`: `LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent17 `LLLH/HHHH/HHHH/HHHL/HHHH/LHHH`: `LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent18 `LLLH/HHHH/HHHH/HHHL/HHHH/HLHL`: `LLHL, LLHH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent19 `LLLH/HHHH/HHHH/HHHL/HHHH/HLHH`: `LLHL, LLHH, LHLL, LHLH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent20 `LLLH/HHHH/HHHH/HHHL/HHHH/HHLL`: `LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
  - parent21 `LLLH/HHHH/HHHH/HHHL/HHHH/HHLH`: `LLHH, LHHL, LHHH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH`
- Symmetry or quotient reductions: none. Every child is enumerated directly.
- Missing cases: NONE for this finite Hurwitz classification. The 42 ordinary-lane and 70 mixed-boundary-lane children remain downstream closure obligations.

## Evidence
- Scripts/tables: audited script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_3.py`.
- Scripts/tables: template script `/home/gdk/guodk/RSPR/workspace/research_outputs/run_r3a_lllh_batch9_hurwitz_probe_2.py`; the audited script changes the parent range and report labels for parents 15-21.
- Scripts/tables: successful command from `/home/gdk/guodk/RSPR/workspace`:

```text
env PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache-rspr-hurwitz uv run python research_outputs/run_r3a_lllh_batch9_hurwitz_probe_3.py
```

- Script result:

```text
WROTE research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_3.md
SUMMARY {'hurwitz_positive': 42, 'hurwitz_mixed': 70}
```

- Representative checks: first Hurwitz-positive child:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHLH/LLLL:
H=CheckResult(ok=True, value=Fraction(3760251751694795621840409000408905704939345096959269462548668484507478711, 4951760157141521099596496896000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4')
```

- Representative checks: first mixed-boundary child:

```text
LLLH/HHHH/HHHH/HHHL/HHHH/LHLH/HHHL:
lower blocker=CheckResult(ok=False, value=Fraction(-145614473207995197997696716857295997426720316529631279977826761804650353, 1237940039285380274899124224000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4')
empty upper=CheckResult(ok=False, value=Fraction(242940582037963152125852305926833207669568380875798475321080038087174191160720443, 4153837486827862102824397063376076800000000000000000000000000000000000000000000000), index=(0, 0, 0, 0, 0, 0, 0), vertex='k2', row='Delta4')
```

- Reproducibility notes: `PYTHONDONTWRITEBYTECODE=1` avoided bytecode writes, and `UV_CACHE_DIR=/tmp/uv-cache-rspr-hurwitz` was used as a runtime cache. The command required workspace write permission because the assigned output path is under the RSPR workspace.
- Reproducibility notes: no downstream frequency replay or boundary-audit runner was invoked for this packet.

## Conclusion Mapping
- Computation result: batch9 parents 15-21 are exactly split by the Hurwitz gate into 42 Hurwitz-positive children and 70 Hurwitz-mixed children, with no Hurwitz-empty children.
- Mathematical claim supported: local finite classification evidence for the next batch9 shard, separating the ordinary fixed-`b_7299` frequency-replay lane from the selected-leaf constrained-boundary lane under `Delta4(k2)>0`.
- Remaining proof obligations: run the fixed-`b_7299` frequency replay on the 42 Hurwitz-positive children and run the selected-leaf constrained `hatF - lambda*Delta4(k2)` audit on the 70 Hurwitz-mixed children. This packet does not claim a global proof, a counterexample, a no-common-`P^5` obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_3.md
