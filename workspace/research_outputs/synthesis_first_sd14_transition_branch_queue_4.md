# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis is from the original problem perspective. The original
fifth-order interval-family problem still has no accepted global proof and no
accepted counterexample or obstruction. Everything below is local
first-SD14 transition-band progress only; it is not a proof, not a
counterexample, not a verifier packet, and not branch exhaustion.

## Inputs Read
- `.codex/agents/synthesis.toml`
- `prompts/synthesis.md`
- `memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `research_outputs/synthesis_first_sd14_transition_branch_queue_3.md`
- `research_outputs/computation_first_sd14_transition_qmid_wnext_selector_search_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_alpha_refine_1.md`
- `research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_fail_diagnosis_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_extension_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_q1_hurwitz_failure_diagnosis_1.md`

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| Center combined `q2/q3` new selector | YES, local first-SD14 positive box only | Medium | Low | No | High for local rows | Promoted through `W=11/2`; extension to `W=6` has an actual frequency-negative value and prior Hurwitz `FAIL/INCONCLUSIVE` |
| qbit `0001` refined-alpha upper strip | YES, local first-SD14 positive box only | Medium | Low | No | High for local rows | Promoted through `h4=252223/40000000`; `252224` is an actual frequency barrier for this selector and `252225` has actual Hurwitz endpoint failure |
| `100x` high-`q1` tail split | YES, local pruning/positive cover only | Medium | Low | No | Medium-high | Actual-alpha `k2,Delta4<0` occurs at first high-`q1` endpoints, but only small high-corner collars are certified empty |
| `000x` remaining h4/split | YES, local positive/empty cover only | Medium | Low | Partly | Medium-high | `0001` fixed-selector extension at centered half-width `2862/40000000` is actual-alpha negative; extension past upper `252223` needs split or different selector |
| Tail lower regions below `sigma` thresholds | YES, local Hurwitz pruning/positive cover only | Medium | Low | No | Medium | Existing tail empty certificates cover only `[sigma,tau]`, leaving `(11/2000,sigma)` gaps |
| q-upper complement | YES, local Hurwitz pruning/positive cover only | Medium | Low | No | Medium | Only one q-upper empty subcell is promoted; complement ownership and overlap with tail cells remain open |

## Local Ledger Update

Parent first-SD14 universe remains:

```text
alpha in [4817457/102400000,12043643/256000000],
P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
q1 in [21/4096,85/16384],
q2 in [3/2048,25/16384],
q3 in [1/1024,17/16384],
q5 in [1/1024,17/16384],
0 <= h4 <= 23/1000.
```

Local whole-`h4` frame remains:

| h4 range | Local status | Evidence |
|---|---|---|
| `[0,11/2000]` | low positive slab | WSPR seed, `epsilon=1/1000` lift, and all-four-vertex Hurwitz persistence |
| `(11/2000,tau)` | transition band | partially covered by the boxes/collars below |
| `[tau,23/1000]` | high Hurwitz-empty slab | local `k2,Delta4<=0` certificate |

where

```text
tau = 37320846802807/5368709120000000.
```

Updated promoted positive boxes:

```text
Center combined q2/q3 at W=11/2:
  selector b(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100,
  q1 in [1351/262144,1353/262144],
  q2 in [3125/2097152,3147/2097152],
  q3 in [2101/2097152,2123/2097152],
  q5 in [263/262144,265/262144],
  h4 in [249021/40000000,249041/40000000],
  status: exact direct-P5 frequency PASS plus imported all-four-vertex
          Hurwitz PASS through W=11/2.

qbit 0001 upper strip under refined alpha:
  selector b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7300s+9/100,
  alpha in [23522739980647/500000000000000,
            9409095992259/200000000000000],
  q1 in [21/4096,169/32768],
  q2 in [3/2048,49/32768],
  q3 in [1/1024,33/32768],
  q5 in [33/32768,17/16384],
  h4 in [251892/40000000,252223/40000000],
  status: exact Hurwitz and direct-P5 frequency PASS.

Previously promoted qbits 0000/0001 centered strip:
  selector b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100,
  qbits 0000 and 0001,
  h4 in [246170/40000000,251892/40000000].

Previously promoted qbits 1000/1001 q-side and h4 boxes:
  selector b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100,
  qbit 1000 q1 in [169/32768,1355/262144],
  qbit 1001 q1 in [169/32768,1353/262144],
  full qbit-side q2/q3/q5 ranges,
  h4 in [247018/40000000,251044/40000000].
```

Updated barriers and diagnostic non-promotions:

```text
Center combined q2/q3:
  W=6 has an actual negative compactified-frequency value for
  s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
  Widths strictly between W=11/2 and W=6 are not closed.

qbit 0001:
  h4 upper 252224/40000000 is not promoted for
  s^5+7520s^4+10010s^3+10010s^2+7300s+9/100;
  the actual blocker is a direct-P5 frequency endpoint negative value.
  h4 upper 252225/40000000 has an actual algebraic-alpha `k2,Delta4`
  Hurwitz endpoint failure.

qbits 1000 and 1001:
  first high-q1 endpoints have actual algebraic-alpha `k2,Delta4<0`;
  only the two high-corner collars are currently certified Hurwitz-empty.
```

## Current Blockers
- The completed center `Wnext` selector search is no longer an active top-rank branch. It promotes the center combined `q2/q3` box through `W=11/2`; only the wider bracket `(11/2,6)` remains open.
- The completed qbit `0001` alpha-refined sidecar is no longer an active top-rank branch. It promotes upper `h4=252223/40000000`; `252224` is an actual direct-`P^5` frequency barrier for the same selector, and `252225` is an actual Hurwitz endpoint failure.
- qbits `1000` and `1001` remain open in the high-`q1` tails outside the certified collars. This is now the smallest high-impact local blocker because the endpoint failures are actual-alpha Hurwitz failures, not alpha-overbox artifacts.
- qbits `0000` and `0001` remain open outside the promoted h4 strips. For `0001`, do not retry the same unsplit fixed selector at centered half-width `2862/40000000` or the same upper-strip selector at `252224/40000000` as if subdivision depth could repair the actual endpoint signs.
- The twelve tail qbits remain open below their displayed `sigma` thresholds and above `11/2000`, except where another promoted local positive or empty box explicitly overlaps.
- The q-upper complement outside the displayed q-upper Hurwitz-empty subcell remains open.
- All promoted local boxes still need selected-leaf bookkeeping, overlap ownership, source/vertex bridges, and final local checksum before any workspace promotion or proof attempt.

## Recommended Direction
- Candidate or hybrid: continue the local transition-band cover, with completed sidecars demoted from active status to promoted evidence.
- Why: the two newest audits remove the old top blockers and leave concrete local gaps. The `100x` high-`q1` tails are the best next active target because they have actual-alpha endpoint Hurwitz pressure plus certified collars, which gives a meaningful split direction.
- Required Sketcher work: after the next computation packets, prepare a deterministic local transition-band checksum ledger with endpoint ownership and gap list.
- Required audits before proof: selected-leaf membership, fixed-selector/direct-`P^5` bridge, Kharitonov vertex-to-interval bridge, source/precondition ledger, and final local-to-original assembly bridge.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Close `100x` high-`q1` tails outside certified collars | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_high_q1_tail_split_1.md` | For `1000`, cover q1 `[1356/262144,85/16384]`; for `1001`, cover q1 `[1354/262144,85/16384]`, each over the full relevant q2/q3/q5 qbit side and `h4 in [247018/40000000,251044/40000000]`, excluding the two already certified high-corner collars by explicit priority. Use exact Hurwitz-empty subboxes, positive selectors, or deterministic splits. | Stop when both tails are covered by exact local certificates, or when a smallest unresolved subcell with actual sign data and next retry owner is isolated. Do not report endpoint Hurwitz failure as a target obstruction. |
| 2 | Cover remaining `000x` h4 and split/selector gaps | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_remaining_h4_splits_1.md` | Separate `0000` from `0001`. Preserve the promoted `0000/0001` centered strip `[246170/40000000,251892/40000000]` and the promoted `0001` upper strip through `252223/40000000`. Cover the remaining portions of `(11/2000,tau)` for these qbits by smaller h4/q splits, separate `0000` promotion where valid, or new exact selectors. | Stop on exact positive/empty subboxes or a minimal actual blocker. Do not try to promote `0001` centered half-width `2862/40000000` with the old fixed selector or upper `252224/40000000` with the `7300s` selector without changing the split/selector route. |
| 3 | Dispose of lower tail regions under certified `sigma` thresholds | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_1.md` | For qbits `0010,0011,0100,0101,0110,0111,1010,1011,1100,1101,1110,1111`, cover each remaining interval `(11/2000,sigma)` by finer Hurwitz-empty cells, positive selectors, or a deterministic prioritized unresolved-subcell table. | Stop when every listed lower region is certified or when the packet gives an exact ranked unresolved list with smallest blockers and no terminal language. |
| 4 | Cover `100x` remaining h4 outside the promoted core strip | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_remaining_h4_splits_1.md` | For the already q1-promoted `1000` and `1001` core ranges, cover transition-band h4 below and above `[247018/40000000,251044/40000000]` by asymmetric h4 splits, refined alpha treatment, changed selectors, or local Hurwitz-empty boxes. | Stop on deterministic local certificates or a smallest split blocker. Retry with asymmetric h4/q1 splits before escalating to source-theorem work. |
| 5 | q-upper complement split | Computation Auditor | `research_outputs/computation_first_sd14_transition_qupper_complement_split_1.md` | Widen or complement the promoted q-upper Hurwitz-empty subcell; record exact overlap priority with `1111` tail, center positives, and any high-q boxes. | Stop on exact widened empty cells, exact positive boxes, or a minimal complement blocker with explicit overlap ownership. |
| 6 | Optional center width bracket beyond `W=11/2` | Computation Auditor | `research_outputs/computation_first_sd14_transition_qmid_wouter_to_6_split_1.md` | If useful after larger gaps shrink, bisect widths strictly between `W=11/2` and `W=6` with fresh all-four-vertex Hurwitz evidence and changed selectors or splits; keep the `W=6` actual frequency-negative row as a local barrier only. | Stop on a sharper pass/fail bracket or exact subboxes. Do not use the `W=6` failure as no-common-SPR evidence. |
| 7 | Local transition-band checksum and ownership ledger | Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Deterministic non-overlap rules, endpoint ownership, qbit/h4 coverage checksum, source artifact list, and explicit remaining gap list after the computation branches above. | Run only after new computation packets materially change coverage. If gaps remain, return exact subcell targets to Computation Auditor. |
| 8 | Source/vertex/assembly bridge packet for promoted local positives | Source Theorem Scout or Sketcher | `research_outputs/source_first_sd14_transition_positive_bridge_1.md` | Source or accepted-local bridge for direct-`P^5` positivity, Kharitonov vertex-to-interval use, selected-leaf membership, strictness conventions, and local-to-original assembly prerequisites. | Do not run as a proof attempt until the checksum ledger exists. Any missing theorem/precondition becomes a source or definition obligation. |

## Rejected Directions
- Keeping `research_outputs/computation_first_sd14_transition_qmid_wnext_selector_search_1.md` as the active top branch: rejected because it now has `PASS_AUDIT` through `W=11/2`; only wider restart work remains.
- Keeping the qbit `0001` `252223` alpha-refine as active: rejected because the refined-alpha packet promotes `252223`; the next upper rows are barriers for the same unsplit selector route.
- Treating actual fixed-selector failures at center `W=6`, qbit `0001` `252224`, or `100x` high-`q1` endpoints as no-common-SPR evidence: rejected. These are local selector/Hurwitz facts only.
- Treating Hurwitz-empty tails or collars as a target obstruction: rejected. They prune local first-SD14 subcells only.
- Merging promoted boxes directly into `proof.tex`: rejected. The fixed-selector positive boxes still require selected-leaf, source, vertex, overlap, checksum, and final assembly bridges.
- Asking for a global source-theorem rescue before local split tasks shrink the current transition-band gaps: rejected for now because the smallest blockers are concrete computation certificate gaps.

## Non-Use Rules
- Local selector failure is not no-common-SPR evidence.
- Hurwitz-empty is only local pruning of boxes where an accepted vertex fails a Hurwitz row.
- Fixed-selector positive boxes still require source/vertex/selected-leaf/assembly bridges before they can support the original problem.
- Positive Bernstein maxima in failed empty-cell searches are inconclusive certificate failures, not positive-selector evidence.
- Rational-alpha overbox artifacts and actual algebraic-alpha endpoint failures must be distinguished before reuse.
- No local packet here is branch exhaustion, global atlas closure, a verified proof, or a verified obstruction.

## Handoff
- Next owner: ComputationAuditor
- File target: `research_outputs/computation_first_sd14_transition_qbits_100x_high_q1_tail_split_1.md`
- Queued alternates remain: YES

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_4.md
