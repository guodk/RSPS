# Source Theorem Package

## Inputs Read

- `/home/gdk/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `papers/YWA2003c.pdf`
- `papers/WY2001c.pdf`
- `papers/WY2001j.pdf`
- `papers/YW2001c.pdf`
- `papers/YW2001j.pdf`
- `papers/YWX2003c.pdf`

Extraction audit:

- Used `mutool info` on all six PDFs.
- Used `mutool draw -F text -o - ...` where text extraction existed.
- `WY2001c.pdf` and `YW2001c.pdf` are image-only under text extraction; I rendered them to temporary page images and inspected the theorem pages visually.
- `YWA2003c.pdf` and some journal PDFs have Type3-garbled formula text; exact statements below are cross-checked against readable page text and the clean chapter extraction in `sources/design_of_robust_strictly_positive_real_transfer_functions.md`.

## Theorem Candidate

- Name: local polynomial-segment and common-SPR-numerator theorem packages.
- Exact usable statement: split into packages P0-P7 below.
- Source or derivation route: local source chapter plus the requested local PDFs.
- Locator: source chapter lines 90-103, 1722-1813, 3248-3312, 3448-3458, 3480-4106; PDF page locators listed per package.
- Statement match: adapted for the current fifth-order interval target; exact for two-polynomial segment subproblems only.

## Package Ledger

### P0. SPR Degree Convention

- Exact usable statement: `P^n` is the set of real nth-order polynomials; `H^n` is the subset of nth-order Hurwitz stable polynomials. For `p(s)=b(s)/a(s)`, `p in SPR` means `b in P^n`, `a in H^n`, and `Re p(j omega)>0` for every real `omega`. `WSPR` instead uses `b in P^{n-1}`.
- Source: source chapter Definition 11.1 and 11.2, lines 90-103; same convention appears in the theorem papers as biproper/equal-order SPR.
- Degree and monicity audit: denominator segment theorems are stated for monic endpoint denominators. The target denominator family is monic. The numerator is exact order `n`; no independent monicity condition on the numerator is part of Definition 11.1. Several constructions first build a WSPR numerator of order `n-1` and then perturb by a small multiple of an arbitrary monic nth-order polynomial to obtain an SPR numerator of exact order `n`.
- Classification: `usable`.

### P1. Fixed-Numerator Segment Endpoint Reduction

- Exact usable statement: for a polynomial segment with endpoint denominators `a1(s), a2(s)`, a fixed polynomial `b(s)` makes `b(s)/a(s)` SPR for every denominator on the segment iff `b(s)/a1(s)` and `b(s)/a2(s)` are SPR.
- Source: source chapter Lemma 11.2, lines 1735-1746; also `WY2001c.pdf`, page 2, Lemma 2.
- Scope: all orders, fixed numerator already chosen.
- Strictness: strict SPR at endpoints is equivalent to strict SPR throughout the segment.
- Classification: `usable` as a verification reduction for one fixed numerator on one segment.

### P2. Fixed-Numerator Interval Vertex Reduction

- Exact usable statement: for an interval polynomial family `K` with four Kharitonov vertices `a_i(s)`, a fixed polynomial `b(s)` works for every `a(s) in K` iff `b(s)/a_i(s)` is SPR for all four vertices.
- Source: source chapter Lemma 11.4, lines 1800-1813; `WY2001c.pdf`, page 2, Lemma 4; `YW2001j.pdf`, page 2, Lemma 2 for the fourth-order paper.
- Scope: all orders for a fixed `b`; it is not an existence theorem for finding `b`.
- Bridge note: for the current quintic target, the exact fifth-order Kharitonov sign pattern is still a notation/source bridge because the chapter display uses an ellipsis for higher coefficients.
- Classification: `needs-bridge-lemma` for final target use until the fifth-order vertex-sign expansion is recorded; otherwise usable as a fixed-`b` reduction.

### P3. Low-Order Segment Theorem

- Exact usable statement: if two endpoint denominators form a stable polynomial segment of order `n <= 4`, then there exists a fixed polynomial making the endpoint ratios, and hence all segment ratios, SPR.
- Source: `WY2001c.pdf`, page 2, Theorem 1 for `n <= 3` and Theorem 3 for fourth-order segments; source chapter Theorem 11.8, lines 3248-3259.
- Scope: segment only, not an interval-family theorem except via additional fourth-order arguments.
- Classification: `not-applicable` to the fifth-order interval target, except as historical evidence.

### P4. Fourth-Order Interval Theorem

- Exact usable statement: for a robustly stable fourth-order interval polynomial family, there exists a fixed polynomial `b(s)` such that `b(s)/a(s)` is SPR for every member of the interval family.
- Source: `YW2001j.pdf`, pages 1-4, Theorem 1; `WY2001c.pdf`, page 2, Theorem 4; source chapter Theorem 11.9, lines 3262-3272.
- Scope: interval families of order four only.
- Classification: `not-applicable` to the fifth-order target. It cannot be applied after reducing or freezing one fifth-order coefficient unless a separate object bridge proves the reduced problem implies the original fifth-order statement.

### P5. Fifth-Order Segment Theorem

- Exact usable statement: for two monic quintic Hurwitz polynomials
  `a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5` and
  `b(s)=s^5+b1 s^4+b2 s^3+b3 s^2+b4 s+b5`,
  there exists a polynomial `c(s)` such that `c(s)/a(s)` and `c(s)/b(s)` are both SPR iff
  `lambda b(s)+(1-lambda)a(s) in H^5` for every `lambda in [0,1]`.
- Source: `YW2001c.pdf`, page 2, Theorem 1; page 3-4 show construction through a quartic WSPR numerator and a small fifth-order perturbation.
- Degree and strictness: the paper's Definition 1 uses biproper/equal-order SPR; its Lemma 5 perturbs an order-four numerator by a small multiple of an arbitrary monic fifth-order polynomial, giving an exact order-five SPR numerator. Strict positivity is `Re c(j omega)/a(j omega)>0` and similarly for `b`.
- Scope: exactly one two-endpoint segment. The numerator may depend on that segment.
- Classification: `needs-bridge-lemma` for the current interval-family proof strategy; usable only for a single segment obligation.

### P6. Arbitrary-Order Segment Theorem

- Exact usable statement: for monic `a(s), b(s) in H^n`, there exists a polynomial `c(s)` such that `c(s)/a(s)` and `c(s)/b(s)` are both SPR iff the whole segment `lambda b(s)+(1-lambda)a(s)` is in `H^n` for every `lambda in [0,1]`.
- Source: `YWA2003c.pdf`, page 1 abstract and page 2 Theorem 1, with Type3-garbled formulas but readable statement; clean source chapter Theorem 11.10, lines 3480-3487, proof outline lines 4094-4099. Lemma 11.20, lines 4047-4074, records the exact-order perturbation from WSPR to SPR.
- Degree and monicity: endpoints are monic nth-order denominators. The numerator produced for SPR is exact order `n`; no numerator monicity is required by the target convention.
- Scope: arbitrary-order two-polynomial segment, including `n=5`.
- Classification: `needs-bridge-lemma` for current fifth-order interval or atlas use; usable only as a two-denominator segment theorem.

### P7. Discrete-Time Segment Theorem

- Exact usable statement: for two Schur-stable endpoint polynomials, Schur stability of their convex combination is necessary and sufficient for an equal-order polynomial numerator making both discrete-time ratios SPR.
- Source: `YWX2003c.pdf`, pages 1-3, Theorem 2; it derives the discrete-time theorem from the continuous-time segment theorem via a bilinear transform.
- Scope: discrete time, Schur stability, unit disk. The current target is continuous-time Hurwitz stability.
- Classification: `not-applicable`.

### P8. Same-Even/Odd and Low-Degree Structured Interval Notes

- Exact usable statement: `WY2001j.pdf` discusses known Hermite-Biehler/positive-pair facts and cites Hollot-Huang-style low-degree or same-even/same-odd interval synthesis results. It does not provide a fifth-order interval theorem or a four-vertex common `P^5` numerator theorem.
- Source: `WY2001j.pdf`, pages 1-2.
- Classification: `not-applicable` to the current segment/common-`P^5` bridge, except as background that structured subfamilies can be easier than the general interval family.

## Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Denominators are monic quintics | Yes for target and P5/P6 segment use | `problem_5th_interval_family.md`; `sketch/target_contract.md`; P5/P6 theorem statements | supplied |
| Denominators are Hurwitz stable | Yes | Target hypothesis for all interval members; Kharitonov reduction in target contract; segment theorem additionally needs every point on the selected segment Hurwitz | supplied for target globally only after robust-stability proof/certificate; segment-specific checks still needed per application |
| Exact SPR convention uses `P^5` numerator | Yes | P0, source lines 90-103 | supplied |
| Same numerator is fixed across all denominators under discussion | Yes | Target contract; P1/P2 reductions | open for interval proof; segment theorem only fixes numerator per segment |
| Segment is a two-endpoint convex combination | Yes for P5/P6 | P5/P6 theorem statements | must be proved for any attempted atlas/cell reduction |
| Segment Hurwitz stability iff condition | Yes for P5/P6 | P5/P6 theorem statements; can be checked by separate robust-stability methods | application-specific |
| Four Kharitonov vertices correctly expanded for `n=5` | Yes for interval-to-vertices bridge | Source lines 1762-1796, target contract notes ellipsis | needs bridge/source expansion |
| Gluing from several segment numerators to one common numerator | Yes for interval family or boundary-sector atlas if using P5/P6 | Not found in local papers | open blocker |
| Uniform strictness/endpoint handling on open boundary sectors | Yes for atlas use near Hurwitz boundary | Not supplied by segment theorem alone | open bridge |
| Constructive exact certificate for the numerator | Needed if replacing Bernstein certificates with verifiable explicit selectors | P5/P6 proofs are constructive but not packaged as exact rational/algebraic certificate data | needs local derivation or computation audit |

## Circularity and Strength Audit

- Equivalent to target: NO for P5/P6 alone. They solve a two-polynomial segment, not a fifth-order interval family.
- Equivalent to target: YES/UNCLEAR for any claimed theorem saying every robustly Hurwitz fifth-order interval family has a common `P^5` numerator. No such theorem was found locally; using that claim would be circular unless independently sourced or locally proved.
- Stronger than target: NO for segment theorem; it is narrower in domain.
- Stronger than target: YES for an arbitrary high-order interval theorem, but local material explicitly does not provide one.
- Independent warrant: PASS for P5/P6 as segment theorems, using the local papers and chapter.
- Independent warrant: FAIL for four-vertex gluing/common-intersection beyond fixed-`b` reductions; no local theorem supplies it.

## Use in Current Proof

- Supported obligation: If a current proof branch isolates a single two-denominator quintic segment and proves that every polynomial on that segment is Hurwitz stable, P5/P6 supply existence of a common exact-order-five SPR numerator for those two endpoints and hence for the segment by P1.
- Supported obligation: If a candidate fixed `b(s)` is already produced for all four Kharitonov vertices, P2 can reduce all-member interval verification to the vertices after the exact fifth-order vertex pattern is recorded.
- Limitation: P5/P6 do not say that the same numerator works for two different segments, for all four Kharitonov vertices, for a 5D interval box, or for a boundary-sector cell. Segmentwise numerators may vary with the segment.
- Limitation: the papers' high-order constructive methods are not exact certificate packages in the current Bernstein/Sturm sense; a computation/audit bridge is needed before replacing explicit cell certificates.
- Required next action: use P5/P6 only as local segment subroutines. Any route that tries to replace cell-by-cell Bernstein certificates must add a separate bridge lemma or local derivation proving common-numerator gluing over the relevant finite vertex set, cell, or atlas sector.

## Focus Questions

1. Exact segment theorem: P5 gives the `n=5` version and P6 gives arbitrary `n`. The theorem is: for two monic same-order Hurwitz endpoint denominators, a common exact-order numerator exists for the two SPR ratios iff the whole denominator segment is Hurwitz stable. Strictness is strict real-part positivity on the imaginary axis. The numerator degree convention is exact `P^n`; no numerator monicity is required by Definition 11.1. The theorem is for a two-polynomial segment, not for an interval family.

2. Coverage of `n=5` polynomial segments: yes. `YW2001c.pdf` is specifically the fifth-order segment paper, and `YWA2003c.pdf`/Theorem 11.10 supersedes it for arbitrary order. This can replace a proof obligation only when the object is genuinely one stable segment. It cannot by itself replace multidimensional cell Bernstein certificates requiring one numerator over an entire cell or four Kharitonov vertices.

3. Interval polynomials beyond `n<=4`: no usable theorem found. The local material explicitly states that higher-order interval-family synthesis is open/conjecturally positive: source lines 3311-3312 and 3453-3458; `YWA2003c.pdf` Remark 6 also says high-order interval systems are under investigation. The theorem package for intervals stops at fourth order.

4. Bridge obligations for current fifth-order interval family or boundary-sector atlas:
   - record the exact quintic Kharitonov vertex pattern;
   - prove robust Hurwitz stability for every segment to which P5/P6 is applied;
   - prove a common-numerator gluing/intersection theorem from segmentwise data to one `P^5` numerator for all required vertices or all denominators in the cell;
   - preserve exact-order SPR, not WSPR, through any perturbation;
   - handle strictness uniformly on closed cells or open boundary sectors;
   - provide exact numerator/certificate data if the branch is meant to replace Bernstein/Sturm certificates.

5. Classification summary:

| Package | Classification | Reason |
|---------|----------------|--------|
| P0 SPR degree convention | `usable` | Exact local definition matches target `P^5`. |
| P1 fixed-numerator segment endpoint reduction | `usable` | Valid fixed-`b` reduction for one segment. |
| P2 fixed-numerator interval vertex reduction | `needs-bridge-lemma` | Needs exact quintic vertex-pattern bridge before final use. |
| P3 low-order segment theorem | `not-applicable` | Stops at `n<=4`; current target is `n=5`. |
| P4 fourth-order interval theorem | `not-applicable` | Stops at fourth-order intervals. |
| P5 fifth-order segment theorem | `needs-bridge-lemma` | Usable for one segment, but insufficient for interval/cell common numerator. |
| P6 arbitrary-order segment theorem | `needs-bridge-lemma` | Includes `n=5` segments, but no four-way/interval gluing. |
| P7 discrete-time segment theorem | `not-applicable` | Schur/discrete-time theorem, not current Hurwitz target. |
| P8 same-even/odd and low-degree notes | `not-applicable` | Background only; no general fifth-order interval package. |

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_local_papers_segment_spr_synthesis_1.md
