# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `routes/regulator_after_mixed_collar_4817457_102400000_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N13_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N14_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N15_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N21_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N23_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N24_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N25_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N31_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N32_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N34_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N35_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N41_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N42_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N43_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N45_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N51_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N52_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N53_certificate_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N54_certificate_1.md`

## Finite Universe
- Parameters: local algebraic mixed collar `(4817457/102400000, alpha)` for the active `BND_(2,4)` lane at `r=1/4`, with `H=23/1000`, `G=4817457/102400000`, and upper boundary `alpha` as supplied by the earlier algebraic boundary/selector artifacts.
- Constraints: this is a checksum and manifest audit over already-written local sidecar artifacts only. The required deterministic first-high/first-low labels are exactly `N12,N13,N14,N15,N21,N23,N24,N25,N31,N32,N34,N35,N41,N42,N43,N45,N51,N52,N53,N54`.
- Boundary cases: no certificate ledgers were replayed or strengthened. Boundary and overlap details remain owned by the individual sidecar artifacts. The recorded `global_uncovered_remainder` field is required to be `not NONE`, so this packet is not a terminal global cover.

## Exhaustiveness
- Argument: `rg --files routes` restricted to `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N[0-9][0-9]_certificate_1.md` returned exactly 20 files. After extracting labels from filenames, the sorted labels matched the required list exactly.
- Symmetry or quotient reductions: NONE used in this summary. The twenty declared labels were checked directly, without quotienting or inferring one label from another.
- Missing cases: NONE within the declared twenty-label local manifest. Extra `Nij` certificates under the same prefix: NONE.

## Evidence
- Scripts/tables: local shell checks used filename enumeration with `rg --files`, marker extraction with `awk`, and ordered SHA-256 checksums with `sha256sum`. These are reproducibility checks for existing artifacts, not mathematical proof verification.
- Representative checks: every one of the 20 accepted input artifacts has final `PASS_AUDIT`, final `COMPUTATION_AUDITOR_DONE`, local/non-terminal status language, selector `(s+1)^5` (with `N15` recorded as `fixed_selector: (s+1)^5`), `rank_114_algebraic_selector_used: 0`, `exact_subdivision_used: 0`, `pending_or_blocked_cells_in_this_packet: 0`, `fixed_selector_blockers: 0`, `adaptive_selector_count: 0`, and `global_uncovered_remainder: not NONE`.
- Reproducibility notes: ordered manifest digest, computed from the ordered `sha256sum` listing below, is `bc1dc885c5eefebd9bbd2f9cf33964cd27312bb4133071069dd63e31db423c44`.

Ordered artifact checksums:

| Cell | SHA-256 |
|---|---|
| `N12` | `29ed08c65934751246aa3962c16eee05057808cc8ec51c2a16b3cc078847c1e1` |
| `N13` | `1060f73f67abcb7619d473a1cc3a0c9eef276a270f01df73e673769849a3d843` |
| `N14` | `3436d7e5e5f2fd64775d5623bfdbdac3b637827fbe72e93170d79a6cc0f1c1bf` |
| `N15` | `7ff1a2829e9448b83d630720c19067c95f16039fc0c754b08493aa126b085c45` |
| `N21` | `74313c6579f8632f43f1dbe5279207a62c42ca53a66f1f60896b9f770ba1d228` |
| `N23` | `7c7c0f040c0e403203eedfc49064cafa62849d305ce5e0a4dc16461ae9b3c516` |
| `N24` | `e7a8a02e929a69c2a59225f487a2c690c71c1c30183d1acc227757387e3d685f` |
| `N25` | `2d51ecfdf0a864e4ffaae60b653102daf8dc9be234a10b297bb8f7b13ffb1b9a` |
| `N31` | `126f484b5c4b75aee55bd5e830a120d472b669fe42f97f95db9200b218ada7c2` |
| `N32` | `d0f11881959cf74244137e2bf91d8fdc5284332da703c1ab493f25f421424d0c` |
| `N34` | `82b49068cace5f8e056e07e81b5e6add6cbb1e9ff1ae203dbccd7cd4731836e3` |
| `N35` | `48a798f814f1239c5623f9c62b270e31f50dd9608596740b0a59c4107d27822f` |
| `N41` | `86895e7e29db87c765de7a8d716dbef7c16590d12d5827e870cb658f89ca085d` |
| `N42` | `2afe8dad8b8aa5ab6d6202f0519c0679b539c195d54902cc9224a50576f236d1` |
| `N43` | `0381eaae939c320881fd457790f635127a884569ea21c68a384582671b8d801b` |
| `N45` | `e7c275bf4f696c564137a1b01b4c4b9cc10f24ed05f963089950ff61776d174e` |
| `N51` | `b1a964ec9f98f537d56874cb591afbeba7214aabac37eb23c01f69e1a8e1a07a` |
| `N52` | `ab1b4ea51ce638f809c9eddc6e2e09eb43f1445317b8cb0dd13ae6d28d36f639` |
| `N53` | `a4a5045c556ecda9b0c33de34ef80833646c99d11b0211fd4cb53a0e7a9701e0` |
| `N54` | `2a8c785e0ed5543292ef0c265b1e73b3435d4fabc99265431d30d10f40420a4e` |

## Conclusion Mapping
- Computation result: the 20 existing algebraic mixed-collar sidecar artifacts for `(4817457/102400000, alpha)` pass this local checksum/manifest audit. No missing label, duplicate label, extra `Nij` certificate, pending sidecar, fixed-selector blocker, exact subdivision, rank-114 selector fallback, or adaptive selector use was found in the declared local packet.
- Mathematical claim supported: local/non-terminal acceptance of this checksum summary over the 20 existing sidecar artifacts only.
- Remaining proof obligations: this packet does not prove the original fifth-order interval-family target, does not prove a theorem, does not produce a counterexample or obstruction, does not show branch exhaustion, does not certify a global `BND_(2,4)` cover, and does not assemble a 46-leaf atlas cover. The sidecar fields themselves record `global_uncovered_remainder: not NONE`.

## Recommendation
PASS_AUDIT

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md
