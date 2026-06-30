# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis is from the original problem perspective. The original
fifth-order interval-family problem still has no accepted global proof and no
accepted counterexample or obstruction. Everything below is local
first-SD14 transition-band progress only; it is not a proof, not a
counterexample, and not a verifier packet.

## Inputs Read
- `.codex/agents/synthesis.toml`
- `prompts/synthesis.md`
- `memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `research_outputs/sketch_first_sd14_transition_branch_queue_2.md`
- `research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_fail_diagnosis_1.md`
- `research_outputs/computation_first_sd14_transition_qmid_combined_q2q3_bisect_2.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_extension_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_alpha_refine_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_q1_hurwitz_failure_diagnosis_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_q1_ladder_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_ladder_enlarge_1.md`
- `research_outputs/computation_first_sd14_transition_tail_empty_bisect_late_tail_1.md`
- `research_outputs/computation_first_sd14_transition_tail_empty_bisect_midtail_1.md`
- `research_outputs/computation_first_sd14_transition_tail_empty_bisect_111x_1.md`
- `research_outputs/computation_first_sd14_transition_qupper_hurwitz_subcell_1.md`
- `research_outputs/computation_first_sd14_low_slab_hurwitz_audit_1.md`
- `research_outputs/computation_first_sd14_small_epsilon_lift_1.md`
- `research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_2.md`

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| Low slab plus high slab frame | YES, local first-SD14 only | Medium | Low | No | High for local rows | Does not address transition band `(11/2000,tau)` except as boundary context |
| Center `Wf` positive box | YES, local direct-`P^5` box | Medium | Low | No | High | `Wnext` has an actual fixed-selector negative value, so widening needs new selector or split |
| qbit `0001` new-selector upper strip | YES, local direct-`P^5` box | Medium | Low | No | High | `252223/40000000` is not promoted; alpha/sharpened treatment or split is pending |
| qbits `1000`,`1001` positive ladders | YES, local direct-`P^5` boxes | Medium | Low | No | High | Full high-`q1` tails are not closed outside the small empty collars |
| Tail Hurwitz-empty bisections | YES, local Hurwitz pruning | Medium | Low | No | High for listed tails | Below each listed `sigma` is still unresolved |
| q-upper Hurwitz-empty subcell | YES, local Hurwitz pruning | Medium | Low | No | High | q-upper complement remains open |

## Local Ledger Update

Parent first-SD14 universe:

```text
alpha in [4817457/102400000,12043643/256000000],
P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
q1 in [21/4096,85/16384],
q2 in [3/2048,25/16384],
q3 in [1/1024,17/16384],
q5 in [1/1024,17/16384],
0 <= h4 <= 23/1000.
```

Local whole-`h4` frame:

| h4 range | Local status | Evidence |
|---|---|---|
| `[0,11/2000]` | low positive slab | WSPR seed `x=(125/34,229/51,67/76,5/12)`, `epsilon=1/1000` lift, and all-four-vertex Hurwitz persistence |
| `(11/2000,tau)` | transition band | partially covered by the boxes/collars below |
| `[tau,23/1000]` | high Hurwitz-empty slab | local `k2,Delta4<=0` certificate |

where

```text
tau = 37320846802807/5368709120000000.
```

Newly promoted positive boxes:

```text
Center Wf:
  selector b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100,
  q1 in [1351/262144,1353/262144],
  q2 in [819327734/549755813888,824839434/549755813888],
  q3 in [550892278/549755813888,556403978/549755813888],
  q5 in [263/262144,265/262144],
  h4 in [249021/40000000,249041/40000000].

qbit 0001 upper strip to 252222:
  selector b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7300s+9/100,
  q1 in [21/4096,169/32768],
  q2 in [3/2048,49/32768],
  q3 in [1/1024,33/32768],
  q5 in [33/32768,17/16384],
  h4 in [251892/40000000,252222/40000000].

B1000_q1_r3_q235_full_h4_w2013:
  selector b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100,
  q1 in [169/32768,1355/262144],
  q2 in [3/2048,49/32768],
  q3 in [1/1024,33/32768],
  q5 in [1/1024,33/32768],
  h4 in [247018/40000000,251044/40000000].

B1001_q1_r1_q235_full_h4_w2013:
  selector b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100,
  q1 in [169/32768,1353/262144],
  q2 in [3/2048,49/32768],
  q3 in [1/1024,33/32768],
  q5 in [33/32768,17/16384],
  h4 in [247018/40000000,251044/40000000].
```

Newly promoted Hurwitz-empty collars/subcells:

```text
q-upper Hurwitz-empty subcell:
  q1 in [10827/2097152,85/16384],
  q2 in [3147/2097152,25/16384],
  q3 in [2123/2097152,17/16384],
  q5 in [2123/2097152,17/16384],
  h4 in [24903/4000000,55037586898807/8589934592000000].

EMPTY_CANDIDATE_1000_Q1_R4_TOP_COLLAR:
  q1 in [1356/262144,85/16384],
  q2 in [6271/4194304,49/32768],
  q3 in [4223/4194304,33/32768],
  q5 in [4223/4194304,33/32768],
  h4 in [251043/40000000,251044/40000000].

EMPTY_CANDIDATE_1001_Q1_R2_TOP_COLLAR:
  q1 in [1354/262144,85/16384],
  q2 in [25087/16777216,49/32768],
  q3 in [16895/16777216,33/32768],
  q5 in [17407/16777216,17/16384],
  h4 in [251043/40000000,251044/40000000].
```

Tail Hurwitz-empty thresholds certified on `[sigma,tau]`:

| qbits | certified lower threshold `sigma` |
|---|---|
| `0010` | `965160341063795262687/144115188075855872000000` |
| `0011` | `307705930294902904088197/46116860184273879040000000` |
| `0100` | `62089813576786698477139/9223372036854775808000000` |
| `0101` | `61860768229789486672777/9223372036854775808000000` |
| `0110` | `298717228386231481615227/46116860184273879040000000` |
| `0111` | `14878594841416006509823/2305843009213693952000000` |
| `1010` | `75804854878116663815533/11529215046068469760000000` |
| `1011` | `151037008312857341115447/23058430092136939520000000` |
| `1100` | `60963477583484428333503/9223372036854775808000000` |
| `1101` | `30367213714119568958611/4611686018427387904000000` |
| `1110` | `293085571253053794321557/46116860184273879040000000` |
| `1111` | `72985053911527275800097/11529215046068469760000000` |

## Current Blockers
- `Wnext = 2755851/524288` for the center combined q2/q3 box requires a new exact selector or a deterministic split; the fixed selector has an actual negative `k2` frequency value.
- qbit `0001` at upper endpoint `252223/40000000` is not promoted; the next sidecar should sharpen the alpha treatment for `b_new`, split, or change selector.
- qbits `1000` and `1001` have actual algebraic-alpha `k2,Delta4<0` at the first q1-ladder failing top endpoints, but the full high-`q1` tails are not closed.
- qbits `0000`, `0001`, `1000`, and `1001` remain open outside the promoted h4 strips and collars.
- For the twelve tail qbits, regions below their displayed `sigma` thresholds and above `11/2000` remain unresolved except where another local positive or empty box explicitly overlaps.
- The q-upper complement outside the displayed q-upper subcell remains open.

## Recommended Direction
- Candidate or hybrid: continue the local transition-band cover by running the two active/pending computation sidecars first, then attack the largest open qbit complements by split/selector or local Hurwitz pruning.
- Why: the newest packets promote concrete positive boxes and empty collars, but the remaining blockers are still local certificate gaps, not theorem-level or source-theorem gaps.
- Required Sketcher work: after the next computation sidecars, make a deterministic overlap/checksum ledger for all promoted transition-band boxes before any workspace promotion is requested.
- Required audits before proof: fixed-`b` direct-`P^5` vertex-to-interval bridge, accepted Kharitonov vertex bridge, selected-leaf ownership, source theorem/precondition ledger, and final local-to-original assembly bridge.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Active/pending center `Wnext` selector or split | Computation Auditor | `research_outputs/computation_first_sd14_transition_qmid_wnext_selector_search_1.md` | Exact selector or deterministic split for the `Wnext` q2/q3 box, with all-four-vertex Hurwitz persistence and compactified direct-`P^5` positivity | Promote only on exact pass; if candidate selectors have actual negative values, split q2/q3 or return a restartable local blocker, not a no-common-SPR claim |
| 2 | Active/pending qbit `0001` `252223` alpha refine | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_0001_252223_alpha_refine_1.md` | Exact treatment of the `b_new` row at `h4` upper endpoint `252223/40000000`: refined alpha, algebraic-alpha replay, split, or changed selector | Promote only if the actual algebraic-alpha branch passes; if not, record the smallest failing local row and retry by split/selector |
| 3 | Close `100x` high-`q1` tails outside collars | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_high_q1_tail_split_1.md` | For `1000`, q1 `[1356/262144,85/16384]`; for `1001`, q1 `[1354/262144,85/16384]`; decompose outside the two displayed top collars by smaller Hurwitz-empty boxes or positive selectors | Stop when tails are covered with deterministic subboxes or a restartable smallest blocker is isolated |
| 4 | Cover remaining `0000/0001` h4 outside promoted strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_remaining_h4_splits_1.md` | Separate `0000` from `0001`; use the `0000` fixed-selector width evidence where valid and new selector/split evidence for `0001` beyond the old-selector failure | Stop on exact positive/empty subboxes; retry with smaller h4/q splits when a selector gives actual local negatives |
| 5 | Cover remaining `1000/1001` h4 outside promoted strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_remaining_h4_splits_1.md` | Local split/selector or empty-cell evidence for `h4` below/above `[247018/40000000,251044/40000000]` and outside high-corner collars | Stop on covered deterministic subboxes; retry with asymmetric h4 and q1 splits before escalating |
| 6 | Lower tail regions under `sigma` | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_1.md` | For qbits `0010,0011,0100,0101,0110,0111,1010,1011,1100,1101,1110,1111`, dispose of `(11/2000,sigma)` by finer Hurwitz-empty boxes or positive selectors | Stop when each lower region has local certificates or a prioritized unresolved subcell list |
| 7 | q-upper complement | Computation Auditor | `research_outputs/computation_first_sd14_transition_qupper_complement_split_1.md` | Widen or complement the q-upper empty subcell; decide overlap with `1111` tail and center positives by deterministic q/h4 subcells | Stop on exact widened empty, positive boxes, or a minimal complement blocker |
| 8 | Local transition-band checksum and ownership ledger | Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Deterministic non-overlap rules, endpoint ownership, qbit/h4 coverage checksum, and explicit list of remaining gaps after ranks 1-7 | Run only after new computation packets; if gaps remain, return to Computation Auditor with exact subcell targets |
| 9 | Source/vertex/assembly bridge packet for promoted local positives | Source Theorem Scout or Sketcher | `research_outputs/source_first_sd14_transition_positive_bridge_1.md` | Source or accepted-local bridge for fixed-selector `P^5`, Kharitonov vertex-to-interval use, selected-leaf membership, and final assembly prerequisites | Do not run as a proof attempt until a local checksum ledger exists; any missing theorem/precondition becomes a source obligation |

## Rejected Directions
- Treating the fixed-selector failures at `Wnext`, qbit `0001`, or `100x` q1 endpoints as no-common-SPR evidence: rejected. These are local selector or Hurwitz/certificate facts only.
- Treating Hurwitz-empty tails or collars as a target obstruction: rejected. They prune local first-SD14 subcells only.
- Asking for a global source-theorem rescue before the active local sidecars and remaining split tasks finish: rejected for now because the current blockers are concrete local certificate gaps.
- Merging promoted boxes directly into `proof.tex`: rejected. The fixed-selector positive boxes still require source, vertex, selected-leaf, overlap, checksum, and final assembly bridges.

## Non-Use Rules
- Local selector failure is not no-common-SPR evidence.
- Hurwitz-empty is only local pruning of boxes where an accepted vertex fails a Hurwitz row.
- Fixed-selector positive boxes still require source/vertex/assembly bridges before they can support the original problem.
- Positive Bernstein maxima in failed empty-cell searches are inconclusive certificate failures, not positive-selector evidence.
- No local packet here is branch exhaustion, global atlas closure, a verified proof, or a verified obstruction.

## Handoff
- Next owner: ComputationAuditor
- File target: `research_outputs/computation_first_sd14_transition_qmid_wnext_selector_search_1.md`
- Queued alternates remain: YES

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_3.md
