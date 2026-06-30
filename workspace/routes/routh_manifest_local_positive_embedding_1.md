# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_ratio_bernstein_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_routh_ratio_spr5_cell_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/bernstein_cell_spr5_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/qe_cad_common_spr5_decision_atlas_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/one_parameter_spr5_continuation_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`, with local-positive embedding requested by the current task
- Computation artifacts: the boundary-sector manifest, Routh-ratio coordinate audit, exact `SPR5` encoding audit, fixed-`b` Kharitonov bridge source packet, and four local positive packets listed above
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_manifest_local_positive_embedding_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch file,
generator directory, verifier directory, proof candidate, or unrelated route
artifact was edited.

## Finite Universe
- Parameters:
  - Raw endpoint variables `l_j<=u_j`, `j=1,...,5`.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5),
    k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5),
    k4=(l1,l2,u3,u4,l5).
    ```
  - For one Hurwitz quintic vertex `k_i`, Routh ratios
    ```text
    rho_im=Delta_m(k_i)/Delta_{m-1}(k_i),  Delta_0=1.
    ```
  - Compactified coordinates
    ```text
    y_im=rho_im/(1+rho_im)=Delta_m/(Delta_m+Delta_{m-1}).
    ```
  - Endpoint-compatible Routh domain `D_R` and compactified domain `D_Y` are
    exactly as declared in
    `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`.
- Manifest thresholds:
  ```text
  LOW(p):  y_p <= 1/3
  HIGH(p): y_p >= 2/3
  WCOL(m): w_m <= 1/2
  WCORE(m): w_m >= 1/3
  ```
  with priority: first LOW ratio slot, then first HIGH ratio slot, then first
  width collar, then CORE.
- Fixed numerator inherited by all embedded local positives:
  ```text
  b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
  ```
- Boundary cases:
  - `r=0` on the centered ray is included. It is a degenerate interval
    family with `l=u=(5,10,10,5,1)`, but its Routh ratios are positive.
  - Degenerate width predicates at `r=0` are recorded below; no certificate in
    this embedding divides by an interval width.
  - `t=0` and `t=infinity` strictness are inherited from the local positive
    packets.

## Exhaustiveness
- Argument:
  - This audit exhausts only the declared local-positive packets against the
    already-declared boundary-sector manifest.
  - It computes exact `D_R/D_Y` placement for the centered certificates
    `[0,1/10]`, `[0,2/19]`, `[0,1/4]`, and for endpoint boxes `A` and `B`.
  - It does not attempt a full global cover, does not certify any full
    top-level manifest leaf, and does not change the 46-leaf coverage
    checksum from the boundary-sector sidecar.
- Symmetry or quotient reductions:
  - Only the already-audited `omega -> t=omega^2`, compactification
    `t -> u=t/(1+t)`, Routh-ratio coordinate map, and fixed-numerator
    Kharitonov bridge are used.
  - No scaling slice or quotient of the endpoint domain is introduced.
- Missing cases:
  - Every point of `INF_(1,1)` outside the listed one-parameter centered ray
    and the two static endpoint boxes remains uncertified.
  - All other top-level manifest leaves remain without certified subleaves
    from this audit.
  - No empty-cell certificates, subdivision tree, or global coverage checksum
    beyond the original top-level manifest are supplied.

## Evidence

### Centered-Ray Coordinate Formula

For
```text
c=(5,10,10,5,1),
a_j^-(r)=(1-r)c_j,  a_j^+(r)=(1+r)c_j,
```
the accepted vertices are the four centered vertices recorded in the local
positive packets. Their exact Hurwitz determinants are:

| vertex | `Delta1` | `Delta2` | `Delta3` | `Delta4` | `Delta5` |
|---|---:|---:|---:|---:|---:|
| `k1` | `5-5r` | `40-10r-50r^2` | `280+665r-970r^2-375r^3` | `1024+1952r-7201r^2+2850r^3+1375r^4` | `1024+928r-9153r^2+10051r^3-1475r^4-1375r^5` |
| `k2` | `5+5r` | `40+10r-50r^2` | `280-665r-970r^2+375r^3` | `1024-1952r-7201r^2-2850r^3+1375r^4` | `1024-928r-9153r^2-10051r^3-1475r^4+1375r^5` |
| `k3` | `5+5r` | `40+110r+50r^2` | `280+585r-470r^2-375r^3` | `1024-352r-8401r^2-1650r^3+1375r^4` | `1024+672r-8753r^2-10051r^3-275r^4+1375r^5` |
| `k4` | `5-5r` | `40-110r+50r^2` | `280-585r-470r^2+375r^3` | `1024+352r-8401r^2+1650r^3+1375r^4` | `1024-672r-8753r^2+10051r^3-275r^4-1375r^5` |

Thus the exact Routh and compactified coordinates are
```text
rho_im(r)=Delta_im(r)/Delta_i,m-1(r),
y_im(r)=Delta_im(r)/(Delta_im(r)+Delta_i,m-1(r)).
```
This is the reproducible coordinate route: compute the five displayed
determinants from the accepted vertex, divide adjacent determinants, then
apply `y=rho/(1+rho)`.

Endpoint width slacks on this centered ray are
```text
(w1,w2,w3,w4,w5)=(10r,20r,20r,10r,2r).
```

### Centered-Ray Manifest Placement

For the full range `0<=r<=1/4`, the exact no-LOW check is
```text
y_im>1/3  <=>  rho_im>1/2  <=>  2 Delta_im - Delta_i,m-1 > 0.
```
Bernstein lower bounds of `2 Delta_im-Delta_i,m-1` on `[0,1/4]` are:

| vertex | bounds for `m=1,...,5` | minimum |
|---|---:|---:|
| `k1` | `13/2, 65, 520, 1768, 284631/512` | `13/2` |
| `k2` | `9, 145/2, 2515/32, 4425/128, 35925/512` | `9` |
| `k3` | `9, 75, 520, 49925/128, 299925/512` | `9` |
| `k4` | `13/2, 55/2, 6555/32, 144121/128, 158231/512` | `13/2` |

The first ratio slot in lexicographic order is `(1,1)`. It is HIGH throughout
`[0,1/4]` because
```text
rho_11=Delta_11=5-5r >= 15/4 > 2.
```
Equivalently `y_11=(5-5r)/(6-5r) >= 15/19 > 2/3`.

Therefore the manifest placement of every centered interval
```text
0<=r<=1/10,  0<=r<=2/19,  0<=r<=1/4
```
is the selected top-level leaf
```text
INF_(1,1)
```
under the declared priority rule. The smaller two ranges are certified
subleaves contained in the larger centered-ray subleaf.

At `r=0`,
```text
rho_1=rho_2=rho_3=rho_4=(5,8,7,128/35,1),
y_1=y_2=y_3=y_4=(5/6,8/9,7/8,128/163,1/2),
w1=w2=w3=w4=w5=0.
```
Thus `r=0` lies on the degenerate-width stratum, but it is still assigned by
the manifest priority to `INF_(1,1)`, not to a `WID_m` leaf, because the
HIGH scan occurs before the width-collar scan.

### Boxes A/B Coordinate Data

The positive boxes are static endpoint-domain points. They are not open
neighborhoods in endpoint space.

Box `A`:
```text
l=(47/10,49/5,99/10,24/5,19/20)
u=(51/10,51/5,101/10,26/5,21/20)
w=(2/5,2/5,1/5,2/5,1/10).
```

| vertex | `rho_1,...,rho_5` | `y_1,...,y_5` |
|---|---:|---:|
| `k1` | `(47/10, 1892/235, 280617/37840, 2001643/561234, 19/20)` | `(47/57, 1892/2127, 280617/318457, 2001643/2562877, 19/39)` |
| `k2` | `(51/10, 668/85, 17793/2672, 1113527/296550, 21/20)` | `(51/61, 668/753, 17793/20465, 1113527/1410077, 21/41)` |
| `k3` | `(51/10, 702/85, 6611/936, 1112747/330550, 21/20)` | `(51/61, 702/787, 6611/7547, 1112747/1443297, 21/41)` |
| `k4` | `(47/10, 1798/235, 8717/1240, 69107/17434, 19/20)` | `(47/57, 1798/2033, 8717/9957, 69107/86541, 19/39)` |

All displayed `y` values are greater than `1/3`; the minimum is `19/39`.
The first HIGH slot is `(1,1)` because `y_11=47/57>2/3`. Hence box `A` is a
certified zero-dimensional subleaf of selected top-level leaf `INF_(1,1)`.

Box `B`:
```text
l=(9/2,39/4,19/2,19/4,9/10)
u=(11/2,41/4,21/2,21/4,11/10)
w=(1,1/2,1,1/2,1/5).
```

| vertex | `rho_1,...,rho_5` | `y_1,...,y_5` |
|---|---:|---:|
| `k1` | `(9/2, 95/12, 3759/475, 182921/50120, 9/10)` | `(9/11, 95/107, 3759/4234, 182921/233041, 9/19)` |
| `k2` | `(11/2, 353/44, 10657/1765, 1529669/426280, 11/10)` | `(11/13, 353/397, 10657/12422, 1529669/1955949, 11/21)` |
| `k3` | `(11/2, 375/44, 12307/1875, 1536749/492280, 11/10)` | `(11/13, 375/419, 12307/14182, 1536749/2029029, 11/21)` |
| `k4` | `(9/2, 89/12, 3309/445, 183201/44120, 9/10)` | `(9/11, 89/101, 3309/3754, 183201/227321, 9/19)` |

All displayed `y` values are greater than `1/3`; the minimum is `9/19`.
The first HIGH slot is `(1,1)` because `y_11=9/11>2/3`. Hence box `B` is a
certified zero-dimensional subleaf of selected top-level leaf `INF_(1,1)`.

### Certified-Subleaf Ledger

| source packet | endpoint domain | fixed numerator | manifest placement | certificate inherited | coverage status |
|---|---|---|---|---|---|
| `routes/bernstein_cell_spr5_certificate_1.md` | Centered ray `C_{1/10}: a_j^\pm=(1 +/- r)c_j`, `0<=r<=1/10` | `(s+1)^5` | selected leaf `INF_(1,1)` | Exact Hurwitz Bernstein margins and compactified Bernstein positivity for all four vertices | certified local subleaf; contained in `C_{1/4}` |
| `routes/qe_cad_common_spr5_decision_atlas_1.md` | Centered ray `C_{2/19}: a_j^\pm=(1 +/- r)c_j`, `0<=r<=2/19` | `(s+1)^5` | selected leaf `INF_(1,1)` | Exact Sturm Hurwitz replay and nonnegative-coefficient all-frequency positivity | certified local subleaf; contained in `C_{1/4}` |
| `routes/one_parameter_spr5_continuation_certificate_1.md` | Centered ray `C_{1/4}: a_j^\pm=(1 +/- r)c_j`, `0<=r<=1/4` | `(s+1)^5` | selected leaf `INF_(1,1)` | Exact Sturm Hurwitz replay and compactified one-parameter positivity for all four vertices | certified maximal known centered-ray subleaf |
| `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`; rechecked in `routes/qe_cad_common_spr5_decision_atlas_1.md` | Static endpoint family `A` with `l,u` displayed above | `(s+1)^5` | selected leaf `INF_(1,1)` | Exact Hurwitz determinant table and compactified Bernstein margin at least `33/50` | certified zero-dimensional subleaf only |
| `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`; rechecked in `routes/qe_cad_common_spr5_decision_atlas_1.md` | Static endpoint family `B` with `l,u` displayed above | `(s+1)^5` | selected leaf `INF_(1,1)` | Exact Hurwitz determinant table and compactified Bernstein margin at least `9/20` | certified zero-dimensional subleaf only |

The fixed-numerator Kharitonov vertex-to-interval bridge is available from
`routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` for local
interval-family use after a single fixed `b` is certified on all four
accepted vertices. This audit records that bridge as an inherited source
packet; it does not reprove the source theorem.

## Conclusion Mapping
- Computation result:
  - `ROUTH_MANIFEST_LOCAL_POSITIVE_EMBEDDING_LEDGER_READY`.
  - The centered ranges `[0,1/10]`, `[0,2/19]`, and `[0,1/4]` all embed as
    certified subleaves of selected manifest leaf `INF_(1,1)`.
  - The static endpoint boxes `A` and `B` embed as certified
    zero-dimensional subleaves of selected manifest leaf `INF_(1,1)`.
  - The `r=0` degeneracy is included and assigned to `INF_(1,1)` by the
    declared priority rule, despite lying on all width-degenerate strata.
- Mathematical claim supported:
  - The listed local endpoint domains inherit exact four-vertex Hurwitz and
    `SPR5` positivity certificates for the single fixed exact-order-five
    numerator `(s+1)^5`.
  - With the already-recorded fixed-`b` Kharitonov bridge, these are local
    interval-family positive certificates.
  - This does not prove the original universal fifth-order target and does
    not certify the full top-level leaf `INF_(1,1)`.
- Remaining proof obligations:
  - The boundary-sector manifest still has 46 uncertified top-level leaves as
    full leaves. This audit adds certified subleaves only.
  - A global positive proof still needs a finite subdivision/coverage
    checksum of the full endpoint-compatible `D_Y`, exact selectors on every
    certified cell, exact Hurwitz and all-frequency certificates on every
    cell, empty-cell certificates where used, and degenerate/boundary/infinity
    ledgers.
  - The residual part of `INF_(1,1)` outside the centered ray and boxes `A/B`
    is not covered.
  - The original universal target remains `NEEDS_MORE_EVIDENCE`.

## Recommendation
PASS_AUDIT for the declared local-positive embedding/subleaf ledger only.

NEEDS_MORE_EVIDENCE remains for the original universal fifth-order target and
for the global boundary-sector Routh manifest. The smallest next owner is
Computation Auditor for exact subdivision/certification of residual portions
of `INF_(1,1)` or for embedding additional local positive packets into the
same manifest. Generator and Verifier remain blocked for the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_manifest_local_positive_embedding_1.md
