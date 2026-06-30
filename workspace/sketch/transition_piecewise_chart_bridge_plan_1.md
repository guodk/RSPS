# Transition Piecewise Chart Bridge Plan

## Scope And Classification

Classification: `restartable-bridge-plan`, non-terminal.

This plan addresses the isolated SD14 shard001 transition band

```text
B = [4041/8192,4043/8192]
```

in the alpha-exterior strict lane. It does not prove the fifth-order interval
family target, does not give a counterexample, and does not verify any
mathematics. Its purpose is to state when a piecewise or frequency-local chart
certificate is compatible with the original fixed-numerator `SPR5` target, and
what sidecar data are needed before any Generator can use such a certificate.

Compatibility answer:

```text
A piecewise/frequency-local chart certificate is target-compatible exactly when
the piecewise object is only the positivity certificate, coordinate chart,
basis, denominator clearing, multiplier, or proof identity.  For each declared
endpoint cell or computation row, the numerator polynomial itself must be one
fixed exact normalized P^5 spine p_* throughout all frequency charts, all
accepted Kharitonov vertices, and all denominator choices covered by that
cell/row.
```

For the current `limit=8` transition diagnostic lane, the synthesis and
Computation Auditor packets requested the stronger local object: one exact
batch-level six-tuple

```text
p_* = (1,p1,p2,p3,p4,p5)
```

used across the declared row, vertex, and chart universe. A later full atlas
may instead have one spine per endpoint cell, with an overlap/selection rule,
but it may not have different spines for different frequency charts inside the
same interval-family certificate.

The following are not target-compatible unless an exact common-spine bridge is
added:

- a frequency-local selector `p_j` on chart `j` with no equality to one
  common `p_*`;
- an affine or coordinate-dependent numerator `p(u)` whose coefficients vary
  with the frequency coordinate;
- local chart coordinates `q_j` that merely produce positive certificates but
  do not satisfy exact equations `T_j q_j=p_*`;
- WSPR, lower-order, monic-only, sampled-frequency, or solver-status evidence.

## Inputs Read

- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/certificate_atlas_assembly_bridge_plan_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/brainstorm_transition_piecewise_chart_bridge_1.md`
- `routes/synthesis_transition_certificate_format_1.md`
- `routes/transition_fixed_spine_exact_certificate_1.md`
- `routes/transition_active_face_barrier_diagnostic_1.md`
- `server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.md`
- `server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_face_matrix_dual_probe_fixed_broad_l8.md`

The current local facts are all non-terminal: fixed-selector tests, affine
selector LP, active replay, active-face barrier sidecar, and pure-Python exact
face-matrix dual probes have produced neither a fixed `p_*` nor a small exact
dual obstruction.

## 1. Exact Definitions And Semantics Needed For An Allowed Chart

### `def:transition_frequency_coordinate`

- **Needed semantics**: the coordinate in which the band
  `[4041/8192,4043/8192]` is stated must be named exactly. The sidecar must say
  whether this is the compactified frequency coordinate used by the Bernstein
  scripts, the half-line variable `t`, or another rational transform of
  `t in [0,infty]`.
- **Allowed chart map**: a chart is an exact map
  `phi_j : X_j -> I_j`, usually from `X_j=[0,1]` to a rational or algebraic
  subinterval `I_j` of `B`.
- **Required data**: formulas for `phi_j`, inverse formulas if used,
  denominators introduced by the map, sign ledgers for those denominators, and
  endpoint images.
- **Open risk**: if the current scripts' band coordinate is not already an
  accepted workspace convention, route this to Definition Auditor before proof
  use.

### `def:chart_cover`

- **Needed semantics**: charts cover the whole closed transition band, with no
  one-point gaps at `4041/8192`, `2021/4096`, or `4043/8192`.
- **Allowed conventions**: either closed charts with overlapping endpoints, or
  half-open chart ownership plus a separate strict endpoint ledger.
- **Required data**: finite chart list, exact endpoints, parent/subdivision
  tree, coverage checksum, and overlap rule.
- **Not enough**: the existing half-band and `1/16384` residual subdivisions are
  diagnostic search subdivisions, not a certified chart cover by themselves.

### `def:normalized_p5_spine`

- **Needed semantics**: `p_*=(1,p1,p2,p3,p4,p5)` represents one exact
  fifth-order real numerator

  ```text
  b_*(s)=s^5+p1 s^4+p2 s^3+p3 s^2+p4 s+p5.
  ```

- **Target relation**: the source accepts exact `P^5`, no numerator monicity,
  and strict Definition 11.1 SPR. Normalizing to leading coefficient `1` is
  allowed only through a positive-scaling ledger: either the certificate works
  directly in the `b0=1` chart, or it proves the unnormalized leading
  coefficient is positive and scales without changing signs.
- **Incompatibility condition**: if a local chart has a numerator with
  coefficients depending on the chart variable or frequency, it is not a fixed
  numerator unless exact equations identify that local expression with the same
  constant `p_*`.

### `def:local_coordinate_spine`

- **Allowed local coordinates**: a chart may use a local vector `q_j`, a local
  basis, local scaling, or algebraic field representation to improve
  conditioning.
- **Required bridge**: every local coordinate vector must satisfy an exact
  chart-level identity

  ```text
  T_j(q_j)=p_*
  ```

  in the standard `P^5` coefficient basis. The map `T_j` may be a matrix or
  rational map, but denominators and nondegeneracy conditions must be recorded.
- **Not enough**: numerical equality, endpoint-only equality, or equality after
  substituting a sampled frequency is not a common-spine certificate.

### `def:row_universe_and_scope`

- **Current diagnostic scope**: the active-face sidecar uses `limit=8`, serials
  `15999969` through `15999976`, accepted vertices `k1,k2,k3,k4`, and the band
  `B`.
- **Required semantics**: the sidecar must state whether it covers only these
  `8` representative rows, the `128` residual samples, all children from a
  shard, or an endpoint-domain cell family.
- **Target warning**: a certificate for the `limit=8` row universe is a local
  computation certificate only. It becomes target-relevant only after being
  embedded in a verified atlas or in another verified coverage argument.

## 2. Lemma Obligations For One Fixed Spine With Local Positivity Certificates

The following is a bridge DAG, not a proof.

```text
def:transition_frequency_coordinate
  + def:chart_cover
  + def:normalized_p5_spine
  + def:row_universe_and_scope
  -> lem:allowed_chart_manifest

lem:allowed_chart_manifest
  + lem:common_spine_identity
  + lem:pullback_identity
  + lem:local_strict_positivity
  -> lem:chart_vertex_spr5

lem:chart_vertex_spr5
  + lem:transition_band_assembly
  -> lem:fixed_spine_transition_certificate

lem:fixed_spine_transition_certificate
  + src:fixed_b_kharitonov_spr5_bridge
  + atlas:global_or_cell_coverage
  -> thm:conditional_use_in_global_atlas
```

### `lem:allowed_chart_manifest`

- **Statement**: the chart sidecar declares the exact frequency coordinate,
  chart cover, row/cell universe, accepted vertices, and one normalized
  numerator-spine field.
- **Proof obligations supplied**: none; this is a manifest obligation for a
  future Computation Auditor packet.
- **Failure mode**: missing row universe, unowned chart endpoints, or a chart
  coordinate whose relation to Definition 11.1 frequency is not recorded.

### `lem:common_spine_identity`

- **Statement**: for every chart `j`, all local coordinate data represent the
  same exact `p_*` in the standard `P^5` coefficient basis.
- **Allowed data**:
  - direct substitution of the same six-tuple `p_*` in every chart; or
  - exact transition equations `T_j q_j=p_*`, including denominator signs and
    field/isolation data if algebraic numbers occur.
- **Load-bearing obligation**: this lemma is what prevents target drift from a
  frequency-local selector atlas to the accepted fixed-`b` target.
- **Added or strengthened hypotheses**: none if the sidecar supplies exact
  identities. If it instead assumes equality of local selectors, the route is
  not generator-ready.

### `lem:pullback_identity`

- **Statement**: for each declared row or endpoint cell, each accepted vertex
  `v in {k1,k2,k3,k4}`, and each chart `j`, the sidecar polynomial
  `G_{row,v,j}(x)` is exactly

  ```text
  D_{row,v,j}(x) * F_{v,p_*}(phi_j(x))
  ```

  after the declared chart substitution and denominator clearing, where
  `D_{row,v,j}(x)>0` on the chart domain.
- **Dependencies**: audited `F_SPR5` encoding from the existing computation
  packets and the accepted vertex signs from the source-theorem packet.
- **Proof obligations supplied**: exact coefficient identity, positive
  denominator ledger, and field/sign checks.
- **Failure mode**: a local polynomial certified positive without a coefficient
  identity to the standard `F_SPR5` expression is not proof-usable.

### `lem:local_strict_positivity`

- **Statement**: each `G_{row,v,j}(x)` is strictly positive on the full local
  chart domain.
- **Allowed certificate shapes**:
  - exact Bernstein lower bounds after subdivision;
  - Sturm or Sturm-Habicht root exclusion plus endpoint signs;
  - Markov-Lukacs/SOS identities with exact PSD or rational Gram data;
  - Positivstellensatz or another exact certificate with a recorded theorem
    package.
- **Strictness obligations**: positive lower margin, endpoint signs, no weak
  `>=0` substitution without a separate no-zero argument, and explicit
  treatment of the original `t=0` and `t=infinity` endpoints if the chart
  compactification touches them.
- **Failure mode**: raw active-face cuts, failed LP searches, or numerical PSD
  output are not local strict positivity certificates.

### `lem:transition_band_assembly`

- **Statement**: if every chart in the finite cover proves strict positivity
  for the same `p_*`, then `F_{v,p_*}>0` holds on the whole declared transition
  band for every declared row/cell and accepted vertex.
- **Dependencies**: chart cover checksum, endpoint convention, and local
  strictness.
- **Overlap rule**: overlapping closed endpoints are acceptable because both
  adjacent charts prove strict positivity there. Half-open ownership is
  acceptable only with a separate proof that excluded endpoints are covered
  elsewhere.
- **Failure mode**: certifying only the left-edge replay slab
  `[4041/8192,2068993/4194304]` or only the terminal active cuts does not cover
  the full band.

### `lem:fixed_spine_transition_certificate`

- **Statement**: for the declared row/cell universe and the transition band,
  the exact numerator `p_*` is a fixed `SPR5` numerator for the accepted
  vertices on that local universe.
- **Scope warning**: this remains local to the declared row/cell universe and
  frequency band. It is not a proof of the original universal theorem, nor a
  no-common-`P^5` obstruction.
- **Current status**: open. No existing artifact supplies `p_*`, chart cover,
  pullback identities, or strict positivity certificates.

### `thm:conditional_use_in_global_atlas`

- **Statement**: a verified transition certificate can be used in a future
  atlas only after the atlas also supplies its endpoint-domain coverage,
  overlap/selection rule, Hurwitz certificates, and the fixed-`b` Kharitonov
  bridge citation.
- **Dependency**: `sketch/certificate_atlas_assembly_bridge_plan_1.md`.
- **Current status**: conditional and not generator-ready for the original
  target.

## 3. Data Sidecars Required From Computation Auditor

The smallest useful next computation artifact is a replayable sidecar, not
another fixed/affine selector LP transcript. Suggested local names:

```text
server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_piecewise_fixed_spine_chart_l8.sidecar.jsonl
server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_piecewise_fixed_spine_chart_l8.md
```

Minimum fields:

```text
metadata:
  classification: local-non-terminal-computation-sidecar
  source_rows_path
  source_rows_hash
  serials
  row_universe_scope
  accepted_vertices: k1,k2,k3,k4
  transition_band: [4041/8192,4043/8192]
  frequency_coordinate_definition
  relation_to_F_SPR5_coordinate

p_star:
  exact_tuple: (1,p1,p2,p3,p4,p5)
  coefficient_field
  normalization_bridge
  scope: batch_common | cell_common
  no_frequency_dependence: true

charts:
  chart_id
  parent_band
  local_domain
  phi_j
  endpoint_images
  closed_or_half_open_convention
  denominator_sign_ledger
  coverage_checksum

local_coordinates:
  chart_id
  basis_description
  q_j_if_used
  T_j
  exact_identity_T_j_q_j_equals_p_star
  nondegeneracy_and_denominator_signs

pullback_identities[row,vertex,chart]:
  F_SPR5_source_formula
  pulled_back_polynomial_coefficients
  denominator_multiplier
  exact_coefficient_identity_hash_or_table
  denominator_positive_on_chart

positivity_certificates[row,vertex,chart]:
  certificate_type
  certificate_data
  strict_margin
  endpoint_ledger
  t_zero_and_infinity_ledger_if_applicable
  algebraic_field_and_isolating_data_if_applicable

audit_summary:
  rows_certified
  vertices_certified
  charts_certified
  uncovered_rows_vertices_charts
  unsupported_theorem_packages
  nonterminal_scope_statement
```

Additional sidecars that would be useful but are not substitutes for the
certificate above:

- stronger exact LP/projection backend result on
  `core_band_transition_active_face_barrier_l8.sidecar.jsonl`;
- exact candidate-selection ledger explaining how `p_*` was found;
- exact no-common dual certificate for the frozen face matrix, if found;
- active-face switch ledger with algebraic breakpoints, if the chart cover is
  derived from the observed `k1/k2/k4` transition.

If Computation Auditor cannot supply `p_*`, it should return a restartable
blocker rather than a proof claim. The blocker should say whether the failure is
candidate selection, chart semantics, exact positivity data, theorem package,
or tooling.

## 4. Generator-Ready Parts

No terminal Generator-ready proof branch exists now.

The following parts become Generator-ready only after the corresponding
Computation Auditor sidecar and any needed source/definition packets exist:

| Part | Generator status | Required before use |
|---|---|---|
| `lem:common_spine_identity` | conditional | exact `p_*` and exact `T_j q_j=p_*` identities |
| `lem:pullback_identity` | conditional | coefficient identity tables and positive denominator ledgers |
| `lem:local_strict_positivity` | conditional | accepted positivity certificate theorem or elementary certificate data |
| `lem:transition_band_assembly` | conditional | complete chart cover checksum and strict endpoint convention |
| `lem:fixed_spine_transition_certificate` | conditional local only | all rows/vertices/charts certified for the declared local universe |
| `thm:conditional_use_in_global_atlas` | not ready for original target | global atlas/cell coverage and fixed-`b` Kharitonov bridge integration |

Generator must not fill in a missing numerator, missing chart, missing
coefficient identity, missing strict margin, or missing theorem package.

## 5. Blockers Requiring Source Theorem Scout Or Definition Auditor

### Definition Auditor blockers

Route to Definition Auditor if any of the following remain ambiguous:

- the exact meaning of the transition-band coordinate and its relation to the
  Definition 11.1 frequency variable;
- whether the sidecar's `b0=1` normalization is being used only as a positive
  scaling chart, rather than as an extra monicity assumption on the target;
- whether local chart coordinates `q_j` are only representations of one
  polynomial or are secretly frequency-dependent numerators;
- closed, open, or half-open endpoint ownership for charts covering
  `[4041/8192,4043/8192]`;
- the scope of a "row" versus endpoint cell versus interval family in this
  sidecar, especially if the computation moves from `limit=8` to `128`
  residual samples or a shard-level atlas;
- any mismatch between script labels `k1,k2,k3,k4` and the accepted quintic
  Kharitonov vertex signs.

### Source Theorem Scout blockers

Route to Source Theorem Scout before proof use if the sidecar relies on any of
these as load-bearing facts and they are not locally derived:

- Markov-Lukacs, Sturm-Habicht, SOS/PSD, Positivstellensatz, or another exact
  positivity representation theorem for the chosen chart domain;
- a finite-support Farkas, Motzkin, Helly, or chart-cone separation theorem
  used to prove either common-spine existence or no-gluing for a declared
  finite constraint family;
- an exact theorem that strict positivity of the pulled-back chart polynomial
  after denominator clearing is equivalent to Definition 11.1 positivity on
  the original frequency interval;
- any change to the already usable fixed-`b` Kharitonov `SPR5` bridge, exact
  `P^5` convention, or quintic vertex sign package.

The existing source-theorem packet is usable for the fixed supplied numerator
bridge from four accepted vertices to the full interval family. It does not
construct `p_*` and does not justify a new chart positivity theorem.

## Ranked Next-Owner Recommendation

1. **Computation Auditor**: instantiate this bridge plan as a local
   non-terminal sidecar. First try a stronger exact LP/projection backend on
   the existing active-face matrix to obtain a candidate `p_*`; if a candidate
   is found, produce the piecewise fixed-spine chart sidecar with exact chart
   cover, pullback identities, strict local certificates, and scope ledger. If
   no candidate or dual is found, return a restartable blocker naming the
   missing item.
2. **Definition Auditor**: take the next turn only if Computation Auditor cannot
   state the chart coordinate, normalization, row/cell scope, or endpoint
   convention without ambiguity.
3. **Source Theorem Scout**: take the next turn before any Markov-Lukacs,
   Sturm-Habicht, SOS/PSD, Positivstellensatz, Helly, Farkas, or chart-cone
   theorem becomes load-bearing.
4. **Sketcher**: resume only after a sidecar exists but needs DAG splitting or
   atlas-integration repair.
5. **Generator**: blocked until a complete specialist-owned local certificate
   sidecar exists and all source/definition blockers above are resolved.

SKETCH_COMPLETE
Lemmas: 7 bridge obligations
DAG: allowed chart manifest -> common-spine identity and pullback identities
-> local strict positivity -> transition-band assembly -> conditional local
fixed-spine certificate -> possible future atlas use. No proof or obstruction
is claimed.
