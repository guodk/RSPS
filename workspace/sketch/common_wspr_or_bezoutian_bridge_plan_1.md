# Common WSPR Or Bezoutian Completion Bridge Plan

## Scope
Assignment: Regulator-after-Synthesis-4 bridge isolation for the two remaining
source gaps:

1. common-HB/Obreschkoff denominator data -> one common quartic WSPR numerator,
   followed by the conditional finite-family WSPR-to-exact-`P^5` lift;
2. fixed-denominator Bezoutian/Hermite criteria -> a four-vertex common exact
   `P^5` numerator via a possible completion/common-intersection lemma.

This file states bridge candidates and classifies their status. It does not
prove any lemma and does not write proof text.

## Target-Preserving Reduction
The accepted target remains:

```text
For every robustly Hurwitz stable monic quintic interval family K, there is
one fixed real exact-order-five numerator b(s) in P^5 such that b(s)/a(s) is
SPR for every a(s) in K.
```

For a quintic vertex

```text
a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5
```

write

```text
a(j omega)=E_a(t)+j omega O_a(t),  t=omega^2,
E_a(t)=a1 t^2-a3 t+a5,
O_a(t)=t^2-a2 t+a4.
```

For an exact quintic numerator

```text
b(s)=b0 s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5,
```

the audited fixed-denominator SPR polynomial is

```text
F_a,b(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

For a Hurwitz denominator, `b/a` is SPR iff `F_a,b(t)>0` for every
`t>=0`. Strict SPR forces `b0>0`, so a normalized `b0=1` chart is valid only
after recording the positive-scaling bridge.

For a monic quartic WSPR numerator

```text
c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4,
```

the audited WSPR polynomial is

```text
F^W_a,c(t)
  = (a1-x1)t^4
    + (x3-a1 x2+a2 x1-a3)t^3
    + (a1 x4-a2 x3+a3 x2-a4 x1+a5)t^2
    + (-a3 x4+a4 x3-a5 x2)t
    + a5 x4.
```

Common WSPR is not terminal. It is useful only after a simultaneous lift to one
common exact `P^5` SPR numerator.

## Classification Key
- `sourced`: exact theorem, definition, or source-compatible theorem package is recorded.
- `computational`: exact formula, certificate format, or local certificate is recorded; not a theorem by itself.
- `conditional`: usable only after named hypotheses or certificates are supplied.
- `near-target`: after standard reductions it is essentially the fifth-order common-numerator target or a stronger sufficient route for it.
- `unsourced obligation`: no independent source or exact certificate currently supplies the statement.
- `rejected`: not target-preserving or already refuted as a terminal route.

## Bridge Ledger

| ID | Statement shape | Dependencies | Status | Circularity risk | Next owner |
|---|---|---|---|---|---|
| `src:def_SPR_WSPR` | Definition 11.1 uses `b in P^5`, `a in H^5`, and strict `Re(b(j omega)/a(j omega))>0`; Definition 11.2 WSPR uses a `P^4` numerator. | `problem_5th_interval_family.md`, `sketch/target_contract.md`, local source chapter | sourced | low | none unless Definition Auditor is re-opened |
| `cmp:SPR5_encoding` | For fixed Hurwitz quintic `a`, `b/a` is SPR iff `F_a,b(t)>0` on `[0,infty)`. | `routes/computation_spr5_encoding_1.md`, Definition 11.1 | computational/sourced | low | Computation Auditor only for candidate-specific certificates |
| `cmp:WSPR5_encoding` | For fixed Hurwitz quintic `a`, monic quartic `c/a` is WSPR iff `F^W_a,c(t)>0` on `[0,infty)`. | `routes/computation_spr5_encoding_1.md`, Definition 11.2 | computational/sourced | low, but non-terminal | Computation Auditor only for candidate-specific certificates |
| `src:HB_global_slots` | Robust Hurwitz stability gives Hermite-Biehler root data and strict global slots for the denominator quadratics `E_i,O_i` of the four vertices. | `routes/source_theorem_hb_interlacer_1.md` | sourced for denominator geometry | low | none; use as denominator input only |
| `src:Obreschkoff_common_interlacer` | Same-degree real-rooted denominator-piece families have common interlacers iff nonnegative linear combinations are real-rooted; for quadratics this gives slot/common-interlacer tests. | `routes/source_theorem_hb_interlacer_1.md` | sourced for real-rooted denominator pieces | medium if promoted to numerator synthesis | none unless a new theorem-use package is proposed |
| `core:HB_slots_to_common_WSPR` | From the strict global denominator slots for the four quintic vertices, produce one monic quartic `c` with `F^W_{k_i,c}(t)>0` for all `t>=0` and all `i=1,...,4`. | `src:HB_global_slots`, `src:Obreschkoff_common_interlacer`, `cmp:WSPR5_encoding` | unsourced obligation; near-target sufficient bridge | high: this is the missing common-WSPR theorem, not a consequence of sourced interlacing | Computation Auditor for exact CAD/Sturm/SOS certificate of the local implication; otherwise proof-recovery/regulator rather than Generator |
| `cond:finite_WSPR_to_P5_lift` | If one common strict WSPR quartic `c` works for finitely many Hurwitz quintics `a_i`, then `b_eps(s)=eps s^5+c(s)` is one exact `P^5` SPR numerator for all `a_i` for every sufficiently small common `eps>0`. | `cmp:SPR5_encoding`, `cmp:WSPR5_encoding`, source Theorem 11.4 as recorded in `routes/source_theorem_obreschkoff_wspr_lift_1.md` | conditional/sourced-local bridge | low after strict WSPR seed; not useful without seed | Generator could prove only after a WSPR seed is supplied; Computation Auditor for explicit eps/margins in certificate form |
| `bridge:WSPR_vertices_to_interval` | If `core:HB_slots_to_common_WSPR` and `cond:finite_WSPR_to_P5_lift` give one `P^5` numerator for all four vertices, then the fixed-numerator Kharitonov SPR reduction gives the same numerator for every `a in K`. | fixed-numerator vertex reduction, exact vertex pattern, lifted common `P^5` numerator | final interval-family bridge; conditional | low, but must not precede the lift | Source Theorem Scout/Verifier later for reduction preconditions |
| `src:Bezoutian_fixed_denominator` | For fixed Hurwitz quintic `a`, Definition 11.1 SPR is equivalent to half-line positivity of `F_a,b`, equivalently to the complete discrimination/Bezoutian no-real-zero criterion for the even polynomial. | `routes/source_theorem_bezoutian_oscillatory_spr5_1.md`, `routes/computation_spr5_encoding_1.md` | sourced/computational encoding | low | none; use only as per-vertex certificate format |
| `bridge:Bezoutian_affine_cone` | For each fixed vertex, construct an affine positive-definite Hermite/Bezoutian matrix `H_i(b)` whose positivity is equivalent to `b/k_i` being SPR. | desired from fixed-denominator criteria | unsourced as stated; largely superseded by separate-`P_i` KYP encoding | medium: matrix form may only repackage `F_i>0` | Source Theorem Scout only if a precise affine criterion is proposed; otherwise do not use |
| `core:Bezoutian_four_cone_completion` | Given four robust-stable Kharitonov vertices and their fixed-denominator Bezoutian/Hermite criteria, prove `intersection_i {b in P^5 : b/k_i is SPR} != empty`, with vertex-dependent certificates allowed and no common-storage assumption. | `src:Bezoutian_fixed_denominator`, Kharitonov vertex data, possibly oscillatory/sign-regular denominator structure | unsourced obligation; near-target/common-intersection lemma | very high: combined with final vertex reduction this is the reduced target | no Generator until independent source or exact certificate exists; if pursued, Computation Auditor for finite cell/certificate or Regulator/ProofRecovery for route redesign |
| `bridge:oscillatory_completion_theorem` | An independent oscillatory, sign-regular, total-positive, or matrix-completion theorem forces a common numerator parameter satisfying all four vertex SPR cones. | `src:Bezoutian_fixed_denominator`, any exact theorem package | unsourced; no locator found | high unless theorem is independently sourced and strictly weaker than the target | Source Theorem Scout only after a candidate theorem name/statement is supplied |
| `core:common_P5_four_vertices` | Every robustly Hurwitz stable monic quintic interval family has four vertices admitting one common exact `P^5` SPR numerator. | all reductions and `cmp:SPR5_encoding` | near-target core obligation; not sourced | maximal: this is the reduced positive target | not generator-ready; needs new construction, exact global certificate, or verified source |
| `core:universal_common_WSPR` | Every robustly stable quintic Kharitonov quadruple admits one common quartic WSPR numerator. | `cmp:WSPR5_encoding`, HB/Obreschkoff data if used | near-target sufficient theorem; unsourced | high: stronger route than needed, and source chapter says high-order interval problem is open | Computation Auditor for exact certificate or ProofRecovery; not terminal by itself |
| `obs:SOS_dual_format` | A Markov-Lukacs/SOS all-frequency dual certificate can prove no normalized common `P^5` numerator for a fixed endpoint box. | `routes/sos_dual_common_spr5_obstruction_1.md` | computational certificate format only | low as format; no obstruction data | Computation Auditor with exact endpoint box and exact dual |
| `obs:separate_KYP_dual_format` | A separate-`P_i` KYP dual can prove no common `P^5` numerator for a fixed endpoint box; common-`P` evidence is rejected. | `routes/kyp_separate_pi_obstruction_dual_1.md` | computational certificate format only | low as format; no obstruction data | Computation Auditor with exact endpoint box and exact dual |

## Branch A: HB/Obreschkoff Common-WSPR Route

### Sourced Inputs
- Hermite-Biehler gives the correct quintic even/odd root order for each
  Hurwitz vertex.
- Robust stability of the whole interval family gives strict global separation
  of the denominator slots for the four vertices.
- Obreschkoff/common-interlacing is usable only for real-rooted denominator
  pieces or for a later reduction that genuinely becomes a real-rootedness
  question.
- The WSPR and SPR frequency polynomials are audited.
- The finite-family WSPR-to-`P^5` lift is conditionally supported after a
  common strict WSPR seed is known.

### Local Bridge Candidate A1
Statement shape:

```text
Let k_1,...,k_4 be the four accepted Kharitonov vertices of a robustly
Hurwitz stable monic quintic interval family. Let E_i,O_i have roots
e_i1<e_i2 and o_i1<o_i2, and assume the strict global slot inequalities

  max_i e_i1 < min_i o_i1,
  max_i o_i1 < min_i e_i2,
  max_i e_i2 < min_i o_i2.

Then there are real x1,x2,x3,x4 such that the monic quartic

  c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4

satisfies F^W_{k_i,c}(t)>0 for every t>=0 and every i=1,...,4.
```

Classification: `unsourced obligation`, `near-target`, `needs-local-derivation`.

Why not sourced: the recovered HB and Obreschkoff/common-interlacing results
control denominator real-rootedness and slot geometry. They do not solve the
four simultaneous strict affine half-line positivity systems in `x1,...,x4`.
The previously proposed HB slot template was exactly refuted and cannot be
reused as this bridge.

Circularity risk: high. Stated universally, this is a new common-numerator
existence theorem strong enough, after the conditional lift, to settle the
positive target. It must have an independent proof or exact semialgebraic
certificate, not just the theorem name "Obreschkoff".

Next owner if this route is retained: Computation Auditor for an exact
semialgebraic implication/certificate over the slot domain, or ProofRecovery
if no tractable certificate family is proposed. Do not send to Generator as a
proof task in the current state.

### Local Bridge Candidate A2
Statement shape:

```text
Let a_1,...,a_m be Hurwitz monic quintics and suppose one monic quartic c
satisfies F^W_{a_i,c}(t)>0 on [0,infty) for every i. Then for sufficiently
small eps>0, the exact quintic numerator b_eps(s)=eps s^5+c(s) satisfies
F_{a_i,b_eps}(t)>0 on [0,infty) for every i.
```

Classification: `conditional`, `sourced/local`, not terminal by itself.

Dependencies and strictness:
- requires strict WSPR positivity on the full half-line for the same `c`;
- uses finiteness to choose one common positive `eps`;
- exact certificate form should record either the displayed positive bound on
  `eps` or direct Sturm/SOS margins for all lifted `F_{a_i,b_eps}`.

Circularity risk: low. It is a lift, not the common-numerator existence
theorem.

Next owner: after a WSPR seed exists, Generator may prove the abstract lift or
Computation Auditor may give explicit exact margins. Before A1 or an exact
WSPR certificate exists, this item does not make the branch generator-ready.

## Branch B: Bezoutian/Hermite Completion Route

### Sourced Inputs
- Fixed-denominator Definition 11.1 SPR is exactly the half-line positivity of
  `F_a,b(t)`.
- The local source's complete discrimination system and Bezout matrix note are
  usable as fixed-denominator no-real-root tests for the even-frequency
  polynomial.
- Vertex-dependent certificates are allowed. The target does not require one
  common KYP storage matrix, one common Bezoutian certificate, or any common
  certificate object beyond the numerator `b`.

### Local Bridge Candidate B1
Statement shape:

```text
For the four accepted Kharitonov vertices k_1,...,k_4 of any robustly
Hurwitz stable monic quintic interval family, the four fixed-denominator
SPR numerator regions

  Omega_i = { b in P^5 : F_{k_i,b}(t)>0 for all t>=0 }

have nonempty intersection.
```

Classification: `near-target`, `unsourced obligation`.

Why not sourced: Bezoutian/Hermite criteria decide membership in each
`Omega_i`. They do not imply the intersection of four such regions is
nonempty. Generic openness, convexity, separate feasibility, or pairwise
evidence is insufficient.

Circularity risk: very high. With the fixed-numerator vertex-to-interval
reduction, this is exactly the reduced positive target.

Next owner if this route is retained: not Generator. It needs either a new
independent source theorem, a direct constructive rule, or a global exact
computation certificate. The smallest mathematical sidecar would be
Computation Auditor for a finite cell/SOS/Sturm certificate if a concrete
completion rule is proposed.

### Local Bridge Candidate B2
Statement shape:

```text
There is an independently sourced oscillatory/sign-regular/total-positive
completion theorem whose hypotheses are verified by the four denominator
Bezoutian/Hermite data and whose conclusion gives one common numerator
b in P^5 satisfying all four fixed-denominator SPR criteria.
```

Classification: `unsourced obligation`; currently no theorem package.

Circularity risk: high. Unless the source theorem has hypotheses and a
conclusion strictly independent of the fifth-order interval target, it is just
Candidate B1 in matrix language.

Next owner: Source Theorem Scout only if a precise theorem candidate is named;
otherwise route recovery. Do not cite "oscillatory matrix completion" or
"sign-regular completion" without an exact theorem statement, preconditions,
and non-circularity audit.

### Rejected Or Non-Terminal Bezoutian Uses
- A fixed-denominator Bezoutian test proves only `b in Omega_i` for one `i`;
  it is an encoding, not an existence theorem.
- Four separate feasible denominator tests do not produce one common `b`.
- A common storage matrix or common certificate is stronger than the target and
  cannot be used as an equivalent formulation without a completeness theorem.
- A numerical SDP status, floating dual ray, or sampled-frequency test is not
  a completion theorem or obstruction.

## Final Interval-Family Bridge Obligations
These obligations are separate from the core common-numerator bridge. They
must be discharged after one common vertex numerator has been obtained, not
used to create the numerator.

| ID | Statement shape | Status | Owner before terminal use |
|---|---|---|---|
| `final:vertex_pattern` | The four quintic Kharitonov vertices are the accepted alternating endpoint vertices `k1=(l1,u2,u3,l4,l5)`, `k2=(u1,l2,l3,u4,u5)`, `k3=(u1,u2,l3,l4,u5)`, `k4=(l1,l2,u3,u4,l5)`. | provisionally accepted; source audit still required before terminal proof | Source Theorem Scout or Verifier audit |
| `final:robust_stability_to_vertices` | Robust Hurwitz stability of `K` gives all four vertices Hurwitz, and every denominator in `K` is Hurwitz. | sourced/accepted reading | Verifier audit in final proof |
| `final:fixed_b_vertex_to_interval` | If one fixed exact `P^5` numerator is SPR for all four vertices, then it is SPR for every denominator in `K`. | sourced from fixed-numerator Kharitonov SPR reduction; conditional on one common vertex numerator | Source Theorem Scout/Verifier audit |
| `final:strict_P5_convention` | The terminal numerator is exact order five, real, and independent of `a`; WSPR and lower-order numerators are non-terminal unless lifted. | sourced target contract | Verifier audit |
| `final:exact_certificates` | Every asserted positivity on `[0,infty)` has exact Sturm, Markov-Lukacs/SOS, CAD/QE, or equivalent certificate with strict margin. | computational obligation for any explicit construction or obstruction | Computation Auditor |

## Generator-Readiness Assessment
No current branch is generator-ready for a proof of the original target.

Reasons:
- `core:HB_slots_to_common_WSPR` is unsourced and near-target; the conditional
  WSPR-to-`P^5` lift cannot run without a common strict WSPR seed.
- `core:Bezoutian_four_cone_completion` is unsourced and near-target; fixed
  Bezoutian/Hermite criteria are only per-denominator encodings.
- Broad statements such as `common_P5_four_vertices` or universal common-WSPR
  are explicitly near-target and cannot be treated as sourced proof inputs
  without an independent source or exact computation certificate.
- Local one-pole cells, stress-box witnesses, exact dual formats, failed
  deterministic rules, and failed obstruction searches are non-terminal.
- No exact robust endpoint obstruction with no-common-`P^5` certificate exists.

Conditional sublemmas that could be proved later:
- the finite-family WSPR-to-`P^5` lift, after a common WSPR seed and strict
  margins are supplied;
- candidate-specific fixed-denominator positivity certificates, after a
  numerator or endpoint box is supplied.

These conditional sublemmas do not form a generator-ready terminal DAG.

## Recommended Next Owner
For this active bridge-isolation branch, the result is `RESTART_OBLIGATION`.
The Regulator-after-Synthesis-4 queue has already consumed the positive cell
audit, direct HB cell audit, conic obstruction search, counterexample
generation/replay, and this bridge-isolation slot without producing a proof
DAG or exact obstruction.

Recommended next owner from the branch queue:

```text
Orchestrator using proof-recovery workflow
target = recovery/branch_recovery_after_synthesis_4.md
```

If the Orchestrator instead keeps one of these two bridge routes alive, the
smallest non-generator sidecar is:

```text
Computation Auditor
task = exact semialgebraic certificate or refutation for a sharply declared
       local common-WSPR or Bezoutian/common-intersection bridge
```

## Non-Terminal Warnings Preserved
- Common WSPR is not the target unless one common exact `P^5` lift is supplied.
- Empty WSPR evidence is not a counterexample to the accepted SPR target.
- Fixed-denominator encodings do not prove a common numerator exists.
- Pairwise, local-cell, common-storage, sampled-frequency, and solver-status
  evidence is not terminal.
- Missing source material is restart state, not a proof or disproof.

SKETCHER_DONE output=sketch/common_wspr_or_bezoutian_bridge_plan_1.md
