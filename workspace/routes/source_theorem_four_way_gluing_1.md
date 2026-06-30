# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/segment_gluing_bridge_plan_1.md`, section `Exact Four-Way Gluing Lemma Needed`
- Proof obligation: `STATUS.md` active branch 18 and `routes/synthesis_3.md` rank 2
- Candidate theorem name: four-way convex/Helly/KKM gluing specialized to SPR numerator regions for the four Kharitonov vertices
- Research/query outputs: local source packets and source searches listed below
- Output file: `routes/source_theorem_four_way_gluing_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `routes/synthesis_3.md`
- `recovery/branch_recovery_after_synthesis_2.md`
- `sketch/segment_gluing_bridge_plan_1.md`
- `routes/source_theorem_packet_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/computation_spr5_encoding_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- No local `memory.md` was found under `/home/gdk/data/RSPR/workspace`.

## Sources Searched

| Source or query | Result relevant to this audit | Use status |
|---|---|---|
| Local chapter `sources/design_of_robust_strictly_positive_real_transfer_functions.md` | Definitions 11.1-11.4, Proposition 11.2, Theorem 11.1, Theorem 11.4, Lemma 11.4, Theorem 11.10, and high-order open-problem passages | Usable only for definitions, convexity, WSPR-to-SPR perturbation after a common WSPR point, vertex reduction, and the two-polynomial segment theorem |
| `routes/source_theorem_packet_1.md` | Prior audit found low-order interval theorem, arbitrary-order segment theorem, interval vertex reduction, and WSPR-to-SPR machinery; no fifth-order interval theorem | Supports scope boundary and pairwise segment input only |
| `routes/source_theorem_hb_interlacer_1.md` | Prior audit sourced Hermite-Biehler and common interlacer denominator geometry; no numerator bridge | Not a four-way SPR numerator theorem |
| `routes/hb_slot_template_wspr_audit_1.md` | Exact refutation of a specific HB slot-template WSPR construction | Rejects one sufficient template only; not a target obstruction |
| `routes/computation_spr5_encoding_1.md` | Exact `F_SPR5` and `F_WSPR5` encodings and strictness certificate formats | Supplies local semialgebraic meaning of the regions |
| Web search: `"robust strictly positive real" synthesis interval polynomials Helly common numerator`, `"strictly positive real" "Helly" "Kharitonov" numerator`, `"robust SPR synthesis" "interval polynomials" "common numerator"` | Found the known segment, low-order, and algorithmic SPR literature; no four-way Helly/KKM/common-numerator theorem | No usable source |
| arXiv `math/0202240`, "Geometric Characterization of Strictly Positive Real Regions and its Applications" | Confirms region geometry and algorithmic design framing; does not guarantee high-order interval-family nonempty intersection | Convexity/algorithmic background only |
| arXiv `math/0202242`, "Robust SPR Synthesis for Low-Order Polynomial Segments and Interval Polynomials" | States low-order `n < 5` interval/segment existence | Order blocker for this target |
| arXiv `math/0210452` and `math/0211012`, segment/arbitrary-order polynomial-family titles | Abstracts state the two-endpoint convex-combination theorem | Pairwise segment input only |
| Generic convexity sources for Helly and KKM: UC Davis geometric/topological combinatorics notes; Ben-El-Mechaiekh, arXiv `1501.05813` | Helly, KKM, and a Klee/Ghouila-Houri convex-union intersection theorem exist with precise hypotheses | Hypotheses do not match the four SPR regions from currently available data |

## Local Region Setup

Let `K` be a robustly Hurwitz stable monic quintic interval family with accepted
Kharitonov vertices `k_1,...,k_4`. For a vertex `k_i`, define

```text
Omega_i = { b in P^5 : b(s)/k_i(s) is SPR under Definition 11.1 }.
```

Using `routes/computation_spr5_encoding_1.md`, if

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
```

then for fixed Hurwitz `k_i`, membership in `Omega_i` is exactly

```text
b0 > 0 and F_{k_i,b}(t) > 0 for every t >= 0.
```

Because the inequalities are affine in the numerator coefficients, each
`Omega_i` is an open convex cone in `R^6`. After the audited positive-scaling
normalization `b0=1`, the chart

```text
R_i = { (b1,...,b5) in R^5 : (1,b1,...,b5) in Omega_i }
```

is an open convex subset of `R^5`. The terminal target is not this chart; it is
one exact-order-five numerator in `P^5`. The chart is only a way to state the
intersection problem after `b0>0` has been justified.

The sourced two-polynomial segment theorem gives, for every pair of vertices,

```text
R_i cap R_j != empty.
```

The active branch needs the strictly stronger conclusion

```text
R_1 cap R_2 cap R_3 cap R_4 != empty,
```

or equivalently one exact `P^5` numerator common to all four vertex SPR regions.

## Theorem Candidate

- Name: Four-way convex/Helly/KKM gluing theorem for fifth-order SPR numerator regions.
- Exact usable statement needed here:

```text
Let K be a robustly Hurwitz stable monic fifth-order interval polynomial
family with Kharitonov vertices k_1,...,k_4. For each i, let Omega_i be the
exact-order-five SPR numerator region for k_i under Definition 11.1.

Assume the available sourced inputs:
1. each Omega_i is the fixed-denominator SPR region in P^5;
2. for each pair i<j, the segment [k_i,k_j] is Hurwitz stable, so the
   two-polynomial segment theorem gives Omega_i cap Omega_j nonempty.

Then Omega_1 cap Omega_2 cap Omega_3 cap Omega_4 is nonempty.
Moreover, the point in the intersection represents one real exact-order-five
numerator b(s) which works for all four vertices and therefore, by Lemma 11.4,
for every denominator in K.
```

- Source or derivation route: unavailable as an independent theorem. Generic
  Helly/KKM intersection theorems are sourced below, but their hypotheses are
  not supplied by pairwise segment numerators.
- Locator: no exact locator found in the local SPR chapter, arXiv SPR papers
  searched, University of Minnesota Conservancy SPR records, or generic
  Helly/KKM sources searched.
- Statement match: unavailable.

## Component Theorem Audit

### Candidate A: Convexity of Fixed-Denominator SPR Regions

- Name: SPR region convexity.
- Exact usable statement:
  For `a(s) in H_n`, the source SPR region `Omega_a` is a nonempty open convex
  cone in `R^{n+1}`. In the monic numerator chart `Omega_{1a}`, the region is a
  nonempty open unbounded convex set in `R^n`.
- Source or derivation route:
  Local chapter Proposition 11.2 and Theorem 11.1; arXiv `math/0202240`
  records the same region-characterization paper.
- Locator:
  `sources/design_of_robust_strictly_positive_real_transfer_functions.md`,
  lines around 118-153 and 241-246; arXiv `https://arxiv.org/abs/math/0202240`.
- Statement match: exact for convexity; not an intersection theorem.

Use status: usable for saying each `R_i` is open convex in `R^5`. It does not
give a common point.

### Candidate B: Helly's Theorem

- Name: Helly theorem for convex sets in `R^d`.
- Exact usable statement:
  For a finite family of convex sets in `R^d`, if every subfamily of at most
  `d+1` sets has nonempty intersection, then the whole family has nonempty
  intersection. The UC Davis notes also state a special case for `d+2` convex
  sets where every `d+1` subfamily intersects.
- Source or derivation route:
  Generic convex geometry source.
- Locator:
  UC Davis notes, `https://www.math.ucdavis.edu/~deloera/TEACHING/MATH280/GEOTOPO_for_GAMES%2BOPTIMA/280notes.pdf`,
  Theorem 2.36 lines around 1510-1517; search result also located recent
  discrete geometry papers restating the standard theorem.
- Statement match: adapted generic theorem.

Use status: not usable here. In the normalized exact SPR chart the ambient
dimension is `d=5`, so Helly requires all subfamilies of size at most `6`.
Since there are only four regions, that hypothesis includes the desired
four-way intersection itself. In the unnormalized cone the dimension is `6`,
making the gap larger. In the WSPR monic chart the dimension is `4`, but
Helly still does not turn pairwise intersections of four sets into a four-way
intersection. No source found lowers the Helly number of these SPR regions to
`2`.

### Candidate C: KKM / Convex KKM Theorem

- Name: Knaster-Kuratowski-Mazurkiewicz lemma and convex KKM principle.
- Exact usable statement:
  In simplex form, if closed sets cover a simplex in the KKM face-compatible
  way, then their total intersection is nonempty. In convex KKM form, a
  set-valued map with nonempty closed convex values and the KKM finite-face
  covering property has the finite intersection property, with an added
  compactness hypothesis giving nonempty total intersection.
- Source or derivation route:
  Generic KKM sources.
- Locator:
  UC Davis notes, Theorem 2.23, lines around 998-1009; Ben-El-Mechaiekh,
  "Intersection Theorems for Closed Convex Sets and Applications",
  `https://arxiv.org/abs/1501.05813`, PDF lines around 228-239.
- Statement match: generic theorem only.

Use status: not usable here. The current data give four open convex numerator
regions and pairwise intersections from segment synthesis. They do not give a
simplex, a KKM map, a face-covering condition, closed values, compactness, or a
strictness-preserving closed approximation. Proving such a KKM structure for
the SPR regions would be a new bridge lemma.

### Candidate D: Klee/Ghouila-Houri Convex-Union Intersection Theorem

- Name: Convex-union intersection theorem for closed convex sets.
- Exact usable statement:
  If `C_1,...,C_n` are nonempty closed convex sets in a topological vector
  space, their union is convex, and the required proper subfamilies have common
  points, then the total intersection is nonempty.
- Source or derivation route:
  Ben-El-Mechaiekh records this as Proposition 3 and relates it to Klee's
  theorem.
- Locator:
  `https://arxiv.org/pdf/1501.05813`, lines around 111-118 and 199-217.
- Statement match: adapted generic theorem.

Use status: not usable here. For `n=4`, this route would at least need
triple-intersection data and a proof that `R_1 union R_2 union R_3 union R_4`
or a suitable closed strict-margin replacement is convex. The segment theorem
supplies only pairwise intersections, and no union-convexity theorem for SPR
regions was found.

### Candidate E: Two-Polynomial Segment SPR Theorem

- Name: arbitrary-order polynomial-segment robust SPR synthesis theorem.
- Exact usable statement:
  For two monic `n`th-order Hurwitz polynomials `p` and `q`, a common SPR
  numerator for `p` and `q` exists if and only if every polynomial in the
  segment `lambda p + (1-lambda) q`, `0 <= lambda <= 1`, is Hurwitz.
- Source or derivation route:
  Local chapter Theorem 11.10; arXiv segment records `math/0210452` and
  `math/0211012`; already audited in `routes/source_theorem_packet_1.md`.
- Locator:
  `sources/design_of_robust_strictly_positive_real_transfer_functions.md`,
  lines around 3472-3480 and 4094-4102; `https://arxiv.org/abs/math/0210452`;
  `https://arxiv.org/abs/math/0211012`.
- Statement match: exact for two endpoints, not for four vertices.

Use status: usable only for `Omega_i cap Omega_j != empty`. It does not
produce one numerator for all four Kharitonov vertices.

### Candidate F: Low-Order Interval Theorem

- Name: robust SPR synthesis for low-order interval polynomials.
- Exact usable statement:
  For low-order stable polynomial segments or interval polynomials, with
  `n < 5` in the arXiv record and `n <= 4` in the local chapter summary, a
  fixed SPR numerator exists.
- Source or derivation route:
  Local chapter and arXiv `math/0202242`.
- Locator:
  `sources/design_of_robust_strictly_positive_real_transfer_functions.md`,
  lines around 80-83, 1581-1584, and 3311-3316; `https://arxiv.org/abs/math/0202242`.
- Statement match: unavailable for the active `n=5` target.

Use status: scope boundary only. It does not settle the first open case.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family with source coefficient order | yes | `problem_5th_interval_family.md` | supplied as target |
| Robust Hurwitz stability of every member of `K` | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices and stability reduction | yes | accepted reading; local Lemma 11.3; prior packets | supplied for stability language |
| Fixed-numerator interval-to-vertex reduction | yes | local Lemma 11.4; `routes/source_theorem_packet_1.md` | supplied as a reduction only |
| Exact `P^5` numerator convention, no terminal WSPR substitution | yes | Definition 11.1; `routes/computation_spr5_encoding_1.md` | supplied |
| Convexity of each fixed-vertex SPR numerator region | yes for a Helly route | local Proposition 11.2 and Theorem 11.1 | supplied |
| Normalized ambient dimension for exact SPR numerators is `R^5` | yes for Helly | `routes/computation_spr5_encoding_1.md`; `b0>0` scaling | supplied |
| Pairwise intersections of all vertex SPR regions | yes as segment input | Theorem 11.10 plus robust stability of segments inside `K` | supplied pairwise only |
| Triple intersections or full `d+1`-wise intersections | yes for Helly/Klee routes | no source or local proof | open blocker |
| KKM face-covering map or simplex cover | yes for KKM route | no source or local proof | open blocker |
| Closed/compact strict-margin replacement of open SPR regions | yes for closed KKM/Klee routes | no source or local proof | open blocker |
| A theorem lowering the Helly number of these SPR regions to `2` | yes if pairwise data is to suffice | no source found | open blocker |
| One common exact-order-five numerator for all four vertices | yes | no source found | open blocker |
| Bridge from one common vertex numerator to all of `K` | yes after common numerator | Lemma 11.4 | conditional, not currently usable |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| Define `R_i` as exact SPR5 numerator region for vertex `k_i` | Definition 11.1 and `routes/computation_spr5_encoding_1.md` | supported |
| `R_i` is open convex in `R^5` after `b0=1` normalization | Proposition 11.2, Theorem 11.1, and affine `F_SPR5` encoding | supported |
| `R_i cap R_j` is nonempty for each pair | Theorem 11.10 plus segment-in-interval bridge | supported pairwise |
| Pairwise intersections imply four-way intersection | no generic theorem; false for general convex sets in dimension at least 2 | open, not source-supported |
| Helly theorem applies non-tautologically | Helly requires `d+1`-wise intersections; here `d=5` in the normalized chart | blocker |
| KKM theorem applies | requires KKM face-covering, closed convex values, and compactness/finite-intersection bridge | open |
| Strict closed-set theorem yields strict SPR, not weak closure point | no margin bridge recorded | open |
| One common WSPR point, if used, lifts to one common exact `P^5` numerator | Theorem 11.4 for fixed denominator plus finite-family margin argument | conditional bridge; common WSPR point not supplied |
| One common vertex numerator implies all denominators in `K` | Lemma 11.4 | conditional on the missing common numerator |

## Equivalence Smoke Tests

- Exact-match: the exact four-way gluing theorem is the same as
  `glue:four_vertex_common_numerator` from `sketch/segment_gluing_bridge_plan_1.md`.
- Reformulation: after Lemma 11.4, a common numerator for all four vertices
  becomes the original interval-family conclusion. Thus the candidate is not
  an external theorem unless independently sourced or locally derived.
- Parameter: using `b0=1` is only a positive-scaling chart. It cannot replace
  the exact `P^5` numerator convention without recording the scaling bridge.
- Extremal-domain: closed KKM/Klee-style arguments would have to pass between
  strict open regions and closed approximants. No epsilon-margin bridge is
  currently recorded.
- Rigidity: no equality-case or uniqueness theorem is available that would
  force pairwise segment numerators to coincide.
- Boundary: `F_{k_i,b}(t)>0` must hold on all `t>=0`, including `t=0` and
  the point at infinity encoded by the leading term.
- Strength: a theorem saying all pairwise-intersecting convex SPR regions have
  common intersection would be a special `2`-Helly theorem for these regions.
  No such source was found.
- Source-dependence: the local source explicitly treats higher-order interval
  SPR synthesis as open/conjectural; the exact four-way theorem would settle
  the active reduced fifth-order problem.

## Generic Convexity Countercheck

Generic convexity cannot be the missing gluing theorem. In `R^2`, let

```text
C1 = { (x,y) : x >= 0 },
C2 = { (x,y) : y >= 0 },
C3 = { (x,y) : x + y <= -1 },
C4 = R^2.
```

These are closed convex sets and every pair intersects, but
`C1 cap C2 cap C3 cap C4` is empty. This is not an SPR counterexample and is
not evidence against the target. It is only a smoke test showing that pairwise
intersection plus convexity is not a valid generic inference.

## Circularity and Strength Audit

- Equivalent to target: YES for the exact G4-P5-SPR gluing candidate after
  the already-sourced vertex reduction; NO for the generic Helly/KKM theorems
  by themselves.
- Stronger than target: YES if stated for arbitrary four pairwise-intersecting
  SPR numerator regions or arbitrary robustly stable Kharitonov quadruples;
  essentially the reduced core target if restricted to interval-family
  Kharitonov vertices.
- Independent warrant: FAIL for the exact four-way/common-numerator theorem.
  PASS only for the side facts of convexity, Helly/KKM under their own
  hypotheses, and two-polynomial segment synthesis.

## Use in Current Proof

- Supported obligation:
  - Each fixed-vertex exact SPR numerator region is open convex.
  - The normalized exact SPR chart has ambient dimension `5`.
  - The segment theorem gives pairwise intersections for vertex pairs.
  - Generic Helly/KKM/Klee theorems are available only with additional
    hypotheses not currently supplied.
- Limitations:
  - No independent theorem/source was found that turns the pairwise segment
    numerators into one common exact-order-five numerator.
  - Helly is tautological in the current dimension/family-size count.
  - KKM and convex-union routes require new face-covering, closedness,
    compactness, triple-intersection, or strictness-margin bridges.
  - WSPR information remains non-terminal without one simultaneous lift to
    an exact `P^5` SPR numerator for the same four vertices.
- Required next action:
  - Do not cite Helly, KKM, or the segment theorem as closing the active
    positive route.
  - If this route is kept, a Sketcher must state a new local bridge lemma with
    additional SPR-specific structure beyond pairwise intersection, followed
    by Generator/Computation Auditor ownership for that lemma.
  - Otherwise the Orchestrator should pop the next queued branch from
    `routes/synthesis_3.md` rather than sending this package to Generator as a
    proof route.

## Classification

`needs-local-derivation`

The exact four-way convex/Helly/KKM gluing theorem specialized to fifth-order
SPR numerator regions is not independently sourced. Generic convex
intersection theorems exist, but their hypotheses are not supplied by the
current pairwise segment data. The missing statement is essentially the active
four-vertex common-numerator bridge.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_four_way_gluing_1.md
