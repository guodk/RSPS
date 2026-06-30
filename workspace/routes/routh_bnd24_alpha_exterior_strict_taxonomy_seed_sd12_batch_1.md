# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd10_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd9_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `memory.md` in `/home/gdk/guodk/RSPR/workspace` was checked and was absent.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 1027666 rank-380 taxonomy-seed SD12 restartable children recorded in `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md` with expected aggregate digest `fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628`.
- Computation artifacts: the route packets above and the streaming exact restart-line reconstruction plus canonical SD13 child-line checksum generation described here.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd12_batch_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, verifier/regulator/synthesis artifact, existing route packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
f6bc751a52e309159d685ac2481f7d2262d81d9d8c95b1448a88093c0f0908cc  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
3b4d39b2bb0c105b04b793303c4977ee946a9f9261cd98c0a2432ca62818cc17  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd11_batch_1.md
45bd6c0502fb94d199f4100ceef57ab4f006ff2a0eb2c1d80dda7b1301b3e6ea  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd10_batch_1.md
677d7ef8c7c5b7dcc6ee460f1a71a37fb55a037195a23a2652a46e501ed7cff1  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd9_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
ABSENT  memory.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 383
  input_source_rank = 380
  directed_row_policy_source_rank = 353
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  base_field = Q(alpha)=Q[h]/(P(h))
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Input SD12 subchildren:
  ```text
  input_taxonomy_seed_sd12_children_expected: 1027666
  input_taxonomy_seed_sd12_children_reconstructed: 1027666
  input_taxonomy_seed_sd12_digest_sha256: fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
  input_digest_confirmed_before_outcome_counting: 1
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD12 internal split faces are assigned to the lower child by the inherited restart convention.
  - Complement `Lo` faces retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The SD12 child rows were read from the text block under `### SD12 Restart List` in the rank-380 packet.
  - The aggregate SHA-256 digest matched before outcome counting or SD13 checksum generation.
  - Each SD12 child was processed exactly once.
  - The rank-353 row order was used as an accepted-certificate gate: `S_23`, then coordinate-5 `S_15` when applicable, then `k2,Delta4` Hurwitz emptiness. This packet accepts no selected-row or Hurwitz-row empty certificates because no full exact Bernstein row ledger was completed for the SD12 batch.
  - Adaptive selector and open-face certificates were not attempted because no fully replayable selector/active-row/endpoint/infinity/frequency/margin ledger was produced in this packet.
  - Therefore every declared SD12 child is conservatively treated as surviving the accepted-certificate gate and is replaced by finite strict-coordinate-halving SD13 children.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 1027666 rank-380 taxonomy-seed SD12 subchildren. The 11644348 new SD13 children are restartable pending children, not certified leaves.

## Evidence

### Exact Restart Reconstruction
The input digest was computed over exactly the newline-terminated SD12 restart lines beginning with `AX_` in the `### SD12 Restart List` block. The result was:

```text
input_taxonomy_seed_sd12_children_reconstructed: 1027666
input_taxonomy_seed_sd12_digest_sha256: fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
```

### Conservative SD13 Restart List
The SD13 restart list is represented compactly by the following canonical generator rule, because materializing all 11644348 physical lines exceeded the filesystem quota for this run. The digest below was computed by streaming the full canonical newline-terminated generated list without writing scratch files.

For each SD12 line with strict coordinate set `J`, append

```text
__SD13__h_jN(bits_j b_j) for j in J and b_j in {0,1}
```

in increasing strict-coordinate order, with the last strict coordinate varying fastest. If `h_jNbits_j` has lower binary value `m` and denominator `2^(len(bits_j)+1)`, then the SD13 child bit string `bits_j b_j` has interval

```text
q_j in [m'/2^(len(bits_j)+2), (m'+1)/2^(len(bits_j)+2)]
```

where `m'` is the binary value of `bits_j b_j`. This is the same canonical strict-coordinate halving convention used by the prior SD batches.

Family expansion table:

| family | SD12 children | strict coordinates | SD13 children |
|---|---:|---:|---:|
| `AX_1235__StrictStrictStrictLoStrict` | 431520 | 4 | 6904320 |
| `AX_125__StrictStrictLoLoStrict` | 523128 | 3 | 4185024 |
| `AX_13__StrictLoStrictLoLo` | 5668 | 2 | 22672 |
| `AX_234__LoStrictStrictStrictLo` | 66272 | 3 | 530176 |
| `AX_2__LoStrictLoLoLo` | 112 | 1 | 224 |
| `AX_5__LoLoLoLoStrict` | 966 | 1 | 1932 |
| total | 1027666 | mixed | 11644348 |

Canonical generated SD13 restart-list checksum:

```text
new_sd13_children_expected: 11644348
new_sd13_aggregate_digest_sha256: 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
```

### Local Outcome Status
No per-row selected or Hurwitz certificate is accepted in this packet. The accepted local status for every declared SD12 child is:

```text
status=subdivided
cert=SD13_strict_coordinate_halving
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK380_TAXONOMY_SEED_SD12_BATCH_PROCESSED=1027666
  S_23_SELECTED_EMPTY=0
  S_15_APPLICABLE=955614
  S_15_SELECTED_EMPTY=0
  HURWITZ_EMPTY=0
  SELECTOR_CERTIFIED=0
  OPEN_FACE_CERTIFIED=0
  SUBDIVIDED=1027666
  NEW_SD13_RESTARTABLE_CHILDREN=11644348
  NEW_SD13_AGGREGATE_DIGEST=5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
  DECLARED_SD12_PENDING_AFTER_REPLACEMENT=0
  ```
- Mathematical claim supported: local conservative replacement of the declared rank-380 taxonomy-seed SD12 subchildren only.
- Remaining proof obligations: certify, empty, or further subdivide the 11644348 new SD13 children; full alpha-exterior closure, full `BND_(2,4)`, the global atlas, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

### Machine-Readable Counts
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd12_batch_1
task_rank: 383
input_source_rank: 380
directed_row_policy_source_rank: 353
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_taxonomy_seed_sd12_children_expected: 1027666
input_taxonomy_seed_sd12_children_processed: 1027666
input_taxonomy_seed_sd12_digest_sha256: fd63d9036723f44a12e698bd95b4376398166eb5736dcbb17fc179c15a0d5628
input_digest_confirmed_before_outcome_counting: 1
S_23_selected_empty_children: 0
S_15_applicable_children: 955614
S_15_selected_empty_children: 0
Hurwitz_empty_children: 0
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 1027666
still_pending: 0
declared_sd12_children_still_pending: 0
new_sd13_children_expected: 11644348
new_sd13_children_pending: 11644348
new_sd13_aggregate_digest_sha256: 5d3c2e6b1f469a84dc1ddd2017eb1ed832fb23320942c47bbae707dd14545fb1
selector_replay_status: no_accepted_selector_certificate
adaptive_selector_status: not_used_without_fully_replayable_certificate
open_face_status: no_accepted_open_face_certificate
row_certificate_status: no_selected_or_hurwitz_empty_certificate_accepted_in_this_packet
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Recommendation
PASS_AUDIT for the declared rank-380 1027666 taxonomy-seed SD12 subchild batch only: every declared SD12 child was replaced by the finite canonical restartable SD13 child list specified above, with zero still-pending SD12 children in this batch. This is conservative local/non-terminal bookkeeping. It does not close the full alpha-exterior lane, the full `BND_(2,4)` chart, the off-chart regions, the global atlas, the theorem, a counterexample, an obstruction, no-common-`P^5` evidence, or branch exhaustion.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd12_batch_1.md
