# Kstar Anonymous Special Vertex Plan

## Scope

This is a minimal restartable Sketcher route plan. It responds to the human
clarification that the expert's `k4` is not necessarily local lowercase `k4`;
it means one of the four Kharitonov vertices.

Use the anonymous symbol `K_*` for the special vertex until an endpoint pattern
or a Computation Auditor ledger identifies it.

This packet is not proof text, not a counterexample, not a Verifier packet, and
not a theorem.

## Fixed Target Obligation

The accepted local vertices remain:

```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

The final fixed-`b` SPR/Hurwitz obligation remains a four-vertex obligation.
No route step may end with a three-vertex reduction.

## Route Hypothesis

Working hypothesis only:

```text
There may be one anonymous special vertex K_* in {k1,k2,k3,k4}
whose recorded role in a declared local audit scope is boundary-only.
```

This is not currently a theorem. Current evidence does not prove that exactly
one such vertex exists, that it is globally boundary-only, or that it can be
removed from any final check.

## Candidate Compatibility Table

| Candidate for `K_*` | Compatibility with current evidence | Conflict / pressure | Current route status |
|---|---|---|---|
| `k1` | Possible only if "boundary-only" is given a narrow meaning excluding known `k1` rows. | Existing audits record `k1` in structural or first-failure roles such as `S_15` and fixed-selector/diagnostic failures. | Formally open, but currently pressured. |
| `k2` | Endpoint-compatible if the special vertex means the high-corner `Delta4` pattern `(u1,l2,l3,u4,u5)`. | Existing local `k2` evidence includes `S_23`, `k2,Delta4`, first-blocker, selector-failure, and strict interior-witness pressure. | Endpoint-plausible, but boundary-only-conflicted unless notions differ. |
| `k3` | Possible only if known `k3` diagnostic rows are outside the intended meaning of active/special. | Existing evidence includes `k3` first-failure or selector-refutation rows. | Formally open, but currently pressured. |
| `k4` | Best scoped fit in current lowercase evidence: seen as ordinary four-vertex check or boundary bookkeeping, with no accepted raw active-row/first-failure witness found in the audited scope. | There are low-confidence heuristic one-pole stress hits involving `k4`; these are not accepted active-row evidence but need audit before dismissal. | Tentative best fit, not uniquely identified and not theorem-level. |

## Next Computation Auditor Task

Next owner: `ComputationAuditor`.

Suggested artifact:

```text
routes/computation_kstar_candidate_boundary_only_audit_1.md
```

Minimal task:

```text
Audit all four candidates k1,k2,k3,k4 in one declared finite evidence universe.
For each candidate, classify it as compatible, conflicted, or insufficient
evidence for the boundary-only K_* role; or report that current evidence cannot
uniquely identify K_*.
```

Required ledger items:

- finite universe of files/rows/lanes/ranks/leaves covered;
- endpoint pattern for each candidate;
- accepted exact appearances by category: boundary bookkeeping, ordinary
  four-vertex check, active row, structural row, first-failure witness,
  selector first-blocker, strict interior witness, heuristic stress hit;
- explicit separation of endpoint compatibility from boundary-only behavior;
- explicit audit of the `k4` heuristic stress hits before treating `k4` as the
  best fit;
- final statement preserving all four fixed-`b` Kharitonov SPR/Hurwitz checks.

## Forbidden Language

Do not say:

- only three Kharitonov vertices need to be checked;
- `K_*` is proved to exist or be unique;
- local `k4` is definitely the special vertex;
- local `k2` is definitely the special vertex;
- the original target is proved, disproved, obstructed, or settled;
- a no-common-`P^5` certificate has been found.

## Restart Summary

Use `K_*` as an anonymous special vertex among `k1,k2,k3,k4`. Current scoped
evidence tentatively favors local `k4`, but `k2` remains endpoint-plausible and
`k1/k3` remain formal candidates until audited. The next smallest step is a
Computation Auditor four-candidate boundary-only ledger.

SKETCH_COMPLETE
Lemmas: 0 theorem lemmas; 1 restartable route hypothesis.
DAG: anonymous `K_*` clarification -> four-candidate Computation Auditor audit
-> Regulator decision -> no current Generator/Verifier handoff.
