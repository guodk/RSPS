# Route Synthesis

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/synthesis.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_piecewise_chart_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_new_exact_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_obstruction_first_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/certificate_atlas_assembly_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| Piecewise chart / common-spine routes from `brainstorm_transition_piecewise_chart_bridge_1.md` | Yes if every chart is tied to one exact global `P^5` numerator | Low to medium; chart positivity format may need a named positivity statement | Medium; local coordinates must not become frequency-dependent numerators | No, if charts are certificate data rather than fixed/affine selector LP reruns | High for common-spine identities and chart cover checks | Still needs a single global `p_*`; local selectors alone are not target evidence |
| Exact certificate routes from `brainstorm_transition_new_exact_certificate_1.md` | Yes if the sidecar certifies one fixed `p_*` on the declared transition band | Medium; Markov-Lukacs, Sturm-Habicht, or SOS format must be stated exactly before proof use | Low; compatible with exact `P^5`, no monicity, and fixed-`b` source packet | No; changes from active-cut LP to exact polynomial identities or root-exclusion certificates | High for Markov-Lukacs/Sturm sidecars with coefficient equality and strict margins | Candidate numerator selection remains unresolved; local row/slab evidence is not global coverage |
| Obstruction-first routes from `brainstorm_transition_obstruction_first_1.md` | Potentially, but only after an explicit robust-Hurwitz endpoint box and no-common-`P^5` certificate | Medium to high; projective, CAD, moment-cone, or dual identities need exact theorem/format support | Medium; projective charts and `b0=0` boundary must be audited | No, if it avoids small Farkas supports and fixed/affine selector LPs | Medium to high depending on sidecar size | Too early to promote local `k1/k2/k4` transition diagnostics to target-level obstruction evidence |

## Recommended Direction
- Candidate or hybrid: Hybrid of the exact certificate packet and the common-spine/piecewise certificate packet: a local transition-band fixed-numerator sidecar using exact Markov-Lukacs or Sturm-Habicht certificates, with optional chart-local bases but one recorded global numerator spine `p_*`.
- Why: This is the cleanest certificate-format change for the isolated SD14 shard001 transition band `[4041/8192,4043/8192]`. It avoids blind SD15/SD16 subdivision, avoids repeating the fixed-selector and affine-selector LP searches, and makes the proof-use boundary explicit: only one exact `P^5` numerator fixed across all charts can feed the accepted fixed-`b` Kharitonov bridge. The current `k4` active-cut dominance and left-edge `k1 (1,1,0,1,1,0,6)` replay failures should be treated as local diagnostic guidance for choosing charts or candidates, not as obstruction evidence.
- Required Sketcher work: Not needed before a local diagnostic sidecar if the Computation Auditor keeps the result explicitly local. Before any proof-level use, a Sketcher bridge must state the finite chart cover, the single-spine rule `T_j q_j=p_*`, endpoint conventions for `[4041/8192,4043/8192]`, the row/cell universe covered, and why chart-local certificate data do not change the numerator.
- Required audits before proof: Computation Auditor must record exact coefficient identities, denominator sign ledgers, strict `t=0` and infinity checks, exact Markov-Lukacs/PSD or Sturm-Habicht data, chart coverage checksum, and the same global `p_*` in every chart. Source Theorem Scout is needed only if the chosen Markov-Lukacs/Sturm/SOS statement is not already accepted in the workspace. Verifier remains blocked until a complete specialist-owned proof artifact exists.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Fixed-spine exact transition certificate sidecar for `[4041/8192,4043/8192]` | ComputationAuditor | `/home/gdk/guodk/RSPR/workspace/routes/transition_fixed_spine_exact_certificate_1.md` | One exact global `P^5` numerator spine `p_*`; exact chart cover of the transition band; for each declared row/vertex/chart, Markov-Lukacs or Sturm-Habicht positivity certificates for the pulled-back `F_SPR5`; strict margins and endpoint/infinity ledger; explicit statement that the sidecar is local/non-terminal unless embedded in an atlas | If no fixed `p_*` can be supplied without reverting to the old fixed/affine selector LP, or if exact identities cannot be rationalized, stop with a restartable blocker and activate rank 2 or 3 |
| 2 | Common-spine chart bridge if the rank-1 sidecar needs proof-level chart semantics | Sketcher | `/home/gdk/guodk/RSPR/workspace/sketch/transition_common_spine_chart_bridge_plan_1.md` | Formal ledger for chart-local bases, transition equations `T_j q_j=p_*`, closed/open endpoint conventions, row-universe declaration, and compatibility with the existing certificate atlas assembly bridge | Stop if the proposed chart bridge would require frequency-dependent numerators; retry with rank 1 using only fixed-spine certificates |
| 3 | Algebraic active-face barrier diagnostic for the recurring `k1/k2/k4` faces | ComputationAuditor | `/home/gdk/guodk/RSPR/workspace/routes/transition_active_face_barrier_diagnostic_1.md` | Exact active-face family extraction on the transition band, including `k4` terminal cuts and left-edge `k1` replay face; algebraic minimax/KKT or interval sign ledger; clear label as exploratory unless it covers all declared continuous constraints | Stop if the active-face list is incomplete or only reproduces small Farkas/LP failure; retry rank 1 with a different exact positivity format |
| 4 | Projective numerator escape audit for the local certificate family | ComputationAuditor | `/home/gdk/guodk/RSPR/workspace/routes/transition_projective_numerator_escape_audit_1.md` | Finite projective chart ledger for normalized numerator space, including `b0>0`, boundary/escape charts, and exact signs showing whether the transition failure is coordinate/certificate-family specific | Stop if no explicit endpoint box or no complete chart coverage is available; do not claim target obstruction |
| 5 | Transition-informed obstruction inverse design | CounterexampleHunter | `/home/gdk/guodk/RSPR/workspace/routes/counterexample_transition_tangency_endpoint_box_1.md` | Candidate robust-Hurwitz endpoint box guided by the transition faces, plus a replay-ready no-common-`P^5` signature for later Computation Auditor audit | Activate only after ranks 1-4 fail to produce positive fixed-spine evidence or a coordinate escape; any output remains non-terminal until exact replay |

## Rejected Directions
- Blind SD15/SD16 subdivision of shard001: rejected for this branch because the route history already localizes the current fixed-selector obstruction to `[4041/8192,4043/8192]` and says more subdivision is not the next useful move.
- Repeating fixed-selector or affine-selector LP searches: rejected because the latest diagnostics already tested fixed unit slices, affine interpolation, affine active LP, half-band affine active LP, and recursive replay of affine cycle candidates without producing a certificate.
- Frequency-local selector atlas with different numerators and no bridge: rejected as non-target evidence. It may be diagnostic, but it cannot support the accepted fixed-`b` target.
- Small finite active-cut Farkas contradiction search: rejected as the main branch because the configured searches found no certificate and would repeat the same certificate family.
- Target-level obstruction language from the `k1/k2/k4` transition data: rejected. The data are local, exploratory, unaudited, and do not give a robust-Hurwitz endpoint box or no-common-`P^5` certificate.

## Handoff
- Next owner: ComputationAuditor
- File target: `/home/gdk/guodk/RSPR/workspace/routes/transition_fixed_spine_exact_certificate_1.md`
- Queued alternates remain: YES

SYNTHESIS_DONE output=/home/gdk/guodk/RSPR/workspace/routes/synthesis_transition_certificate_format_1.md
