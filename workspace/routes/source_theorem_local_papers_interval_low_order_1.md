# Source Theorem Package

## Filled Inputs
- Problem file: `problem_5th_interval_family.md`
- Lemma or target statement: `sketch/target_contract.md`
- Proof obligation: audit local `papers/` and source material for interval-polynomial robust SPR synthesis theorems, especially low-order interval cases and fifth-order interval-family claims
- Candidate theorem name: local low-order interval-polynomial robust SPR synthesis package
- Research/query outputs: local source markdown, rendered/key PDF pages, and prior route packets listed below
- Output file: `routes/source_theorem_local_papers_interval_low_order_1.md`

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `STATUS.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `sources/interval_systems_robust_spr_synthesis.md`
- `Design of Robust Strictly Positive Real Transfer Functions.raw.txt`
- `chinese_pages/page-1.png`
- `chinese_pages/page-2.png`
- `chinese_pages/page-3.png`
- `chinese_pages/page-4.png`
- `routes/source_theorem_packet_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `routes/source_theorem_obreschkoff_wspr_lift_1.md`
- `routes/synthesis_7.md`
- `papers/WY1999j.pdf`
- `papers/WY1999ja.pdf`
- `papers/YH1999j.pdf`
- `papers/YW1999c.pdf`
- `papers/YWT1999c.pdf`
- `papers/YW2000c.pdf`
- `papers/YW2001ja.pdf`
- `papers/YW2001ja1.pdf`
- `papers/YWA2004j.pdf`
- `papers/YWA2004ja.pdf`

No `STATUS.md`, `proof.tex`, or log file was edited. No proof was written, no verifier was run, and no subagent was spawned.

## Audit Conclusion

The local paper package does not contain a positive theorem for fifth-order interval-polynomial robust SPR synthesis.

The exact positive interval theorem available locally is the low-order theorem through order `n <= 4`. The local material also contains positive theorems for two-polynomial convex combinations/segments, including fifth-order and arbitrary-order segments. Those segment theorems do not supply one common numerator for all four Kharitonov vertices of a fifth-order interval family. The scanned interval-systems source explicitly treats interval families of order greater than four as an open, conjecturally positive problem with no counterexample known to the authors.

Therefore the current target is exactly the first high-order interval-family case singled out by the local sources: `n = 5`.

## PDF Extraction and Scope Audit

| Local file | Extraction status | Relevant statement recovered | Use status |
|---|---|---|---|
| `papers/WY1999j.pdf` | Type3 text garbled; title page rendered | "A new approach to robust synthesis of strictly positive real transfer functions"; algorithmic WSPR/SPR-region method; no exact fifth-order interval theorem on inspected title/abstract | background only |
| `papers/WY1999ja.pdf` | searchable Chinese text and rendered title page | Complete characterization/robust synthesis method; low-order stable interval polynomial sets and low-order stable polynomial segments have necessary and sufficient conditions; high-order cases are reported effective numerically | supports low-order scope and algorithmic status |
| `papers/YH1999j.pdf` | image-only; title page rendered | "A necessary and sufficient condition on robust SPR stabilizability for low degree systems"; abstract states low-degree `n <= 3` two-polynomial/segment condition | low-degree segment/interval background, not fifth-order |
| `papers/YW1999c.pdf` | Type3 text garbled; title page rendered | notes on definitions of SPR/MSPR/WSPR | definition background only |
| `papers/YWT1999c.pdf` | Type3 text garbled; title page rendered | complete characterization of SPR regions in coefficient space; explicit low-order criteria | fixed-denominator/region background only |
| `papers/YW2000c.pdf` | Type3 text partly garbled; title page rendered | design method; abstract states necessary and sufficient conditions for robust SPR design of low-order `n <= 4` polynomial segments or interval polynomials | supports low-order scope |
| `papers/YW2001ja.pdf` | image-only; title page rendered | robust SPR synthesis for fourth-order convex combinations; abstract is two fourth-order polynomials | segment only |
| `papers/YW2001ja1.pdf` | Type3 text garbled; title page rendered | same fourth-order convex-combination paper/version | segment only |
| `papers/YWA2004j.pdf` | Type3 text garbled; title page rendered | "Robust strictly positive real synthesis for polynomial families of arbitrary order"; abstract is for any two nth-order polynomials `a(s),b(s)` and their convex combination | arbitrary order segment only |
| `papers/YWA2004ja.pdf` | rendered title page; text mostly readable visually | Chinese version of arbitrary-order polynomial-family result; abstract is again two nth-order polynomials and their convex combination | arbitrary order segment only |
| `sources/interval_systems_robust_spr_synthesis.md` / `chinese_pages/*.png` | image-only source markdown plus visual inspection | explicitly asks the interval-system problem for order greater than four and states no counterexample found, conjecturing a positive answer | open-problem evidence |

## Theorem Candidate A
- Name: low-order interval-polynomial robust SPR synthesis theorem.
- Exact usable statement:
  - For a monic interval polynomial family
    `K={s^n+a_1 s^(n-1)+...+a_n : a_i in [a_i^-,a_i^+]}`,
    if `K` is robustly Hurwitz stable and `n <= 4`, then there exists one fixed real polynomial `b(s)` such that `b(s)/a(s)` is strictly positive real for every `a(s) in K`, in the source's SPR convention.
  - The source gives this in components:
    - Definition 11.1: SPR means `b in P^n`, `a in H^n`, and `Re[b(j omega)/a(j omega)] > 0` for every real `omega`.
    - Lemma 11.3: an interval family is robustly stable iff its four Kharitonov vertex polynomials are in `H^n`.
    - Lemma 11.4: for a fixed numerator `b`, SPR on the whole interval family is equivalent to SPR on the four Kharitonov vertices.
    - Theorem 11.7: for low order `n <= 3`, the four Kharitonov vertices of a stable interval family have nonempty common monic WSPR region.
    - Theorem 11.9: for the four Kharitonov vertices of a fourth-order stable interval family `K`, there is a fixed `b(s)` such that `b(s)/a(s)` is SPR for every `a(s) in K`.
- Source or derivation route:
  - `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, Definition 11.1/11.2, Lemmas 11.3/11.4, Theorems 11.7/11.9, and the low-order summary.
  - `papers/WY1999ja.pdf` and `papers/YW2000c.pdf` title/abstract/scope statements agree that low-order interval/segment cases are necessary and sufficient.
  - The scanned interval-systems source page 2 states that robust stability is sufficient and necessary for arbitrary polynomial segments and low-order `n <= 4` interval polynomials.
- Locator:
  - Definitions: source lines 90-103.
  - Lemma 11.3 and Lemma 11.4: source lines 1748-1814.
  - Low-order summary: source lines 70-82 and 1720-1728.
  - Theorem 11.7: source lines 2343-2374.
  - Theorem 11.9: source lines 3262-3292.
  - Post-Theorem 11.9 low-order summary and high-order warning: source lines 3311-3316.
  - Conclusion: source lines 4917-4935.
  - Scanned interval-systems paper: `chinese_pages/page-2.png`.
- Statement match: exact for `n <= 4`; unavailable for `n = 5`.

## Preconditions
| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic interval polynomial family | yes for source theorem and target | source interval notation lines 1748-1760; target file | supplied |
| Robust Hurwitz stability of the whole interval family | yes | target hypothesis; source Lemma 11.3 | supplied as hypothesis |
| Order `n <= 4` | needed for Candidate A | source Theorem 11.7/Theorem 11.9 and summaries | fails for current target |
| Four Kharitonov vertices in source convention | yes | source Lemma 11.3 and prior `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` | usable for reductions |
| Fixed numerator independent of denominator | yes | source Lemma 11.4 and target contract | supplied |
| Definition 11.1 strict `P^n` SPR, not WSPR | yes | source Definition 11.1/11.2; target contract | supplied, with WSPR lift obligations if used |

## Circularity and Strength Audit
- Equivalent to target: NO. Candidate A stops at `n <= 4`; the target is `n = 5`.
- Stronger than target: NO.
- Independent warrant: PASS for `n <= 4`; FAIL as a fifth-order interval theorem.

## Use in Current Proof
- Supported obligation: source-backed historical boundary and low-order analogy.
- Limitations: cannot be cited to prove the fifth-order target.
- Required next action: any positive route must supply a new fifth-order common-numerator theorem, construction, finite cover, or local derivation; any obstruction route must supply an explicit fifth-order interval family and exact no-common-`P^5` certificate.

## Theorem Candidate B
- Name: fixed-numerator Kharitonov vertex-to-interval SPR reduction.
- Exact usable statement: for a monic interval family `K` and its four Kharitonov vertices `k_1,...,k_4`, one supplied fixed real numerator `b(s)` works for every `a(s) in K` iff the same `b(s)` makes `b(s)/k_i(s)` SPR for each of the four vertices.
- Source or derivation route: source Lemma 11.4, with Definition 11.1 and the fixed-supplied-numerator audit already isolated in `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`.
- Locator: source lines 1800-1814; application after Theorem 11.9 at source lines 3286-3292.
- Statement match: adapted to `n = 5` as a reduction, not an existence theorem.

## Preconditions
| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Interval family and four Kharitonov vertices | yes | target and source convention | supplied |
| One already chosen fixed numerator `b` | yes | not supplied by this theorem | open for target |
| SPR convention for each denominator | yes | Definition 11.1 | supplied |

## Circularity and Strength Audit
- Equivalent to target: NO. It reduces verification for a supplied `b`; it does not assert such a `b` exists.
- Stronger than target: NO.
- Independent warrant: PASS as a bridge/reduction.

## Use in Current Proof
- Supported obligation: if a future packet supplies one exact `P^5` numerator and four exact vertex SPR certificates, this theorem transfers it to the whole interval family.
- Supported obstruction reduction: if a future packet proves no exact `P^5` numerator works for the four vertices, then no exact `P^5` numerator works for all of `K`.
- Limitations: does not prove nonemptiness of the four-way vertex SPR intersection.
- Required next action: keep as a final bridge, not as a proof.

## Theorem Candidate C
- Name: arbitrary-order two-polynomial segment theorem.
- Exact usable statement: for any two monic `n`th-order Hurwitz polynomials `a(s)` and `b(s)`, the Hurwitz stability of every convex combination `lambda b(s)+(1-lambda)a(s)`, `lambda in [0,1]`, is necessary and sufficient for the existence of one polynomial `c(s)` such that both `c(s)/a(s)` and `c(s)/b(s)` are SPR.
- Source or derivation route:
  - Theorem 11.10 in the source chapter.
  - `papers/YWA2004j.pdf` and `papers/YWA2004ja.pdf`, title/abstract pages: "polynomial families of arbitrary order" but the abstract is explicitly two-polynomial/convex-combination shaped.
  - `papers/YW2001ja.pdf` and `papers/YW2001ja1.pdf`: fourth-order convex-combination special case.
  - Bibliography in the source also lists fifth-order and sixth-order convex-combination papers, which are subsumed by Theorem 11.10.
- Locator:
  - Theorem 11.10 statement: source lines 3468-3487.
  - Proof completion and remarks: source lines 4094-4137.
  - Bibliography refs. 58-62: source lines 5135-5149.
  - `papers/YWA2004j.pdf`, rendered page 1.
  - `papers/YWA2004ja.pdf`, rendered page 1.
  - `papers/YW2001ja.pdf`, rendered page 1.
  - `papers/YW2001ja1.pdf`, rendered page 1.
- Statement match: exact for two-polynomial segments, including fifth-order segments; unavailable for full interval boxes.

## Preconditions
| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Exactly two endpoint polynomials | no for target | segment theorem | blocker for interval family |
| Hurwitz stability of the whole segment | yes for theorem | follows for any segment inside a robust interval family, but only pairwise | pairwise supplied |
| One common numerator for those two endpoints | theorem conclusion | theorem | pairwise only |
| One common numerator for all four Kharitonov vertices | yes for target | not supplied by segment theorem | open |
| Four-way gluing from pairwise segment numerators to one numerator | yes if this route is used | no local source found | open |

## Circularity and Strength Audit
- Equivalent to target: NO.
- Stronger than target: NO. It is arbitrary in order but weaker in family shape.
- Independent warrant: PASS for segment use; FAIL for full interval-family settlement.

## Use in Current Proof
- Supported obligation: pairwise sanity check and possible ingredient for a future gluing route.
- Limitations: fifth-order convex-combination theorems do not imply the fifth-order interval theorem.
- Required next action: any segment-to-interval use requires a separate four-vertex gluing/common-intersection bridge.

## Theorem Candidate D
- Name: high-order interval-family positive theorem.
- Exact usable statement needed here: for every robustly Hurwitz stable monic interval family of order `n >= 5`, or at least `n = 5`, there exists one fixed exact-order numerator `b(s)` such that `b(s)/a(s)` is SPR for every denominator in the family.
- Source or derivation route: unavailable in the local material.
- Locator:
  - The source says it does not know whether the low-order segment-to-interval relationship holds for higher-order `n >= 5` systems: lines 3311-3312.
  - The source states that the higher-order stable interval-family question is still open, no counterexample has been found, and the authors conjecture a positive answer: lines 3448-3458.
  - The conclusion says the high-order interval-polynomial SPR synthesis problem remains under investigation: lines 4931-4935.
  - The scanned interval-systems paper page 2 asks the interval-system problem for order greater than four and reports no counterexample, conjecturing a positive answer.
- Statement match: unavailable.

## Preconditions
| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic fifth-order interval family | yes | target | supplied |
| Robust Hurwitz stability | yes | target | supplied as hypothesis |
| Positive fifth-order interval existence theorem | yes | no local paper supplies it | open |
| Non-circular warrant independent of target | yes | not found | fail |

## Circularity and Strength Audit
- Equivalent to target: YES for `n = 5`.
- Stronger than target: YES if stated for all `n >= 5`.
- Independent warrant: FAIL. The local papers identify this as open/conjectural rather than proved.

## Use in Current Proof
- Supported obligation: none as proof support.
- Limitations: cannot be cited as theorem; using it would be circular.
- Required next action: prove locally, find a new independent source, or pursue counterexample/obstruction.

## Focus Questions

### 1. Exact theorem for `n <= 4`

For low-order monic interval polynomial families, the local sources support:

```text
If K is a robustly Hurwitz stable monic interval polynomial family of order
n <= 4, then there exists one fixed real numerator b(s) such that b(s)/a(s)
is SPR for every a(s) in K.
```

The exact local source decomposition is: `n <= 3` via Theorem 11.7 and WSPR-to-SPR perturbation; `n = 4` via Theorem 11.9 for the four Kharitonov vertices plus Lemma 11.4 to pass from vertices to the whole interval family. The source summaries and `papers/YW2000c.pdf` state the low-order interval result as necessary and sufficient because robust stability is necessary for any SPR synthesis and sufficient for `n <= 4`.

### 2. Positive theorem for `n = 5` interval polynomials?

No local paper read states a positive theorem for full fifth-order interval polynomial families. The fifth-order-positive material is segment-shaped:

- Theorem 11.10 proves arbitrary-order two-polynomial segment synthesis.
- The bibliography and title-page audit identify a fifth-order convex-combination paper, but it concerns two endpoint polynomials.
- The 2004 arbitrary-order papers have broad titles, but their abstracts and theorem shape are two-polynomial convex-combination/segment statements.

These do not give one common numerator for the four Kharitonov vertices of a fifth-order interval family.

### 3. Kharitonov or finite-vertex synthesis conditions

Usable finite-vertex facts are:

- Lemma 11.3: robust stability of a monic interval family is equivalent to Hurwitz stability of the four Kharitonov vertices.
- Lemma 11.4: for one supplied fixed numerator `b`, interval-family SPR is equivalent to SPR on the four Kharitonov vertices.
- Theorem 11.9: when those four vertices come from a fourth-order stable interval family, a suitable fixed numerator exists.

Preconditions: monic interval family, real coefficient intervals, source Kharitonov vertex convention, strict Definition 11.1 SPR for the final numerator, and robust Hurwitz stability. For the current quintic target, the vertex reduction is usable, but the four-way common-numerator existence step remains open.

### 4. Is the current target the open high-order interval case?

Yes. The local sources set the boundary at interval families of order `n <= 4` and then explicitly ask the higher-order interval-family problem for `n >= 5`. The workspace target is `n = 5`, the first open high-order interval case under that division.

### 5. Usable packages and remaining bridges

Usable now:

- Definition 11.1/11.2: exact distinction between SPR (`P^n`) and WSPR (`P^(n-1)`).
- Theorem 11.4 / WSPR-to-SPR perturbation: conditional lift from a strict common WSPR seed to SPR, with a finite-family epsilon bridge still requiring explicit certification if data are used.
- Lemma 11.3: Kharitonov robust-stability reduction.
- Lemma 11.4: fixed-numerator interval-to-four-vertex SPR reduction.
- Theorem 11.9: terminal low-order interval theorem for `n = 4`, usable only as context/scope boundary.
- Theorem 11.10: arbitrary-order segment theorem, usable only for two-polynomial segments.
- Local-paper open-problem package: strong evidence that the full fifth-order interval theorem is not already supplied locally.

Remaining bridge obligations:

- Existence of one common exact `P^5` numerator for the four accepted quintic Kharitonov vertices.
- If using pairwise segments: a non-circular four-way gluing/common-intersection theorem, not merely pairwise common numerators.
- If using WSPR: a strict common quartic WSPR seed plus a certified common positive epsilon yielding exact `P^5` SPR for all vertices.
- If using computation: a complete finite cover or exact construction with robust Hurwitz, four-vertex SPR, strictness, endpoint/infinity, and coverage ledgers.
- If refuting: explicit interval endpoints, accepted Kharitonov vertices, robust Hurwitz certificate, and exact no-common-`P^5` certificate.
- Any high-order interval theorem citation must be sourced independently; the local papers mark that statement open/conjectural.

## Classification

`needs-local-derivation`

The low-order and segment source packages are usable within their stated scopes, but the fifth-order interval-family target is not settled by the local papers. The target remains a genuine proof-or-counterexample obligation.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_local_papers_interval_low_order_1.md
