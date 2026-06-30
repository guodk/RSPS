# R2 Frequency-Tail Recurrence Or Escape Bridge Plan

## Scope

Classification: `structural-bridge-plan`.

This is a Sketcher-owned computation/proof-plan bridge for the local R2
q2-side1 frequency-tail blocker. It is not proof text, not a counterexample,
not a no-common-`P^5` obstruction, not full R2 closure, and not branch
exhaustion. The computation packets below are used only as local finite
evidence.

No subagents were spawned.

## Inputs Read

- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/sketcher.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/memory/index.md`
- `/home/gdk/guodk/RSPR/workspace/memory/branch_states.jsonl`
- `/home/gdk/guodk/RSPR/workspace/memory/failed_paths.jsonl`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`
- Existing local bridge-plan style examples under `/home/gdk/guodk/RSPR/workspace/sketch/`.

`memory.md` was not present as a top-level file; the refreshed memory index and
the route/status memory JSONL files were read instead.

## Accepted Local Finite Evidence

The accepted evidence is exactly local and finite.

1. The depth38 adaptive packet, the depth40 q2-side1 packet, and the depth42
   q2-side1 iter2 packet each have fresh `PASS_AUDIT` status only for their
   declared finite universes.

2. Each packet checks exactly `4096 * 5 * 2 = 40960` one-step split children
   at its declared max frequency depth: 38, 40, and 42.

3. The same side pattern is stable across depths 38, 40, and 42:
   - For each of `q2,q3,q5,h4`, side `0` closes for all `4096` parents and
     side `1` remains `frequency_residual` for all `4096` parents.
   - For `q1`, only three side-0 children close and the other `8189` q1
     children remain `frequency_residual`.

4. The latest local universe in the diagnostic packet is the `4096` depth42
   output rows with `kind=frequency_residual`, `direction=q2`, and `side=1`.
   All have `upstream_direction=q2` and `upstream_side=1`.

5. The diagnostic packet records matched ancestry for all `4096` latest
   parents: no missing source lines from depth42 to depth40, and no missing
   source lines from depth40 to depth38. The depth38 ancestors are all
   `frequency_residual/q2/1` rows whose source fields point to the prior
   q1-levels14 frequency-tail run.

6. The depth42 side-sibling ledger gives side-0 closure for every latest parent:
   - `q2` side-0: `4096` `selector_positive`, all with selector
     `r2_boundary_new`.
   - `q3` side-0: `4096` `selector_positive`, with selectors
     `r2_boundary_new`, `b_7299`, and `b_001`.
   - `q5` side-0: `4096` `selector_positive`, all with selector `b_001`.
   - `h4` side-0: `4096` `selector_positive`, with selectors `b_001` and
     `b_7299`.

7. The three `q1` closures are label-specific exceptions. After removing
   generation-added `frequencyNNN:` prefixes, the same three base labels recur
   in the depth38, depth40, and depth42 reports. All three use selector
   `r2_mixed_d_1_50000`.

8. In the latest q2-side1 residual rows, all side-1 blockers for
   `q2,q3,q5,h4` fail at the same certificate location:
   `B.ok=False`, vertex/row/index `k2/hatF/(1,1,1,1,1,1,5)`, at max depth
   `42`. The diagnostic packet also records `H.ok=True` for latest q2-side1
   rows, with `H` at `k2/Delta4/(4,2,2,2,2,2,0)`.

9. Selector-count evolution is diagnostic evidence for a certificate-family
   gap, not a proof of an invariant:

```text
packet                    b_001  b_7299  r2_boundary_new  r2_mixed_d_1_50000  b_0001
adaptive split depth38     9200    4119             3065                    3       0
q2-side1 depth40           8562    2390             5432                    3       0
q2-side1 iter2 depth42     6833    2390             7161                    3       0
```

No selected-leaf frequency certificates, selected-leaf constrained certificates,
Hurwitz-empty children, or Hurwitz-mixed children occur in these three packets.

## Bridge Question

The local obstruction is not another finite q2-side1 child list. The bridge
question is:

```text
Can the repeated q2-side1 high-side tail be replaced by a finite structural
obligation: either a recurrence with an escape measure, an invariant plus a
certificate repair, or a finite certificate-format gap ledger that redirects
the route without another same-style high-side bisection?
```

The existing evidence does not prove such a bridge. It only makes the following
candidate plausible enough to plan around:

```text
T = q2-side1 high-side refinement on the local R2 frequency-tail rows.
```

The three audited generations indicate that applying `T` preserves the same
split signature on the latest local tail:

```text
side-0 siblings close in q2,q3,q5,h4;
side-1 children remain frequency_residual in q2,q3,q5,h4;
q1 contributes exactly three stable label-specific side-0 exceptions;
latest blockers concentrate at k2/hatF index (1,1,1,1,1,1,5).
```

This is not yet a theorem. A usable bridge must include an escape component.
A recurrence that merely says the tail maps into a smaller tail would only
formalize an infinite bisection loop.

## Narrow Bridge-Plan DAG

The intended DAG is conditional and non-generator-ready.

```text
fin:tail_universe_4096
  -> fin:matched_ancestry_depth38_40_42
  -> fin:side_sibling_closure_ledger
  -> fin:blocker_signature_ledger

fin:blocker_signature_ledger
  + fin:selector_evolution_ledger
  -> obl:certificate_gap_classification

fin:matched_ancestry_depth38_40_42
  + fin:side_sibling_closure_ledger
  + fin:q1_exception_ledger
  -> obl:tail_recurrence_candidate

obl:tail_recurrence_candidate
  + obl:escape_measure_or_finite_stratification
  + obl:certificate_gap_classification
  -> bridge:r2_frequency_tail_escape

bridge:r2_frequency_tail_escape
  + global R2 route ledgers not supplied here
  -> later proof-sidecar obligation only
```

### `fin:tail_universe_4096`

- **Status**: available from the diagnostic packet.
- **Content**: exact latest finite universe: the `4096` depth42 q2-side1
  `frequency_residual` rows, source spans, upstream tags, and declared packet
  headers.
- **Use limit**: this is not the all-`24573` residual universe and not a global
  R2 domain.

### `fin:matched_ancestry_depth38_40_42`

- **Status**: available from the diagnostic packet.
- **Content**: exact line-level matching for all `4096` latest rows through
  depth40 and depth38, with representative chains.
- **Open extension**: if a recurrence is pursued, the next packet must convert
  this from line ancestry into exact endpoint-transform data for the q2-side1
  child map `T`.

### `fin:side_sibling_closure_ledger`

- **Status**: available as local finite evidence from the diagnostic packet.
- **Content**: for every latest parent, side-0 closures in `q2,q3,q5,h4`,
  selector identities, worst positive `B.value` data, and source spans.
- **Open extension**: a recurrence bridge needs an exact statement of what
  side-0 sibling closure contributes to coverage after iterating `T`. It must
  not silently discard side-1 descendants.

### `fin:q1_exception_ledger`

- **Status**: available from the diagnostic packet.
- **Content**: the three stable q1 side-0 closures, their base labels, source
  fields, selector `r2_mixed_d_1_50000`, slabs, depths, and stats.
- **Open extension**: either prove these are a closed finite exceptional class
  under the declared local tail map, or exclude them from a future recurrence
  by exact label/endpoint stratification. They cannot be treated as generic
  q1 progress.

### `fin:blocker_signature_ledger`

- **Status**: available from the diagnostic packet.
- **Content**: all latest side-1 blockers in `q2,q3,q5,h4` hit
  `k2/hatF/(1,1,1,1,1,1,5)` at max depth `42`; top `B.stats` buckets and
  representative negative `B.value` rows are recorded.
- **Open extension**: the next packet must decide whether this is
  - a Bernstein-depth artifact,
  - a selector-family gap,
  - a missing alternative positivity format,
  - or evidence that the current finite lane lacks an escape mechanism.

### `fin:selector_evolution_ledger`

- **Status**: available as aggregate diagnostic evidence.
- **Content**: `b_001` decreases, `r2_boundary_new` increases, `b_7299`
  stabilizes after depth40, `r2_mixed_d_1_50000` stays at three, and `b_0001`
  remains absent.
- **Open extension**: aggregate counts are insufficient for proof. A useful
  repair packet must connect selector identity to per-parent blocker data and
  exact formulas from the computation tool.

### `obl:certificate_gap_classification`

- **Status**: open.
- **Required statement shape**: classify the latest q2-side1 residuals by an
  exact, replayable certificate attempt that is materially different from the
  current same-style bisection. Acceptable classifications are:
  - certified by a repaired exact selector or exact alternative positivity
    format;
  - still blocked by the same `k2/hatF` index after a declared deeper
    no-bisection replay and a declared selector/certificate repair attempt;
  - stratified into finitely many exact subfamilies with different next
    obligations.
- **Rejected classification**: "prepare another q2-side1 side-1 bisection."

### `obl:tail_recurrence_candidate`

- **Status**: open.
- **Required statement shape**: define the q2-side1 refinement operator `T` on
  exact endpoint boxes, not just on report labels. Then record which finite
  features are preserved under one application of `T`.
- **Minimum data**:
  - exact endpoint formulas before and after q2-side1 refinement;
  - selected R2/Hurwitz precondition status on the tail boxes;
  - side-0 sibling coverage relation for `q2,q3,q5,h4`;
  - the `k2/hatF/(1,1,1,1,1,1,5)` blocker relation for side-1 children;
  - treatment of the three q1 exceptions.
- **Nonterminal warning**: invariance alone is not success. It must be paired
  with an escape measure or a finite certificate repair.

### `obl:escape_measure_or_finite_stratification`

- **Status**: open.
- **Acceptable escape shapes**:
  1. A repaired certificate proves all `4096` latest residual parents at fixed
     depth or by exact alternative positivity, with no further high-side
     bisection.
  2. A finite stratification by ancestry label, endpoint interval, slab, or
     `B.stats` bucket assigns each class to a terminating certificate route.
  3. A theorem-shaped recurrence is stated precisely: a potential, margin, or
     frequency-slab invariant changes monotonically under `T` and forces
     eventual positive certificate after finitely many steps, with all
     preconditions explicit.
- **Rejected escape shapes**:
  - "side-1 boxes get smaller" without a positive stopping mechanism;
  - "the same pattern persisted three times, therefore it continues";
  - "the current selectors fail, therefore no common `P^5` exists."

### `bridge:r2_frequency_tail_escape`

- **Status**: not established here.
- **Purpose**: if the open obligations above are supplied and audited, this
  bridge would stop the repeated finite q2-side1 high-side bisection loop by
  replacing it with a finite certificate, a finite stratification, or a precise
  theorem-shaped recurrence/escape obligation.
- **Downstream gate**: even a successful local bridge is not full R2 closure and
  is not a proof of the original target. It would be one local sidecar needed
  by the larger R2/global route.

## Required Next Finite Ledgers

The next owner should produce a replayable packet with these ledgers.

1. `input_universe_ledger`
   - source paths and line spans for the latest `4096` q2-side1 residual
     parents;
   - hashes or checksums for all source reports used;
   - confirmation that the probe does not include all `24573` residual rows.

2. `endpoint_transform_ledger`
   - exact endpoint boxes for each latest parent;
   - exact q2-side1 child transformation `T`;
   - side-0 sibling endpoint boxes for `q2,q3,q5,h4`;
   - raw interval endpoints and normalized coordinate conventions.

3. `side_sibling_certificate_ledger`
   - for each parent and each of `q2,q3,q5,h4`, side-0 selector identity;
   - worst positive `B.value`, vertex, row, index, slab, depth, and stats;
   - checksum proving every latest parent has the claimed closed side sibling.

4. `high_side_blocker_ledger`
   - per-parent side-1 blocker data for `q2,q3,q5,h4`;
   - exact failed coefficient data at `k2/hatF/(1,1,1,1,1,1,5)`;
   - frequency slab endpoints, depths, `B.stats`, and representative negative
     values;
   - status of `H.ok` and the `k2/Delta4` row.

5. `q1_exception_ledger`
   - the three stable base labels and their generation-specific labels;
   - proof that the recurrence plan either handles them as finite exceptions
     or excludes them by an exact stratification;
   - all other q1 children counted as residual, not progress.

6. `selector_repair_ledger`
   - exact formulas for every selector tested, including any selector already
     defined by the tool but absent from the successful ledgers, such as
     `b_0001` if used;
   - exact formulas and parameter domains for any interpolation, perturbation,
     lambda-style, or active-row selector;
   - strict `P^5` normalization and endpoint checks;
   - per-parent pass/fail table with first failing vertex, row, index, slab,
     and depth.

7. `alternative_certificate_format_ledger`
   - if Bernstein depth is the suspected artifact, a declared no-bisection
     deeper replay on the latest `4096` parents;
   - if a different exact positivity method is used, its replayable data:
     Sturm, Markov-Lukacs/SOS, Positivstellensatz, or another exact method;
   - no sampled-frequency or floating-only evidence as certificate evidence.

8. `decision_and_abandon_ledger`
   - a predeclared decision map;
   - exact success, partial-success, failure, and abandonment conditions;
   - an explicit statement that another same-style q2-side1 high-side
     bisection is not an acceptable default next step.

## Recommended Next Owner

Recommended active owner:

```text
ComputationAuditor
```

Recommended active target:

```text
/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_selector_repair_probe_1.md
```

Suggested research-output target if a computation sidecar is produced:

```text
/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_highside_selector_repair_probe_1.md
```

Reason for this owner choice:

- The diagnostic packet already supplied ancestry and blocker evidence. The
  next missing item is not another route idea but an exact finite test of the
  certificate-format gap.
- Source Theorem Scout is premature because no precise theorem-shaped
  recurrence, potential, or Bernstein monotonicity statement has been named.
- Brainstormer is the right fallback only if the repair probe cannot produce a
  non-speculative recurrence, escape, or certificate-gap ledger.
- A depth-only or cross-direction diagnostic is useful only as a control inside
  the repair probe; it should not be the active branch by itself because the
  current audits already establish the repeated cross-direction side pattern.

## Acceptance Conditions For The Next Computation Auditor Packet

The packet is acceptable if it satisfies all of the following.

1. It declares the finite universe as the latest `4096` depth42 q2-side1
   residual parents and gives exact filters, source paths, source spans, and
   checksums.

2. It does not prepare another same-style q2-side1 side-1 bisection as its main
   evidence.

3. It tests at least one non-default certificate repair route:
   - an exact selector-family augmentation or perturbation with formulas and
     strict `P^5` checks; or
   - an exact alternative positivity format for the common blocker; or
   - a declared no-bisection deeper replay used only to distinguish
     Bernstein-depth artifact from structural selector failure.

4. It records the `endpoint_transform_ledger`, `side_sibling_certificate_ledger`,
   `high_side_blocker_ledger`, `q1_exception_ledger`,
   `selector_repair_ledger`, and `decision_and_abandon_ledger` above.

5. It ends with a non-terminal conclusion map selecting the next owner:
   - Sketcher, if it identifies a precise recurrence/escape obligation from
     the repaired ledgers;
   - Source Theorem Scout, only if it states a precise theorem-shaped need with
     preconditions;
   - Brainstormer, if no non-speculative bridge remains;
   - Computation Auditor, only for a materially different finite packet with a
     declared stopping rule.

The packet is not acceptable if it omits per-parent provenance, claims closure
from aggregate counts, treats fixed-selector failure as no-common-`P^5`, or
extends the same q2-side1 high-side bisection chain without a new stopping
criterion.

## Success And Failure Criteria

### Success

Any one of the following is success for this bridge stage:

- Full local repair: all `4096` latest q2-side1 residual parents are certified
  by an exact repaired selector or alternative positivity certificate, with
  replayable per-parent ledgers and no further high-side bisection.
- Finite stratification: the `4096` parents split into a finite set of exact
  strata, each with a terminating next certificate route and no unclassified
  residual stratum.
- Precise recurrence-plus-escape: the packet states an exact recurrence
  candidate and an exact escape mechanism strong enough to route to Source
  Theorem Scout or a later proof-sidecar owner without guessing.

### Partial Success

Partial success is acceptable only if it is restartable:

- a subset is certified and the remaining subset has exact labels, endpoint
  boxes, blocker data, and a new non-default owner;
- a candidate selector repairs some `B.stats` buckets and leaves a finite,
  explicitly classified residual family;
- a depth-only control closes some parents and records exact residual blockers
  for the rest.

Partial success must not authorize another default q2-side1 high-side bisection.

### Failure

Failure for this bridge stage means:

- no repaired selector or alternative certificate format certifies any
  meaningful class;
- deeper no-bisection replay still hits the same `k2/hatF` blocker signature;
- the endpoint-transform ledger cannot support a recurrence statement without
  guessing;
- the packet cannot separate certificate-format failure from actual selector
  failure.

On this failure, route to constrained Brainstormer:

```text
/home/gdk/guodk/RSPR/workspace/routes/brainstorm_r2_tail_structural_escape_1.md
```

The Brainstormer constraints should forbid another same-style q2-side1
high-side bisection as the default route and should require mechanisms under
`bypass-current-dag`, `construction-first`, and `max-verifiability`.

## When To Abandon Finite Bisection

The same-style finite bisection lane should be considered abandoned for this
local tail if the recommended repair probe fails under the criteria above.

More explicitly:

- Three audited generations plus the diagnostic packet are already enough to
  stop default q2-side1 high-side bisection as a route strategy.
- One non-default repair/control packet is reasonable because it tests a
  different hypothesis: certificate-format gap versus actual local positivity
  difficulty.
- If that packet produces only another `4096` q2-side1 side-1 residual parent
  list with the same side pattern and the same blocker index, do not prepare a
  fourth same-style generation.
- If a later finite packet is allowed, it must change the mathematical
  certificate policy, the coordinate policy, or the stopping rule. Smaller
  boxes alone do not count as a new policy.

Abandoning this finite bisection lane is not branch exhaustion for the original
problem. It only means the local R2 frequency-tail route needs constrained
Brainstormer redesign or a precise theorem-shaped recurrence route.

## Generator And Verifier Gates

Generator remains blocked. This plan supplies no proof text and no
generator-ready lemma statement for the original target.

Verifier remains blocked for the original target. Fresh verification becomes
appropriate only after a specialist supplies an actual proof candidate,
obstruction candidate, or fully specified local certificate sidecar. Computation
audits remain local finite checks and do not verify the mathematics of the
global fifth-order interval-family target.

No proof, counterexample, no-common-`P^5` obstruction, full R2 closure, or
branch exhaustion is claimed.

SKETCHER_DONE output=/home/gdk/guodk/RSPR/workspace/sketch/r2_frequency_tail_recursion_bridge_plan_1.md recommended_active_owner=ComputationAuditor recommended_active_file=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_selector_repair_probe_1.md
