# Literature Three-Vertex Bridge Search For BND_(2,4) R2 Closure15

## Scope

This sidecar searched only inside the RSPR workspace, restricted to:

- `papers/`
- `sources/`
- `routes/`
- `sketch/`
- `research_outputs/`

The PDF search used `mutool draw -F txt -o -` piped to keyword search, so no
intermediate PDF text files were written. Some PDF extraction is OCR/encoding
fragile; the readable converted source file
`sources/design_of_robust_strictly_positive_real_transfer_functions.md` is the
primary local citation for the chapter-level statements.

Keywords and variants searched included:

```text
three-vertex, 3-vertex, three Kharitonov, only three, omitted vertex,
special vertex, weak SPR, WSPR, common point, intersection, Kharitonov,
strictly positive real, fifth-order, higher-order, n >= 5
```

## Direct Three-Vertex Bridge Search Result

No local theorem was found that says a fifth-order interval-family SPR
certificate can omit one of the four Kharitonov vertices, nor a theorem that
identifies a "special vertex" whose SPR/Hurwitz check is implied by the other
three vertices.

The strongest local negative statements are explicit route safeguards:

- `sketch/k4_boundary_only_pattern_split_plan_1.md:157`-`161` says the local
  fixed-numerator source theorem must be used only as a four-vertex interval
  bridge and that no audited source theorem says a fifth-order interval family
  needs only three Kharitonov vertices.
- `sketch/k4_boundary_only_pattern_split_plan_1.md:271`-`275` says no source
  theorem currently supplies either a three-vertex reduction or a high-corner
  `K4` boundary-only theorem.
- `sketch/kstar_anonymous_special_vertex_plan_1.md:24`-`40` records the
  anonymous special-vertex idea only as a route hypothesis and explicitly keeps
  the final fixed-`b` SPR/Hurwitz obligation as a four-vertex obligation.
- `routes/regulator_after_k4_boundary_only_audits_1.md:29`-`32` requires both
  candidate readings of expert `K4` to preserve final four-vertex obligations;
  it rejects theorem-level three-vertex reduction language.
- `routes/computation_k4_boundary_active_audit_1.md:157`-`176` supports only a
  cautious local observation: local `k4` appears as checked vertex or boundary
  bookkeeping, not as an accepted theorem-level removable vertex.

## Positive Local Material That Is Close But Insufficient

### Fixed-`b` Kharitonov Vertex-To-Interval Bridge

The usable local source theorem is four-vertex, not three-vertex:

- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:1792`-`1796`
  states robust stability through the four Kharitonov vertices.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:1800`-`1813`
  states the interval-family SPR reduction through the four Kharitonov vertices.
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md:23`-`39` records
  the fixed supplied numerator reading.
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md:77`-`94` records
  the accepted quintic local vertex patterns:

```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

This is enough to transfer a fixed numerator from all four local vertices to
the whole interval family. It does not imply that local `k2` can be omitted.

### Weak SPR Region Geometry And Lift

The local sources strongly support the researcher's WSPR-region route:

- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:245`-`246`
  says the monic SPR region for one denominator is non-empty, open, unbounded,
  and convex.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:540`-`542`
  says the monic WSPR region for one Hurwitz denominator is non-empty, bounded,
  and convex.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:757`-`779`
  records the non-open WSPR-region caveat and that a nonempty intersection of
  two or more WSPR regions is not a single point.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:914`-`999`
  gives the WSPR-to-SPR perturbation theorem.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:1422`-`1490`
  frames robust synthesis by first searching the intersection of monic WSPR
  regions.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:1534`-`1579`
  gives the design procedure: find a common WSPR point, then choose a small
  `epsilon` to enter the common SPR region.
- `research_outputs/source_theorem_wspr_region_first_1.md:68`-`130` records the
  finite-family bridge: a common strict quartic WSPR point for the finite
  quintic denominator set can be perturbed to one exact `P^5` SPR numerator.

This is a valid conditional bridge for a finite family, but its open premise is
a common strict WSPR point. In the interval-family target, the finite family is
still the four Kharitonov vertices. The WSPR material therefore does not
justify omitting local `k2`.

### Low-Order And Segment Theorems

The local literature settles nearby but different problems:

- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:1580`-`1582`
  says guaranteed existence is shown for low-order stable interval families
  `n <= 4` or arbitrary-order stable convex combinations.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:3262`-`3275`
  states the fourth-order interval theorem.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:3311`-`3312`
  says the analogous higher-order `n >= 5` question was not known and was under
  investigation.
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md:3451`-`3458`
  says arbitrary-order two-polynomial convex combinations are handled, while
  higher-order stable interval families remain open/conjectural in the source.
- PDF text extraction from `papers/YW2003c.pdf` lines 646-660 and 1088-1097
  likewise identifies the arbitrary-order result as a polynomial-segment/two
  endpoint theorem, not a four-vertex interval theorem.
- PDF text extraction from `papers/YWA2003c.pdf` lines 4923-4935 says the
  low-order interval-polynomial existence result is known, while high-order
  interval systems remain under investigation.

These results are useful background but do not close the fifth-order local
`omit_k2` bridge.

## Relation To R2 Closure15

`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_15.md:73`-`123`
records the current conditional computation:

```text
omit_k1: all tested selectors fail; first failures are k2.
omit_k2: all tested selectors pass on {k1,k3,k4}.
omit_k3: all tested selectors fail; first failures are k2.
omit_k4: all tested selectors fail; first failures are k2.
```

For `b_7299`, the three-vertex replay on `{k1,k3,k4}` has exact positive lower
bound

```text
169651915951518624717423/2684354560000000000000000
```

and `r2_mixed_d_1_50000` also passes the same omitted-local-`k2` subset.

The computation packet itself marks the conclusion as conditional:

```text
if the external/expert three-vertex theorem applies to this local R2 residual
with the omitted special vertex identified as local k2
```

The local literature search did not find the missing theorem or identification.

## Can This Make Local `omit_k2` Unconditional?

No.

The local material is not sufficient to promote the closure15
`omit_k2` replay to an unconditional certificate. The accepted local source
bridge remains:

```text
fixed numerator works on k1,k2,k3,k4
  => fixed numerator works on the full interval family.
```

The WSPR-region theory gives a promising alternative:

```text
common strict WSPR quartic for k1,k2,k3,k4
  => small lift to one exact P^5 SPR numerator for k1,k2,k3,k4
  => four-vertex fixed-b Kharitonov bridge.
```

It does not give:

```text
common strict WSPR quartic for k1,k3,k4
  => local k2 is automatic,
```

nor any theorem that a special fourth vertex is always boundary-only or
removable in the fifth-order interval SPR synthesis problem.

## Remaining Gap

To make closure15 unconditional using the three-vertex replay, one still needs
a new bridge with all of the following:

1. A precise theorem statement for fifth-order interval SPR synthesis or for
   this R2 chart saying that one Kharitonov vertex check is implied by the
   other three.
2. A definition of the "special vertex" compatible with the local endpoint
   patterns.
3. A proof or citation that the special vertex for the closure15 R2 chart is
   local `k2=(u1,l2,l3,u4,u5)`.
4. A statement preserving the fixed supplied numerator and all-frequency
   strict SPR meaning; boundary-only heuristic evidence is not enough.

Without this bridge, the local `k2` all-frequency/frequency-slab failure in
four-vertex checks remains a real open certificate obligation.

## Recommended Next Step

Do not adopt closure15 as an unconditional positive certificate.

Use the three-vertex replay only as diagnostic evidence unless an external
expert/source theorem is supplied. The practical local routes are:

1. Continue exact four-vertex R2 closure for the local `k2` slab by selector
   search, subdivision, or a certificate tailored to the local `k2` frequency
   blocker.
2. In parallel, search for a four-vertex common strict WSPR seed and an exact
   small-`epsilon` lift, because that route is locally source-backed.
3. If the expert can provide the exact three-vertex theorem, verify its
   hypotheses and endpoint-pattern mapping against the local closure15 R2
   chart before promoting the replay.

Conclusion: local bridge evidence is negative for three-vertex omission and
positive only for a four-vertex WSPR/lift or four-vertex fixed-`b` certificate
route.
