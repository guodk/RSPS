# Sketch Route Plan: WSPR-Region-First For RSPR Quintic Interval Families

## Scope And Status

Classification: `restartable-route-plan`.

This is a Sketcher-owned route canonicalization after the expert advice that
each Kharitonov vertex should first be treated through its weak SPR region. It
is not a proof, not an obstruction, not Generator-ready, and not
Verifier-ready. It writes no proof text and makes no edit to
`/home/gdk/guodk/RSPR/workspace`.

## Inputs Read

- `/home/gdk/guodk/project/InformalProver/.codex/agents/sketcher.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/sketcher.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/source_theorem_wspr_region_first_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/wspr_algorithm_failure_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/hb_slot_to_numerator_bridge_plan_1.md`
- Local route notes found by `rg`, especially
  `routes/source_theorem_packet_1.md`,
  `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`,
  `routes/source_theorem_obreschkoff_wspr_lift_1.md`,
  `routes/hb_slot_template_wspr_audit_1.md`,
  `sketch/common_wspr_or_bezoutian_bridge_plan_1.md`,
  `sketch/local_papers_algorithmic_route_implications_1.md`,
  `routes/synthesis_local_papers_route_impact_1.md`, and
  `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`.

## Exact Target Route

Let

```text
K={s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5 : aj in [lj,uj]}
```

be a robustly Hurwitz monic quintic interval family. Use the accepted
Kharitonov vertices in coefficient order `(a1,a2,a3,a4,a5)`:

```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

For each vertex

```text
ki(s)=s^5+a1i s^4+a2i s^3+a3i s^2+a4i s+a5i,
```

define the monic WSPR region

```text
Omega^W_{1,ki} = {
  (x1,x2,x3,x4) in R^4 :
  c_x(s)=s^4+x1 s^3+x2 s^2+x3 s+x4
  and c_x(s)/ki(s) is WSPR
}.
```

Equivalently, using `t=omega^2 >= 0`, membership in
`Omega^W_{1,ki}` is the strict half-line condition

```text
F^W_i(t;x)
  = (a1i-x1)t^4
    + (x3-a1i x2+a2i x1-a3i)t^3
    + (a1i x4-a2i x3+a3i x2-a4i x1+a5i)t^2
    + (-a3i x4+a4i x3-a5i x2)t
    + a5i x4
  > 0
for every t >= 0.
```

The canonical WSPR-region-first core obligation is:

```text
prove or exactly certify that

  Omega^W_{1,k1} cap Omega^W_{1,k2}
  cap Omega^W_{1,k3} cap Omega^W_{1,k4} != empty

for the declared robustly Hurwitz quintic interval family, or cell-wise over
a finite exact cover of the robust-Hurwitz endpoint domain.
```

After a common strict point `x` is supplied, set

```text
c_x(s)=s^4+x1 s^3+x2 s^2+x3 s+x4,
b_epsilon(s)=epsilon s^5+c_x(s),  epsilon > 0.
```

The conditional lift is: choose one sufficiently small positive `epsilon`
that works for all four vertices, certify `b_epsilon(s)/ki(s)` is Definition
11.1 SPR for `i=1,2,3,4`, then use the fixed-numerator Kharitonov
vertex-to-interval bridge to transfer the same exact `P^5` numerator to all
`a(s) in K`.

## Source-Backed Facts

1. Definition 11.1 target convention is exact `P^5` SPR for quintic
   denominators: real exact-order-five numerator, Hurwitz denominator, and
   strict positive real part on every real frequency. Definition 11.2 WSPR is
   separate and uses a `P^4` numerator.

2. For one Hurwitz quintic denominator, the monic WSPR region
   `Omega^W_{1a} subset R^4` is nonempty, bounded, and convex. This is a
   one-denominator fact only; it does not supply a common point for four
   Kharitonov vertices.

3. The finite-family WSPR-to-SPR lift is usable conditionally: if one strict
   monic quartic WSPR numerator works for all four vertices, source Theorem
   11.4 and finiteness allow one common sufficiently small `epsilon>0`, so
   `epsilon s^5+c(s)` is an exact `P^5` SPR numerator for all four vertices.

4. The exact `F_SPR5(t)` and `F_WSPR5(t)` encodings from
   `routes/computation_spr5_encoding_1.md` are the accepted computation
   language for all-frequency certificates. Sturm, Markov-Lukacs/SOS,
   Bernstein, CAD/QE, or equivalent exact half-line certificates are acceptable
   certificate formats; floating plots or solver status are not.

5. The fixed-numerator Kharitonov bridge is usable only after a supplied fixed
   exact `P^5` numerator works on the four accepted vertices. It is not a
   numerator existence theorem.

6. The local WSPR packet `routes/wspr_algorithm_failure_1.md` gives a positive
   local WSPR certificate near `(s+1)^5`; it is not universal, not terminal,
   and does not include an audited simultaneous SPR lift.

7. The readable local papers support low-order interval results and
   arbitrary-order two-polynomial segment results. They do not supply a
   fifth-order four-vertex interval-family theorem or a four-way gluing
   theorem.

## Open Obligations

1. Common WSPR seed: produce a source-independent proof, local derivation, or
   exact semialgebraic certificate for a point in the four-region intersection.
   This is the core open obligation.

2. Strict certificate: for the selected `x`, prove
   `F^W_i(t;x)>0` on `[0,infty)` for all four vertices, including `t=0` and
   infinity. A reusable format is
   `F^W_i(t;x)-eta_i(1+t)^4 >= 0` with exact `eta_i>0`, certified by an exact
   method.

3. If the route is cell-wise rather than universal, give a finite cover of the
   relevant endpoint/Routh-ratio domain, deterministic overlap ownership, and
   a checksum. Each cell must supply one selector valid for all endpoint
   families in that cell.

4. WSPR-to-SPR lift: after the WSPR seed, provide either an exact common
   `epsilon` with a margin argument or direct exact certificates for
   `F_SPR5_i(t;b_epsilon)>0` on `[0,infty)` for all four vertices.

5. Final bridge: record the exact `P^5` convention, strictness, accepted
   quintic Kharitonov signs, robust Hurwitz checks, and fixed-`b`
   vertex-to-interval source package before any interval-family conclusion.

6. Negative WSPR evidence is non-terminal. Empty common WSPR would only refute
   this sufficient route; it is not a no-common-`P^5` SPR obstruction.

## Downgrade Of Direct SPR Coefficient-Positive Sector Arguments

Direct `SPR5` coefficient-positive, Bernstein-positive, or sector/cell
arguments should be treated only as local sufficient certificates. They may
certify that a declared cell and a declared exact `P^5` selector work, or that
a lifted WSPR selector has strict all-frequency positivity on a declared cell.

They must not be used as a universal fifth-order interval theorem, as a
replacement for the four-region WSPR intersection obligation, or as a global
proof unless an exact finite atlas with coverage and overlap checks is also
supplied. Local successes with `(s+1)^5`, sector-center rules, or positive
coefficient rows remain regression/selector evidence, not a terminal route.

## HB Slot Bridge Warning

The old packet `sketch/hb_slot_to_numerator_bridge_plan_1.md` is not a proof
route unless its missing bridge is independently supplied. Its open node was:

```text
global denominator HB slot inequalities
  -> one common monic quartic WSPR numerator for all four vertices.
```

That bridge is a new common-numerator existence statement, not a consequence
of the denominator slot theorem alone. The specific proposed slot template

```text
C(t)=(t-r1)(t-r3),  L(t)=lambda(r2-t)
```

was exactly refuted in `routes/hb_slot_template_wspr_audit_1.md`. The
denominator HB/Obreschkoff data can still be used as geometric input for a
new Computation Auditor certificate, but the old template cannot be revived as
proof support.

## Next Owners And Acceptance Conditions

Primary next owner: `Computation Auditor`.

Suggested target, if the Orchestrator activates this branch:

```text
/home/gdk/guodk/RSPR/workspace/routes/computation_four_vertex_monic_wspr_region_first_1.md
```

The Computation Auditor must produce one of the following:

1. Exact positive certificate for a common monic WSPR point:
   - accepted Kharitonov vertices and Hurwitz preconditions;
   - one tuple `x=(x1,x2,x3,x4)`, or a cell-wise exact selector formula;
   - exact proof that `x in Omega^W_{1,ki}` for all four vertices;
   - exact margins on `[0,infty)`, including `t=0` and infinity;
   - one common `epsilon>0` and exact `P^5` SPR certificates for
     `b_epsilon=epsilon s^5+c_x` on all four vertices, or a separate explicit
     handoff for that lift.

2. Exact local/cell certificate:
   - declared cell domain, parameter field, overlap rule, and checksum;
   - one WSPR seed or lifted `P^5` selector valid on the whole cell;
   - exact WSPR and/or SPR half-line certificates for all four vertices;
   - non-terminal scope statement if the cell is not part of a complete cover.

3. Exact failure or blocker:
   - a precise semialgebraic universe searched;
   - whether failure is only for an ansatz/template/sector;
   - why it is not a target obstruction unless it rules out every exact
     `P^5` numerator for an explicit robust-Hurwitz interval family.

Secondary owners:

- `Source Theorem Scout` only if a new named theorem is proposed for universal
  four-way WSPR-region nonemptiness, geometric order reduction beyond
  two-polynomial segments, or a non-circular selector theorem. The existing
  source packets do not supply that theorem.
- `Sketcher` or `PlanRefiner` after a positive Computation Auditor packet, to
  assemble a generator-ready DAG with the WSPR seed, epsilon lift, and
  fixed-`b` interval bridge as separate nodes.
- `Generator` only after the DAG has no open common-WSPR, lift, cover, or
  source theorem obligations.
- `Verifier` only after there is a proof candidate or an exact
  obstruction-ready packet. Current WSPR-region-first status does not meet
  that gate.
- `Regulator/Synthesis` if the Computation Auditor returns mixed ansatz
  failures or competing local certificate directions.

## Restart Summary

The canonical route is:

```text
source definitions and fixed-b bridge
  + exact F_WSPR5/F_SPR5 encodings
  -> prove/certify nonempty four-way monic WSPR region intersection
  -> choose one common epsilon and lift to exact P^5 SPR on all four vertices
  -> apply fixed-numerator Kharitonov vertex-to-interval bridge
  -> only then consider proof assembly and verification.
```

Open status remains `RESTART_OBLIGATION`. No proof or obstruction is claimed.
