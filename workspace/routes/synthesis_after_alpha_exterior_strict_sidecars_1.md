# Route Synthesis

## Inputs Read
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `routes/regulator_after_alpha_exterior_refined_blockers_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md`
- `routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`
- `routes/regulator_after_algebraic_mixed_collar_summary_1.md`
- Route history file: none found in this workspace.
- Rank 343 target checked: `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md` is absent, so it is treated as an active sidecar only.
- Rank 344 target checked: `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md` is absent, so it is treated as an active sidecar only.

Candidate route files supplied for this synthesis:
- Rank 338: `routes/regulator_after_alpha_exterior_refined_blockers_1.md`
- Rank 339: `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- Rank 340: `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- Rank 341: `routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md`
- Rank 342: `routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md`

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| Rank 338 regulator order: semialgebraic/open-face pilot first, adaptive plan second, then synthesis/off-chart/atlas/assembly | YES: keeps local `P^5` and non-terminal alpha-exterior scope | Low | Low to medium: relies on raw/open-face ownership ledgers already in rank 329 | NO | High as a dispatch packet | Its first branch has now returned no child closure and a local CAD/QE tooling blocker. |
| Rank 339 exact semialgebraic pilot | YES: exact `P^5`, selected `BND_(2,4)`, strict alpha-exterior only | Low | Medium: open strict faces and selected/Hurwitz subset handling are load-bearing | NO for diagnostics; YES if repeated as another local CAD attempt without tools | Medium: exact samples are checkable, but no CAD/QE certificate exists | No child was certified or emptied; CAD/QE tools were unavailable; rank-114 selector is refuted on a raw `AX_5` sample, so rank-114 cannot be a universal strict-cell selector. |
| Rank 340 adaptive selector/open-face/subdivision plan | YES: keeps exact order-five selectors, fixed across four vertices for each parameter point | Low; LSIP/source use only if later invoked | Medium: must enforce `b0>0`, `c5>0`, open-face strictness, and no vertex/frequency-dependent selectors | NO | High if exact LP rows, margins, and replay ledgers are recorded | It is a plan, not evidence; success depends on exact implementation over `Q(alpha)` or declared extensions. |
| Rank 341 semialgebraic/open-face brainstorm | YES | Low to medium if new Positivstellensatz/SOS conventions are introduced | Medium: strict open cells and auxiliary faces must be separated | NO | High for explicit CAD/QE or algebraic identity certificates; medium for tool-heavy transcripts | Best routes need CAD/QE or exact certificate tooling not currently present in rank 339's environment. |
| Rank 342 adaptive-selector brainstorm | YES | Low, except LSIP variant if escalated | Medium: finite LP infeasibility and auxiliary-face failures must not be misread | NO | High for finite exact LP/active-row selectors; medium for mask-level LSIP gates | Per-child adaptive selectors can create many ledgers unless clustered by taxonomy or selector library. |
| Ranks 334-337 closed-box fixed/rank-114 replay | YES locally, but only as failed certificate format | Low | Medium: many failures live on auxiliary closed upper faces | YES if rerun unchanged | High for the negative audit data | All 780 children remain pending; this format should not be retried unchanged. |

## Recommended Direction
- Candidate or hybrid: Hybrid of rank 340 and rank 342, constrained by rank 339. Make the active path an exact Computation Auditor pilot for adaptive cell-constant selectors, open-upper-face certificates, and strict-coordinate subdivision on named representative children. Use rank 341 semialgebraic methods as a fallback or companion only when exact CAD/QE, Positivstellensatz/SOS, or explicit projection/sign data are actually available.
- Why: Rank 339 shows that many pending cells contain exact selected/Hurwitz raw sample points, so whole-cell emptiness is unlikely to close the main mass of the 780 cells. It also shows the rank-114 selector fails at a raw selected/Hurwitz `AX_5` point, so the next local progress must allow new exact `P^5` selectors or subdivisions. Rank 340 supplies a computation-ready policy with risk gates; rank 342 supplies the highest-payoff selector search variants.
- Required Sketcher work: none before the next local strict-cell computation, because rank 340 already gives the selector, field, certificate-shape, open-face, overlap, and machine-readable ledger requirements. If the local strict layer returns a precise blocker and the Orchestrator leaves the local lane, the next Sketcher work is the off-chart `BND_(2,4)` residual plan.
- Required audits before proof: exact Computation Auditor ledgers for any certified, emptied, or subdivided strict cells; exact open-face/OUT ownership certificates where upper faces are excluded; exact selector row verification with positive margins; exact selected/Hurwitz/frequency/endpoint/infinity ledgers; later structural and detailed verification only after a full assembly candidate exists.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Active adaptive/open-face representative strict-cell pilot | ComputationAuditor | `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md` | Use ranks 339-342 on the four rank-339 representative children: `AX_1234__StrictStrictStrictStrictLo`, `AX_123__StrictStrictStrictLoHi0`, `AX_12__StrictStrictLoLoLo`, and `AX_1__StrictLoLoLoLo`; record exact `Q(alpha)` selector LP or active-row data, `eta>0`, row evaluations, selected/Hurwitz/frequency/endpoint/infinity ledgers, open-face status, and exact subchild list if subdivided. | Continue to a batch only if at least one representative child is certified, emptied, or replaced by a finite restartable subchild list with checksums. If no representative closes, return a precise blocker with failed rows, field, open-face status, and whether CAD/QE tooling or Regulator rerouting is needed. |
| 2 | 780-cell failure taxonomy sidecar and routing table | ComputationAuditor | `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md` | Machine-readable table for all 780 children: first fixed/rank-114 failure rows, auxiliary upper-face/lower-alpha/band-overlap status, selected/Hurwitz diagnostic status, rank-114-refuted families, suggested next test, and digest against ranks 333-337. | Use as routing evidence only after the file exists. If absent, do not infer family-level closures from rank 339 samples. If produced, it should guide branch 3 batching and semialgebraic fallbacks. |
| 3 | Taxonomy-guided adaptive selector and strict-coordinate subdivision batch | ComputationAuditor | `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_batch_1.md` | Exact cell-constant selector search over `Q(alpha)` or declared extensions, selector-library clustering where repeated patterns appear, open-face Shape C certificates for auxiliary upper faces, strict-coordinate or upper-distance subdivisions with exact child digests, and local certified/empty/subdivided/pending counts. | Activate only after branch 1 gives local progress or branch 2 gives enough taxonomy to avoid a blind 780-child replay. Stop on exact progress counts or a restartable blocker for named families; do not report no-common-`P^5` evidence from LP infeasibility unless a separate valid obstruction certificate is supplied by the proper owner. |
| 4 | Exact semialgebraic/open-face bad-set or selected-Hurwitz CAD/QE fallback | ComputationAuditor | `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_cad_or_certificate_1.md` | For named cells or families, exact CAD/QE projection/sign-invariant data, Positivstellensatz/SOS/Handelman identity, or another replayable exact certificate for raw selected/Hurwitz emptiness or `F_i(u)>0` on the actual raw open set. | Use when adaptive full-box rows fail because bad points are outside the selected/Hurwitz subset or live only on auxiliary faces, or when exact CAD tooling becomes available. Do not retry CAD/QE in the same tool-missing environment without new executable tooling or explicit certificate data. |
| 5 | Determinant/frequency factor ledger to support branches 3-4 | ComputationAuditor | `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md` | Exact factor or pseudo-factor identities over `Q(alpha)` for recurring `k2,Delta4`, `S_24`, endpoint factors such as `a_5`, and first failing `F_SPR5` rows; residual sign ledgers tied to raw/open-face ownership. | Activate if branches 3-4 repeatedly hit the same high-degree or boundary-zero blockers. Stop with explicit factor identities and residual targets, or with a no-useful-factor blocker. |
| 6 | Off-chart top-level `BND_(2,4)` residual plan | Sketcher | `sketch/routh_bnd24_off_chart_residual_plan_1.md` | Computation-ready complement plan for top-level `BND_(2,4)` outside the five-height local chart, with embedding/complement, overlap priority, selected-leaf/Hurwitz obligations, and checksum fields. | Activate only after the local strict alpha-exterior lane makes restartable progress but remains nonclosing, or returns a precise blocker that Regulator accepts as reason to leave the local lane. Do not use this to claim selected `BND_(2,4)` closure. |
| 7 | Other atlas leaves outside selected `BND_(2,4)` | ComputationAuditor | `routes/routh_boundary_sector_leaf_certification_batch_3.md` | Declared 46-leaf manifest targets, exact selected-leaf or empty-cell certificates, selector ledgers where needed, and manifest checksum deltas. | Activate after local/off-chart selected `BND_(2,4)` obligations are either closed locally or explicitly blocked and reprioritized. Stop with leaf-level progress or blockers only. |
| 8 | Atlas assembly ledger | Sketcher | `sketch/routh_boundary_sector_atlas_assembly_after_local_covers_1.md` | Accepted local and top-level leaf ledgers, overlap priority, uncovered-remainder accounting, dependency gates, and final handoff checklist. | Premature until strict alpha-exterior, off-chart `BND_(2,4)`, and other atlas leaf obligations have accepted ledgers. Stop if any required local/top-level ledger is missing. |

## Rejected Directions
- Repeating ranks 334-337 unchanged: rejected. The same whole-closed-box selected/Hurwitz Bernstein emptiness tests and only `(s+1)^5`/rank-114 selector checks left all 780 refined children pending.
- Rank-114-only continuation: rejected. Rank 339 gives an exact raw selected/Hurwitz `AX_5` sample where the rank-114 selector fails at positive frequency.
- Pure local CAD/QE as the immediate active lane in the current shell: not first. Rank 339 found no local `sage`, `qepcad`, `redlog`, or `Singular` executable and no child was closed; use semialgebraic methods after tooling or explicit certificate data is available.
- Strict-coordinate subdivision without selector or open-face policy: not first as a standalone branch. It is useful inside branches 1 and 3, especially for Hurwitz pruning near upper collars, but blind subdivision risks a large leaf count.
- Immediate off-chart `BND_(2,4)`, other atlas leaves, or assembly: queued only. The 780 strict alpha-exterior local children are the smallest recorded blocker unless the next local computation returns a precise rerouting blocker.

## Do-Not-Retry Guidance
- Do not run another pass over the 780 refined strict children using only the prior whole-closed-box format with fixed `(s+1)^5` and rank-114 `b_alpha`.
- Do not treat failure of fixed `(s+1)^5`, rank-114 `b_alpha`, a finite LP row set, or a selector library as no-common-`P^5` evidence.
- Do not count zeros or negative values on `h_j=alpha`, `h_j=U_j`, `h_5=U_5`, `H/G` band faces, or alpha-boundary faces as raw strict-exterior failures without an accepted open-face, OUT-boundary, or overlap ledger.
- Do not cite ranks 343 or 344 as evidence unless their exact target artifacts exist and contain their own audit data.
- Do not interpret rank 339's 692 selected/Hurwitz diagnostic samples as all-frequency certificates or child closures.
- Do not interpret local CAD/QE tooling absence as a mathematical obstruction or branch exhaustion.
- Do not move to final assembly, global `BND_(2,4)`, global 46-leaf atlas coverage, theorem proof, counterexample, obstruction, or branch-exhaustion language from this synthesis.

## Handoff
- Next owner: ComputationAuditor
- File target: `routes/routh_bnd24_alpha_exterior_strict_adaptive_selector_or_subdivision_1.md`
- Queued alternates remain: YES

SYNTHESIS_DONE output=routes/synthesis_after_alpha_exterior_strict_sidecars_1.md
