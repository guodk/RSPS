# K4 Boundary-Only Route Update

Classification: orchestrator-recovery-note.

This note records routing state only. It is not a proof, not a
counterexample, not a verifier packet, and not a replacement for any
specialist-owned artifact.

## Trigger

The human supplied the refined observation that, among the four vertices,
one vertex denoted `K4` in the expert discussion is special: `K1`, `K2`, and
`K3` have appeared as structural cutpoint or first-failure witnesses in some
boxes, while the special `K4` appears only as boundary active. The same
phenomenon was reported from two unrelated experimental lanes:

- a `T1.5.B` lane choosing `K4` as a baseline because it is most constrained
  at the tail;
- a `T4` active-classification lane where `K4` never cuts and appears only
  on the boundary.

## Current Reading Risk

The workspace accepted Kharitonov notation uses lowercase vertices

```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Several current local boundary packets record the all-high Hurwitz boundary
as `k2,Delta4=0`, not lowercase `k4`. Therefore the expert's uppercase `K4`
may be a taxonomy label that maps to local `k2`, or it may use a different
vertex ordering. This mapping must be fixed before any lemma, plan, or proof
uses the observation.

## Source-Theorem Status

The local-paper review found no direct theorem in `papers/` stating that the
fifth-order interval-family problem needs only three Kharitonov vertices, or
that one Kharitonov vertex is always boundary-only. Existing source material
supports only:

- fixed-numerator interval checking by the four Kharitonov vertices;
- low-order interval SPR existence through order four;
- arbitrary-order two-polynomial segment synthesis.

Thus the human observation is a candidate local bridge lemma, not a citable
external theorem.

## Active Specialist Dispatch

Three sidecar audits were dispatched on 2026-06-05:

| Owner | Target artifact | Purpose |
|---|---|---|
| Definition Auditor | `routes/definition_k4_taxonomy_mapping_1.md` | Map expert uppercase `K1,...,K4` to accepted lowercase `k1,...,k4`; define structural cutpoint and boundary active without strengthening the target. |
| Computation Auditor | `routes/computation_k4_boundary_active_audit_1.md` | Audit existing `T4`, rank-353, active-row, and first-blocker evidence for the boundary-only phenomenon. |
| Counterexample Hunter | `routes/counterexample_k4_interior_active_probe_1.md` | Search existing logs/routes for contrary evidence where the special vertex acts as an interior structural witness. |

## Non-Use Rules Until Audited

- Do not write "only three Kharitonov vertices need to be checked" as a
  target-level statement.
- Do not identify expert `K4` with lowercase `k4` unless the Definition
  Auditor records that mapping.
- Do not treat first-failure rows or fixed-selector failures as no-common
  `P^5` evidence.
- Do not use boundary-active evidence to bypass the fixed-`b` four-vertex
  interval reduction required for final assembly.

## Candidate Bridge Shape

If the audits support the observation, the next specialist route should be a
Sketcher plan for a local bridge with the following informal shape:

1. accepted mapping between expert taxonomy vertices and workspace
   Kharitonov vertices;
2. definition of interior structural cutpoint versus boundary active;
3. computation-backed lemma that the special vertex contributes only boundary
   ownership in the relevant local atlas lane;
4. assembly rule saying that interior selector or active-row search may be
   organized around the remaining structural candidates, while final
   four-vertex SPR/Hurwitz obligations remain unchanged.

Recommended next owner after the three sidecars: Regulator if the sidecar
results conflict or mix definition and computation blockers; otherwise
Sketcher for a narrow `k4_boundary_only_bridge_plan`.
