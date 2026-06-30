# Definition Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/definition-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/definition_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_alpha_exterior_refined_blockers_1.md`
- `/home/gdk/guodk/RSPR/workspace/sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `/home/gdk/guodk/RSPR/workspace/Design of Robust Strictly Positive Real Transfer Functions.raw.txt`

## Item
- Symbol/name/phrase: expert uppercase `K1,K2,K3,K4` versus current workspace lowercase `k1,k2,k3,k4`.
- Where it appears:
  - The read workspace files formally define lowercase `k1,k2,k3,k4`.
  - The source chapter formally numbers the Kharitonov vertices as `a1(s),...,a4(s)`, not as uppercase `K1,...,K4`.
  - No authoritative uppercase `K1,...,K4` definition was found in the required local files. Therefore uppercase expert labels are an external convention unless the expert supplies sign patterns.

## Accepted Reading
- Definition:
  - In the current workspace, for a quintic interval family with coefficient endpoints `(l_i,u_i)` in descending coefficient order `(a_1,...,a_5)`, the accepted local vertices are
    ```text
    k1=(l1,u2,u3,l4,l5),
    k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5),
    k4=(l1,l2,u3,u4,l5).
    ```
  - In the local height chart used by the alpha-exterior packets,
    ```text
    l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
    u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
    ```
  - Source/standard numbering candidate:
    ```text
    source a1 or standard K1 -> local k1 = (l1,u2,u3,l4,l5),
    source a2 or standard K2 -> local k2 = (u1,l2,l3,u4,u5),
    source a3 or standard K3 -> local k3 = (u1,u2,l3,l4,u5),
    source a4 or standard K4 -> local k4 = (l1,l2,u3,u4,l5).
    ```
  - Expert/taxonomy numbering candidate, if and only if the expert's `K4` is the vertex described by the high-corner `Delta4` event, or by the endpoint pattern `(u1,l2,l3,u4,u5)`:
    ```text
    expert K4 -> local k2.
    ```
    The remaining expert labels `K1,K2,K3` are not fixed by the files read; carry them by endpoint pattern rather than by index until the expert convention is supplied.
- Source:
  - `sketch/target_contract.md` and `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` record the accepted quintic vertex signs.
  - `sketch/routh_bnd24_alpha_exterior_plan_1.md`, `routes/routh_bnd24_alpha_exterior_alllarge_faces_1.md`, and the algebraic boundary sign ledger consistently locate the alpha high-corner Hurwitz boundary at local `k2,Delta4=0`.
  - The source chapter's Kharitonov display and Lemmas 11.3--11.4 use `a_i(s)` labels; under the accepted quintic expansion these match local `k_i` in the same order.
- Confidence:
  - high for the local/source mapping `source a_i -> local k_i`;
  - medium for the conditional reading `expert K4 -> local k2`, because it is forced by the local `k2,Delta4` high-corner evidence if the expert's `K4` refers to that critical vertex;
  - low for any complete permutation of all expert uppercase labels without the expert's endpoint-sign table.
- Boundary conventions:
  - The all-high alpha point `h1=...=h5=alpha` is an excluded local Hurwitz-boundary point, not a raw Hurwitz-open cell and not target obstruction evidence.
  - Closed-box zeros on auxiliary alpha or upper faces must not be read as raw strict-alpha exterior failures unless an open-face or overlap-priority ledger says so.
  - Local `BND_(2,4)` taxonomy labels are computation bookkeeping only; they are not theorem, counterexample, obstruction, or global atlas closure statements.

## Numbering Mapping Candidates
| Candidate | When usable | Mapping | Status |
|---|---|---|---|
| `STD/SOURCE` | Expert uses the source chapter or standard Kharitonov order | `K1->k1`, `K2->k2`, `K3->k3`, `K4->k4` | ACCEPTED for source/local work |
| `K4_ANCHOR` | Expert says `K4` is the vertex whose high-corner `Delta4` vanishes, or gives endpoint pattern `(u1,l2,l3,u4,u5)` | `K4->k2`; `K1,K2,K3` unresolved among `k1,k3,k4` until sign patterns are given | ACCEPTED only as a draft anchored reading |
| `PATTERN_ONLY` | Any future packet quotes expert uppercase labels without a sign table | Replace the label by its endpoint pattern first; then map to local `k_i` by the four formulas above | Recommended default |

## Ambiguity
- Material ambiguity remains: YES.
- Competing readings:
  1. Source/standard reading: uppercase `K_i` is just another name for source `a_i` and local `k_i`; then `K4` is local `k4`, not local `k2`.
  2. Expert/taxonomy reading: uppercase `K4` denotes the high-corner `Delta4`-critical vertex; then it is local `k2`.
- Effect on target:
  - The ambiguity affects local computation routing, especially any instruction that tests "K4 Delta4" or compares a taxonomy row to the accepted high-corner boundary.
  - It does not change the original fifth-order interval-family target, the accepted local vertex definitions, or any existing `k2,Delta4` computation packet.
  - A later proof or verification packet must not cite "K4" without either the sign pattern or this mapping audit.

## Cannot Use
- Do not rewrite local `k4` facts as facts about the expert's `K4` unless the expert's sign pattern is `(l1,l2,u3,u4,l5)`.
- Do not rewrite expert `K4` as local `k2` under the source/standard numbering.
- Do not claim a full mapping for expert `K1,K2,K3` from the current files alone.
- Do not use `k2,Delta4=0` at the all-high alpha point as coverage beyond `alpha`, as a counterexample, or as no-common-`P^5` evidence.
- Do not treat failure of `(s+1)^5` or the rank-114 selector as a target obstruction.
- Do not use closed auxiliary face failures as raw strict-exterior failures without an open-face or priority ledger.

## Recommendation
HUMAN_CLARIFICATION for the complete expert uppercase permutation.

ACCEPT_READING for the following limited draft:
```text
Use local lowercase k1,k2,k3,k4 as authoritative.
If the expert's uppercase K4 is the high-corner/Delta4-critical vertex,
read it as local k2=(u1,l2,l3,u4,u5).
Otherwise, under source/standard Kharitonov numbering, K4 means local k4.
```

Next owner:
- Orchestrator or Regulator, if a dispatch packet must translate expert labels before assigning computation work.
- Computation Auditor, if a later taxonomy batch must replay rows after replacing ambiguous uppercase labels by endpoint patterns.
- Human, if the expert's actual `K1,...,K4` sign table is needed before routing.

DEFINITION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/definition_k4_taxonomy_mapping_1.md
