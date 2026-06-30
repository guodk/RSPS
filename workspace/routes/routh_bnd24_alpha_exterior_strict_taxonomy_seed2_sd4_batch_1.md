# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md` (the workspace root had no `memory.md`)
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md`
- `routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: exactly the 46 rank-362 second-taxonomy-seed SD4 restartable
  subchildren with expected aggregate digest
  `a177d0a310b2cb84b8d4193cc7c3774c612ea9ad22451b145ecff2a240ae423d`.
- Computation artifacts: the route packets above and the non-persistent exact
  `Q(alpha)` directed Bernstein replay summarized below.
- Output file:
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md`

No subagents were spawned or resumed. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, synthesis artifact, existing
route packet, or non-assigned sidecar was edited.

Source checksums read in this run:

```text
5d912a257dbfd7bf47780eecb6d79af93108f6a634ef58f7a276da35141011c1  /home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md
854795e6085b394981306d12b258b3c8c72a987144b3e1de91c0202bbd3f7a61  /home/gdk/guodk/project/InformalProver/memory.md
9e21125e9c4608e0b69536e884756f057eee23a24bca3899b2b01b9194e08528  STATUS.md
48acca815c3817edb3e38679fc926d8f39d129aebc915da98e67a5d4a31984a5  problem_5th_interval_family.md
d1d3110b32caafe3160b227c7685911ac017ce279602138403b44b12b39fa293  sketch/target_contract.md
b50b5837d6c50d9e8565f1549c0c93d74545dd274258b6fe6a5ddd651d6e12bf  sketch/routh_bnd24_alpha_exterior_plan_1.md
6c4b6d2de2e672e12e9c66ed02ca295eff2cb75b62f49e78b1d72e2daa5ef32a  sketch/routh_bnd24_alpha_exterior_adaptive_selector_plan_1.md
ca366f0f16f4c8e17b4abc6217c48d3c9770da275fdace6764735a66b99e2013  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md
73df899d1d5f42451d30ad90995b0d4045d0351194cdc938242d07844c81addf  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd2_batch_1.md
f3f18ec29d55f8329d6bac9400dd3d7daf175b10d097a6136ab52ce8efb6d299  routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd1_batch_1.md
cab3d451b08127d6bc4cbf19aadbcc26be8cf3c9d226eb2ec6a4f040e957d513  routes/routh_bnd24_alpha_exterior_strict_factor_ledger_1.md
dd599318de6ae2cd2d41c83b2c74d53cfcbe803c6517441aa2fc2a2d27a982d6  routes/routh_bnd24_alpha_exterior_strict_failure_taxonomy_1.md
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
```

## Finite Universe
- Parameters:
  ```text
  task_rank = 366
  input_source_rank = 362
  directed_policy_source_rank = 353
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
- Input SD4 universe:
  ```text
  input_seed2_sd4_children_expected: 46
  input_seed2_sd4_children_observed: 46
  input_seed2_sd4_digest_expected_sha256: a177d0a310b2cb84b8d4193cc7c3774c612ea9ad22451b145ecff2a240ae423d
  input_seed2_sd4_digest_observed_sha256: a177d0a310b2cb84b8d4193cc7c3774c612ea9ad22451b145ecff2a240ae423d
  input_seed2_sd4_digest_status: matched_before_counting
  ```
- The 46 SD4 children are exactly the rank-362 restartable children under the
  seven SD3 survivors recorded in
  `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md`.
- Raw SD4 semantics:
  ```text
  Strict_j: h_j = alpha + (U_j-alpha) q_j
  SD4 strict q intervals have width 1/16, except inherited h5 intervals in
  AX_35 descendants where the parent SD3 interval may be [1/8,1/4].
  Lo_j:       0 <= h_j <= H
  Mid_j:      H <= h_j <= G
  Hi0_j:      G <= h_j <= alpha
  plus selected BND_(2,4) predicates and four-vertex Hurwitz predicates.
  ```
- Boundary cases:
  - Strict lower faces `q_j=0`, equivalently `h_j=alpha`, are auxiliary and
    assigned to smaller strict masks or alpha-boundary bookkeeping.
  - SD4 internal midpoint faces are assigned to the lower child in the new
    SD5 restart list.
  - Complement band faces at `H`, `G`, and `alpha` retain the earlier
    closed-face priority convention.

## Exhaustiveness
- Argument:
  - The canonical rank-362 SD4 list was reconstructed from
    `routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd3_batch_1.md`.
  - The aggregate SHA-256 digest
    `a177d0a310b2cb84b8d4193cc7c3774c612ea9ad22451b145ecff2a240ae423d`
    matched before any outcome was counted.
  - Each of the 46 declared SD4 children was processed exactly once.
  - The rank-353 directed row policy was used before any selector or
    open-face attempt:
    1. first test `S_23=2 Delta3(k2)-Delta2(k2)` by tensor Bernstein
       coefficients on the closed child box;
    2. if that failed and coordinate 5 was a strict coordinate, test
       `S_15=2 Delta5(k1)-Delta4(k1)`;
    3. if those failed, test `k2,Delta4` Hurwitz emptiness.
  - A selected-empty certificate was accepted only when all Bernstein
    coefficients of the selected row were nonpositive on the closed child box.
  - A Hurwitz-empty certificate was accepted only when all Bernstein
    coefficients of `k2,Delta4` were nonpositive on the closed child box.
  - No adaptive selector certificate was accepted. No fully replayable exact
    selector, active-row, endpoint, and frequency ledger for the survivors was
    available in the required inputs.
  - No open-face certificate was accepted. The factor ledger rejects simple
    Shape C/factor shortcuts without exact zero-locus or weighted strictness
    data, and no survivor-specific ledger was available here.
  - Every SD4 child not emptied by the directed rows was replaced by a finite
    exact SD5 strict-coordinate halving list with checksum data.
- Symmetry or quotient reductions: NONE.
- Missing cases: NONE for the declared 46 rank-362 second-taxonomy-seed SD4
  subchildren. The 74 new SD5 children are restartable pending children, not
  certified leaves.

## Evidence

### Exact Method
The selected/Hurwitz computations were run as `uv run python -B -` using
Python standard-library `fractions.Fraction`. No persistent scratch script was
written.

Algebraic coefficients were represented as cubic representatives in
`Q(alpha)` modulo

```text
256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0.
```

Signs were certified by exact rational interval evaluation on the isolating
interval for `alpha`, with bisection against `P` when needed. Zero was
accepted only for the exact zero representative.

The tensor power-to-Bernstein conversion used

```text
x^a = sum_{beta >= a} prod_j binom(beta_j,a_j)/binom(d_j,a_j) B_{beta,d}(x).
```

Directed rows used the degree vectors recorded in the rank-353 factor ledger:

```text
S_23 degree vector:        (2,1,2,1,1)
S_15 degree vector:        (2,2,2,2,3)
k2_Delta4 degree vector:   (2,2,2,2,2)
```

The replay was checked against the rank-362 SD3 packet before accepting the
new SD4 outcomes; it reproduced the published rank-362 counts
`18 S_23`, `17 Hurwitz`, and `7 subdivided` on the 42 SD3 inputs.

### Local Outcomes

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=16 | child_digest=59cd15376a937630302522b48b3348bd18b03d639bd90740185f86c0f148140a
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001 | status=subdivided | cert=SD5_strict_coordinate_halving | children=16 | child_digest=1df3ca035a1bad8de89b4906941273603aaf5ce2cf15bb1f26b6ae22a81e5b2c
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N001_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N001_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N000_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N000_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N001_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N001_h4N001_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N000_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N000_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N001_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N000_h4N001_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N000_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N000_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N001_h5N000 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N001_h2N001_h4N001_h5N001 | status=S_23_selected_empty | cert=S_23_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=8 | child_digest=ce2c4ad1abbf1712f3d06a00065ab91dee8ba52057327fed983795176e28dffe
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001 | status=subdivided | cert=SD5_strict_coordinate_halving | children=8 | child_digest=cda32f3e49e42fc9401c522d3056bd494794c14b49b9ae98d8cad2631339ab09
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N001_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N001_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N000_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N000_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N001_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N001_h4N001_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=8 | child_digest=34cfdd4725e2dc75077d85ebc3e52a217a7cd8f30bbe9d35f730eaf0322611fb
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N001_h4N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N001_h4N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N000_h4N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N000_h4N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N001_h4N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N001_h3N001_h4N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=4 | child_digest=aed3fcfd657a261a84efb2b762e064ae0cef5c49284c1982b550307033ffe09a
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N001_h4N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N001_h4N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=4 | child_digest=a0b6d94bb1e52bd0376adb4a330166b27a537ea045f7a7c2b11625d1d68b6ac7
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001 | status=subdivided | cert=SD5_strict_coordinate_halving | children=4 | child_digest=9408c80a0ab3749dfcd622d74947c20b1690c2189c6cf451e21676192ad2e791
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N001_h5N000 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N001_h5N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010 | status=subdivided | cert=SD5_strict_coordinate_halving | children=4 | child_digest=382c2163328648e7978aaa7daf9522a5992256f9160143de6145a3be1a89cc31
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N011 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N001_h5N010 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N001_h5N011 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000 | status=subdivided | cert=SD5_strict_coordinate_halving | children=2 | child_digest=76fdf7da8f9da92f619e542e6f1040f9fba17574988d336f3eb5b343fca51240
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N001 | status=Hurwitz_empty | cert=k2_Delta4_all_bernstein_nonpositive
```

Summary by parent:

| parent | SD4 children | S_23 empty | S_15 applicable | S_15 empty | Hurwitz empty | selector-certified | open-face-certified | subdivided | SD5 children |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0` | 16 | 2 | 14 | 0 | 12 | 0 | 0 | 2 | 32 |
| `AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0` | 8 | 0 | 8 | 0 | 6 | 0 | 0 | 2 | 16 |
| `AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0` | 8 | 0 | 0 | 0 | 7 | 0 | 0 | 1 | 8 |
| `AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0` | 4 | 0 | 0 | 0 | 3 | 0 | 0 | 1 | 4 |
| `AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0` | 8 | 0 | 8 | 0 | 5 | 0 | 0 | 3 | 12 |
| `AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0` | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |
| total | 46 | 2 | 30 | 0 | 34 | 0 | 0 | 10 | 74 |

Representative surviving-row Bernstein counts are `negative/zero/positive`:

| survivor | `S_23` | `S_15` if tested | `k2_Delta4` |
|---|---:|---:|---:|
| `AX_1245__...__SD4__h1N000_h2N000_h4N000_h5N000` | `6/0/66` | `0/0/324` | `236/0/7` |
| `AX_1245__...__SD4__h1N000_h2N000_h4N000_h5N001` | `6/0/66` | `0/0/324` | `242/0/1` |
| `AX_245__...__SD4__h2N000_h4N000_h5N000` | `0/0/72` | `0/0/324` | `219/0/24` |
| `AX_245__...__SD4__h2N000_h4N000_h5N001` | `0/0/72` | `0/0/324` | `236/0/7` |
| `AX_134__...__SD4__h1N000_h3N000_h4N000` | `0/0/72` | `not_applicable` | `234/0/9` |
| `AX_24__...__SD4__h2N000_h4N000` | `0/0/72` | `not_applicable` | `216/0/27` |
| `AX_35__...__SD4__h3N000_h5N000` | `0/0/72` | `0/0/324` | `163/0/80` |
| `AX_35__...__SD4__h3N000_h5N001` | `0/0/72` | `0/0/324` | `196/0/47` |
| `AX_35__...__SD4__h3N000_h5N010` | `0/0/72` | `0/0/324` | `239/0/4` |
| `AX_3__...__SD4__h3N000` | `0/0/72` | `not_applicable` | `162/0/81` |

### Selector And Open-Face Stage
No accepted selector or open-face certificate is claimed.

```text
selector_mode_attempted: none_accepted_after_directed_rows
normalization_b0: 1 required for any future accepted cell-constant replay
c5_positive_requirement: required for any accepted adaptive replay
exact_active_row_status: no accepted active-row data available from required inputs
adaptive_selector_certificates_accepted: 0
open_face_shape_C_certificates_accepted: 0
```

This is a local certificate-format limitation only. It is not no-common-`P^5`
evidence, not an obstruction, and not an infeasibility certificate. Because
each survivor is replaced by a finite restartable child list below, it is not
a remaining blocker for the declared 46-input batch.

### SD5 Restart List
For each subdivided SD4 child, every strict coordinate interval was split once
at its midpoint. The internal midpoint face is assigned to the lower child.
Canonical SD5 lines are newline-terminated.

Aggregate digest:

```text
new_sd5_children_expected: 74
new_sd5_aggregate_digest_sha256: f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f
```

```text
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0000_h5N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0001_h5N0000 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0000_h4N0001_h5N0001 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0001_h4N0000_h5N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0001_h4N0000_h5N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0001_h4N0001_h5N0000 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0000_h2N0001_h4N0001_h5N0001 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0000_h4N0000_h5N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0000_h4N0000_h5N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0000_h4N0001_h5N0000 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0000_h4N0001_h5N0001 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0001_h4N0000_h5N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0001_h4N0000_h5N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0001_h4N0001_h5N0000 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[0,1/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N000__SD5__h1N0001_h2N0001_h4N0001_h5N0001 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0000_h4N0000_h5N0010 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0000_h4N0000_h5N0011 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[3/32,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0000_h4N0001_h5N0010 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0000_h4N0001_h5N0011 | h1:q=[0,1/32]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0001_h4N0000_h5N0010 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0001_h4N0000_h5N0011 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[3/32,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0001_h4N0001_h5N0010 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0000_h2N0001_h4N0001_h5N0011 | h1:q=[0,1/32]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0000_h4N0000_h5N0010 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0000_h4N0000_h5N0011 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[3/32,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0000_h4N0001_h5N0010 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0000_h4N0001_h5N0011 | h1:q=[1/32,1/16]; h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0001_h4N0000_h5N0010 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0001_h4N0000_h5N0011 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[3/32,1/8]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0001_h4N0001_h5N0010 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_1245__StrictStrictLoStrictStrict__SD1__h1N_h2N_h4N_h5N__SD2__h1N0_h2N0_h4N0_h5N0__SD3__h1N00_h2N00_h4N00_h5N00__SD4__h1N000_h2N000_h4N000_h5N001__SD5__h1N0001_h2N0001_h4N0001_h5N0011 | h1:q=[1/32,1/16]; h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0000 | h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[0,1/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0000_h5N0001 | h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[1/32,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0001_h5N0000 | h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[0,1/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0000_h4N0001_h5N0001 | h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0001_h4N0000_h5N0000 | h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[0,1/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0001_h4N0000_h5N0001 | h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[1/32,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0001_h4N0001_h5N0000 | h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[0,1/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N000__SD5__h2N0001_h4N0001_h5N0001 | h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0010 | h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[1/16,3/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0000_h5N0011 | h2:q=[0,1/32]; h4:q=[0,1/32]; h5:q=[3/32,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0001_h5N0010 | h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0000_h4N0001_h5N0011 | h2:q=[0,1/32]; h4:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0001_h4N0000_h5N0010 | h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[1/16,3/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0001_h4N0000_h5N0011 | h2:q=[1/32,1/16]; h4:q=[0,1/32]; h5:q=[3/32,1/8]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0001_h4N0001_h5N0010 | h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_245__LoStrictMidStrictStrict__SD1__h2N_h4N_h5N__SD2__h2N0_h4N0_h5N0__SD3__h2N00_h4N00_h5N00__SD4__h2N000_h4N000_h5N001__SD5__h2N0001_h4N0001_h5N0011 | h2:q=[1/32,1/16]; h4:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0000_h4N0000 | h1:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0000_h4N0001 | h1:q=[0,1/32]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0001_h4N0000 | h1:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0000_h3N0001_h4N0001 | h1:q=[0,1/32]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0001_h3N0000_h4N0000 | h1:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[0,1/32]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0001_h3N0000_h4N0001 | h1:q=[1/32,1/16]; h3:q=[0,1/32]; h4:q=[1/32,1/16]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0001_h3N0001_h4N0000 | h1:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[0,1/32]
AX_134__StrictMidStrictStrictLo__SD1__h1N_h3N_h4N__SD2__h1N0_h3N0_h4N0__SD3__h1N00_h3N00_h4N00__SD4__h1N000_h3N000_h4N000__SD5__h1N0001_h3N0001_h4N0001 | h1:q=[1/32,1/16]; h3:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0000_h4N0000 | h2:q=[0,1/32]; h4:q=[0,1/32]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0000_h4N0001 | h2:q=[0,1/32]; h4:q=[1/32,1/16]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0001_h4N0000 | h2:q=[1/32,1/16]; h4:q=[0,1/32]
AX_24__LoStrictHi0StrictLo__SD1__h2N_h4N__SD2__h2N0_h4N0__SD3__h2N00_h4N00__SD4__h2N000_h4N000__SD5__h2N0001_h4N0001 | h2:q=[1/32,1/16]; h4:q=[1/32,1/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0000 | h3:q=[0,1/32]; h5:q=[0,1/32]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0000_h5N0001 | h3:q=[0,1/32]; h5:q=[1/32,1/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0001_h5N0000 | h3:q=[1/32,1/16]; h5:q=[0,1/32]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N000__SD5__h3N0001_h5N0001 | h3:q=[1/32,1/16]; h5:q=[1/32,1/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0010 | h3:q=[0,1/32]; h5:q=[1/16,3/32]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0000_h5N0011 | h3:q=[0,1/32]; h5:q=[3/32,1/8]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0001_h5N0010 | h3:q=[1/32,1/16]; h5:q=[1/16,3/32]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N00__SD4__h3N000_h5N001__SD5__h3N0001_h5N0011 | h3:q=[1/32,1/16]; h5:q=[3/32,1/8]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0000_h5N0100 | h3:q=[0,1/32]; h5:q=[1/8,5/32]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0000_h5N0101 | h3:q=[0,1/32]; h5:q=[5/32,3/16]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0001_h5N0100 | h3:q=[1/32,1/16]; h5:q=[1/8,5/32]
AX_35__MidLoStrictLoStrict__SD1__h3N_h5N__SD2__h3N0_h5N0__SD3__h3N00_h5N01__SD4__h3N000_h5N010__SD5__h3N0001_h5N0101 | h3:q=[1/32,1/16]; h5:q=[5/32,3/16]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000__SD5__h3N0000 | h3:q=[0,1/32]
AX_3__LoMidStrictLoHi0__SD1__h3N__SD2__h3N0__SD3__h3N00__SD4__h3N000__SD5__h3N0001 | h3:q=[1/32,1/16]
```

### Machine-Readable Summary
```text
packet_id: routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1
task_rank: 366
local_chart: r=1/4 selected BND_(2,4) strict alpha-exterior
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
base_field: Q(alpha)
extension_field: NONE
input_source_rank: 362
directed_policy_source_rank: 353
input_seed2_sd4_children_expected: 46
input_seed2_sd4_children_processed: 46
input_seed2_sd4_digest_sha256: a177d0a310b2cb84b8d4193cc7c3774c612ea9ad22451b145ecff2a240ae423d
input_seed2_sd4_digest_status: matched_before_counting
S_23_selected_empty_children: 2
S_15_applicable_children: 30
S_15_selected_empty_children: 0
Hurwitz_empty_children: 34
selector_certified_children: 0
open_face_certified_children: 0
subdivided_children: 10
declared_sd4_children_still_pending: 0
new_sd5_children_expected: 74
new_sd5_children_pending: 74
new_sd5_aggregate_digest_sha256: f7f906c48c5df0217838820236c91abb4160f195c4808279cdb3eb770e0dcc9f
selector_stage_accepted_certificates: 0
open_face_stage_accepted_certificates: 0
selector_stage_blocker: no accepted exact selector or active-row data in required inputs
local_alpha_exterior_status: open
full_top_level_BND24_status: open
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
nonterminal_warnings: no full alpha-exterior closure; no full BND_(2,4); no global atlas; no theorem; no counterexample; no obstruction; no no-common-P5 evidence; no branch exhaustion
```

## Conclusion Mapping
- Computation result:
  ```text
  DECLARED_RANK362_SEED2_SD4_BATCH_PROCESSED = 46
  S_23_SELECTED_LEAF_EMPTY = 2
  S_15_APPLICABLE_AFTER_S_23 = 30
  S_15_SELECTED_LEAF_EMPTY = 0
  HURWITZ_EMPTY = 34
  SELECTOR_CERTIFIED = 0
  OPEN_FACE_CERTIFIED = 0
  SUBDIVIDED = 10
  NEW_SD5_RESTARTABLE_CHILDREN = 74
  DECLARED_SD4_PENDING_AFTER_REPLACEMENT = 0
  ```
- Mathematical claim supported:
  - This packet supports only local processing of the declared 46 rank-362
    second-taxonomy-seed SD4 subchildren.
  - The two `S_23` selected-empty SD4 children are locally empty for selected
    `BND_(2,4)` by sufficient closed-box certificates `S_23<=0`.
  - The 34 Hurwitz-empty SD4 children are locally empty for Hurwitz-open
    selected contributions by sufficient closed-box certificates
    `k2,Delta4<=0`.
  - The remaining ten SD4 children have no accepted selector or open-face
    certificate in this packet and are replaced by finite restartable SD5
    children.
- Remaining proof obligations:
  - Certify, empty, or further subdivide the 74 new SD5 children.
  - Continue the larger strict alpha-exterior lane outside this 46-subchild
    batch.
  - Full alpha-exterior closure, full `BND_(2,4)`, off-chart regions, the
    global atlas, theorem proof, counterexample, obstruction,
    no-common-`P^5` evidence, and branch exhaustion remain open.

## Recommendation
PASS_AUDIT for the declared rank-362 46 second-taxonomy-seed SD4 subchild
batch only: every declared SD4 subchild was selected-leaf empty, Hurwitz empty,
or replaced by a finite restartable SD5 child list with checksum data.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed2_sd4_batch_1.md
