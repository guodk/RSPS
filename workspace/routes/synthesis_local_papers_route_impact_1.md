# Route Synthesis

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/synthesis.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `sources/interval_systems_robust_spr_synthesis.md`
- `papers/` metadata/list via `mutool info` for all local PDFs:
  `WY1999j.pdf`, `WY1999ja.pdf`, `WY2001c.pdf`, `WY2001j.pdf`, `YH1999j.pdf`,
  `YW1999c.pdf`, `YW2000c.pdf`, `YW2001c.pdf`, `YW2001j.pdf`,
  `YW2001ja.pdf`, `YW2001ja1.pdf`, `YW2003c.pdf`, `YWA2003c.pdf`,
  `YWA2004j.pdf`, `YWA2004ja.pdf`, `YWT1999c.pdf`, `YWX2003c.pdf`.
- Priority PDFs inspected:
  `papers/YWA2003c.pdf`, `papers/YW2001c.pdf`, `papers/WY2001c.pdf`,
  `papers/YW2001j.pdf`, `papers/YWA2004j.pdf`, `papers/YWA2004ja.pdf`.

## Evidence Inventory
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md` is readable and load-bearing for route impact. It gives Definition 11.1 SPR with exact-order numerator, WSPR/SPR region machinery, an algorithm using WSPR intersections and conversion to SPR, Theorem 11.9 for fourth-order interval families, and Theorem 11.10 for arbitrary-order two-endpoint polynomial segments. It explicitly says the higher-order interval-family problem, including `n >= 5`, remains open/conjectural.
- `sources/interval_systems_robust_spr_synthesis.md` is not text-readable in this workspace. It contains page-image placeholders only; no theorem from it was used as evidence.
- `papers/YWA2003c.pdf` is text-readable. Its title and main theorem are for polynomial segments: any two `n`th-order polynomials admit a common SPR numerator exactly when their convex combination is Hurwitz stable. Its remarks say the method may help broader polytopes/intervals but do not state a fifth-order interval theorem.
- `papers/YW2001c.pdf` is image-only; page images inspected. It is specifically about convex combinations of two fifth-order polynomials. Its abstract and final remarks support the fifth-order segment theorem and say the method may be useful for high-order segments or interval sets, but no interval-box theorem is stated.
- `papers/WY2001c.pdf` is image-only; page images inspected. It proves low-order `n <= 4` stable polynomial segments or interval polynomial families have a fixed SPR numerator. This is below the target order.
- `papers/YW2001j.pdf` is text-readable. It proves Anderson's fourth-order interval claim and includes the four-Kharitonov-vertex reduction for that case. It does not address fifth-order interval boxes.
- `papers/YWA2004j.pdf` is visually readable as the English arbitrary-order segment paper. The first page and chapter text identify the claim as two `n`th-order endpoint polynomials, not a multi-vertex interval box.
- `papers/YWA2004ja.pdf` is the Chinese counterpart. Rendered pages confirm the same arbitrary-order two-polynomial convex-combination theorem shape.

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| Immediate theorem replacement by local papers | NO | high | medium | yes | poor | Available exact theorems cover two-endpoint segments or `n <= 4` intervals, while the target is a fifth-order interval box with one common `P^5` numerator. |
| Segment-theorem bridge/gluing from local papers | CONDITIONAL | high | medium | yes | medium only after new bridge | The missing step is one common numerator for all four Kharitonov vertices, not pairwise segment synthesis. Similar gluing shapes have already been blocked. |
| Algorithmic route optimization from WSPR/SPR region machinery | PARTIAL | medium | medium | partial | medium after exact package | It may improve selector search or reduce cell subdivisions, but the chapter says the algorithm is necessary/sufficient only for segments and `n <= 4` intervals. |
| Continue current constructive local atlas | YES | low | low | no | high | It remains computationally heavy, but it is producing exact local certificates for the actual target contract. |

## Ranked Impact List
1. Immediate route change: none recommended.
   No readable local theorem directly proves the fifth-order interval-family target. The strongest exact theorem package is arbitrary-order polynomial segments, not arbitrary-order interval boxes. The source chapter explicitly keeps the high-order interval problem open.

2. Route optimization: conditional, low-disruption.
   The arbitrary-order segment theorem and WSPR-to-SPR construction may help generate candidate selectors or stress-test residual cells, but only after a Source Theorem Scout records exact statements, strictness conventions, construction steps, and a non-circular bridge obligation. It should not interrupt the active atlas while fixed-selector certificates are still passing.

3. Continue current atlas: recommended active direction.
   The local atlas is preserving the target and making measurable progress: all-large `BND_(2,4)` coverage is closed up to the algebraic high-corner boundary, the first mixed shell is certified, and next-shell cells `N12`-`N15` plus `N21` over `[3/80,9/200]` are certified with `(s+1)^5`. The next live cell is `N31_3_80_9_200`.

## Recommended Direction
- Candidate or hybrid: continue the current constructive local atlas unchanged, with an optional queued literature-derived optimization packet only if certificate cost or selector failure becomes the active blocker.
- Why: the local papers contain useful segment and low-order interval results, but no direct fifth-order interval-box theorem. Replacing the atlas would require exactly the kind of four-vertex/common-numerator bridge that previous route history has treated as missing.
- Required Sketcher work: none for active continuation. If the literature optimization is activated, Sketcher should only be used after Source Theorem Scout isolates a precise non-target bridge lemma; otherwise this repeats failed segment-gluing routes.
- Required audits before proof: exact source-theorem audit for any use of the segment theorem or WSPR algorithm; exact Definition 11.1 degree/strictness audit; explicit bridge ledger from pairwise/segment certificates to one fixed `P^5` numerator for all four interval vertices; Computation Auditor replay for any generated cell certificate.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|------------------|----------------------|
| 1 | Continue mixed-collar next-shell atlas at `N31_3_80_9_200` | ComputationAuditor | `routes/routh_bnd24_mixed_collar_N31_3_80_9_200_certificate_1.md` | exact selected-leaf, Hurwitz, all-frequency, endpoint/infinity, overlap, and checksum ledgers using `(s+1)^5` or a recorded adaptive selector | If fixed selector fails, retry with the existing adaptive-selector/subdivision atlas protocol; do not redirect to literature unless a theorem package is already audited. |
| 2 | Extract exact local-paper segment theorem and algorithm package | SourceTheoremScout | `routes/source_theorem_local_papers_segment_algorithm_1.md` | exact statements from `YWA2003c`, `YWA2004j/ja`, and chapter Theorem 11.10, including strictness, degree convention, constructive steps, and why the result is only segment-level | Stop if the package remains pairwise/two-endpoint only or if it cannot state a checkable construction useful for `n=5` cell selectors. |
| 3 | Benchmark literature-derived selector generation on residual cells | ComputationAuditor | `routes/routh_bnd24_segment_algorithm_selector_probe_1.md` | only after Rank 2 succeeds: exact `n=5` construction translated into replayable selector candidates for representative pending mixed cells | Stop if it does not reduce certificates over `(s+1)^5`/existing adaptive selectors or if it cannot produce one shared numerator for all four relevant vertices. |

## Rejected Directions
- Replace the atlas with the arbitrary-order polynomial-segment theorem: rejected because the theorem is for two endpoints and does not give a common numerator for the four Kharitonov vertices of a fifth-order interval family.
- Treat the fifth-order convex-combination paper as the target theorem: rejected because it proves a two-polynomial segment result, not the interval-family universal statement.
- Treat the WSPR-region algorithm as a proof of the target: rejected because WSPR is not the target and the source only claims necessary/sufficient status for segments or `n <= 4` intervals.
- Use the unreadable Chinese interval-system source as decisive evidence: rejected because no exact theorem package was readable from the local Markdown.
- Pause the progressing atlas for a new obstruction search solely because the literature says the problem was open: rejected as non-terminal; open in the source is not an obstruction to the target.

## Handoff
- Next owner: ComputationAuditor
- File target: `routes/routh_bnd24_mixed_collar_N31_3_80_9_200_certificate_1.md`
- Queued alternates remain: YES

## Non-Terminal Warning
- Literature hints are not proof. Segment theorems, WSPR algorithms, conjectural positivity statements, and "useful for high-order interval systems" remarks cannot support a terminal proof unless exact theorem packages, preconditions, strictness/degree conventions, non-circular bridge obligations, and replayable cell certificates are separately verified.

SYNTHESIS_DONE output=routes/synthesis_local_papers_route_impact_1.md
