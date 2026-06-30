# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_7.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/certificate_atlas_assembly_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/bernstein_cell_spr5_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/qe_cad_common_spr5_decision_atlas_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/one_parameter_spr5_continuation_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/routes/synthesis_7.md`, rank 3 active branch: Routh-ratio Bernstein subdivision/global positive cover
- Computation artifacts: the listed source bridge, assembly bridge, Routh-ratio coordinate audit, SPR5 encoding audit, and local Bernstein/CAD/continuation/algebraic certificates
- Output file: `routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md`

No filesystem writes were attempted in this run. No subagents were spawned. No proof candidate, `proof.tex`, `STATUS.md`, problem file, sketch file, or route artifact was edited.

## Finite Universe
- Parameters:
  - Endpoint variables `l_j <= u_j`, `j=1,...,5`, for the monic quintic interval family.
  - Accepted Kharitonov vertices in coefficient order `(a1,...,a5)`:
    ```text
    k1=(l1,u2,u3,l4,l5),
    k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5),
    k4=(l1,l2,u3,u4,l5).
    ```
  - Normalized exact-order-five numerator chart:
    ```text
    b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5.
    ```
    The `b0=1` chart is admissible only after recording that strict SPR forces `b0>0` and positive scaling preserves the inequalities.
  - Frequency variable `t=omega^2 >= 0`, with compactification available by `u=t/(1+t)`.

- Constraints:
  - Robust Hurwitz stability is to be checked on the four accepted Kharitonov vertices using the fifth-order Hurwitz determinant checklist recorded in `routes/computation_spr5_encoding_1.md`.
  - For a vertex `a=(a1,...,a5)` and numerator `b`, the exact SPR5 polynomial is
    ```text
    F_{a,b}(t)
      = b0 t^5
        + (a1 b1 - a2 b0 - b2) t^4
        + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
        + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
        + (-a3 b5 + a4 b4 - a5 b3) t
        + a5 b5.
    ```
    For a Hurwitz vertex, `b/k_i` is Definition 11.1 SPR5 exactly when `F_{k_i,b}(t)>0` for all `t>=0`.
  - The Routh-ratio coordinates from `routes/computation_routh_ratio_spr5_cell_cover_1.md` are valid for individual Hurwitz quintics. For each vertex, positive ratios `r_{im}>0` and the inverse map `Phi` describe the vertex coefficients. Endpoint-sharing equations and inequalities must be retained; four independent positive ratio orthants are not the interval-family endpoint domain.

- Boundary cases:
  - Degenerate intervals `l_j=u_j` are allowed by the target and must be covered or separately stratified.
  - Coincident Kharitonov vertices and non-generic endpoint-sharing cases cannot be dropped.
  - Hurwitz-boundary ratios `r_{im}=0` are excluded from the open robust-Hurwitz domain, but a global cover must handle approach to these boundaries with strict interior margins.
  - `t=0` and `t=infinity` are part of the strict SPR5 check.
  - WSPR, lower-order numerators, one-pole-only rules, sampled margins, and local positives do not satisfy the active global-cover requirements.

## Exhaustiveness
- Argument:
  - The listed artifacts supply an exact SPR5 encoding, a usable fixed-`b` Kharitonov vertex-to-interval source bridge, an assembly ledger for what a finite certificate atlas must contain, and several exact local positive certificates.
  - The prior Routh-ratio audit supplies a restartable coordinate chart and endpoint-compatibility equations, but it explicitly records `ROUTH_RATIO_FULL_P5_CELL_COVER_NO_CERT`.
  - The Bernstein, QE/CAD, one-parameter continuation, and algebraic extreme/cell packets provide local positive cells or boxes, mostly with `b(s)=(s+1)^5`; none claims or supplies a finite global cover of the full robust-Hurwitz endpoint domain.
  - No listed artifact supplies the active branch output: a Routh-ratio Bernstein subdivision/global positive cover with exact leaf cells, coverage checksum, per-cell full-`P^5` selectors, and per-cell all-frequency certificates.

- Symmetry or quotient reductions:
  - The accepted reductions are only `omega -> t=omega^2`, positive scaling to `b0=1` after strictness is recorded, compactification `t -> u=t/(1+t)` for half-line positivity certificates, and the fixed-numerator Kharitonov bridge after a single supplied `b` works on all four vertices.
  - No artifact provides a quotient or symmetry reduction that turns the endpoint-compatible four-vertex Routh domain into a product of independent vertex domains.

- Missing cases:
  - A finite exact cell list for the full endpoint-compatible Routh-ratio domain is missing.
  - A coverage certificate/checksum, parent subdivision tree, leaf-cell list, and empty-remainder proof are missing.
  - Per-cell full-`P^5` numerator selectors are missing. The available fixed numerator `(s+1)^5` covers only declared local cells/rays/boxes.
  - Per-cell Hurwitz determinant certificates for all four vertices over a global cell cover are missing.
  - Per-cell all-frequency certificates `F_{k_i,b_j}(t)>0` for all `t>=0` and all four vertices over a global cell cover are missing.
  - Strictness ledgers for every global leaf, including `t=0`, `t=infinity`, positive `b0`, and no weak-zero boundary, are missing.
  - Degenerate-interval, coincident-vertex, boundary-approach, and infinity-sector handling for a global cover is missing.
  - An overlap/selection rule assigning one valid fixed numerator to each endpoint family is missing.
  - A terminal-use fixed-`b` Kharitonov bridge citation exists as a usable source packet, but it has not been combined with a complete global atlas because no such atlas is present.

## Evidence
- Scripts/tables:
  - `routes/computation_spr5_encoding_1.md` gives the exact `F_SPR5(t)` polynomial, Hurwitz determinant checklist, and exact certificate formats. It passes as an encoding audit only.
  - `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` gives a usable fixed-numerator Kharitonov bridge and quintic vertex-sign ledger. It is non-terminal because it does not construct a common numerator.
  - `sketch/certificate_atlas_assembly_bridge_plan_1.md` lists the exact fields required for a future atlas: domain definition, coordinate map, coverage checksum, accepted vertices, numerator selector, `P^5` ledger, Hurwitz certificates, all-frequency positivity certificates, strictness, degenerate/boundary handling, overlap rule, and fixed-`b` bridge citation.
  - `routes/computation_routh_ratio_spr5_cell_cover_1.md` records Routh-ratio coordinates and endpoint-sharing equations, but reports no finite exact cell cover, no numerator templates, and no parametric positivity certificates.
  - `routes/bernstein_cell_spr5_certificate_1.md` certifies the centered cell `0<=r<=1/10` with `b(s)=(s+1)^5`.
  - `routes/qe_cad_common_spr5_decision_atlas_1.md` replays the centered cell `0<=r<=2/19` and boxes `A/B`, but records no CAD/Sturm-Habicht decision atlas.
  - `routes/one_parameter_spr5_continuation_certificate_1.md` certifies the centered ray `0<=r<=1/4` with `b(s)=(s+1)^5`.
  - `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md` certifies two local endpoint boxes and records no algebraic obstruction or global positive/negative cell cover.

- Representative checks:
  - Local certificates include exact Hurwitz determinant positivity and exact compactified Bernstein or Sturm positivity for all four accepted vertices on their declared local domains.
  - These checks are reusable as seed cells or regression tests only. They do not establish coverage of arbitrary robust-Hurwitz endpoint families.

- Reproducibility notes:
  - The listed local computations use exact rational arithmetic, Sturm counts, and Bernstein coefficient margins.
  - Tool absence and previous no-cert searches are not treated as mathematical evidence.
  - This audit performed no open-ended search and did not create new computation data.

## Conclusion Mapping
- Computation result:
  - `ROUTH_RATIO_BERNSTEIN_GLOBAL_COVER_NOT_AVAILABLE_FROM_LISTED_ARTIFACTS`.
  - The exact SPR5 encoding, Routh-ratio coordinate setup, fixed-`b` source bridge, and several local positive certificates are available.
  - A complete finite exact global cover is not available in the listed artifacts.

- Mathematical claim supported:
  - The local centered cells/ray and boxes are exact positive data for the fixed numerator `(s+1)^5` on their declared domains.
  - The Routh-ratio setup is a valid restartable coordinate framework for future subdivision work.
  - The listed artifacts do not prove the universal fifth-order interval-family target.
  - The listed artifacts do not refute the target.

- Remaining proof obligations:
  - Supply an exact endpoint-compatible Routh-ratio domain or normalized slice with a proved transport bridge from the raw endpoint domain.
  - Supply finite exact leaf cells and a replayable coverage checksum/empty-remainder certificate for the full declared domain, including degenerate intervals.
  - Supply one exact full-`P^5` selector per cell, fixed for the interval family and independent of the selected denominator.
  - Supply four accepted Kharitonov vertices per cell with no sign-convention drift.
  - Supply exact Hurwitz determinant certificates for all four vertices on every cell.
  - Supply exact all-frequency certificates `F_{k_i,b_j}(t)>0` for every cell, vertex, and `t>=0`, with strict margins at `t=0` and `t=infinity`.
  - Supply boundary, infinity-sector, degenerate-interval, overlap, and deterministic selector ledgers.
  - Cite `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` only after the per-cell fixed numerator works for all four vertices.

## Recommendation
ROUTE_REPAIR_NEEDED.

Do not dispatch Generator, ProofReview, or Verifier from the current active branch. The next owner should be Sketcher for the queued boundary-stratified Routh cover plus compact interior core, target `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`, unless a future Computation Auditor is given a concrete finite exact Routh-ratio subdivision dataset with the missing atlas fields already present. The Sketcher repair should isolate the exact boundary/infinity/degenerate-sector obligations and the residual compact-core certificate format before further global-cover computation is attempted.

COMPUTATION_AUDITOR_DONE output=routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md
