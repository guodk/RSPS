# Regulator Decision

## Inputs Read
- Problem: `problem_5th_interval_family.md`
- Status: `STATUS.md`
- Failed artifact: `routes/routh_bnd24_mixed_collar_next_shell_batch_after_N31_1.md` as the latest non-terminal Computation Auditor packet; no failed proof artifact was supplied.
- Verification report: NONE. The available packets are Computation Auditor, Sketcher, Source Theorem Scout, Synthesis, and Regulator artifacts, not fresh Verifier reports.
- Review packet: NONE
- Recovery packet: NONE
- Route history: `STATUS.md` active queue plus prior Regulator packets; no separate `route_history.md` was supplied.
- Additional context read: project `memory.md`; `sketch/target_contract.md`; `sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`; `routes/routh_bnd24_mixed_collar_first_shell_certificate_1.md`; `routes/routh_bnd24_mixed_collar_N12_3_80_9_200_certificate_1.md`; `routes/routh_bnd24_mixed_collar_N13_3_80_9_200_certificate_1.md`; `routes/routh_bnd24_mixed_collar_N14_3_80_9_200_certificate_1.md`; `routes/routh_bnd24_mixed_collar_N15_3_80_9_200_certificate_1.md`; `routes/routh_bnd24_mixed_collar_N21_3_80_9_200_certificate_1.md`; `routes/routh_bnd24_mixed_collar_N31_3_80_9_200_certificate_1.md`; `routes/source_theorem_local_papers_segment_spr_synthesis_1.md`; `routes/source_theorem_local_papers_interval_low_order_1.md`; `sketch/local_papers_algorithmic_route_implications_1.md`; `routes/synthesis_local_papers_route_impact_1.md`; `routes/routh_bnd24_next_shell_after_9_200_certificate_1.md`; `routes/routh_bnd24_next_shell_after_23_500_certificate_1.md`.

## Classification
- Primary class: plan-dag
- Tags: finite-case, computation, final-assembly
- One-line blocker: The deterministic mixed-collar current shell `0<=h_j<=9/200`, `max h_j>3/80`, `min h_j<23/1000` is locally closed under the recorded refined first-high/first-low enumeration, but this remains only local `BND_(2,4)` evidence and higher mixed shells plus global atlas obligations remain.

## Current-Shell Decision
For routing purposes, accept rank 130's `PARTIAL_AUDIT` as sufficient local computation evidence to close the deterministic current shell `[3/80,9/200]` under its stated first-high/first-low convention and refined `N31` enumeration.

The word `PARTIAL_AUDIT` should be read as partial relative to the full theorem and full atlas, not as an open checksum inside the current deterministic shell. Rank 130 records:

```text
pending_current_shell_cells: 0 under this enumeration
```

after combining:

```text
N12, N13, N14, N15, N21, N31_low,
N31_neutral_h2, N41, N51,
N23, N24, N25, N32, N34, N35, N42, N43, N45, N52, N53, N54.
```

No immediate Sketcher or Computation Auditor revision of that enumeration is required before continuation. A later canonicalization may split coarse boxes such as `N41` and `N51`, but rank 130 says such children would inherit the same fixed-selector certificate; that is not the smallest active blocker.

This acceptance is only a routing decision from the supplied artifacts. It is not fresh mathematical verification and it is not Verifier acceptance.

## Non-Terminal Remainder
The following remain open and must not be collapsed into current-shell closure:

- Higher mixed-below-alpha `BND_(2,4)` shells above `9/200`, with `min h_j<23/1000` and `max h_j` still below the algebraic all-large boundary.
- The local alpha-exterior part of `BND_(2,4)`, where some `h_j>=alpha`, including any selected Hurwitz-open pieces or emptiness certificates.
- Full top-level `BND_(2,4)` outside the local `r=1/4` five-height chart.
- Residual `INF_(1,1)` outside its local subleaves.
- The other top-level manifest leaves: the remaining `BND` and `INF` leaves, the five `WID` leaves, and the `CORE` leaf.
- Global overlap, selection-priority, checksum, and 46-leaf atlas assembly.
- Final bridge from a completed atlas to the original fifth-order interval-family target using the fixed-supplied-numerator Kharitonov reduction.
- Generator and Verifier readiness for the original target.

## Active Dispatch
- Next action: Continue the productive local computation lane with the smallest next mixed-below-alpha height-shell target above `9/200`.
- Active owner: ComputationAuditor
- File target: `routes/routh_bnd24_mixed_collar_9_200_23_500_batch_1.md`
- Context to pass: `problem_5th_interval_family.md`; `STATUS.md`; `sketch/target_contract.md`; `sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`; all current-shell mixed-collar packets through `routes/routh_bnd24_mixed_collar_next_shell_batch_after_N31_1.md`; `routes/computation_spr5_encoding_1.md`; `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`; `routes/routh_bnd24_next_shell_after_9_200_certificate_1.md`; related-work sidecars listed above.
- Target shell: first test
  ```text
  H=23/1000, G=9/200, E=23/500,
  0 <= h_j <= E,
  some h_p > G,
  some h_q < H,
  selected top-level leaf BND_(2,4).
  ```
  Use the same deterministic convention:
  ```text
  p = first index with h_p > G,
  q = first index with h_q < H.
  ```
  The lower shared face `max h_j<=9/200` belongs to the just-closed current shell, and all-large faces with all `h_j>=H` belong to all-large packets before mixed cells.
- Required evidence: a complete table of deterministic cells for this shell, with each cell marked `certified`, `empty`, `subdivided`, `pending`, or `blocked`; exact selected-leaf placement or selected-intersection witness/emptiness status; four-vertex Hurwitz ledgers; all-frequency `F_SPR5(t)>0` certificates including `t=0` and infinity; exact selector formula and field; overlap-priority ledger; checksum against prior first-shell/current-shell/all-large packets; and a precise next owner if any cell blocks.
- Selector rule: first try fixed `(s+1)^5` with the inherited exact `SPR5` encoding and frequency-slab method. If it fails as a certificate format or exact selector, record the exact blocker before using adaptive selectors or the queued WSPR/segment selector oracle.
- Acceptance condition: A restartable Computation Auditor packet that either closes the declared mixed shell with no pending deterministic cells under a stated enumeration, or returns a smallest exact blocker with active next owner and queued alternates.

## Queued Alternates
| Rank | Branch | Owner | File target | Needed evidence | Why not first |
|------|--------|-------|-------------|-----------------|---------------|
| 2 | WSPR/segment selector oracle for hard `BND_(2,4)` cells | ComputationAuditor | `routes/routh_bnd24_wspr_segment_selector_oracle_1.md` | Candidate exact `P^5` selectors generated from a common WSPR seed or segment-geometric construction, followed by full exact four-vertex `SPR5` replay on the target cell; WSPR-only, edge-only, and pairwise data must be marked non-terminal | Fixed-selector batch certification is still progressing; local-paper hints are selector-generation aids, not proof. |
| 3 | Current-shell enumeration canonical repair | Sketcher, or ComputationAuditor for a mechanical split | `sketch/routh_bnd24_current_shell_refined_enumeration_repair_1.md` | An explicit overlap gap, duplicated ownership, or incompatible checksum in rank 130; if only a finer table is desired, split inherited fixed-selector boxes mechanically | Not first because rank 130 records no pending current-shell cells under the stated refined enumeration. |
| 4 | Next higher mixed shell after `23/500` | ComputationAuditor | `routes/routh_bnd24_mixed_collar_23_500_47_1000_batch_1.md` | Same ledgers as the active batch, with exact endpoint choice and overlap priority against the `9/200` to `23/500` shell | Wait for the smaller shell above `9/200` to close or block. |
| 5 | Local alpha-exterior `BND_(2,4)` plan | Sketcher | `sketch/routh_bnd24_alpha_exterior_plan_1.md` | Canonical selected/empty/certify targets for `some h_j>=alpha`, including Hurwitz-boundary and overlap rules | Below-alpha mixed collar is the nearer residual and has an active computation pattern. |
| 6 | Full `BND_(2,4)` off-chart and remaining 46-leaf atlas | Sketcher, then ComputationAuditor/Synthesis as needed | `sketch/routh_boundary_sector_atlas_assembly_after_mixed_collar_1.md` | Full-chart complement ledger, other-leaf priority, global checksum, and owner-ready computation targets | Too broad until local mixed-below-alpha work either completes or reaches a real planning blocker. |

## Do Not Retry
- Do not send rank 130 back for enumeration revision unless a concrete overlap gap, duplicated ownership, or missing deterministic cell is identified.
- Do not route the current-shell packets to Generator or Verifier for the original theorem.
- Do not call the current shell a full top-level `BND_(2,4)` cover, a 46-leaf atlas, a proof, a counterexample, an obstruction, or branch exhaustion.
- Do not use local papers, segment theorems, WSPR algorithms, pairwise segment data, or low-order interval results as proof of the fifth-order interval target.
- Do not treat fixed-selector failures, negative Bernstein control coefficients, or WSPR-only results as no-common-`P^5` evidence.

## Reusable Work
- Accepted target contract: universal fifth-order interval-family question with one fixed exact `P^5` numerator per interval family.
- Fixed-supplied-numerator Kharitonov bridge remains available only after a supplied exact `P^5` numerator is certified on the four accepted vertices.
- Exact `F_SPR5(t)` encoding, Hurwitz determinant ledgers, endpoint/infinity strictness, and compactified Bernstein methods are reusable.
- Local first mixed shell through `3/80` is closed by `M12` plus the first-shell continuation packet.
- Local current mixed shell through `9/200` is now closed under the refined rank-130 enumeration, after combining ranks `N12`, `N13`, `N14`, `N15`, `N21`, `N31_low`, and the fifteen rank-130 cells.
- Local all-large evidence supplies context through the rational shell `9/200<=h_j<=23/500`; this does not cover mixed cells with `min h_j<23/1000`.
- Related-work sidecars are reusable only as route optimization: segment theorems and WSPR/SPR region methods can generate candidate selectors, but they do not supply a fifth-order interval-family theorem or a four-way common-numerator bridge.

## Route History Update
- 2026-06-04: Regulator classified rank 130 as primary `plan-dag` with `finite-case`, `computation`, and `final-assembly` tags. The rank-130 `PARTIAL_AUDIT` is accepted as local computation evidence closing the deterministic current mixed shell `0<=h_j<=9/200`, `max h_j>3/80`, `min h_j<23/1000`, under the recorded refined first-high/first-low enumeration and overlap convention. This is non-terminal: higher mixed-below-alpha shells, alpha-exterior pieces, off-chart `BND_(2,4)`, other leaves, and final atlas assembly remain. Active dispatch: Computation Auditor to `routes/routh_bnd24_mixed_collar_9_200_23_500_batch_1.md`; queued WSPR/segment selector oracle remains non-terminal and must not be used as proof.

## Orchestrator Notes
Rank 130 should be marked closed only in its declared current-shell sense. The next owner should continue the local atlas rather than revise a non-blocking enumeration. If the active `9/200` to `23/500` mixed shell blocks, the Orchestrator can activate the selector oracle or route the exact blocker to Sketcher/Regulator without losing the current-shell closure.

Queued alternates remain: yes.

REGULATOR_DONE classification=plan-dag active_owner=ComputationAuditor queued=5 target=routes/routh_bnd24_mixed_collar_9_200_23_500_batch_1.md
REGULATOR_DONE output=routes/regulator_after_bnd24_current_shell_batch_1.md
