# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_manifest_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd11_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd10_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/computation_spr5_encoding_1.md`
- `memory.md` in `/home/gdk/guodk/RSPR/workspace` was checked and was absent.
- `/home/gdk/guodk/project/InformalProver/memory.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly rank-387 shard 3 of the second taxonomy seed SD12 stream: global lines `2000001-2134988`.
- Computation artifacts: the rank-387 SD12 shard manifest, the rank-384 compact SD12 survivor ledger in `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd11_batch_1.md`, the rank-373 `Pxx` parent definitions, the rank-376 `R` rows, and the streaming exact replay summarized below.
- Output file: `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_3_batch_1.md`

No subagents were spawned or resumed. No `proof.tex`, `STATUS.md`, problem file, sketch artifact, existing route packet, verifier packet, regulator packet, synthesis packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
f006afbc9d57d599a917da1c5b7ef281cee70d027703179b1df2568221aea5f9  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
be2ed73b04e21fabbdde3f208848986f8567d9047db2a182938155e3cbc447a0  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_manifest_1.md
bbd3a7d9a32f3f8601b691f9923b5df6b36907f4d5bd61bd93860621c7b0405b  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd11_batch_1.md
366e439d1beadc5cfcec9ccf6d09008c81fde2bd9de0e337f7cd7bdd116eec81  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd10_batch_1.md
9231f71d1261c5f69f1a27dc0681ff638e4cc716a1bf980c3f86d12c99dbea44  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd8_batch_1.md
23ae986cea71d6aa791a35083b9efb863d8b777902dd767bbed56376a7888009  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd7_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
ABSENT  memory.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 390
  assigned_source_rank = 387
  source_packet_rank = 384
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
- Assigned shard:
  ```text
  global_line_start = 2000001
  global_line_end = 2134988
  input_count = 134988
  shard_digest_expected_sha256 = 1bf0aacef1666e72862262cacdabcccc396271760f94a97be35ab735c8e5e004
  shard_digest_observed_sha256 = 1bf0aacef1666e72862262cacdabcccc396271760f94a97be35ab735c8e5e004
  shard_digest_status = matched
  ```
- Aggregate stream:
  ```text
  aggregate_source = rank-384 compact SD12 survivor ledger via rank-387 manifest convention
  compact_sd12_survivor_ledger_rows = 13937
  compact_sd12_survivor_ledger_digest_expected_sha256 = bb90259b001443f9d035ef5642065320b8d855fab8e266a9e987a1cb7f459edc
  compact_sd12_survivor_ledger_digest_observed_sha256 = bb90259b001443f9d035ef5642065320b8d855fab8e266a9e987a1cb7f459edc
  aggregate_sd12_count_observed = 2134988
  aggregate_sd12_digest_expected_sha256 = 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
  aggregate_sd12_digest_observed_sha256 = 5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424
  aggregate_digest_status = matched
  ```
- Raw SD12 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  h_jNbits means q_j in [n/2^(len(bits)+1),(n+1)/2^(len(bits)+1)],
  where n is the binary value of bits.
  Lo_j: 0 <= h_j <= H
  Mid_j: H <= h_j <= G
  Hi0_j: G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD12 internal midpoint faces are assigned to the lower new SD13 child.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier closed-face priority convention.

## Exhaustiveness
- Argument:
  - The rank-384 compact SD12 survivor ledger was parsed in file order.
  - Its compact digest matched before stream expansion.
  - The referenced rank-373 `Pxx` parent definitions and rank-376 `R` rows were used to reconstruct canonical SD12 child lines.
  - The full aggregate SD12 stream was replayed and hashed before outcome use; its count and digest matched the rank-387 manifest.
  - The assigned shard was exactly the inclusive line range `2000001-2134988`; its count, first line, last line, family counts, and digest matched the manifest.
  - Each assigned shard child was processed once by the directed row certificate gate: first `S_23`, then coordinate-5 `S_15` where the fifth coordinate was strict, then `k2,Delta4`.
  - An empty certificate was accepted only after an exact rational interval upper bound on the expanded sparse row polynomial was nonpositive on the closed SD12 box.
  - Floating interval screening was used only to avoid unnecessary exact arithmetic; it is not a certificate. The only accepted non-subdivision rows were the 23060 children whose exact `k2,Delta4` upper bound was nonpositive.
  - No adaptive selector or open-face certificate was accepted, because no fully replayable selector, active-row, endpoint, infinity, frequency, margin, or open-face ledger was produced in this packet.
  - Every assigned SD12 child not emptied by the accepted directed row gate was replaced by finite canonical SD13 strict-coordinate halving children.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for this assigned shard. All 134988 assigned SD12 children are either Hurwitz empty or replaced by restartable SD13 children; zero assigned SD12 children remain pending.

## Evidence

### Shard Replay
The canonical line hash convention is SHA-256 over each complete child line, including `q` fields, followed by one newline byte. The assigned shard replay gave:

```text
first_line:
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100011__SD11__h2N0000000000_h4N0000011100_h5N0001000110__SD12__h2N00000000000_h4N00000111000_h5N00010001100 | h2:q=[0,1/4096]; h4:q=[7/512,57/4096]; h5:q=[35/1024,141/4096]

last_line:
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000__SD5__h3N0000__SD6__h3N00000__SD7__h3N000001__SD8__h3N0000011__SD9__h3N00000111__SD10__h3N000001110__SD11__h3N0000011101__SD12__h3N00000111011 | h3:q=[59/4096,15/1024]
```

Family counts:

```text
AX_245__LoStrictMidStrictStrict: 56384
AX_134__StrictMidStrictStrictLo: 56960
AX_24__LoStrictHi0StrictLo: 3600
AX_35__MidLoStrictLoStrict: 17984
AX_3__LoMidStrictLoHi0: 60
```

Processed global ranges:

| start | end | family |
|---:|---:|---|
| 2000001 | 2056384 | `AX_245__LoStrictMidStrictStrict` |
| 2056385 | 2113344 | `AX_134__StrictMidStrictStrictLo` |
| 2113345 | 2116944 | `AX_24__LoStrictHi0StrictLo` |
| 2116945 | 2134928 | `AX_35__MidLoStrictLoStrict` |
| 2134929 | 2134988 | `AX_3__LoMidStrictLoHi0` |

### Directed Row Method
The row polynomials were reconstructed from the height chart and the audited Hurwitz determinant formulas. Expanded sparse row statistics matched the rank-353 factor ledger:

| row | support | degree vector | total degree |
|---|---:|---|---:|
| `S_23=2 Delta3(k2)-Delta2(k2)` | 15 | `(2,1,2,1,1)` | 3 |
| `S_15=2 Delta5(k1)-Delta4(k1)` | 61 | `(2,2,2,2,3)` | 5 |
| `k2,Delta4` | 36 | `(2,2,2,2,2)` | 4 |

The interval upper-bound certificate used the exact published isolating interval for `alpha`,

```text
4817457/102400000 < alpha < 12043643/256000000,
```

and exact rational outer intervals for each `h_j` box. Since all `h_j` intervals are nonnegative, each sparse monomial's upper contribution was computed by using upper variable bounds for positive coefficients and lower variable bounds for negative coefficients. A row was accepted only when the resulting exact rational upper bound was `<= 0`.

Representative status rows:

```text
subdivided:
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100011__SD11__h2N0000000000_h4N0000011100_h5N0001000110__SD12__h2N00000000000_h4N00000111000_h5N00010001100 | h2:q=[0,1/4096]; h4:q=[7/512,57/4096]; h5:q=[35/1024,141/4096] | status=subdivided | cert=SD13_strict_coordinate_halving_after_no_directed_row_certificate | children=8

Hurwitz_empty:
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001__SD6__h2N00000_h4N00000_h5N00010__SD7__h2N000000_h4N000001_h5N000100__SD8__h2N0000000_h4N0000011_h5N0001000__SD9__h2N00000000_h4N00000111_h5N00010001__SD10__h2N000000000_h4N000001110_h5N000100011__SD11__h2N0000000000_h4N0000011100_h5N0001000110__SD12__h2N00000000000_h4N00000111001_h5N00010001100 | h2:q=[0,1/4096]; h4:q=[57/4096,29/2048]; h5:q=[35/1024,141/4096] | status=Hurwitz_empty | cert=k2_Delta4_exact_interval_upper_nonpositive | children=0
```

Status table digests use canonical rows of the form:

```text
<SD12 line> | status=<status> | cert=<certificate> | children=<new-child-count>
```

with one trailing newline per row.

```text
status_table_digest_sha256: f89a5d25b289aaeeb6b9769e7abbb87a973485db3c8d35d61dcd59b76354dea3
empty_status_digest_sha256: d1a824aedb5a1d5df6bb0daa60be2fbb19dc2fd2186e47736af0719dc6382f9e
subdivided_status_digest_sha256: dcf347cd09d4e31675ba2b6a6960a23867b9456b004ebcf8c9f4ec23351740c6
```

### SD13 Restart Ledger
The 111928 subdivided SD12 children are represented by the canonical generator rule below. For each subdivided SD12 line with strict coordinate set `J`, append

```text
__SD13__h_jN(bits_j b_j) for j in J and b_j in {0,1}
```

in increasing strict-coordinate order, with the last strict coordinate varying fastest. The `q` fields are recomputed from the resulting SD13 bit strings under the same convention as the input stream. The full generated SD13 list was streamed and hashed without writing a scratch list.

Family expansion table:

| family | SD12 input | Hurwitz empty | subdivided | strict coordinates | new SD13 children |
|---|---:|---:|---:|---:|---:|
| `AX_245__LoStrictMidStrictStrict` | 56384 | 13364 | 43020 | 3 | 344160 |
| `AX_134__StrictMidStrictStrictLo` | 56960 | 9000 | 47960 | 3 | 383680 |
| `AX_24__LoStrictHi0StrictLo` | 3600 | 111 | 3489 | 2 | 13956 |
| `AX_35__MidLoStrictLoStrict` | 17984 | 585 | 17399 | 2 | 69596 |
| `AX_3__LoMidStrictLoHi0` | 60 | 0 | 60 | 1 | 120 |
| total | 134988 | 23060 | 111928 | mixed | 811512 |

```text
new_sd13_children_expected: 811512
new_sd13_children_pending: 811512
new_sd13_aggregate_digest_sha256: bf006f93b9450c701123db9e142491b813e5163e48573c67b43891fd04c3dfab
```

### Machine-Readable Counts
```json
{
  "packet_id": "routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_3_batch_1",
  "task_rank": 390,
  "assigned_source_rank": 387,
  "source_packet_rank": 384,
  "directed_row_policy_source_rank": 353,
  "input_count": 134988,
  "processed_line_ranges": [
    {"start": 2000001, "end": 2056384, "family": "AX_245__LoStrictMidStrictStrict"},
    {"start": 2056385, "end": 2113344, "family": "AX_134__StrictMidStrictStrictLo"},
    {"start": 2113345, "end": 2116944, "family": "AX_24__LoStrictHi0StrictLo"},
    {"start": 2116945, "end": 2134928, "family": "AX_35__MidLoStrictLoStrict"},
    {"start": 2134929, "end": 2134988, "family": "AX_3__LoMidStrictLoHi0"}
  ],
  "digest_checks": {
    "compact_sd12_survivor_ledger_digest_sha256": "bb90259b001443f9d035ef5642065320b8d855fab8e266a9e987a1cb7f459edc",
    "compact_sd12_survivor_ledger_digest_status": "matched",
    "aggregate_sd12_count": 2134988,
    "aggregate_sd12_digest_sha256": "5651f33487a6a334045083150d5a1f0d51386d6a261ce4dc9fd10aaad14cd424",
    "aggregate_sd12_digest_status": "matched",
    "shard_sd12_digest_sha256": "1bf0aacef1666e72862262cacdabcccc396271760f94a97be35ab735c8e5e004",
    "shard_sd12_digest_status": "matched"
  },
  "family_counts": {
    "AX_134__StrictMidStrictStrictLo": 56960,
    "AX_245__LoStrictMidStrictStrict": 56384,
    "AX_24__LoStrictHi0StrictLo": 3600,
    "AX_35__MidLoStrictLoStrict": 17984,
    "AX_3__LoMidStrictLoHi0": 60
  },
  "selected_empty_counts_by_row": {
    "S_23": 0,
    "S_15": 0
  },
  "S_15_applicable_children": 74368,
  "Hurwitz_empty_count": 23060,
  "Hurwitz_empty_cert": "k2_Delta4_exact_interval_upper_nonpositive",
  "selector_open_face_certified_count": 0,
  "selector_certified_count": 0,
  "open_face_certified_count": 0,
  "subdivided_count": 111928,
  "new_SD13_child_count": 811512,
  "new_SD13_child_digest_sha256": "bf006f93b9450c701123db9e142491b813e5163e48573c67b43891fd04c3dfab",
  "pending_count": 0,
  "status_table_digest_sha256": "f89a5d25b289aaeeb6b9769e7abbb87a973485db3c8d35d61dcd59b76354dea3",
  "empty_status_digest_sha256": "d1a824aedb5a1d5df6bb0daa60be2fbb19dc2fd2186e47736af0719dc6382f9e",
  "subdivided_status_digest_sha256": "dcf347cd09d4e31675ba2b6a6960a23867b9456b004ebcf8c9f4ec23351740c6",
  "row_certificate_status": "accepted exact interval upper-bound certificates only",
  "adaptive_selector_status": "not used",
  "open_face_status": "not used",
  "local_status": "local_nonterminal_shard_processed"
}
```

## Conclusion Mapping
- Computation result:
  ```text
  ASSIGNED_SD12_SHARD_3_PROCESSED = 134988
  S_23_SELECTED_EMPTY = 0
  S_15_APPLICABLE = 74368
  S_15_SELECTED_EMPTY = 0
  HURWITZ_EMPTY = 23060
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 111928
  NEW_SD13_RESTARTABLE_CHILDREN = 811512
  DECLARED_SD12_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supplies local/non-terminal computation evidence only for rank-387 shard 3 of the second taxonomy seed SD12 stream.
  - The 23060 Hurwitz-empty children are locally empty by exact rational interval upper-bound certificates for `k2,Delta4<=0` on the closed SD12 boxes.
  - The 111928 remaining SD12 children have no accepted selected-empty, selector, or open-face certificate here and are replaced by finite restartable SD13 children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 811512 new SD13 children.
  - Process other shards and lanes not assigned to this packet.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the global atlas, theorem proof, counterexample, obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for this assigned rank-387 shard 3 only: every assigned SD12 child was either certified Hurwitz-empty or replaced by a finite canonical SD13 restart list, with zero still-pending SD12 children in the shard. This is local/non-terminal evidence only and is not a proof of the original theorem.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd12_shard_3_batch_1.md
