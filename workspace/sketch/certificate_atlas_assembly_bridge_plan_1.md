# Certificate Atlas Assembly Bridge Plan

## Scope And Classification

Classification: `conditional-bridge-ledger`.

This file isolates the local-to-global assembly bridge for a future finite
certificate atlas. It is not a proof of the fifth-order interval-family
target, not a counterexample, and not a computation sidecar. Its purpose is to
state the exact data that a future global cover must supply before a Generator
can assemble a proof candidate.

The active source input after rank 77 is usable:
`routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` records the
fixed-numerator Kharitonov `SPR5` bridge, Definition 11.1 exact `P^5`
convention, strictness, no numerator monicity, and the accepted quintic vertex
signs. That source package does not construct a numerator and does not prove
global existence.

## Inputs Read

- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_7.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/bernstein_cell_certificate_bridge_plan_1.md`
- `routes/bernstein_cell_spr5_certificate_1.md`
- `routes/qe_cad_common_spr5_decision_atlas_1.md`
- `routes/one_parameter_spr5_continuation_certificate_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/brainstorm_after_synthesis_6_global_cover_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`

## Fixed Objects

For endpoints `x=(l_1,u_1,...,l_5,u_5)` with `l_j<=u_j`, use the accepted
Kharitonov vertices in coefficient order `(a_1,...,a_5)`:

```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

For a vertex `a=(a1,...,a5)` and
`b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`, use the audited polynomial
from `routes/computation_spr5_encoding_1.md`:

```text
F_{a,b}(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

For a Hurwitz vertex, `b/k_i` is Definition 11.1 `SPR5` exactly when
`F_{k_i,b}(t)>0` for all `t>=0`. Strict `SPR5` forces `b0>0`, so a positive
scaling chart `b0=1` is allowed only with an explicit ledger entry.

## Atlas Data Required

A future finite endpoint-domain certificate atlas must contain the following
fields. Missing any field keeps the branch non-generator-ready.

| Field | Required data |
|---|---|
| Domain definition | Exact semialgebraic definition of the raw endpoint domain `D_raw={l_j<=u_j and k_i(x) in H^5 for i=1,...,4}` or an exact normalized/compactified slice with a proved transport bridge from `D_raw`. |
| Coordinate map | If Routh-ratio or another normalized chart is used, exact formulas, positive denominators, endpoint-sharing equations, inequalities, and proof that clearing denominators preserves signs. |
| Coverage proof/checksum | Finite index set `J`, cells `C_j`, closure convention, parent/subdivision tree or projection-cell list, and a replayable certificate that `union_j C_j` covers the declared domain or slice. Include a checksum/list of all leaf cells and an exact empty-remainder proof. |
| Accepted vertices | For every cell, the four vertices must be the accepted `k1,...,k4` above. No silent sign convention change is allowed. |
| Numerator selector | For each cell `C_j`, one exact real `P^5` selector `b_j(x)` or constant `b_j`, fixed for the interval family `K(x)` and independent of the selected denominator `a in K(x)`. Algebraic selectors need defining polynomials, branch rules, and isolating data. |
| Exact `P^5` and `b0=1` ledger | Either `b_{j,0}(x)=1`, or `b_{j,0}(x)>0` plus the positive-scaling bridge to `b0=1`. Record that `b0=0`, WSPR, and lower-order evidence are not used. |
| Four vertex Hurwitz certificates | For every `j` and `i=1,...,4`, exact Hurwitz determinant certificates for `k_i(x)` on `C_j`, using determinant signs, Sturm-over-cell, Bernstein lower bounds, CAD signs, SOS/Positivstellensatz, or another replayable exact method. |
| All-frequency `F_SPR5>0` certificates | For every `j` and `i`, exact proof that `F_{k_i(x),b_j(x)}(t)>0` for every `x in C_j` and `t>=0`. Acceptable formats include compactified Bernstein margins, Sturm-over-CAD, Markov-Lukacs/SOS with strict margins, Positivstellensatz identities, or a hand-checkable inequality chain. |
| Strictness ledger | Explicit `t=0` and `t=infinity` checks, strict positive margins, exact field/sign tests, and no replacement of `>` by `>=` unless a separate no-zero argument is supplied. |
| Degenerate interval handling | Cells and certificates must include or separately stratify cases `l_j=u_j`, coincident vertices, and non-generic endpoint-sharing. No proof step may divide by an interval width without a complementary zero-width stratum. |
| Boundary handling | If the atlas compactifies an unbounded domain or approaches Hurwitz-boundary faces, it must give strict interior certificates and exact charts/collars for every boundary or infinity sector used in the cover. |
| Overlap/selection rule | If cells overlap, state a deterministic selector, for example the least-index cell containing `x`, or prove that any containing cell gives a valid numerator. This is needed to define one final `b` for each interval family. |
| Fixed-`b` Kharitonov citation | Final cell-to-interval use must cite `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`, including exact `P^5`, strict Definition 11.1, no monicity, and the accepted quintic signs. |

If a normalized slice is used instead of `D_raw`, the sidecar must additionally
record the inverse or lifting map, the numerator transport formula, and a proof
that `SPR5` for the normalized object implies `SPR5` for the original interval
family with one numerator fixed on that original family.

## Local-To-Global DAG

```text
src:def_spr5_and_exact_p5
  -> cmp:F_SPR5
  -> cell:all_frequency_vertex_spr5

src:kharitonov_vertex_signs
  -> cell:accepted_vertices
  -> cell:four_vertex_hurwitz

atlas:domain_or_normalized_slice
  -> atlas:finite_cells_with_checksum
  -> atlas:overlap_selection_rule

cell:accepted_vertices
  + cell:selector_fixed_exact_p5
  + cell:four_vertex_hurwitz
  + cell:all_frequency_vertex_spr5
  -> lem:cell_four_vertex_common_spr5

lem:cell_four_vertex_common_spr5
  + src:fixed_b_kharitonov_spr5_bridge
  -> lem:cell_interval_family_spr5

atlas:finite_cells_with_checksum
  + atlas:overlap_selection_rule
  + (lem:cell_interval_family_spr5 for every cell)
  -> thm:conditional_atlas_assembly
```

### `src:def_spr5_and_exact_p5`
- **Status**: usable from `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`.
- **Content**: Definition 11.1 uses `b in P^5`, a Hurwitz denominator, and
  strict real-part positivity for all real frequencies. No numerator monicity
  is imposed.

### `cmp:F_SPR5`
- **Status**: usable from `routes/computation_spr5_encoding_1.md`.
- **Content**: for fixed Hurwitz `a`, `SPR5` is equivalent to
  `F_{a,b}(t)>0` for all `t>=0`.

### `atlas:domain_or_normalized_slice`
- **Status**: open global sidecar obligation.
- **Statement**: declare exactly what set is being covered. The default set is
  `D_raw`; an alternative normalized or Routh-ratio slice is admissible only
  with an exact equivalence/transport ledger.
- **Failure mode to reject**: covering four independent Hurwitz ratio
  orthants without endpoint-sharing compatibility.

### `atlas:finite_cells_with_checksum`
- **Status**: open global sidecar obligation.
- **Statement**: give a finite exact cell family covering the declared domain.
  The certificate must include degenerate intervals and boundary/infinity
  sectors if the chosen coordinates require them.
- **Failure mode to reject**: a partial cover, a seed-cell list, sampled
  coverage, or a tool-transcript without replay data.

### `cell:selector_fixed_exact_p5`
- **Status**: open per-cell sidecar obligation.
- **Statement**: on each cell `C_j`, the sidecar supplies one exact numerator
  `b_j(x)` that is fixed for the interval family represented by `x`.
- **Allowed dependence**: `b_j` may depend on the endpoint family `x`; it may
  not depend on the denominator selected inside `K(x)`.
- **Strictness**: record `b0=1` or prove `b0>0` and the scaling bridge.

### `cell:four_vertex_hurwitz`
- **Status**: open per-cell sidecar obligation.
- **Statement**: all four accepted Kharitonov vertices are Hurwitz throughout
  `C_j`, with exact determinant certificates.
- **Purpose**: supplies denominator positivity for `F_SPR5` and the robust
  Hurwitz hypothesis needed by the fixed-`b` interval bridge.

### `cell:all_frequency_vertex_spr5`
- **Status**: open per-cell sidecar obligation.
- **Statement**: for all `x in C_j`, all `t>=0`, and every vertex `i`,
  `F_{k_i(x),b_j(x)}(t)>0`.
- **Certificate shape**: compactified Bernstein, Sturm-over-CAD,
  Markov-Lukacs/SOS, Positivstellensatz, or another exact replayable method.
- **Mandatory endpoints**: include `t=0` and `t=infinity`; record strict
  margins, not only weak nonnegativity.

### `lem:cell_four_vertex_common_spr5`
- **Status**: conditional on the per-cell sidecar data.
- **Statement**: if `cell:selector_fixed_exact_p5`,
  `cell:four_vertex_hurwitz`, and `cell:all_frequency_vertex_spr5` hold on
  `C_j`, then for every endpoint point `x in C_j`, the same selected
  numerator `b_j(x)` is Definition 11.1 `SPR5` for all four accepted
  Kharitonov vertices.
- **Added hypotheses**: none; all conditions are atlas certificate data.

### `lem:cell_interval_family_spr5`
- **Status**: conditional on `lem:cell_four_vertex_common_spr5` and the usable
  fixed-`b` Kharitonov source bridge.
- **Statement**: for every `x in C_j`, the same numerator `b_j(x)` works for
  every denominator in the interval family `K(x)`.
- **Citation**: `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`.
- **Not supplied here**: existence of any `C_j` or `b_j`.

### `atlas:overlap_selection_rule`
- **Status**: open global sidecar obligation.
- **Statement**: choose one cell for each endpoint point in the finite cover,
  or prove every overlapping cell supplies a valid numerator. A deterministic
  least-index rule is acceptable if membership in the selected cell is exactly
  decidable from the coverage certificate.

### `thm:conditional_atlas_assembly`
- **Status**: conditional bridge only.
- **Statement**: if a future Computation Auditor sidecar supplies every atlas
  field above and every per-cell certificate passes fresh verification, then
  the local cell conclusions assemble into a positive proof candidate for the
  original universal target.
- **Current status**: not established, because no finite global atlas exists.

## Already Certified Local Examples

These examples are reusable as seed cells, regression tests, or pilot leaves
inside a future atlas. They are not global coverage data.

| Example | Source packet | Certified content | Non-terminal boundary |
|---|---|---|---|
| Centered `[0,1/10]` | `routes/bernstein_cell_spr5_certificate_1.md` | Exact centered cell with `b(s)=(s+1)^5`, four vertex Hurwitz margins, and compactified Bernstein margins. | Covers only that centered one-parameter cell. |
| Centered `[0,2/19]` | `routes/qe_cad_common_spr5_decision_atlas_1.md` | Exact centered cell with `b(s)=(s+1)^5`, Hurwitz Sturm checks, and all-frequency positivity by nonnegative coefficients. | Partial positive replay, no decision atlas. |
| Centered `[0,1/4]` | `routes/one_parameter_spr5_continuation_certificate_1.md` | Exact continuation/Sturm certificate with `b(s)=(s+1)^5` on the centered ray. | Covers only the centered ray, not arbitrary endpoint boxes. |
| Boxes `A` and `B` | `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` and `routes/qe_cad_common_spr5_decision_atlas_1.md` | Exact rational endpoint-box positive controls with `b(s)=(s+1)^5`, Hurwitz tables, and Bernstein margins. | Finite local examples, no cover or obstruction. |

If any of these are included in a future atlas, the sidecar must place them in
the declared domain coordinates, assign cell IDs, prove their relation to the
global coverage tree, and handle overlaps with neighboring cells. Their
existence does not reduce the remaining global obligations.

## Next Computation Auditor Sidecar Target

Preferred next sidecar:

```text
routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md
```

This target matches Synthesis 7's ranked Routh-ratio Bernstein
subdivision/global-cover route. The sidecar should begin by declaring the
endpoint-compatible Routh-ratio domain from
`routes/computation_routh_ratio_spr5_cell_cover_1.md`, including the inverse
map `Phi`, positive ratio denominators, and endpoint-sharing equations. It must
then supply, or explicitly fail to supply without terminal language, a finite
subdivision tree with:

1. exact cells covering the declared endpoint-compatible domain or a proved
   normalized slice;
2. a coverage checksum and empty-remainder certificate;
3. one exact full-`P^5` selector per cell in the normalized chart `b0=1`;
4. four accepted vertex tuples per cell;
5. four Hurwitz determinant certificates per cell;
6. four all-frequency `F_SPR5>0` certificates per cell, preferably by cleared
   denominator compactified Bernstein margins or Sturm/SOS certificates;
7. strictness, `t=0`, infinity, and degenerate-interval ledgers;
8. an overlap/selection rule;
9. final citation of the fixed-`b` Kharitonov bridge.

Fallback target if Routh-ratio boundary coverage cannot be made precise:

```text
sketch/routh_boundary_sector_spr5_bridge_plan_1.md
```

That fallback is a Sketcher task, not a computation sidecar, and should be
used only to isolate boundary/infinity sectors before further computation.

## Generator And Verifier Gates

### Generator Gate

Generator remains blocked for the original target. A Generator may be
considered only after a specialist-owned Computation Auditor sidecar supplies a
complete finite atlas with all fields in this plan. The Generator may assemble
and cite verified atlas data; it must not invent missing cells, selectors,
coverage arguments, Hurwitz certificates, positivity certificates, or
normalization bridges.

### Verifier Gate

Verifier remains blocked for the original target because there is no complete
proof candidate and no complete finite atlas. Once a complete sidecar exists,
fresh verification should be staged:

1. structural verification of target preservation, domain/slice equivalence,
   coverage, degenerate intervals, overlap selection, exact `P^5`, and
   fixed-numerator dependence;
2. detailed verification of per-cell Hurwitz certificates, per-cell
   all-frequency `F_SPR5>0` certificates, strictness and `b0=1` ledger, and
   the fixed-`b` Kharitonov bridge citation;
3. only after those pass, verification of any Generator-assembled proof
   candidate.

Rejected handoffs: local cells, boxes `A/B`, failed searches, missing tools,
sampled margins, WSPR/lower-order data, one-pole-only rules, and partial CAD
or subdivision transcripts are not sufficient for Generator, ProofReview, or
Verifier.

SKETCH_COMPLETE
Lemmas: 12 bridge items
DAG: finite endpoint-domain atlas -> per-cell fixed exact `P^5` selector,
four-vertex Hurwitz, and all-frequency `F_SPR5` certificates -> fixed-`b`
Kharitonov interval bridge -> conditional atlas assembly. Global atlas data
remain open Computation Auditor obligations.
