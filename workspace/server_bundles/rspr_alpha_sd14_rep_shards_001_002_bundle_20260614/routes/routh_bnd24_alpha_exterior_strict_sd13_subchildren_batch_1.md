# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `memory.md` in `/home/gdk/guodk/RSPR/workspace` was checked and was absent.
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd12_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd11_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_sd10_subchildren_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 2323742 rank-379 representative strict SD13 restartable children recorded in `routes/routh_bnd24_alpha_exterior_strict_sd12_subchildren_batch_1.md` with aggregate digest `9ebf6b7fe7fa12190e87953baa44843a0038ba2158b1d3caa9943c2d2733c495`.
- Computation artifacts: the route packets above and the non-persistent exact rational interval row replay described here.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_sd13_subchildren_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, existing route packet, or non-assigned sidecar output was edited. This packet is local, non-terminal computation evidence only.

Source checksums and input-block checksum used in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
ABSENT  memory.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
f6bc751a52e309159d685ac2481f7d2262d81d9d8c95b1448a88093c0f0908cc  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
restart_block_sha256=9ebf6b7fe7fa12190e87953baa44843a0038ba2158b1d3caa9943c2d2733c495  routes/routh_bnd24_alpha_exterior_strict_sd12_subchildren_batch_1.md
3cb735ac4d087b7e194699413cec0cd8288029ab88a44e947d649c5c7b23cf68  routes/routh_bnd24_alpha_exterior_strict_sd11_subchildren_batch_1.md
da772883e515dab1732471e6a2d668fd0396e836012022d4d4d5e061b101733e  routes/routh_bnd24_alpha_exterior_strict_sd10_subchildren_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
```

## Finite Universe
- Parameters:
  ```text
  rank_or_sidecar = 381
  input_source_rank = 379
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD13 restartable children:
  ```text
  input_sd13_children_expected: 2323742
  input_sd13_children_reconstructed: 2323742
  input_sd13_aggregate_digest_sha256: 9ebf6b7fe7fa12190e87953baa44843a0038ba2158b1d3caa9943c2d2733c495
  input_sd13_digest_status: matched_rank379_before_outcome_counting
  input_digest_convention: full newline-terminated restart lines, including q-interval fields
  ```
- Input family distribution:
  ```text
  AX_1: 414
  AX_12: 27664
  AX_123: 52608
  AX_1234: 2243056
  ```
- Raw SD13 strict-coordinate semantics:
  ```text
  q_j=(h_j-alpha)/(U_j-alpha)
  each SD13 line supplies exact closed dyadic q-intervals for the strict coordinates
  SD split faces are assigned to the lower child
  Lo_j: 0 <= h_j <= H for coordinates not listed with q-intervals
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates
  coordinate-5 strict children in this batch: 0
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD internal split faces are assigned to the lower child.
  - Complement band faces retain the prior closed-face priority convention.

## Exhaustiveness
- Argument:
  1. The SD13 restart block in the rank-379 packet was reconstructed exactly before outcome counting.
  2. The reconstructed count was `2323742` and the SHA-256 digest was `9ebf6b7fe7fa12190e87953baa44843a0038ba2158b1d3caa9943c2d2733c495`, matching the declared digest.
  3. Each reconstructed parent line was processed once in the original order during the completed exact-row replay.
  4. The directed row order was `S_23`, then coordinate-5 `S_15` when applicable, then `k2,Delta4` Hurwitz emptiness.
  5. No coordinate-5 strict child occurred, so the `S_15` branch had zero applicable cases.
  6. No adaptive selector, LP selector, all-frequency certificate, or open-face certificate was accepted.
  7. Every row not emptied by an accepted exact interval certificate was split into finitely many SD14 restartable children by halving every strict q-interval.
- Symmetry or quotient reductions: none introduced in this computation. The input representatives are used exactly as declared by the rank-379 packet.
- Missing cases: NONE for the declared SD13 batch. This does not close any global atlas or prove a theorem.

## Evidence
### Exact Method
```text
S_23_row_policy: attempted first
S_23_formula: 2515/32 + 25/2*h5 - 625/8*h4 - 259/4*h3 - 175/2*h2 - 195/4*h1 - 2*h3^2 + 25/2*h2*h3 + 2*h1*h5 - 25*h1*h4 - 15*h1*h3 - 14*h1*h2 - 25/2*h1^2 + 2*h1*h2*h3 - 2*h1^2*h4
S_23_exact_row_support: 15
S_23_floating_candidates_checked_exactly: 0
S_23_exact_interval_upper_selected_empty: 0
S_23_exact_candidate_rejects: 0
S_15_coordinate5_applicable: 0
k2_Delta4_row_policy: attempted after S_23 and S_15
k2_Delta4_exact_row_support: 36
k2_Delta4_floating_candidates_checked_exactly: 209834
k2_Delta4_exact_interval_upper_Hurwitz_empty: 209834
k2_Delta4_exact_candidate_rejects: 0
```

Floating interval arithmetic was used only as a candidate filter. Every selected-empty or Hurwitz-empty line counted below was accepted only after exact rational interval-upper replay returned a nonpositive upper bound. A line not accepted by exact replay was not counted as empty; it was subdivided.

No selector, adaptive LP, all-frequency, or open-face certificate is used. Every non-empty outcome below is only a restartable subdivision.

### Restartable SD14 Subdivision Rule
For every `status=subdivided` SD13 parent, the canonical SD14 children are reconstructed by halving every strict-coordinate q-interval in coordinate order. If

```text
h_j:q=[a,b]
```

appears in the parent and the current SD13 coordinate code is `h_jC`, then the two child pieces are

```text
h_jC0 with h_j:q=[a,(a+b)/2]
h_jC1 with h_j:q=[(a+b)/2,b]
```

For a parent with strict coordinates `(j_1,...,j_m)`, the child order is lexicographic over bits in that coordinate order, with the last coordinate varying fastest. The expanded child-line convention is full newline-terminated data:

```text
<parent_id>__SD14__<h_j child codes in coordinate order> | <h_j:q=[...]>; ...
```

A direct line-by-line expansion was attempted only inside the assigned output artifact, but the filesystem quota rejected the write at 528 MiB. The complete SD14 restart list is therefore recorded here by this canonical reconstruction rule plus the aggregate digest below; no large scratch file or sidecar was created.

Representative lines:

```text
first_input_sd13_line: AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h4N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h4N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h4N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h4N00000000000__SD13__h1N000000000000_h2N000000000000_h3N000000000000_h4N000000000000 | h1:q=[0,1/8192]; h2:q=[0,1/8192]; h3:q=[0,1/8192]; h4:q=[0,1/8192]
last_input_sd13_line: AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000110__SD8__h1N0001100__SD9__h1N00011001__SD10__h1N000110011__SD11__h1N0001100111__SD12__h1N00011001110__SD13__h1N000110011101 | h1:q=[413/8192,207/4096]
first_new_sd14_line: AX_1234__StrictStrictStrictStrictLo__SD1__h1N_h2N_h3N_h4N__SD2__h1N0_h2N0_h3N0_h4N0__SD3__h1N00_h2N00_h3N00_h4N00__SD4__h1N000_h2N000_h3N000_h4N000__SD5__h1N0000_h2N0000_h3N0000_h4N0000__SD6__h1N00000_h2N00000_h3N00000_h4N00000__SD7__h1N000000_h2N000000_h3N000000_h4N000000__SD8__h1N0000000_h2N0000000_h3N0000000_h4N0000000__SD9__h1N00000000_h2N00000000_h3N00000000_h4N00000000__SD10__h1N000000000_h2N000000000_h3N000000000_h4N000000000__SD11__h1N0000000000_h2N0000000000_h3N0000000000_h4N0000000000__SD12__h1N00000000000_h2N00000000000_h3N00000000000_h4N00000000000__SD13__h1N000000000000_h2N000000000000_h3N000000000000_h4N000000000000__SD14__h1N0000000000000_h2N0000000000000_h3N0000000000000_h4N0000000000000 | h1:q=[0,1/16384]; h2:q=[0,1/16384]; h3:q=[0,1/16384]; h4:q=[0,1/16384]
last_new_sd14_line: AX_1__StrictLoLoLoLo__SD1__h1N__SD2__h1N0__SD3__h1N00__SD4__h1N000__SD5__h1N0001__SD6__h1N00011__SD7__h1N000110__SD8__h1N0001100__SD9__h1N00011001__SD10__h1N000110011__SD11__h1N0001100111__SD12__h1N00011001110__SD13__h1N000110011100__SD14__h1N0001100111001 | h1:q=[825/16384,413/8192]
```

### Local Outcome Digests
Canonical status-table rows have schema

```text
<parent_id> | status=<S_23_selected_empty|Hurwitz_empty|subdivided> | cert=<certificate_id> | children=<count>
```

Their newline-terminated checksums are:

```text
status_table_digest_sha256: 6db281bf888c6a01db39c9bafeb23c0bac184abfaed6d4ca4adf6d1f78159224
empty_status_digest_sha256: 452f5fbb1992d555ecdbf45e3a47c87f504816d2f594e87b9ab88a2fa63e7633
subdivided_status_digest_sha256: f49d0bbf73f24373a577f8896093a921f30da3f54ea101f4d822f975a330d108
aggregate_new_SD14_digest_sha256: 9239ac67fe77c879309d937b946548d8f76eddeca0bc5f0406b736f2dd97eb81
```

Empty family distribution:

```text
  AX_1: 1
  AX_12: 116
  AX_1234: 209717
```

Subdivided family distribution:

```text
  AX_1: 413
  AX_12: 27548
  AX_123: 52608
  AX_1234: 2033339
```

New SD14 family distribution:

```text
  AX_1: 826
  AX_12: 110192
  AX_123: 420864
  AX_1234: 32533424
```

### Machine-Readable Counts
```text
packet_id: routh_bnd24_alpha_exterior_strict_sd13_subchildren_batch_1
rank_or_sidecar: 381
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 379
input_sd13_children_expected: 2323742
input_sd13_children_processed: 2323742
input_sd13_aggregate_digest_sha256: 9ebf6b7fe7fa12190e87953baa44843a0038ba2158b1d3caa9943c2d2733c495
input_digest_confirmed_before_outcome_counting: 1
processed: 2323742
S_23_selected_empty: 0
S_23_selected_empty_children: 0
S_15_applicable: 0
S_15_applicable_children: 0
S_15_selected_empty: 0
S_15_selected_empty_children: 0
Hurwitz_empty: 209834
Hurwitz_empty_children: 209834
selector_certified: 0
selector_certified_children: 0
open_face_certified: 0
open_face_certified_children: 0
subdivided: 2113908
subdivided_children: 2113908
still_pending: 0
declared_sd13_children_still_pending: 0
new_SD14_children_expected: 33065306
new_SD14_children_pending: 33065306
new_sd14_children_expected: 33065306
new_sd14_children_pending: 33065306
aggregate_new_SD14_digest_sha256: 9239ac67fe77c879309d937b946548d8f76eddeca0bc5f0406b736f2dd97eb81
new_sd14_aggregate_digest_sha256: 9239ac67fe77c879309d937b946548d8f76eddeca0bc5f0406b736f2dd97eb81
selector_replay_status: no_accepted_selector_certificate
adaptive_selector_status: not_used_without_fully_replayable_certificate
open_face_shape_C_status: no_accepted_shape_C_certificate
status_table_digest_sha256: 6db281bf888c6a01db39c9bafeb23c0bac184abfaed6d4ca4adf6d1f78159224
empty_status_digest_sha256: 452f5fbb1992d555ecdbf45e3a47c87f504816d2f594e87b9ab88a2fa63e7633
subdivided_status_digest_sha256: f49d0bbf73f24373a577f8896093a921f30da3f54ea101f4d822f975a330d108
full_expanded_sd14_child_block_materialized: 0
full_expanded_sd14_child_block_materialization_blocker: filesystem_quota_at_528MiB
local_alpha_exterior_status: open
full_top_level_BND24_status: open
```

## Conclusion Mapping
- Computation result: PASS_AUDIT for this declared rank-379 SD13 batch as local computation evidence. The input digest was confirmed before outcome counting. Exactly `209834` SD13 parents were emptied by exact `k2,Delta4` interval replay, and exactly `2113908` SD13 parents were replaced by `33065306` canonical restartable SD14 child lines with aggregate digest `9239ac67fe77c879309d937b946548d8f76eddeca0bc5f0406b736f2dd97eb81`.
- Mathematical claim supported: under the local strict alpha-exterior setup and accepted encoding conventions, every declared SD13 child in this batch is either locally Hurwitz-empty by the recorded exact interval row or has been replaced by the recorded finite SD14 restart list. This supports only the local restart step for this batch.
- Remaining proof obligations: all newly declared SD14 children remain pending for later local computation or proof routing. This packet does not assert global `BND_(2,4)`, a theorem, a counterexample, an obstruction, 46-leaf atlas closure, or branch exhaustion.

## Recommendation
PASS_AUDIT for the declared rank-379 2323742 SD13 child batch only: every declared SD13 child was Hurwitz empty or replaced by a finite restartable SD14 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_sd13_subchildren_batch_1.md
