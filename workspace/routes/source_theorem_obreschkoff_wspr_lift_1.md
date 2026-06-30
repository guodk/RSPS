# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `routes/synthesis_4.md`, rank 7, Obreschkoff/common-WSPR intersection plus simultaneous `P^5` lift
- Proof obligation: source theorem package for a common-HB-interlacing-to-common-WSPR theorem and a separate finite-family WSPR-to-Definition-11.1-SPR lift
- Candidate theorem name: Obreschkoff/common-WSPR intersection plus simultaneous exact `P^5` SPR lift
- Research/query outputs: local route packets, local source chapter, and focused web locators listed below
- Output file: `routes/source_theorem_obreschkoff_wspr_lift_1.md`

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_4.md`
- `routes/brainstorm_after_recovery_known_theorem_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/wspr_algorithm_failure_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_packet_1.md`
- `routes/source_theorem_four_way_gluing_1.md`
- `sketch/hb_slot_to_numerator_bridge_plan_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`

No `proof.tex`, proof candidate, canonical decomposition, or `STATUS.md` was
edited. No agents were spawned.

## Locators Searched

| Source or query | Relevant content found | Use status |
|---|---|---|
| Local source Definition 11.1/11.2, lines 90-103 | `P^5` numerator for SPR; `P^4` numerator for WSPR; strict positive real part on all real frequencies | usable definitions |
| Local source Theorem 11.4, lines 914-998 | For one Hurwitz denominator, a monic WSPR point can be perturbed in any monic degree-`n` direction into the SPR region for sufficiently small positive `epsilon` | usable for the conditional lift |
| Local source design procedure, lines 1476-1490 and 1568-1579 | For a finite family, a nonempty common WSPR intersection is the algorithmic input before taking a small `epsilon` into the common SPR intersection | supports finite-family lift shape, not WSPR existence |
| Local source Lemma 11.4, lines 1800-1813 | Fixed-numerator interval-to-four-Kharitonov-vertices SPR reduction | usable only after a common `P^5` numerator exists |
| Local source open-problem passage, lines 3448-3458 | Higher-order interval-family SPR synthesis is open/conjecturally positive in the source | blocks broad citation as settled |
| Ellard-Smigoc, arXiv `1701.07912`, lines 35-68 | Hermite-Biehler theorem: Hurwitz stability gives real interlacing roots of even/odd pieces | already usable via `routes/source_theorem_hb_interlacer_1.md` |
| Marcus-Spielman-Srivastava, Interlacing Families I, lines 287-300 and 360-370 | Common interlacing criterion: same-degree positive-leading polynomials have a common interlacing iff all nonnegative linear combinations are real-rooted | usable for denominator real-rooted/common-interlacer facts only |
| arXiv `math/0202240` | Geometric characterization of SPR/WSPR regions and WSPR-to-SPR construction; no universal high-order interval WSPR intersection theorem | algorithm/region background only |
| arXiv `math/0202242` | Low-order `n < 5` interval/segment existence theorem | order blocker for this target |
| arXiv `math/0210452` and University of Minnesota segment record | Arbitrary-order two-polynomial segment theorem | pairwise only; not four-vertex common WSPR |
| Web queries: `"Obreschkoff" "weak strictly positive real" WSPR common numerator`, `"Hermite-Biehler" "WSPR" "common" "numerator"`, `"weak monic SPR region" "Obreschkoff"`, `"common interlacing" "weak SPR" polynomial` | No source found for common-HB-interlacing implies a common quartic WSPR numerator | unavailable |

## Theorem Candidate A
- Name: Obreschkoff/common-HB-interlacing to common quartic WSPR numerator.
- Exact usable statement needed here:

```text
Let k_1,...,k_4 be the four monic quintic Kharitonov vertices of a
robustly Hurwitz stable fifth-order interval family. Write

  k_i(j omega)=E_i(t)+j omega O_i(t),  t=omega^2,
  E_i(t)=a_{1i}t^2-a_{3i}t+a_{5i},
  O_i(t)=t^2-a_{2i}t+a_{4i}.

Assume the Hermite-Biehler root data have the strict global slot order

  max_i e_{i1} < min_i o_{i1},
  max_i o_{i1} < min_i e_{i2},
  max_i e_{i2} < min_i o_{i2},

where E_i has roots e_{i1}<e_{i2} and O_i has roots o_{i1}<o_{i2}.
Then there exists one monic quartic

  c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4

such that c(s)/k_i(s) is WSPR for i=1,2,3,4, equivalently

  F^W_i(t)
    = (a_{1i}-x1)t^4
      + (x3-a_{1i}x2+a_{2i}x1-a_{3i})t^3
      + (a_{1i}x4-a_{2i}x3+a_{3i}x2-a_{4i}x1+a_{5i})t^2
      + (-a_{3i}x4+a_{4i}x3-a_{5i}x2)t
      + a_{5i}x4
    > 0

for every t>=0 and every i.
```

- Source or derivation route:
  unavailable. The sourced Hermite-Biehler and common-interlacing/Obreschkoff
  facts control real-rootedness and denominator root slots. They do not supply
  the numerator coefficients `x1,...,x4` satisfying the four strict affine
  half-line positivity systems.
- Locator:
  no exact locator found in the local SPR chapter, the prior source packets,
  arXiv SPR papers checked, the MSS common-interlacing source, or the focused
  web queries listed above.
- Statement match: unavailable.

### Candidate A Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family with accepted coefficient order | yes | `problem_5th_interval_family.md`, `sketch/target_contract.md` | supplied |
| Robust Hurwitz stability of the full interval family | yes | target hypothesis | supplied as hypothesis |
| Four Kharitonov vertices are Hurwitz | yes | Kharitonov theorem, source Lemma 11.3, target reading | supplied |
| Hermite-Biehler even/odd decomposition for monic quintics | yes | `routes/source_theorem_hb_interlacer_1.md`; Ellard-Smigoc locator | supplied |
| Strict global denominator slot separation for the four vertices | yes | `routes/source_theorem_hb_interlacer_1.md` | supplied as denominator geometry |
| Obreschkoff/common-interlacing theorem for real-rooted polynomials | yes only for denominator/interlacer facts | MSS Lemma 4.5 locator | supplied, but limited |
| Theorem turning denominator slot data into one common WSPR numerator | yes | no source found | open blocker |
| Avoidance of refuted slot template | yes | `routes/hb_slot_template_wspr_audit_1.md` | supplied as warning, not construction |

## Theorem Candidate B
- Name: explicit simultaneous finite-family WSPR-to-`P^5` SPR lift.
- Exact usable statement:

```text
Let a_1,...,a_m be Hurwitz monic quintics and let

  c(s)=s^4+x1 s^3+x2 s^2+x3 s+x4

be one monic quartic such that c(s)/a_i(s) is WSPR for every i. For

  a_i(j omega)=E_i(t)+j omega O_i(t),  t=omega^2,
  O_i(t)=t^2-a_{2i}t+a_{4i},

write F^W_i(t)>0 for the WSPR numerator polynomial. Set

  b_epsilon(s)=epsilon s^5+c(s),  epsilon>0.

Then

  F^{SPR}_{i,epsilon}(t)
    = F^W_i(t) + epsilon t^3 O_i(t).

Define

  epsilon_* =
    min_i inf { F^W_i(t)/(-t^3 O_i(t)) :
                t>=0 and t^3 O_i(t)<0 },

with the convention that the infimum over an empty set is +infinity. For
Hurwitz quintics this negative set is bounded; since F^W_i is strictly
positive, epsilon_*>0. Therefore every

  0 < epsilon < epsilon_*

gives one exact fifth-order real numerator b_epsilon(s) in P^5 such that
b_epsilon(s)/a_i(s) is SPR under Definition 11.1 for every i.
```

- Source or derivation route:
  local derivation from the audited `F_WSPR5` and `F_SPR5` formulas in
  `routes/computation_spr5_encoding_1.md`, consistent with source Theorem
  11.4. The source theorem gives the one-denominator sufficiently-small
  perturbation statement; finiteness lets one take the minimum allowable
  `epsilon` across the four vertices. The displayed `b_epsilon=s^5 epsilon+c`
  gives an explicit common direction and preserves Definition 11.1 because
  its leading coefficient is positive.
- Locator:
  local source Theorem 11.4, lines 914-998; local source design procedure,
  lines 1568-1579; `routes/computation_spr5_encoding_1.md`, SPR5/WSPR5
  formulas.
- Statement match: adapted/local bridge from sourced theorem and audited
  formulas.

### Candidate B Preconditions

| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Finite family of Hurwitz quintic denominators | yes | four Kharitonov vertices under robust stability | supplied |
| One common monic quartic WSPR numerator | yes | Candidate A or computation certificate | open blocker |
| Strict WSPR positivity on all `t>=0` | yes | exact certificate required for the chosen `c` | open until Candidate A/certificate exists |
| Exact `F_WSPR5` and `F_SPR5` encodings | yes | `routes/computation_spr5_encoding_1.md` | supplied |
| One common perturbation direction | yes | choose `alpha(s)=s^5` | supplied by statement |
| One common positive epsilon | yes | finite minimum `epsilon_*` above | locally derivable after WSPR seed |
| Exact-order-five numerator in Definition 11.1 | yes | `b_epsilon` has leading coefficient `epsilon>0` | supplied |
| Optional replayable numeric epsilon | needed for a certificate-based proof | Sturm/CAD/SOS or exact minimization after explicit data | open until explicit WSPR seed exists |

## Component Bridge Ledger

| Component | Where justified | Status |
|-----------|-----------------|--------|
| SPR uses `b in P^5`; WSPR uses `c in P^4` | Definition 11.1/11.2, local source lines 90-103 | supported |
| Four-vertex interval reduction for a fixed numerator | source Lemma 11.4, lines 1800-1813 | conditional on common `P^5` numerator |
| HB denominator slot data from robust quintic stability | `routes/source_theorem_hb_interlacer_1.md` | supported |
| Obreschkoff/common-interlacing for real-rooted denominator pieces | MSS Lemma 4.5 and prior HB packet | supported for real-rooted/common-interlacer facts |
| Common denominator interlacing implies common quartic WSPR numerator | no source found; not the refuted template; not generic convex gluing | open blocker |
| Refuted slot template is avoided | `routes/hb_slot_template_wspr_audit_1.md` | supported warning |
| WSPR seed lifts to exact `P^5` numerator for the same finite family | Theorem 11.4 plus displayed epsilon bridge | conditionally supported |
| Common WSPR or WSPR failure is terminal for the target | target contract and source Example 11.10 warning | rejected |

## Circularity and Strength Audit
- Equivalent to target:
  - Candidate A alone: NO. It proves a WSPR sufficient route, not the full
    SPR target.
  - Candidate A plus Candidate B plus Lemma 11.4: UNCLEAR/near-core. Under
    the already-supplied HB-slot consequence of robust stability, it would
    settle the original fifth-order target positively.
- Stronger than target:
  - Candidate A is stronger than needed in method: it demands a common WSPR
    seed, while the target only asks for a common `P^5` SPR numerator.
  - Candidate B is not stronger than target; it is a conditional bridge from
    a stronger WSPR seed to the target numerator class.
- Independent warrant:
  - Hermite-Biehler and common-interlacing denominator facts: PASS.
  - Candidate A numerator theorem: FAIL/UNCLEAR. No independent source or
    derivation route is recorded.
  - Candidate B finite-family lift: PASS conditional on a common strict WSPR
    seed, with exact epsilon still to be certified once data are explicit.

## Equivalence Smoke Tests
- Exact-match: Candidate A is not the original interval-family theorem, but
  after the accepted HB-slot reduction it is a new common-numerator existence
  lemma for the active positive route.
- Reformulation: Obreschkoff/common interlacing concerns real-rootedness of
  linear combinations. Expanding definitions does not turn it into the
  four-polynomial inequalities `F^W_i(t)>0`.
- Parameter: choosing `epsilon` in Candidate B is a perturbation bridge, not a
  change of target. The final numerator has exact degree five.
- Extremal-domain: Candidate B needs strict positivity on the whole half-line
  `t>=0`; an exact certificate should handle `t=0`, the negative set of
  `O_i`, and infinity.
- Rigidity: no equality or uniqueness statement makes the four WSPR regions
  share a point.
- Boundary: WSPR remains non-terminal; empty WSPR is not an obstruction to
  SPR, and a WSPR-only success must be lifted.
- Strength: a universal Candidate A theorem would be a significant new
  sufficient theorem for the first open interval case, despite being narrower
  than arbitrary common SPR.
- Source-dependence: the local source explicitly says the higher-order
  interval-family problem is open/conjectural; Candidate A cannot be inferred
  from that chapter.

## Use in Current Proof
- Supported obligation:
  - The exact finite-family lift from one common strict quartic WSPR numerator
    to one common exact `P^5` SPR numerator can be used as a conditional bridge.
  - The bridge may take the explicit form `b_epsilon(s)=epsilon s^5+c(s)`.
  - Once such `b_epsilon` works for the four vertices, source Lemma 11.4
    transfers the same fixed numerator to the whole interval family.
- Limitations:
  - No theorem or locator was found proving that common HB/Obreschkoff
    denominator data imply a common quartic WSPR numerator for the four
    quintic Kharitonov vertices.
  - The refuted HB WSPR slot template remains refuted and cannot be reused.
  - Generic Helly/KKM or pairwise segment synthesis does not supply Candidate
    A.
  - The lift does not help until a common WSPR seed is actually established.
- Required next action:
  - Do not send this branch to Generator as a proof route.
  - If kept, the smallest missing owner is Generator/Computation Auditor for a
    local derivation or exact semialgebraic certificate of Candidate A under
    the global slot hypotheses, explicitly avoiding the refuted template.
  - Alternatively resketch toward a direct `P^5` construction, since direct
    `P^5` diagnostics in `routes/direct_hb_two_quadratic_spr5_audit_1.md`
    remain viable while common-WSPR is unsourced.

## Classification

`needs-local-derivation`

The finite-family WSPR-to-`P^5` SPR lift is conditionally supported, but the
load-bearing common-WSPR existence theorem from HB/Obreschkoff denominator
data has no independent source and is a new bridge lemma for this route.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_obreschkoff_wspr_lift_1.md
