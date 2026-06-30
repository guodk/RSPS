# Route Synthesis

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/synthesis.md`
- `/data/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/data/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/data/RSPR/workspace/STATUS.md`
- `/home/gdk/data/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/data/RSPR/workspace/sketch/initial_plan.md`
- `/home/gdk/data/RSPR/workspace/routes/brainstorm_positive_1.md`
- `/home/gdk/data/RSPR/workspace/routes/brainstorm_obstruction_1.md`
- `/home/gdk/data/RSPR/workspace/routes/source_theorem_packet_1.md`
- `/home/gdk/data/RSPR/workspace/logs/source_theorem_scout_1.md`

No local `memory.md` was present in `/home/gdk/data/RSPR/workspace`.

## Accepted Target Reading
- The target is the universal fifth-order interval-family assertion from `problem_5th_interval_family.md` and `sketch/target_contract.md`.
- A terminal positive result must produce, for every robustly Hurwitz stable monic quintic interval family, one fixed real `b(s) in P^5` working for all denominators in the family under source Definition 11.1.
- A terminal negative result must produce one explicit robustly Hurwitz stable monic quintic interval family and a certificate that no admissible real `P^5` numerator works.
- The fixed numerator may depend on the interval family but not on the selected denominator.
- WSPR is not the target. Empty WSPR intersection is not a counterexample unless an audited theorem upgrades it to empty SPR, and common WSPR is only a route to SPR after an audited perturbation bridge.

## Candidate Comparison
| Candidate | Target preserved | Source risk | Definition risk | Repeats history | Verifier checkability | Main concern |
|-----------|------------------|-------------|-----------------|-----------------|-----------------------|--------------|
| `routes/brainstorm_positive_1.md` | Mostly yes when routes end in common SPR for all four vertices; WSPR-only subroutes are non-terminal | medium to high | medium, because several routes pass through WSPR or external interlacing/KYP tools | no | medium, high only after clean lemma DAGs and exact inequalities | Positive routes need a genuinely new fifth-order four-vertex bridge not supplied by the source. |
| `routes/brainstorm_obstruction_1.md` | yes for Route 1 direct empty SPR; no for WSPR-only algorithm failure | medium | high unless degree, scaling, and non-monic numerator charts are audited | no | medium to high if rational exact certificates are produced | Numerical or WSPR infeasibility can easily be mistaken for a target counterexample. |
| `routes/source_theorem_packet_1.md` | yes as a boundary/audit packet, not as a proof route | low | low to medium; it supports definitions and reductions but leaves exact terminal-use details to audit | no | high for route selection | It found no theorem settling `n=5`; it supplies reductions and warnings only. |

## Recommended Direction
- Candidate or hybrid: obstruction-first direct SPR search, with a positive four-vertex bridge queued and a shared SPR/WSPR inequality audit supporting both.
- Why: the source-theorem packet rules out a citation shortcut. A direct empty-SPR search is the shortest terminal-capable negative route and can also generate exact data for the positive branch if it fails. The best positive routes all require a new fifth-order bridge, so they should be staged only after their exact obligations are made explicit.
- Required Sketcher work: a fifth-order four-vertex bridge DAG separating source reductions from the new core lemma, with no hidden use of pairwise segment synthesis or WSPR algorithm success as a final conclusion.
- Required audits before proof:
  - Definition 11.1 degree/scaling audit for `P^5`, including exact order versus at-most order, non-monic leading coefficient, and admissible normalization charts.
  - Fixed-numerator interval reduction audit for source Lemma 11.4 under the accepted SPR convention.
  - Explicit fifth-order Kharitonov vertex sign pattern audit.
  - Exact SPR5 and WSPR5 inequality or discrimination package, including strict positivity on all real frequencies and boundary handling.
  - WSPR-to-SPR perturbation audit if any route uses WSPR regions.

## Recommended Branch Queue
| Rank | Branch | Owner | File target | Needed evidence | Stop/retry condition |
|------|--------|-------|-------------|-----------------|----------------------|
| 1 | Direct four-vertex empty SPR obstruction search | CounterexampleHunter | `routes/counterexample_search_1.md` | Explicit rational or algebraic interval endpoints; four Kharitonov vertices; robust Hurwitz certificate; exact no-common-`P^5` SPR certificate for all four vertices; normalization/scaling audit for arbitrary real numerators | Terminal only if exact robust stability and empty SPR are certified. If only numerical, sampled-frequency, monic-only, or WSPR-only evidence appears, mark non-terminal and route to ComputationAuditor or DefinitionAuditor. |
| 2 | Positive fifth-order four-vertex bridge | Sketcher | `sketch/fifth_order_vertex_bridge_plan_1.md` | Lemma DAG reducing the target to four vertex SPR regions using audited Lemma 11.4; explicit new core lemma for common `P^5` numerator existence; dependencies for separation/Hurwitz-boundary or common-intersection argument; final interval bridge obligations | Terminal-capable only if the DAG isolates a generator-ready new core lemma and all source/definition dependencies are auditable. If the core lemma is only pairwise, WSPR-only, or algorithmic, keep it non-terminal. |
| 3 | Exact SPR5/WSPR5 semialgebraic encoding audit | ComputationAuditor | `routes/computation_spr5_encoding_1.md` | Derivation or source-backed encoding of `Re(b(j omega)/a(j omega))>0` for quintic `a` and admissible quintic `b`; positivity criteria on `t=omega^2 >= 0`; strict inequality margin handling; separate WSPR formula and perturbation preconditions; reproducible exact scripts/certificates if any | Evidence-gathering by itself. It becomes terminal support only when attached to Branch 1 infeasibility or Branch 2 positive feasibility with exact certificates. |
| 4 | Hermite-Biehler/common-interlacer positive route | SourceTheoremScout | `routes/source_theorem_hb_interlacer_1.md` | Exact Hermite-Biehler statement for quintics in the source coefficient convention; any common-interlacer or Obreschkoff theorem applicable to the four Kharitonov quadratic pieces; bridge from interlacer data to common SPR or common WSPR plus perturbation | Terminal-capable only if the interlacer criterion is necessary/sufficient for the target four-vertex SPR problem. If it proves only a sufficient subclass, demote to evidence for Branch 2. |
| 5 | Segment theorem plus four-vertex gluing | Sketcher | `sketch/segment_gluing_bridge_plan_1.md` | Use of source Theorem 11.10 only for pairwise stable segments; precise new Helly/KKM/selection or convex-geometric bridge from pairwise/edge numerators to one common four-vertex numerator; explanation of why the bridge is fifth-order-specific and not assumed by the source | Terminal-capable only with a valid four-way gluing theorem. Pairwise feasibility alone is non-terminal and must not be used as proof of the interval target. |
| 6 | Quantifier-elimination endpoint-cell search | ComputationAuditor | `routes/qe_endpoint_cell_search_1.md` | Reduced semialgebraic problem for endpoint boxes, robust Hurwitz constraints, common SPR feasibility, rational sample extraction, and exact certificate format for feasible or infeasible cells | Primarily evidence-gathering and candidate-generation. Terminal only if it yields a small exact counterexample or universal feasibility certificate that a Verifier can audit. |
| 7 | WSPR-only algorithm failure search | ComputationAuditor | `routes/wspr_algorithm_failure_1.md` | Exact common WSPR feasibility or infeasibility for the four vertices; clear separation from SPR; statement of any possible upgrade theorem or explicit note that none is available | Non-terminal unless an audited theorem relates the WSPR result to the accepted SPR target. Useful as diagnostics for Branches 1-3 only. |

## Branch Details

### Rank 1: Direct Four-Vertex Empty SPR Obstruction Search
- First owner: CounterexampleHunter.
- Terminal capability: terminal-capable as a negative solution, because source Lemma 11.4 reduces the interval condition to the four Kharitonov vertices once audited.
- Exact artifacts:
  - `routes/counterexample_search_1.md` containing proposed endpoints and the induced four vertices.
  - Robust Hurwitz evidence for the interval family, preferably exact Routh-Hurwitz checks on the Kharitonov vertices.
  - A precise encoding of admissible `b(s) in P^5`, including non-monic and scaling cases.
  - A no-common-SPR certificate plan or exact certificate, with all computation marked for ComputationAuditor review.
- Warnings:
  - Empty WSPR intersection is not a counterexample.
  - Empty intersection after fixing `b` monic is not enough unless normalization is justified for all admissible real `P^5` numerators.
  - Sampled-frequency infeasibility is not evidence for all real frequencies.

### Rank 2: Positive Fifth-Order Four-Vertex Bridge
- First owner: Sketcher.
- Terminal capability: terminal-capable as a positive solution if it creates a generator-ready universal DAG with a new common-numerator lemma.
- Exact artifacts:
  - `sketch/fifth_order_vertex_bridge_plan_1.md` with a dependency ledger.
  - A statement of the core fifth-order common-numerator lemma over the four Kharitonov vertices.
  - A bridge from common vertex numerator to the full interval family using source Lemma 11.4.
  - Explicit source and definition obligations before any Generator receives the DAG.
- Warnings:
  - The arbitrary-order segment theorem gives pairwise common numerators only.
  - A WSPR-intersection proof must include a simultaneous WSPR-to-SPR perturbation bridge for all four vertices.
  - The source says the high-order interval-family case remains open, so no hidden citation can close the core lemma.

### Rank 3: Exact SPR5/WSPR5 Semialgebraic Encoding Audit
- First owner: ComputationAuditor.
- Terminal capability: evidence-gathering unless paired with a full exact certificate proving feasibility or infeasibility.
- Exact artifacts:
  - `routes/computation_spr5_encoding_1.md` with the exact algebraic encoding and a certificate checklist.
  - Separate subsections for SPR with quintic `b` and WSPR with quartic numerator.
  - Positivity-over-`[0,infty)` criterion and strictness handling.
  - Reproducibility notes for any symbolic, CAD, SOS, or rational arithmetic tools.
- Warnings:
  - WSPR formulas are not interchangeable with SPR formulas.
  - Strict inequalities cannot be replaced by non-strict boundary conditions without a perturbation or margin argument.

### Rank 4: Hermite-Biehler/Common-Interlacer Positive Route
- First owner: SourceTheoremScout.
- Terminal capability: conditional. It can become terminal only if the sourced interlacing criterion exactly matches the common SPR or common WSPR plus perturbation target.
- Exact artifacts:
  - `routes/source_theorem_hb_interlacer_1.md` with exact statements, preconditions, and non-circularity audit.
  - A list of conversion obligations for Sketcher if the route remains viable.
- Warnings:
  - A common interlacer for denominator pieces may be only sufficient.
  - Any conversion to WSPR must still return to SPR under Definition 11.1.

### Rank 5: Segment Theorem Plus Four-Vertex Gluing
- First owner: Sketcher.
- Terminal capability: terminal-capable only if the missing four-way gluing theorem is supplied.
- Exact artifacts:
  - `sketch/segment_gluing_bridge_plan_1.md` separating the known two-polynomial segment theorem from the new four-vertex gluing obligation.
  - Candidate named theorem route if using Helly, KKM, nerve, or selection tools.
  - A proof-obligation ledger showing why pairwise numerators can be made one common numerator.
- Warnings:
  - Pairwise or edgewise common numerators do not imply a four-way intersection in general.
  - This route must not silently convert segment feasibility into interval-family feasibility.

### Rank 6: Quantifier-Elimination Endpoint-Cell Search
- First owner: ComputationAuditor.
- Terminal capability: mostly evidence-gathering; terminal only after a small exact certificate is extracted.
- Exact artifacts:
  - `routes/qe_endpoint_cell_search_1.md` with reduced variables, invariance of reductions, exact endpoint samples, and certificate format.
  - Explicit distinction between SPR and WSPR feasibility maps.
- Warnings:
  - Solver `unknown`, floating infeasibility, or large opaque CAD output is not a proof.
  - Any endpoint normalization needs a separate audit before it can support the original target.

### Rank 7: WSPR-Only Algorithm Failure Search
- First owner: ComputationAuditor.
- Terminal capability: non-terminal under current accepted reading.
- Exact artifacts:
  - `routes/wspr_algorithm_failure_1.md` with exact WSPR intersection status and algorithmic implications.
  - A statement either giving an audited WSPR-to-SPR obstruction upgrade, or explicitly saying no such upgrade is known.
- Warnings:
  - Empty WSPR intersection can show failure of the source design procedure, not failure of the target.
  - The source packet flags Example 11.10 as a warning that WSPR and SPR distinctions matter.

## Audit Dependencies
| Dependency | Needed by | Current status | Next owner if unresolved |
|------------|-----------|----------------|--------------------------|
| Definition 11.1 exact admissible numerator class `P^5`, including exact degree and scaling | all terminal branches, especially Branch 1 | partially sourced, still must be explicit in terminal artifact | DefinitionAuditor or SourceTheoremScout |
| No monicity requirement on `b(s)` and valid normalization charts | Branch 1, Branch 3, Branch 6 | open for obstruction use | DefinitionAuditor and ComputationAuditor |
| Fifth-order Kharitonov vertex sign pattern | all vertex reductions | accepted provisionally, exact formula audit still needed | SourceTheoremScout |
| Source Lemma 11.4 fixed-numerator interval-to-vertices reduction | Branches 1, 2, 5, 6 | source packet supports it, terminal use should restate preconditions | SourceTheoremScout |
| WSPR-to-SPR simultaneous perturbation for four vertices | Branches 2, 4, 7 if WSPR is used | conditional source support, not a target proof | SourceTheoremScout or Sketcher |
| Exact SPR5/WSPR5 positivity encoding | Branches 1, 2, 3, 6, 7 | open | ComputationAuditor |
| Strict inequality and boundary/margin handling | all terminal branches | open | ComputationAuditor, then Verifier |
| Four-way gluing from pairwise segment numerators | Branch 5 | no source found | Sketcher, possibly SourceTheoremScout |

## Rejected Directions
- Cite a fifth-order or high-order interval-family theorem: rejected because the source-theorem packet found no independent theorem settling the target.
- Apply low-order Theorem 11.9 directly: rejected because it stops at fourth order.
- Use the arbitrary-order segment theorem as the final proof: rejected because it gives pairwise/two-endpoint synthesis, not one numerator for four Kharitonov vertices.
- Treat empty WSPR intersection as a counterexample: rejected as terminal evidence under the accepted SPR target.
- Treat numerical SDP, CAD, gridding, or sampled-frequency failure as proof: rejected unless converted into exact verifier-checkable certificates.

## Handoff
- Next owner: CounterexampleHunter.
- File target: `routes/counterexample_search_1.md`.
- Queued alternates remain: YES.
- Recommended active dispatch: assign CounterexampleHunter to Branch 1 with explicit instructions that only an exact empty-SPR obstruction can be terminal. The same dispatch should record WSPR-only or numerical results as non-terminal evidence and should preserve exact rational/algebraic data for ComputationAuditor.

SYNTHESIS_DONE output=routes/synthesis_1.md
