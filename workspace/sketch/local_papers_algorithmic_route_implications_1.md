# Local Papers Algorithmic Route Implications

## Scope

Classification: `route-improvement-plan`.

This is a Sketcher-owned planning artifact. It is not a proof, not a
counterexample, not an obstruction, not Generator-ready, and not
Verifier-ready. No subagents were spawned. No `STATUS.md`, `proof.tex`,
logs, problem files, route files, source files, generator directories, or
verifier directories were edited.

Task focus: read the local chapter and prioritized related-work PDFs for
algorithmic or geometric ideas that could optimize the current
boundary-sector/Routh atlas proof plan for the accepted fifth-order interval
family target.

## Inputs Read

- `/home/gdk/guodk/project/InformalProver/prompts/sketcher.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `sources/interval_systems_robust_spr_synthesis.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `sketch/segment_gluing_bridge_plan_1.md`
- `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`
- Recent local mixed-collar packets through
  `routes/routh_bnd24_mixed_collar_N31_3_80_9_200_certificate_1.md`.

Prioritized PDFs inspected:

- `papers/YWA2003c.pdf`: text-readable. Title metadata and extracted text:
  "Solution to the general robust strictly positive real synthesis problem
  for polynomial segments."
- `papers/YW2003c.pdf`: text-readable. Title text: "Robust Strictly Positive
  Real Synthesis for Convex Combination of the Sixth-Order Polynomials."
- `papers/YWA2004j.pdf`: text extraction mostly encoded/garbled, but English
  bibliographic fragments were visible.
- `papers/YWA2004ja.pdf`: partly readable only through English references and
  metadata fragments; body text is mostly encoded/garbled in this environment.
- `papers/YW2001c.pdf`: image-only under `mutool`; metadata title is "Robust
  strictly positive real synthesis for convex combination of the fifth-order
  polynomials."
- `papers/WY2001c.pdf`: image-only under `mutool`; metadata title is "Robust
  SPR synthesis for low-order polynomial segments and interval polynomials."

Tool limitation: `pdftotext`, `tesseract`, and `pdftoppm` are not available in
this environment. The image-only or encoded PDFs should not be used as
load-bearing sources until OCR/manual source recovery is assigned to Source
Theorem Scout or a human.

## Current Route Context

The active proof route is a boundary-sector/Routh atlas with exact local
certificates. The local `BND_(2,4)` all-large chain is certified through
`23/1000 <= h_j < alpha`, and the first mixed shell plus several
`[3/80,9/200]` next-shell cells have been certified with the fixed exact
selector

```text
b(s)=(s+1)^5.
```

The recently read mixed-collar packets `N12`, `N13`, `N14`, `N15`, `N21`, and
`N31` all certify the whole ambient height box for the cell, not just the
selected semialgebraic slice, using the same seven compactified-frequency
slabs and the same fixed selector. That is strong evidence that the current
atlas should remain the main branch.

## Local Source Findings

### SPR And WSPR Regions

The chapter defines:

- `SPR` for order `n`: `b(s) in P^n`, `a(s) in H^n`, and
  `Re(b(j omega)/a(j omega)) > 0` for all real `omega`.
- `WSPR` for order `n`: numerator in `P^{n-1}` with the same Hurwitz
  denominator and strict real-part inequality.
- `Omega_a`: the coefficient region of exact-order SPR numerators for fixed
  denominator `a`.
- `Omega^W_a`: the coefficient region of WSPR numerators for fixed denominator
  `a`.

Implication for this workspace:

- WSPR is a useful construction layer, not the target.
- Any WSPR branch must end with one common exact `P^5` numerator for the same
  four Kharitonov vertices.

### WSPR-To-SPR Construction

The chapter's Theorem 11.4 gives the relevant lift:

```text
if one monic WSPR point c is in Omega^W_{1a}, then for sufficiently small
epsilon > 0, c(s)+epsilon alpha(s) lies in the SPR region Omega_a, for any
chosen monic degree-n direction alpha(s).
```

For a finite vertex set, this can be made simultaneous by taking the minimum
of the strict margins for the four denominators. The current proof should not
reprove this abstractly in the atlas branch; if a common WSPR seed is found,
Computation Auditor can instead certify one explicit lifted `P^5` selector by
the already audited `F_SPR5(t)>0` format.

Recommended use:

- Use WSPR-to-SPR as a selector-generation sidecar when fixed `(s+1)^5` fails.
- Do not use WSPR emptiness or pairwise WSPR data as terminal evidence. The
  chapter gives a three-vertex polytopic example where all pairwise WSPR
  intersections are nonempty but the triple WSPR intersection is empty, while
  a common SPR numerator still exists.

### Segment Theorem

The readable papers and chapter state the arbitrary-order two-polynomial
segment theorem:

```text
For two monic nth-order Hurwitz polynomials a and b, Hurwitz stability of
lambda b + (1-lambda)a for all lambda in [0,1] is necessary and sufficient
for existence of one polynomial c such that c/a and c/b are both SPR.
```

For Kharitonov vertices of a robustly stable interval family, each coefficient
segment lies inside the interval box and is therefore Hurwitz stable. Thus the
segment theorem supplies pairwise common numerators for vertex pairs.

But this does not supply one numerator for all four vertices. The existing
`sketch/segment_gluing_bridge_plan_1.md` correctly classifies the missing
four-way gluing lemma as blocked. The local sources reinforce that warning:
the chapter explicitly separates polynomial segments from higher-order
interval families and states the higher-order interval problem as open.

Recommended use:

- Use the segment theorem on edges or lines as a local selector generator or
  as an edge certificate after exact source preconditions are recorded.
- Do not replace all-frequency cell certificates by edge/line segment
  certificates unless a new four-way or multilinear bridge is supplied.
- A valid edge-to-cell bridge would need one fixed selector for all relevant
  cell vertices/faces or an exact proof that edge-generated selectors glue to
  a common selector throughout the cell. Pair-dependent segment selectors are
  not enough.

### Geometric Algorithm With Order Reduction

The segment theorem proof introduces algebraic/geometric regions in
`R^{n-1}`. For `n=5`, the chapter writes the three ellipse equations that
define the order-reduced geometry used in the construction. The design
procedure is:

1. Build bounded WSPR or segment-geometric regions.
2. Find a point in their intersection.
3. Perturb/lift the resulting lower-order numerator to an exact `P^n` SPR
   numerator.

The readable `YWA2003c.pdf` and `YW2003c.pdf` remarks also say this leads to
a geometric algorithm with order reduction, efficient for high-order
polynomial segments, and suggest possible relevance to polytopes or
multilinear families.

Limit:

- The available readable text does not give a source theorem that solves the
  four-vertex quintic interval-family problem.
- The order-reduction algorithm is reliable source material for two-polynomial
  segments. Its use for a four-vertex interval cell needs either exact
  computation certificates or a new audited source theorem.

## Focus Question Answers

### 1. New SPR/WSPR Plan?

Yes, but only as a sidecar plan.

The source defines SPR/WSPR regions and gives a WSPR-to-SPR perturbation. A
new Sketcher plan could isolate a finite-family bridge:

```text
common strict WSPR quartic for the four vertices
  -> one explicit small epsilon
  -> one exact P^5 SPR numerator for all four vertices.
```

This bridge is target-preserving and low risk after the common WSPR seed is
known. The hard part remains finding a common WSPR seed for all four vertices
or proving a cell-wise sufficient condition. Because previous WSPR template
routes were refuted or non-terminal, this should not displace the atlas.

### 2. Segment Theorem On Edges Or Lines?

Use it locally only with a bridge.

For a single line segment of denominators, the segment theorem can reduce
synthesis to endpoint data. For a cell or a four-vertex Kharitonov family, it
does not by itself reduce the all-frequency certificates. The missing step is
one of:

- a four-way common-numerator gluing theorem for the four SPR regions;
- a multilinear/box bridge showing that one edge-generated selector works on
  all relevant cell vertices and hence throughout the interval by the fixed
  Kharitonov bridge;
- an exact computation certificate that the selected edge-generated selector
  satisfies `F_SPR5(t)>0` on the full height cell.

Without one of these, segment data should be used as a candidate-generator
only.

### 3. Systematic Selector Generation?

Yes. The sources suggest two computation-oriented selector mechanisms:

1. WSPR-region search: use the bounded monic WSPR box, the audited WSPR
   half-line polynomial, Sturm/CDS-style positivity, and a finite-family
   small-epsilon lift.
2. Segment geometric search: for difficult edges or stress faces, use the
   order-reduced ellipse construction from the segment theorem to find a
   lower-order common numerator, then lift and certify the resulting `P^5`
   selector.

These are better as exact selector oracles than as proof replacements. The
current atlas already has a robust exact certificate format; the missing
optimization is to generate selectors more systematically when `(s+1)^5` or
previous adaptive selectors fail.

### 4. Recommended Route Choice

Recommendation: keep the current atlas as the active route, modify cell
prioritization toward batched fixed-selector certification, and add one
Computation Auditor sidecar for systematic selector generation. Add Source
Theorem Scout only for the narrow geometric-order-reduction algorithm if the
sidecar needs a source theorem beyond the already readable segment theorem.
Do not activate Regulator/Synthesis unless the atlas hits a real selector or
coverage blocker.

## Owned Next Actions

### Action A: Continue The Atlas In Batches

Owner: `Computation Auditor`.

Suggested target:

```text
routes/routh_bnd24_mixed_collar_next_shell_batch_after_N31_1.md
```

Task:

- Enumerate all remaining deterministic first-high/first-low cells in the
  current `[3/80,9/200]` mixed shell that are not covered by `N12`, `N13`,
  `N14`, `N15`, `N21`, and `N31`.
- First test the full closed ambient box for each cell with
  `b(s)=(s+1)^5` and the existing seven frequency slabs.
- For each cell, return one of:
  `fixed-selector-certified`, `empty`, `needs-subdivision`, or
  `needs-new-selector`.
- Preserve the overlap-priority faces and checksum fields from the recent
  packets.

Reason:

The recent packets show that whole-cell fixed-selector certificates are still
working. This is lower risk and more immediately productive than launching a
new global source-theorem route.

### Action B: Add A Selector-Oracle Sidecar

Owner: `Computation Auditor`.

Suggested target:

```text
routes/routh_bnd24_wspr_segment_selector_oracle_1.md
```

Task:

- Implement a non-terminal exact selector generator for local `BND_(2,4)`
  stress cells where fixed `(s+1)^5` fails.
- Inputs:
  - audited `SPR5` and `WSPR5` frequency polynomials;
  - chapter Theorem 11.4 finite-family lift;
  - segment theorem geometry for two-polynomial stress edges;
  - current cell endpoint boxes and selected Kharitonov vertices.
- Output:
  - candidate quartic WSPR seed or segment-derived lower-order seed;
  - explicit rational/algebraic epsilon or lifted `P^5` selector;
  - exact `F_SPR5(t)>0` replay on the full target cell, or a precise failure
    reason.
- Non-terminal warnings:
  - WSPR-only success is not enough;
  - edge-only success is not enough;
  - pairwise selector success is not enough;
  - final use requires the same lifted exact `P^5` numerator on all four
    accepted vertices for the full cell.

Reason:

This captures the useful algorithmic content of the papers without asking a
Generator to prove a near-target four-way theorem.

### Action C: Conditional Source Theorem Scout

Owner: `Source Theorem Scout`, only if Action B needs more than the currently
readable source statements.

Suggested target:

```text
routes/source_theorem_geometric_order_reduction_spr_segments_1.md
```

Task:

- Recover the exact statement and algorithmic details of the "geometric
  algorithm with order reduction" cited in the readable papers and chapter.
- Determine whether it is only a two-polynomial segment algorithm or whether
  it has an independently sourced polytopic/multilinear theorem.
- OCR or manually source the currently unreadable prioritized PDFs if needed:
  `YW2001c.pdf`, `WY2001c.pdf`, `YWA2004j.pdf`, and `YWA2004ja.pdf`.
- Record exact preconditions, output numerator convention, strictness, and
  non-circularity.

Trigger:

- Use this only after a concrete selector-oracle need appears. Do not delay
  current atlas batching for this source audit.

### Action D: Conditional Regulator Or Synthesis

Owner: `Regulator` or `Synthesis`, only after a real route conflict appears.

Trigger:

- Activate if the batched atlas reports repeated `needs-new-selector` or
  `needs-subdivision` cells and the selector-oracle sidecar returns multiple
  plausible but incompatible next routes.

Task:

- Rank:
  1. continue atlas with refined frequency slabs;
  2. use WSPR-to-`P^5` selector oracle;
  3. use segment-geometric edge selector oracle;
  4. create a new Sketcher bridge plan only if an actual four-way/multilinear
     bridge statement is available;
  5. pause for Source Theorem Scout if the route depends on unreadable local
     papers.

## Route Decisions

Keep:

- Current boundary-sector/Routh atlas.
- Exact tensor-Bernstein all-frequency certificates.
- Fixed `(s+1)^5` first-pass strategy for same-shell cells.
- Adaptive/algebraic selectors only after fixed-selector failure.

Modify:

- Batch the remaining same-shell cells instead of dispatching one at a time
  when they share the same selector and slab pattern.
- Add a reusable exact selector-oracle sidecar for future fixed-selector
  failures.

Do not use as terminal:

- WSPR-only certificates.
- Pairwise segment certificates.
- Edge-only selector certificates.
- Generic convexity, openness, Helly language, or "geometric algorithm" claims
  without exact theorem preconditions.
- Image-only or encoded PDF claims until Source Theorem Scout recovers them.

## Practical Impact On The Current Branch

The local papers do not suggest replacing the atlas. They suggest a better
fallback mechanism for future hard cells:

```text
fixed (s+1)^5 whole-cell certificate
  -> if fail, try exact WSPR/segment selector oracle
  -> certify the resulting exact P^5 selector by existing Bernstein/Sturm/SOS
     cell machinery
  -> only then consider bridge/source recovery.
```

For the active `BND_(2,4)` mixed-below-alpha work, the next smallest
productive action is still a Computation Auditor atlas packet, now preferably
batched over the remaining `[3/80,9/200]` mixed cells with a common checksum.
