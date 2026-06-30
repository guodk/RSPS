# BND_(2,4) Residual Manifest Refinement Plan

## Scope

Classification: `focused-residual-manifest-plan`.

This is a Sketcher-owned plan for the next residual `BND_(2,4)` computation after the local certificates. It is not proof text, not a counterexample, and not a global cover.

## Inputs Read

- `problem_5th_interval_family.md`
- `STATUS.md`
- `memory.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/regulator_after_routh_local_cover_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/routh_manifest_local_positive_embedding_1.md`
- `routes/routh_centered_ray_height_frontier_1.md`
- `routes/routh_s4k2_adjacent_leaf_certificate_1.md`
- `routes/routh_boundary_sector_leaf_certification_batch_1.md`
- `routes/routh_centered_ray_full_range_thickening_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned.

## Current Certified Local Pieces

The reusable local certificates are:

- `INF_(1,1)`: centered/thickened certificates with fixed `b=(s+1)^5`, through `0<=r<=1/4`, independent height at least `0<=h_j<=3/200`.
- `BND_(2,4)` diagonal: `r=1/4`, `h1=...=h5=h`, `1/50<=h<=11/500`.
- `BND_(2,4)` five-parameter box: `r=1/4`, `1/50<=h_j<=9/400`.
- Wider fixed-selector probe: `r=1/4`, `1/50<=h_j<=23/1000`, same `b=(s+1)^5`, blocked only by a Bernstein control-coefficient lower bound `-3/16000` for `k2` on frequency slab `[1/4,1/2]`.

The last item is a certificate-format blocker. It is not an exact witness of `F_SPR5<=0`, not a failure of `(s+1)^5`, and not a mathematical obstruction to the target.

## Manifest Conventions

Use the existing priority manifest.

For a ratio slot `(i,m)`, write

```text
S_im = 2 Delta_m(k_i) - Delta_{m-1}(k_i).
```

Then

```text
LOW(i,m) <=> S_im <= 0.
```

The selected leaf `BND_(2,4)` means:

```text
S_11,...,S_15,S_21,S_22,S_23 > 0,
S_24 <= 0.
```

Every residual subcell must first certify this manifest placement or mark its intersection with `BND_(2,4)` empty. If a subcell lies in `INF_(1,1)` by the priority rule, it must not be counted as residual `BND_(2,4)` coverage.

## Smallest Residual Domains

Set

```text
H0 = 3/200,
L  = 1/50,
C  = 9/400,
H  = 23/1000.
```

Use the local height chart at

```text
r=1/4,
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

The immediate next residual should be:

```text
R_upper = {L <= h_j <= H for all j} \ {L <= h_j <= C for all j},
intersected with selected BND_(2,4).
```

Use first-large priority cells:

```text
U_p:
  L <= h_i <= C      for i<p,
  C <= h_p <= H,
  L <= h_i <= H      for i>p,
p=1,...,5.
```

Checksum expectation for `[L,H]^5` before further subdivision:

```text
1 certified core cell [L,C]^5 + 5 upper shell cells U_p = 6 cells,
uncovered remainder NONE.
```

The second residual is the transition/mixed collar between the prior `INF_(1,1)` box and the all-large `BND_(2,4)` box:

```text
R_mix = {0 <= h_j <= H for all j,
         max_j h_j >= H0,
         min_j h_j <= L}
         minus the already certified INF box [0,H0]^5,
intersected with selected BND_(2,4).
```

For a replayable subdivision, use first-raised/first-low cells:

```text
T_pq:
  h_i <= H0 for i<p,
  H0 <= h_p <= H,
  h_i >= L for i<q,
  0 <= h_q <= L,
  0 <= h_i <= H for all i,
p,q=1,...,5.
```

Some `T_pq` cells may be empty because the first-raised and first-low constraints conflict; those must receive exact empty-cell certificates. The local window checksum expectation is:

```text
1 certified INF cell [0,H0]^5
+ 1 certified BND core [L,C]^5
+ 5 upper shell cells U_p
+ 25 transition cells T_pq
= 32 priority cells before nested subdivision,
uncovered remainder NONE.
```

This is a local height-window checksum only. It does not change the global 46-leaf manifest checksum and does not certify any full top-level leaf.

## Certificate Priorities

Priority 1: fixed selector with repaired certificate format.

Use

```text
b(s)=(s+1)^5.
```

For `R_upper`, first retry the fixed selector on `U_p` cells with refined frequency slabs. Keep the existing slabs except split the blocked slab:

```text
[0,1/4],
[1/4,3/8],
[3/8,1/2],
[1/2,3/4],
[3/4,1].
```

If a Bernstein lower bound remains negative, split `[1/4,1/2]` dyadically again before declaring blocker. A negative Bernstein coefficient alone is only a format blocker.

Priority 2: exact alternative positivity format.

For any fixed-selector subcell with a Bernstein-format blocker, Computation Auditor should attempt one of:

- Sturm-over-cell or Sturm-Habicht root exclusion for the relevant `F_i`;
- Markov-Lukacs/SOS strict margin;
- Positivstellensatz certificate;
- finer height subdivision with the same fixed selector.

Only an exact point with `F_i(t)<=0` for the fixed selector may be recorded as fixed-selector failure, and that still is not target obstruction.

Priority 3: adaptive full `P^5` selector.

If fixed `(s+1)^5` has an exact failure on a subcell, switch to a normalized exact `P^5` selector

```text
b_C(s)=s^5+B1_C s^4+B2_C s^3+B3_C s^2+B4_C s+B5_C,
```

where `B_j_C` are rational or algebraic functions of the endpoint/height parameters. The selector may depend on the interval family cell, but not on a selected denominator inside the interval family. Algebraic branches need defining polynomials and isolating intervals.

Do not use WSPR, `b0=0`, monic-only infeasibility, or frequency-dependent numerators.

## Required Computation Auditor Ledgers

Each sidecar must include:

- exact subcell definitions and normalized variables, for example `(1000 h_j-20)/3` on `[1/50,23/1000]`;
- endpoint ordering;
- selected-leaf ledger: earlier `S_im>0` and `S_24<=0`, or exact empty intersection with `BND_(2,4)`;
- Hurwitz determinant lower bounds for all four accepted vertices;
- compactified `u=t/(1+t)` all-frequency certificates for all four vertices;
- strict `t=0` ledger, especially `a5_i B5_C>0`;
- strict infinity ledger, `b0=1` or `b0>0` plus positive-scaling bridge;
- coverage checksum listing certified, empty, subdivided, and pending leaves;
- overlap rule: prior certified cells are selected first, then first-large `U_p`, then first-raised/first-low `T_pq`.

## Certificate-Format Blockers Versus Mathematical Obstructions

The following are non-terminal blockers only:

- `S_24<0` at `H=1/50`: this is a manifest-placement crossing from `INF_(1,1)` into `BND_(2,4)`, not SPR failure.
- Bernstein lower bound `-3/16000` on the wider `[1/50,23/1000]^5` probe: this blocks that coarse Bernstein certificate, not the actual positivity claim.
- fixed `(s+1)^5` failing on a subcell, if later proved exactly: this would only block that selector, not the existence of another exact `P^5` numerator.

A target obstruction would require an explicit robustly Hurwitz interval family and an exact no-common-`P^5` certificate for all possible fixed numerators. No current packet supplies that.

## Ranked Next-Owner Queue

1. Computation Auditor: `routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`  
   Certify or subdivide the five `U_p` upper-shell cells in `R_upper`, starting with fixed `(s+1)^5` and split frequency slabs.

2. Computation Auditor: `routes/routh_s4k2_transition_collar_certificate_1.md`  
   Certify, empty, or subdivide the selected-`BND_(2,4)` part of the `T_pq` transition collar, with explicit non-overlap from the prior `INF_(1,1)` certified box.

3. Computation Auditor: `routes/routh_s4k2_adaptive_p5_selector_probe_1.md`  
   Use only after an exact fixed-selector failure, not after a Bernstein-format blocker.

4. Regulator: `routes/regulator_after_routh_s4k2_residual_batch_1.md`  
   Use after the upper-shell and transition packets classify their residuals, especially if statuses mix certified, empty, format-blocked, and exact fixed-selector-failed cells.

5. Counterexample Hunter: `routes/counterexample_after_routh_bnd24_exact_failure_1.md`  
   Use only after exact negative evidence suggests a robust endpoint family with no common exact `P^5` numerator. Do not activate from certificate-format failure alone.

## Generator And Verifier Gates

Generator remains blocked because there is no full `BND_(2,4)` leaf certificate, no residual manifest cover, no complete global 46-leaf checksum, and no proof candidate.

Verifier remains blocked for the original target because the current evidence is local sidecar evidence only. Fresh verification becomes appropriate only after a complete sidecar supplies exact coverage, selectors, Hurwitz certificates, all-frequency strict positivity, overlap selection, and the fixed-`b` Kharitonov bridge ledger.

No global proof, counterexample, obstruction, Verifier readiness, or branch exhaustion is claimed.

SKETCHER_DONE output=sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md
