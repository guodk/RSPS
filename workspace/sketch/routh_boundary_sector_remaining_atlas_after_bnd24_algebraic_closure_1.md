# Remaining Boundary-Sector Atlas After Algebraic BND_(2,4) Closure

## Scope

Classification: `restartable-residual-atlas-plan`.

This is a Sketcher-owned plan. It is not a proof, not a counterexample, not an
obstruction, not Generator-ready, and not Verifier-ready. No subagents were
spawned. This artifact is staged at `/tmp/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
because writing to the requested RSPR sketch path was not available during this
turn.

## Canonical Residual Map After Ranks 81-114

Global manifest from `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`:

```text
20 BND leaves: first ratio slot with LOW
20 INF leaves: no LOW, first ratio slot with HIGH
5  WID leaves: no LOW/HIGH, first width collar
1  CORE leaf:  no LOW/HIGH and no width collar
total: 46 top-level leaves
```

For ratio slot `(i,m)`, use

```text
S_im = 2 Delta_m(k_i) - Delta_{m-1}(k_i),  Delta_0=1.
LOW(i,m) <=> S_im <= 0.
```

Thus selected top-level `BND_(2,4)` means

```text
S_11,...,S_15,S_21,S_22,S_23 > 0,
S_24 <= 0.
```

Current full-leaf status:

```text
top-level leaves declared: 46
full top-level leaves certified: 0
full top-level leaves empty: 0
top-level leaves with certified local subleaves: 2
  INF_(1,1), BND_(2,4)
pending full top-level leaves: 46
global uncovered remainder: not NONE
```

Reusable local `INF_(1,1)` evidence after ranks 81-88:

- Centered ray/local thickening through `0<=r<=1/4`.
- Independent local height box `0<=h_j<=3/200`.
- Static endpoint boxes `A` and `B`.
- These are local subleaves only; residual `INF_(1,1)` is still open.

Reusable local `BND_(2,4)` height chart:

```text
r=1/4,
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Local lower-window evidence:

```text
H0 = 3/200,
L0 = 1/50,
C0 = 9/400,
H  = 23/1000.
```

- `[0,H0]^5` is certified inside `INF_(1,1)`.
- `[L0,C0]^5` is certified inside `BND_(2,4)`.
- Five first-large upper-shell cells cover `[L0,H]^5 \ [L0,C0]^5`.
- The transition collar has seven certified selected `BND_(2,4)` intersections
  and eighteen empty selected `BND_(2,4)` contributions.
- This closes only the local height-window bookkeeping through `0<=h_j<=H`.

Ranks 95-114 complete only the local all-large `BND_(2,4)` chain:

```text
r=1/4,
H <= h_j < alpha,  j=1,...,5,
```

where `alpha` is the unique root of

```text
256h^4+4608h^3+65696h^2+251440h-11975=0
```

in

```text
(4817457/102400000, 12043643/256000000).
```

The endpoint `h_j=alpha` is excluded because the high-corner
`k2,Delta4=0`. No coverage beyond `alpha` is claimed.

What remains after ranks 81-114:

1. Local mixed-height `BND_(2,4)` collar below `alpha`:

   ```text
   r=1/4,
   0 <= h_j < alpha,
   min_j h_j < H < max_j h_j,
   selected leaf BND_(2,4).
   ```

   This is the nearest local residual left by the union of the lower window
   `0<=h_j<=H` and the all-large chain `H<=h_j<alpha`.

2. Local alpha-exterior height-chart residual:

   ```text
   r=1/4,
   some h_j >= alpha,
   selected leaf BND_(2,4),
   four accepted vertices Hurwitz.
   ```

   This may be partly empty, but the all-high Hurwitz boundary alone does not
   certify the whole selected intersection empty.

3. Full top-level `BND_(2,4)` outside the five-height local chart, in the full
   endpoint-compatible Routh domain `D_Y`.

4. Residual `INF_(1,1)` outside its local centered/thickened subleaves.

5. The other 44 manifest leaves:

   ```text
   19 BND leaves other than BND_(2,4)
   19 INF leaves other than INF_(1,1)
   5 WID leaves
   1 CORE leaf
   ```

6. Global atlas assembly, overlap, and final bridge bookkeeping.

## Separated Obligations

### A. Full/Top-Level BND_(2,4) Obligations

`BND24-local-mixed-below-alpha`:

- Cover or empty the selected `BND_(2,4)` part of
  `r=1/4`, `0<=h_j<alpha`, `min h_j < H < max h_j`.
- Use deterministic first-high/first-low cells.
- Supply selected-leaf placement, Hurwitz signs, exact `P^5` selector,
  all-frequency positivity, endpoint/infinity ledgers, overlap rule, and
  checksum fields.

`BND24-local-alpha-exterior`:

- Decide the selected `BND_(2,4)` intersection with `some h_j>=alpha`.
- Prefer empty-cell certificates from exact Hurwitz or selected-leaf signs.
- If a Hurwitz-open selected piece exists, certify it with exact `P^5`
  selector and all-frequency positivity.

`BND24-off-chart`:

- Work in the full `D_R` or `D_Y` variables.
- Do not substitute the five-height chart without an embedding/complement
  ledger.
- Certify, empty, or subdivide the full selected top-level leaf.

### B. Other 46-Leaf Obligations

`INF_(1,1)` residual:

- Existing certificates are local subleaves only. The residual top-level leaf
  must be certified, emptied, or subdivided.

Other `INF` leaves:

- For each first-HIGH leaf with no prior LOW, provide selected-leaf placement
  and exact `P^5` certificates or empty-cell certificates.

Other `BND` leaves:

- For each first-LOW leaf other than `(2,4)`, provide selected-leaf placement
  and exact `P^5` certificates or empty-cell certificates.

`WID_m` leaves:

- Handle width collars and degenerate intervals without dividing by `w_m`
  unless complementary strata are supplied.

`CORE`:

- Certify the compact interior core only after boundary, infinity, and width
  leaves have explicit ledgers.

### C. Bookkeeping/Assembly Obligations

Every future computation packet should report:

```text
packet_id:
top_level_leaf:
ambient_variables:
cell_definition:
overlap_priority:
selected_leaf_status: certified | empty | subdivided | blocked
selector_formula:
selector_field: Q | Q(alpha) | other declared algebraic field
hurwitz_certificate_status:
frequency_certificate_status:
t0_endpoint_status:
infinity_status:
empty_cell_certificate_status:
subdivision_children:
certified_local_subleaf_count:
empty_local_subleaf_count:
pending_local_subleaf_count:
full_top_level_leaf_status:
global_46_leaf_checksum_delta:
uncovered_remainder:
nonterminal_warnings:
```

## Next Smallest Computation-Ready Region

First target:

```text
target cell: M12_first_shell
top-level leaf under test: BND_(2,4)
r=1/4
H=23/1000
G=3/80
0 <= h_j <= G for j=1,...,5
h1 in [H,G]
h2 in [0,H]
```

Raw residual interpretation:

```text
h1 > H,
h2 < H.
```

The closed faces are allowed for exact certificates but must be assigned by
overlap priority:

```text
h1=H: prior lower-window packets
h2=H: prior lower-window/all-large priority before this cell
h1>H and h2<H: owned by M12_first_shell
```

Normalized variables:

```text
h1 = (46 + 29 x1)/2000,  0 <= x1 <= 1
h2 = (23 x2)/1000,       0 <= x2 <= 1
h3 = (3 x3)/80,          0 <= x3 <= 1
h4 = (3 x4)/80,          0 <= x4 <= 1
h5 = (3 x5)/80,          0 <= x5 <= 1
```

Endpoint and vertex definitions:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Selected-leaf alternatives:

1. Prove the selected `BND_(2,4)` intersection empty:

   ```text
   M12_first_shell intersect
   {S_11,...,S_15,S_21,S_22,S_23>0, S_24<=0}
   = empty.
   ```

2. If nonempty, first try fixed selector

   ```text
   b(s)=(s+1)^5.
   ```

   Certify all four accepted vertices Hurwitz and prove `F_i(t)>0` for all
   `t>=0`, `i=1,...,4`, using the exact `F_SPR5` encoding.

3. If there is an exact fixed-selector failure, switch to an adaptive exact
   `P^5` selector

   ```text
   b_C(s)=s^5+B1_C s^4+B2_C s^3+B3_C s^2+B4_C s+B5_C.
   ```

   Negative Bernstein coefficients alone are not enough to switch; refine
   frequency or height first.

Certificate expectations:

- Selected-leaf ledger for all earlier `S` tests and `S_24`.
- Endpoint-ordering ledger.
- Hurwitz determinant signs for all four vertices.
- `t=0` strictness: `a_{i5} B5_C>0`.
- Infinity strictness: `b0=1` or `b0>0` plus scaling bridge.
- All-frequency strictness on `t>=0`; no weak `>=0` without exact no-zero
  proof.
- Checksum fields:

```text
local_mixed_shell_id: M12_first_shell
ambient_cells_processed: 1
selected_BND24_empty: 0 or 1
selected_BND24_certified: 0 or 1
selected_BND24_subdivided: integer
new_selector_count:
frequency_slab_count:
overlap_faces_assigned:
remaining_first_shell_cells:
remaining_mixed_below_alpha_cells:
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Ranked Next-Owner Queue

1. Computation Auditor:
   `routes/routh_bnd24_mixed_collar_M12_3_80_certificate_1.md`

   Certify, empty, or subdivide `M12_first_shell`.

2. Computation Auditor:
   `routes/routh_bnd24_mixed_collar_first_shell_certificate_1.md`

   Continue the rational first mixed shell `0<=h_j<=3/80` with deterministic
   first-high/first-low cells and a certified/empty/subdivided/pending ledger.

3. Computation Auditor:
   `routes/routh_bnd24_mixed_collar_remaining_height_shells_1.md`

   Continue mixed-collar coverage through the all-large breakpoint sequence up
   to `alpha`. Reuse rank-specific selectors only after re-establishing their
   ledgers on each mixed cell.

4. Computation Auditor:
   `routes/routh_bnd24_alpha_exterior_empty_or_certificate_1.md`

   Decide selected `BND_(2,4)` pieces with `some h_j>=alpha`.

5. Sketcher:
   `sketch/routh_bnd24_off_chart_residual_plan_1.md`

   Specify a full `D_Y` residual plan for top-level `BND_(2,4)` outside the
   five-height chart if local mixed/alpha-exterior work blocks or completes.

6. Computation Auditor:
   `routes/routh_boundary_sector_leaf_certification_batch_3.md`

   Certify or empty declared batches of other top-level leaves from the
   46-leaf manifest.

7. Sketcher:
   `sketch/routh_boundary_sector_atlas_assembly_after_local_covers_1.md`

   Use only when bookkeeping, not new cell certification, becomes the smallest
   blocker.

## Non-Terminal Warnings And Gates

- Local all-large `BND_(2,4)` coverage is exactly

  ```text
  r=1/4, 23/1000<=h_j<alpha.
  ```

- The endpoint `h_j=alpha` is excluded because high-corner `k2,Delta4=0`.
  No coverage beyond `alpha` is claimed.
- This is not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas, not a
  proof, not a counterexample, and not an obstruction.
- Mixed-height points with `min h_j < 23/1000 < max h_j` remain uncovered.
- Fixed-selector failures are not no-common-`P^5` certificates.
- Negative Bernstein control coefficients are certificate-format blockers
  unless an exact failing point is supplied for the tested selector.
- Empty selected-leaf cells are coverage bookkeeping, not target obstructions.
- WSPR, lower-order, monic-only, sampled-frequency, numerical, solver-unknown,
  or limiting-boundary evidence is non-terminal.
- Generator remains blocked until a complete specialist-owned proof DAG or
  global positive atlas exists.
- Verifier remains blocked for the original target. Future verification must
  first be structural for target preservation, coverage, overlap, exact `P^5`
  dependence, and fixed-`b` Kharitonov bridge, then detailed for every Hurwitz
  and all-frequency certificate.

SKETCHER_DONE output=sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md
