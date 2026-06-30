# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_summary_1.md`
- `sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- `routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- representative algebraic mixed-collar sidecars
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md`
  and
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N54_certificate_1.md`
- mechanical manifest checks over all 20 files
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N[0-9][0-9]_certificate_1.md`

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: local alpha-exterior selected `BND_(2,4)` sidecar requested by rank 330
- Computation artifacts: the route packets listed above and the exact mechanical manifest checks recorded below
- Output file: `routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
artifact, verifier artifact, regulator artifact, or existing route certificate
was edited.

## Finite Universe
- Parameters:
  ```text
  r = 1/4
  H = 23/1000
  G = 4817457/102400000
  P(h)=256h^4+4608h^3+65696h^2+251440h-11975
  alpha = the unique root of P in
          (4817457/102400000,12043643/256000000)
  ```
- Local height chart:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5)
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5)

  k1=(l1,u2,u3,l4,l5)
  k2=(u1,l2,l3,u4,u5)
  k3=(u1,u2,l3,l4,u5)
  k4=(l1,l2,u3,u4,l5)
  ```
- Selected `BND_(2,4)` constraints:
  ```text
  S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),  Delta_0=1
  S_11,...,S_15,S_21,S_22,S_23 > 0
  S_24 <= 0
  ```
- Boundary cases separated:
  - Below-alpha raw cells: existing ranks 95-327 own only raw regions with all
    `h_j < alpha`.
  - Alpha faces already appearing as closed faces of ranks 307-326:
    the 20 deterministic mixed-collar cells
    `N12,N13,N14,N15,N21,N23,N24,N25,N31,N32,N34,N35,N41,N42,N43,N45,N51,N52,N53,N54`.
    Their sidecars certify closed boxes but assign every `h_j=alpha` face to
    alpha-exterior bookkeeping.
  - Excluded all-high Hurwitz boundary: `h1=...=h5=alpha`; rank 114 records
    `k2,Delta4=0` there, so this point is not Hurwitz-open.
  - Open alpha-exterior pieces: any region with some `h_j > alpha`, or
    all-large alpha faces not explicitly assigned by a computation-ready
    cell definition, has no current finite cell list.

## Exhaustiveness
- Argument:
  - The current inputs are computation-ready only for a narrow alpha-face
    ledger inherited from already-certified closed mixed-collar boxes. For
    those faces, the sidecars already give selected-leaf, Hurwitz,
    endpoint/infinity, and all-frequency ledgers for the fixed selector
    `b(s)=(s+1)^5`.
  - The current inputs are not computation-ready for the full local
    alpha-exterior residual. Rank 116 states only the high-level condition
    `some h_j>=alpha` and says the all-high Hurwitz boundary alone does not
    empty the selected intersection. The rank 329 alpha-exterior plan named in
    `STATUS.md` is not present at
    `sketch/routh_bnd24_alpha_exterior_plan_1.md`.
  - No canonical decomposition of the open exterior was created in this audit.
- Symmetry or quotient reductions:
  - NONE used for alpha-exterior. The only reductions inherited from prior
    certificates are `omega -> t=omega^2` and `u=t/(1+t)` inside the sidecar
    frequency ledgers.
- Missing cases:
  - A finite cell decomposition for `{some h_j>alpha}` in the local chart.
  - A declared ownership rule for all alpha faces, including all-large faces
    with `H<=h_j<=alpha`, at least one `h_j=alpha`, and not all coordinates
    equal to `alpha`.
  - Exact cell definitions separating selected-leaf-empty cells, Hurwitz-empty
    cells, and Hurwitz-open selected pieces.
  - Normalized variables and ambient upper bounds for any `h_j>alpha` pieces.
  - Selector and frequency-slab ledgers for any nonempty Hurwitz-open selected
    pieces beyond `alpha`.

## Evidence
- Scripts/tables:
  - `rg`/`wc` manifest checks found 20 algebraic mixed-collar sidecars with
    alpha-face bookkeeping language.
  - `rg`/`wc` found 20 sidecars with fixed-selector success for `(s+1)^5`,
    20 final `PASS_AUDIT` markers, and 20 final
    `COMPUTATION_AUDITOR_DONE` markers.
  - `sha256sum` was run on the 20 sidecars, the rank-327 summary, the rank-114
    algebraic residual selector packet, and the rank-116 atlas plan.
- Representative checks:
  - `N12` certifies the closed box
    ```text
    h1 in [G,alpha], h2 in [0,H], h3,h4,h5 in [0,alpha],
    ```
    uses `(s+1)^5`, and assigns every closed `h_j=alpha` face to
    alpha-exterior bookkeeping. It records all four vertices Hurwitz on the
    full closed cell and strict all-frequency `F_SPR5(t)>0`.
  - `N54` certifies the closed box
    ```text
    h1,h2,h3 in [H,G], h4 in [0,H], h5 in [G,alpha],
    ```
    uses `(s+1)^5`, and assigns its `h5=alpha` face to alpha-exterior
    bookkeeping. It records selected `BND_(2,4)` on the whole closed box,
    Hurwitz positivity, and strict all-frequency `F_SPR5(t)>0`.
  - Rank 114 records the all-high boundary as excluded:
    `h_j=alpha` is not Hurwitz at the high corner because `k2,Delta4=0`.
- Reproducibility notes:
  - This audit did not replay the large Bernstein ledgers from ranks 307-326;
    it checked their existing final markers and alpha-face ownership language.
  - Ordered rank-327 summary digest:
    `ea095ccc1302dd3aa9ff54c404d30e1e5006666380eaaf738ddc36dfd68c43a9`.
  - Rank-114 algebraic residual selector digest:
    `c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726`.
  - Rank-116 atlas plan digest:
    `f0ad579f5a2df7e33012c34195c14ec703a575ac1c68f6420504d2c1b06c2e69`.

## Conclusion Mapping
- Computation result:
  ```text
  ALPHA_EXTERIOR_PARTIAL_FACE_CERTIFICATE_REUSABLE
  ALPHA_EXTERIOR_OPEN_REGION_NOT_COMPUTATION_READY
  ```
- Mathematical claim supported:
  - The 20 algebraic mixed-collar sidecars supply reusable exact certificate
    evidence for their closed `h_j=alpha` faces: selected-leaf bookkeeping,
    four-vertex Hurwitz checks, endpoint/infinity checks, and strict
    all-frequency `SPR5` positivity with fixed selector `(s+1)^5`.
  - The all-high point `h1=...=h5=alpha` is separated as an excluded Hurwitz
    boundary point, not a Hurwitz-open certificate cell and not an obstruction.
- Remaining proof obligations:
  - This artifact does not decide the full selected alpha-exterior set
    `{some h_j>=alpha}`.
  - The open exterior `{some h_j>alpha}` needs a specialist-owned cell plan
    before further computation audit.
  - The all-large alpha faces not already covered by explicit closed mixed-cell
    certificates need declared ownership and fresh ledgers if rank-114 selector
    data is to be reused.
  - Global `BND_(2,4)`, off-chart regions, other 46-leaf leaves, final atlas
    assembly, theorem proof, counterexample, obstruction, and branch exhaustion
    remain open.

Precise blocker and next owner:
- Missing file: `sketch/routh_bnd24_alpha_exterior_plan_1.md`.
- Needed from Sketcher:
  1. finite cell definitions for local alpha-exterior
     `r=1/4`, selected `BND_(2,4)`, `some h_j>=alpha`;
  2. explicit separation of below-alpha raw cells, alpha faces, the all-high
     `k2,Delta4=0` boundary, and open `h_j>alpha` pieces;
  3. overlap priority with ranks 95-327, including whether the closed-face
     certificates from ranks 307-326 may be counted for alpha-face coverage;
  4. exact empty-cell targets for selected-leaf or Hurwitz failure;
  5. certificate targets for any Hurwitz-open selected pieces, including
     selector choice, coefficient field, normalized variables, frequency slabs,
     endpoint/infinity fields, and checksum fields.
- Next owner: Sketcher for `sketch/routh_bnd24_alpha_exterior_plan_1.md`,
  then Computation Auditor can replay the declared cells.

## Recommendation
ROUTE_REPAIR_NEEDED

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md
