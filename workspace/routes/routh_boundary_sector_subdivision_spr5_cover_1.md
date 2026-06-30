# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `routes/synthesis_7.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md`
- `sketch/certificate_atlas_assembly_bridge_plan_1.md`
- `routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- reusable local positive packets listed in the task

## Finite Universe
- Raw endpoints: `x=(l1,u1,...,l5,u5)`, `lm<=um`.
- Accepted vertices:
  `k1=(l1,u2,u3,l4,l5)`, `k2=(u1,l2,l3,u4,u5)`,
  `k3=(u1,u2,l3,l4,u5)`, `k4=(l1,l2,u3,u4,l5)`.
- `D_raw`: endpoints with all four `k_i` Hurwitz.
- Routh ratios: `r_im=Delta_m(k_i)/Delta_{m-1}(k_i)>0`.
- Inverse map:
  `q_i=r_i4+r_i2*r_i5/r_i3`,
  `A_i1=r_i1`,
  `A_i2=r_i2+r_i3/r_i1+q_i/r_i2`,
  `A_i3=r_i3+r_i1*q_i/r_i2`,
  `A_i4=q_i+r_i5/r_i1`,
  `A_i5=r_i5`.
- `D_R`:
  `A11=A41<=A21=A31`,
  `A22=A42<=A12=A32`,
  `A23=A33<=A13=A43`,
  `A14=A34<=A24=A44`,
  `A15=A45<=A25=A35`.

Bridge: `D_raw -> D_R` by applying Routh ratios to the four Hurwitz vertices. `D_R -> D_raw` by recovering the displayed endpoints; positivity of ratios gives `Delta_m(k_i)=prod_{q<=m} r_iq>0`.

Compactification: `y_im=r_im/(1+r_im)`, so `r_im=y_im/(1-y_im)`, `0<y_im<1`. Define `D_Y` by substituting this into `D_R`. Clearing denominators is sign-preserving on the open domain because all factors `y_im`, `1-y_im`, `r_i1`, `r_i2`, `r_i3` are positive.

Width slacks:
`w1=A21-A11`, `w2=A12-A22`, `w3=A13-A23`, `w4=A24-A14`, `w5=A25-A15`.
If `w_m=N_m/D_m` with `D_m>0`, then `w_m=0` iff `N_m=0`.

Thresholds chosen:
`eps0=eta0=1/4`, `eps1=eta1=1/3`.

Sector labels:
- `LOW(p): y_p<=1/3`
- `MID(p): 1/4<=y_p<=3/4`
- `HIGH(p): y_p>=2/3`
- `WCOL(m): w_m/(1+w_m)<=1/3`, equivalently `w_m<=1/2`
- `WCORE(m): w_m/(1+w_m)>=1/4`, equivalently `w_m>=1/3`

Priority manifest:
- `BND_p`, 20 leaves: first ratio slot with `LOW(p)`.
- `INF_p`, 20 leaves: no `LOW`, first ratio slot with `HIGH(p)`.
- `WID_m`, 5 leaves: no `LOW/HIGH`, first width with `WCOL(m)`.
- `CORE`, 1 leaf: no `LOW/HIGH`, all widths outside collars.

Coverage checksum:
`46` top-level leaves declared; uncovered top-level remainder in open `D_Y`: `NONE`; certified leaves: `0`; leaves still requiring certificate subdivision: `46`.

## Exhaustiveness
The 46 priority leaves cover the open compactified endpoint-compatible Routh domain: scan ratio slots for LOW, then HIGH, then scan widths for collars; if none occur, the point is in CORE. Degenerate intervals are included because `w_m=0` implies `WCOL(m)`.

Missing cases for certificates:
- no strict full-`P^5` selector on any leaf;
- no Bernstein/Sturm/SOS all-frequency certificate on any leaf;
- no per-leaf empty-cell certificate;
- no refined subdivision tree;
- no overlap rule beyond the top-level priority assignment;
- no certified handling of boundary/infinity factored limits beyond the manifest definitions.

## Evidence
The exact SPR5 polynomial, Hurwitz determinants, Routh-ratio inverse map, and fixed-`b` Kharitonov bridge are available from the read artifacts. Local positives such as centered cells/rays and boxes `A/B` remain reusable regression cells only; they are not embedded into this global manifest.

## Conclusion Mapping
Computation result: `ROUTH_BOUNDARY_SECTOR_MANIFEST_READY` at top-level sector-manifest granularity.

Certificate result: `ROUTH_BOUNDARY_SECTOR_CERTIFICATES_NOT_READY`.

Mathematical claim supported: restartable finite boundary/infinity/width/core universe for future computation. This does not prove or refute the fifth-order interval-family target.

Remaining proof obligations: refine/certify the 46 leaves, supply exact `P^5` selectors, prove four-vertex Hurwitz and `F_SPR5(t)>0` for all `t>=0`, include `t=0` and infinity strictness, and then cite the fixed-`b` Kharitonov bridge.

## Recommendation
NEEDS_MORE_EVIDENCE.

Next owner: Computation Auditor if continuing with exact subdivision/certification of this manifest; Sketcher or Definition Auditor only if the workflow wants to change the compactification, boundary convention, or domain bridge.

COMPUTATION_AUDITOR_DONE output=routes/routh_boundary_sector_subdivision_spr5_cover_1.md
