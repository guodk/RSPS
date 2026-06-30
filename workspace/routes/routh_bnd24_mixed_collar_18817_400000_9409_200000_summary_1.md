# Computation Audit

## Inputs Read
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N12_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N13_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N14_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N15_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N21_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N23_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N24_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N25_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N31_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N32_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N34_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N35_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N41_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N42_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N45_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N51_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N52_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N53_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N54_certificate_1.md`

## Finite Universe
- Parameters: mixed-collar shell `[18817/400000,9409/200000]`, height `H=23/1000`, with the accepted deterministic first-high/first-low overlap convention.
- Constraints: local checksum summary for the 20 expected single-cell certificates only.
- Expected cells: `N12, N13, N14, N15, N21, N23, N24, N25, N31, N32, N34, N35, N41, N42, N43, N45, N51, N52, N53, N54`.
- Boundary cases: closed-cell overlap faces are treated only under the accepted deterministic first-high/first-low convention recorded in the input certificates. This summary does not create a new boundary convention and does not certify any unlisted cell.

## Exhaustiveness
- Argument: the 20 input paths all exist. The exposed cell labels, using the variants `rank_*_cell`, `local_packet_cell`, `cell label`, and `newly_certified_cells`, match exactly the expected set:
  `N12, N13, N14, N15, N21, N23, N24, N25, N31, N32, N34, N35, N41, N42, N43, N45, N51, N52, N53, N54`.
- Symmetry or quotient reductions: NONE used in this summary. The check is a direct file-by-file checksum over the listed artifacts.
- Missing cases: NONE relative to the listed 20-cell local checksum universe.
- Extra cases: NONE in the exposed single-cell labels of the listed artifacts.
- Duplicates: NONE in the exposed single-cell labels of the listed artifacts.

## Evidence
- Scripts/tables: no new computation script was used. I checked the listed files locally with file existence checks, field scans for `PASS_AUDIT`, cell-label fields, selector fields, rank-106/subdivision fields, and direct reads of variant checksum blocks.
- Representative checks:
  - Every listed artifact has recommendation/status `PASS_AUDIT`.
  - Every listed artifact states local/non-terminal status and limits itself to its declared single cell.
  - Every listed artifact uses selector `(s+1)^5`.
  - The rank-106 all-large selector is not used where exposed by a numeric field, including variants such as `rank_106_all_large_selector_used: 0` and `rank_106_selector_used: 0`; otherwise the prose says the rank-106 selector was not used or not needed.
  - Exact subdivision is not used where exposed by a numeric field, including `exact_subdivision_used: 0`; otherwise the prose says subdivision was not used/not needed, or in `N52` records `subdivision used: NONE`.
  - The numeric packet counters for `selected_BND24_subdivided_cells`, `pending_or_blocked_cells_in_this_packet`, `fixed_selector_blockers`, and `adaptive_selector_count` are zero where exposed. For formatting variants without the full numeric counter table, the certificate text is unambiguous: the fixed selector passed, no adaptive or obstruction evidence is used, and no subdivision is recorded.
- Reproducibility notes: this is a local text audit of the listed certificate artifacts in `/home/gdk/guodk/RSPR/workspace`. It is not a black-box proof substitute and does not independently verify the mathematical proof obligations inside the certificates.

## Conclusion Mapping
- Computation result: `BND24_MIXED_COLLAR_18817_400000_9409_200000_20_CELL_LOCAL_SUMMARY_PASS`.
- Mathematical claim supported: local/non-terminal checksum closure for exactly the 20 listed mixed-collar single-cell artifacts, under the accepted deterministic first-high/first-low overlap convention, with selector `(s+1)^5` and no rank-106/subdivision/adaptive fallback used in the recorded certificate data.
- Remaining proof obligations: all claims outside this 20-cell local checksum summary remain open. In particular, this summary does not claim a full top-level `BND_(2,4)` cover, a 46-leaf atlas cover, an original theorem proof, a counterexample, an obstruction, or branch exhaustion.

## Recommendation
PASS_AUDIT for this local/non-terminal 20-cell checksum summary only.

BND24_MIXED_COLLAR_18817_400000_9409_200000_20_CELL_LOCAL_SUMMARY_PASS
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_summary_1.md
