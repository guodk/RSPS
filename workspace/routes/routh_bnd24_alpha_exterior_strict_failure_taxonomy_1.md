# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md`
- `routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md`
- `routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: the 780 pending refined strict alpha-exterior children recorded
  by ranks 334-337.
- Computation artifacts: the route packets above and the exact diagnostic
  child-id/sample-count replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route certificate, or sidecar output was edited.

## Finite Universe
- Local chart:
  ```text
  r = 1/4
  selected leaf = BND_(2,4)
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = unique root of P in
          (4817457/102400000,12043643/256000000)
  coefficient_field = Q(alpha)
  U=(15/4,15/2,15/2,15/4,3/4)
  ```
- Child-id rule:
  ```text
  AX_J__B1B2B3B4B5
  1 <= |J| <= 4
  Bj=Strict for j in J
  Bj in {Lo,Mid,Hi0} for j notin J
  ```
- Raw ownership:
  ```text
  Strict_j: alpha < h_j < U_j
  Lo_j:     0 <= h_j <= H
  Mid_j:    H <= h_j <= G
  Hi0_j:    G <= h_j <= alpha
  plus selected BND_(2,4) and four-vertex Hurwitz predicates
  ```
- Boundary cases:
  - Strict lower faces `h_j=alpha` are auxiliary and belong to smaller strict
    masks or alpha-boundary bookkeeping.
  - Strict upper faces `h_j=U_j` are auxiliary `OUT_j`
    Hurwitz-boundary/coefficient-bound faces, not raw strict-exterior points.
  - Complement-band faces at `H`, `G`, and `alpha` are closed certificate
    overlaps governed by earlier priority conventions.
  - The coarse all-strict mask `AX_12345` was already locally Hurwitz-empty in
    rank 333 and is not one of these 780 pending refined children.

Child counts:

| J_size | masks | children per mask | total children | rank source | status in source |
|---:|---:|---:|---:|---|---|
| 4 | 5 | 3 | 15 | 334 | all pending |
| 3 | 10 | 9 | 90 | 335 | all pending |
| 2 | 10 | 27 | 270 | 336 | all pending |
| 1 | 5 | 81 | 405 | 337 | all pending |
| total | 30 | mixed | 780 | 334-337 | all pending |

## Exhaustiveness
- Argument:
  - The table below lists all 30 nonempty strict masks with `1<=|J|<=4`.
  - For each mask family the child count is exactly `3^(5-|J|)`, from the
    independent choices `Lo,Mid,Hi0` in the complement coordinates.
  - The `child_id_digest` in each row is the SHA-256 digest of the canonical
    newline-terminated child-id list for that row, generated in lexicographic
    band order `Lo,Mid,Hi0`.
  - The full 780-child digest is recorded in the checksum block.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE as bookkeeping for the 780 pending refined child ids.
  All 780 remain pending local computation obligations; this packet certifies
  or empties no child.

## Evidence

### Source Checksums
```text
8fe4b72b25f2207ebea3992c4f8178d6e66b7ce8a898796ea312d0027528c242  STATUS.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
170b324b129eba49226319f164ded6d7d011c66baa05687787b97a31f738d18c  routes/routh_bnd24_alpha_exterior_strict_semialgebraic_pilot_1.md
d5afe0988754fb7696baf58da947d160206d6f42cec6bdd7399b4d5c6775244a  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size4_1.md
d8ac7f7120c7be7a0cc3fcee5f93b9496cc4dcee2f4f13dbe272b48aa60766ad  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size3_1.md
e0344dc7bd75d5bc28f9406c47f5035577d86d6b26b010a89bd357f00cdc9d6b  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size2_1.md
366973580f67e0c781a02141cd163d7f906b9c887f7a82bfa9cba62b0f88e173  routes/routh_bnd24_alpha_exterior_strict_masks_refined_size1_1.md
ff218ea6d9002cabebe7d721883b59d14f5df87db8382596cbdc3b9c60da39e1  routes/brainstorm_alpha_exterior_semialgebraic_escape_1.md
38159ef2fae6a4b90f47b8edb7d6fd990fb2eb4ca5d9f500858ae92d7f6f833f  routes/brainstorm_alpha_exterior_adaptive_selector_escape_1.md
d4965d302ed17536ccd9c8663233e04f22ac620a011a6da3e0d8faeb874503aa  routes/routh_bnd24_alpha_exterior_strict_masks_pilot_1.md
```

### Diagnostic Replay
The rank-339 diagnostic sample rule was replayed using exact rational
arithmetic:

```text
Strict_j -> 941/20000
Lo_j     -> 0
Mid_j    -> H
Hi0_j    -> G
```

The replay used the accepted `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)` selected
predicates and the fifth-order Hurwitz determinants from the prior encoding
packet. This replay is diagnostic only. It supplies no all-frequency
certificate and no empty-cell certificate.

Replay totals matched rank 339:

| J_size | children | diagnostic selected | diagnostic Hurwitz | diagnostic selected and Hurwitz |
|---:|---:|---:|---:|---:|
| 4 | 15 | 15 | 10 | 10 |
| 3 | 90 | 90 | 80 | 80 |
| 2 | 270 | 265 | 260 | 255 |
| 1 | 405 | 352 | 400 | 347 |
| total | 780 | 722 | 750 | 692 |

Rank-114 raw selector refutation:
- The only raw selected/Hurwitz rank-114 refutation recorded in the inputs is
  `AX_5__LoLoLoLoStrict` at `h=(0,0,0,0,1/10)`, vertex `k3`, and
  `t=1/15`.
- All other rank-114 failures in ranks 334-337 are closed-box certificate
  failures unless a later packet records raw selected/Hurwitz bad-set data.

### Failure Taxonomy Table
Legend:
- `SE0` means no selected-empty certificate was found by the source packet.
- `HE0` means no Hurwitz-empty certificate was found by the source packet.
- `aux_upper_face_flag=1` means an auxiliary upper strict face failure or
  upper-face certificate blocker is recorded for the family in ranks 334-337.
- `not_recorded` means no such flag is available in the compressed source
  packet; it is not a mathematical negative.
- `band_overlap_faces_present=1` records that the family has complement
  `Lo/Mid/Hi0` closed overlap faces.

| family | J_size | children | rank_source | rank334_337_source | first_failure_class | aux_upper_face_flag | lower_alpha_aux_flag | band_overlap_faces_present | rank339_selected_and_hurwitz_sample_count | rank339_selected_sample_count | rank339_hurwitz_sample_count | rank114_refutation_status | recommended_next_test | secondary_next_test | child_id_digest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AX_1234 | 4 | 3 | 334 | size4 exact child rows | SE0_HE0_FIXED_NEGATIVE_RANK114_NEGATIVE | partial_from_bits_or_not_recorded | 1_of_3_Hi0_child_has_k2Delta4_aux_alpha_zero | 1 | 2 | 3 | 2 | closed_box_fail_only; no raw rank114 refutation recorded | selected/Hurwitz CAD/QE | strict-coordinate subdivision, adaptive LP | 68b934187a6602a939223a8a9d409867c4cd17fb04bb041664d9b8edbf2c89f9 |
| AX_1235 | 4 | 3 | 334 | size4 exact child rows | SE0_HE0_FIXED_NEGATIVE_RANK114_NEGATIVE | 1 | 1_of_3_Hi0_child_has_k2Delta4_aux_alpha_zero | 1 | 2 | 3 | 2 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 1b377e62fa05c124893d2484e213ce48e04194b5251571806cbc0505c0502e53 |
| AX_1245 | 4 | 3 | 334 | size4 exact child rows | SE0_HE0_FIXED_NEGATIVE_RANK114_NEGATIVE | 1 | 1_of_3_Hi0_child_has_k2Delta4_aux_alpha_zero | 1 | 2 | 3 | 2 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 622d8dad2b522b3acb29f398468cfeeff88e4416589d92a1bbb62789ae50b335 |
| AX_1345 | 4 | 3 | 334 | size4 exact child rows | SE0_HE0_FIXED_NEGATIVE_RANK114_NEGATIVE | 1 | 1_of_3_Hi0_child_has_k2Delta4_aux_alpha_zero | 1 | 2 | 3 | 2 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 5f11471fa883d09d6593c7ab0cec3d6174be1fc3eefc236c23cca42035bb7396 |
| AX_2345 | 4 | 3 | 334 | size4 exact child rows | SE0_HE0_FIXED_NEGATIVE_RANK114_NEGATIVE | 1 | 1_of_3_Hi0_child_has_k2Delta4_aux_alpha_zero | 1 | 2 | 3 | 2 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | a011193a2b9831d587d7e2e02e7f01220c442242d4363338b98b6e694771bf80 |
| AX_123 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | not_recorded | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | selected/Hurwitz CAD/QE | strict-coordinate subdivision, adaptive LP | 1b0934e4851cb648b3a6ea94e05d8d9e4fc967af7b58b391a52c84492f4b0bec |
| AX_124 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | not_recorded | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | selected/Hurwitz CAD/QE | strict-coordinate subdivision, adaptive LP | f066fec34bcf4905ebcb47613557f5d949840c81a51fc6d0c0e77c5951638421 |
| AX_125 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | 1 | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | de6fdad05dbf3537afac4c34a3b5053b5941689237c352bdb5ed59752fac254d |
| AX_134 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | not_recorded | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | selected/Hurwitz CAD/QE | strict-coordinate subdivision, adaptive LP | a1d9ac63f45443f51101e8daa4a5835a8231492a688504cf960dcc460a9780ce |
| AX_135 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | 1 | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 19d630a96c7208f65ff3ad021acf0c15a3a0ae5a332d8bd79f6806e8d88f4a12 |
| AX_145 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | 1 | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | a94cdaab5934e4f70f5ca16b610259e32b17ced3778f16cd67397413d46baabf |
| AX_234 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | not_recorded | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | selected/Hurwitz CAD/QE | strict-coordinate subdivision, adaptive LP | f4811a75270b0dc126dc0a0034374f11adda50f64be052a6a3b73ebbca0fa47d |
| AX_235 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | 1 | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 6cca876b8d67eb10ea358149e4799a5172b3050c991cf424793486e23c9a2ac7 |
| AX_245 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | 1 | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 2a2375e587bfd0aaacc22663501f1d1475aec50c9f16c2046570f8adba41b342 |
| AX_345 | 3 | 9 | 335 | size3 compressed child ledger | SE0_HE0_FIXED_FAIL_RANK114_FAIL | 1 | 1_of_9_all_complement_Hi0_child_has_aux_alpha_zero | 1 | 8 | 9 | 8 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | f5296afa2024a4dd4100e9db3c7ac353bc33994fdc0085ae5224dfe8513ae309 |
| AX_12 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 25 | 26 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | adaptive LP | strict-coordinate subdivision, selected/Hurwitz CAD/QE | c38ab85c108c2eeec7af05c64c77d0b0dec3f42296d0d821e446e7224e5a4cd3 |
| AX_13 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 26 | 27 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | adaptive LP | strict-coordinate subdivision, selected/Hurwitz CAD/QE | fcfff2e6c28f9100d5ff70c979f0bf80b335251b928626da644c3c270a6b8ade |
| AX_14 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 25 | 26 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | adaptive LP | strict-coordinate subdivision, selected/Hurwitz CAD/QE | 1487578e5c5aa174e506bc2dc6729cdc2ef164c50a9bd81aff2233ab9e9d0d8a |
| AX_15 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 26 | 27 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 740878c21da640996c8416cf64b4d62aa3b538d84cc74e164eb3ee032122126a |
| AX_23 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 25 | 26 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | adaptive LP | strict-coordinate subdivision, selected/Hurwitz CAD/QE | 91de6f79a887a4e7a41c6ae1eaf6ed8930c263b30288c09880834330e0835202 |
| AX_24 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 25 | 26 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | adaptive LP | strict-coordinate subdivision, selected/Hurwitz CAD/QE | f04e0ca7e7911eea916bb76bdae4df6f234f18efa695ed46dcbc74c809af6a7b |
| AX_25 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 26 | 27 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | 18ff36ca54755bc8794c6b4b92060a8ec3cbed593ce64c57535e77713b382b0e |
| AX_34 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 25 | 26 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | adaptive LP | strict-coordinate subdivision, selected/Hurwitz CAD/QE | c57748286eddd9df033ee578cebd207f78fda391bdf336c528e815e6654017c2 |
| AX_35 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 26 | 27 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | c32d1e29afe7710d6de0c391ecb413c9b89273a38d4d9b8a920db4895197233e |
| AX_45 | 2 | 27 | 336 | size2 representative row per mask | SE0_HE0_FIXED_FIRST_NONPOSITIVE_RANK114_FIRST_NONPOSITIVE | 1 | 1_of_27_all_complement_Hi0_child_checked_k2Delta4_216_1_26 | 1 | 26 | 27 | 26 | closed_box_fail_only; no raw rank114 refutation recorded | open-face repair | adaptive LP, strict-coordinate subdivision | a82781fc2d1b4186763ba5ace4289bd069068555d5cdd0e035ab91ba4578fa94 |
| AX_1 | 1 | 81 | 337 | size1 compressed family ledger | SE0_HE0_FIXED_CLOSED_BOX_FAIL_RANK114_UPPER_FACE_FAIL | 1 | not_recorded_in_rank337_refined_packet | 1 | 70 | 71 | 80 | closed_box_fail_only; no raw rank114 refutation recorded | strict-coordinate subdivision | open-face repair, adaptive LP | ec06bb0dcaadcd552c3ddfb5cb210916b3ed5ae7281f23848d08fcd2d0775fc1 |
| AX_2 | 1 | 81 | 337 | size1 compressed family ledger | SE0_HE0_FIXED_CLOSED_BOX_FAIL_RANK114_UPPER_FACE_FAIL | 1 | not_recorded_in_rank337_refined_packet | 1 | 66 | 67 | 80 | closed_box_fail_only; no raw rank114 refutation recorded | strict-coordinate subdivision | open-face repair, adaptive LP | 5934cf3f9e00f07878a456bf21d681815bf740e9638e5900adbd914441947e03 |
| AX_3 | 1 | 81 | 337 | size1 compressed family ledger | SE0_HE0_FIXED_CLOSED_BOX_FAIL_RANK114_UPPER_FACE_FAIL | 1 | not_recorded_in_rank337_refined_packet | 1 | 70 | 71 | 80 | closed_box_fail_only; no raw rank114 refutation recorded | strict-coordinate subdivision | open-face repair, adaptive LP | e0072c625be2e5f29e67305a5f98aa0d50636338fd12755dbc8903feb9cad47d |
| AX_4 | 1 | 81 | 337 | size1 compressed family ledger | SE0_HE0_FIXED_CLOSED_BOX_FAIL_RANK114_UPPER_FACE_FAIL | 1 | not_recorded_in_rank337_refined_packet | 1 | 66 | 67 | 80 | closed_box_fail_only; no raw rank114 refutation recorded | strict-coordinate subdivision | open-face repair, adaptive LP | f66e2848e9ae4334a1ac94b336c67beb4bbd8955afc30232f5bc814cdfb6972c |
| AX_5 | 1 | 81 | 337 | size1 compressed family ledger | SE0_HE0_FIXED_CLOSED_BOX_FAIL_RANK114_UPPER_FACE_FAIL | 1 | not_recorded_in_rank337_refined_packet | 1 | 75 | 76 | 80 | AX_5__LoLoLoLoStrict raw selected/Hurwitz sample refutes rank114 at t=1/15; do_not_use_rank114_alone | adaptive LP | selected/Hurwitz CAD/QE, strict-coordinate subdivision | 2bc0280432567551bd0a8c411f523a67aca11978cbdbbf1ee9f56091fe1991f5 |

### Machine-Readable Checksum Fields
```text
packet_id: routh_bnd24_alpha_exterior_strict_failure_taxonomy_1
rank_or_sidecar: 344
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
table_schema: family,J_size,children,rank_source,rank334_337_source,first_failure_class,aux_upper_face_flag,lower_alpha_aux_flag,band_overlap_faces_present,rank339_selected_and_hurwitz_sample_count,rank339_selected_sample_count,rank339_hurwitz_sample_count,rank114_refutation_status,recommended_next_test,secondary_next_test,child_id_digest
table_compression: one row per strict mask family; full children reconstructed by child-id rule and band order Lo,Mid,Hi0
family_rows: 30
children_expected: 780
children_accounted: 780
children_empty_delta: 0
children_certified_delta: 0
children_pending_delta: 780
rank339_diagnostic_selected_and_hurwitz_points: 692
rank339_diagnostic_selected_points: 722
rank339_diagnostic_hurwitz_points: 750
rank114_raw_refutation_family_count: 1
rank114_raw_refutation_child_ids: AX_5__LoLoLoLoStrict
full_child_id_digest_sha256: cf199c6e46f12e39915fbc4cbe1952489116651e7b637dd2fddf0dabcaf21150
family_taxonomy_table_digest_sha256: b44f44db2a14587652a19dcbcaf045da3ee5ab5b9ea464c20d2463c9547ec0cd
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no cell certified; no cell emptied; no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  STRICT_ALPHA_EXTERIOR_780_CHILD_FAILURE_TAXONOMY_WRITTEN
  CHILDREN_BY_SIZE_4_3_2_1 = 15,90,270,405
  ALL_780_CHILDREN_PENDING_UNDER_INPUT_CERTIFICATE_STATUS
  RANK339_DIAGNOSTIC_SELECTED_HURWITZ_POINTS = 692
  RAW_RANK114_REFUTATION_RECORDED_ONLY_FOR_AX_5__LoLoLoLoStrict
  ```
- Mathematical claim supported:
  - This is a bookkeeping/computation taxonomy for restartable local work on
    the 780 pending refined strict alpha-exterior children.
  - Ranks 334-337 did not certify or empty any of the 780 children by their
    tested whole-box selected-leaf, Hurwitz, fixed `(s+1)^5`, or rank-114
    selector certificate formats.
  - Rank 339 provides diagnostic selected/Hurwitz sample evidence for
    `692/780` children and a raw selected/Hurwitz rank-114 selector failure
    only in `AX_5__LoLoLoLoStrict`.
- Remaining proof obligations:
  - Exact open-face repair is still needed where failures live on auxiliary
    upper faces.
  - Exact adaptive `P^5` selector LP or active-row replay is still needed for
    families where fixed selectors are exhausted, especially `AX_5`.
  - Exact selected/Hurwitz CAD/QE or directed subdivision is still needed for
    families where whole-box signs remain too coarse.
  - Full alpha-exterior closure, full top-level `BND_(2,4)`, off-chart
    regions, other atlas leaves, final assembly, theorem proof, counterexample,
    obstruction, no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
NEEDS_MORE_EVIDENCE

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
