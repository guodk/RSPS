# Source Theorem Package

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/source_theorem_scout.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/SKILL.md`
- `/data/guodk/project/InformalProver/.agents/skills/source-theorem/reference-source-theorem-package.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_7.md`
- `routes/brainstorm_after_synthesis_6_bridge_reduction_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/one_parameter_spr5_continuation_certificate_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/source_theorem_packet_1.md`
- `logs/source_theorem_scout_1.md`
- `sources/design_of_robust_strictly_positive_real_transfer_functions.md`
- `Design of Robust Strictly Positive Real Transfer Functions.raw.txt`
- `sources/interval_systems_robust_spr_synthesis.md`

## Theorem Candidate
- Name: fixed-numerator Kharitonov vertex-to-interval SPR bridge, with quintic Kharitonov vertex sign ledger.
- Exact usable statement: Let
  `K={a(s)=s^n+a_1 s^{n-1}+...+a_n : a_i in [a_i^-,a_i^+]}` be a monic interval polynomial family, and let `k_1,...,k_4` be its four Kharitonov vertex polynomials in the source convention. For one supplied fixed real numerator `b(s)` of the order required by Definition 11.1, the same `b` satisfies `b(s)/a(s) in SPR` for every `a(s) in K` if and only if `b(s)/k_i(s) in SPR` for `i=1,2,3,4`.
- Source or derivation route:
  - Definition 11.1 gives SPR as `b in P^n`, `a in H^n`, and `Re[p(j omega)]>0` for every real `omega`; see source lines 90-98.
  - Definition 11.2 gives WSPR separately as `b in P^{n-1}`; see source lines 101-103. It is not the target condition.
  - Lemma 11.3 is the Kharitonov robust-stability theorem for the four vertex polynomials; see source lines 1792-1796.
  - Lemma 11.4, attributed to Dasgupta and Bhagwat, is the interval SPR vertex theorem; see source lines 1800-1813.
  - The source later uses Lemma 11.4 in the supplied-numerator direction: after a `b` works on the four vertices of a fourth-order interval family, the same `b` works on all of `K`; see source lines 3286-3292.
  - Theorem 11.5 supplies a fixed-denominator SPR/WSPR region characterization. The converted theorem statement is OCR-fragile in its discriminant-sequence condition, but the formula for `Re[b(j omega)/a(j omega)]` as an even polynomial divided by `|a(j omega)|^2` is recorded at source lines 1177-1218 and is consistent with `routes/computation_spr5_encoding_1.md`.
- Locator:
  - Definitions: `sources/design_of_robust_strictly_positive_real_transfer_functions.md`, lines 90-103.
  - SPR/WSPR region notation: same source, lines 114-138.
  - Kharitonov vertices and Lemmas 11.3-11.4: same source, lines 1748-1814.
  - Fixed-`b` use of Lemma 11.4 in Theorem 11.9 discussion: same source, lines 3262-3292.
  - Theorem 11.5 and real-part formula: same source, lines 1144-1218.
- Statement match: adapted. The source lemma is stated for order `n`; the target uses the `n=5` specialization and Definition 11.1 for exact `P^5`.

## Exact Source Statement Recovery

### Definition 11.1
The source defines `P^n` as all nth-order real polynomials and `H^n` as nth-order Hurwitz stable polynomials. Definition 11.1 says `p(s)=b(s)/a(s)` is SPR when `b(s) in P^n`, `a(s) in H^n`, and `Re[p(j omega)]>0` for every real `omega`.

Audit consequences for the target:
- The numerator is exact order five when the denominator has order five.
- The source definition imposes no monicity condition on `b`.
- Strict positivity is `>0` on the imaginary axis for all real frequencies.

### Definition 11.2
Definition 11.2 is separate: WSPR uses `b(s) in P^{n-1}`, the same Hurwitz denominator condition, and the same strict real-part inequality. WSPR or lower-order evidence is therefore not terminal for the accepted `P^5` SPR target without a separate lift.

### Lemma 11.3
Lemma 11.3 states that if `k_1,...,k_4` are the four Kharitonov vertex polynomials of an interval family `K`, then `K` is robustly stable if and only if all four vertices lie in `H^n`.

### Lemma 11.4
Lemma 11.4 states the Kharitonov vertex-to-interval SPR reduction for an interval family `K` and its four Kharitonov vertices. The source wording uses "there exists a fixed polynomial `b(s)`" and then compares all of `K` with the four vertices. The later discussion after Theorem 11.9 applies Lemma 11.4 to the same already-selected `b`, so the package records the fixed-supplied-numerator reading as usable:

```text
if a supplied fixed b works for k_1,...,k_4, then the same b works for every a in K.
```

The converse needed for obstruction reduction is also available: if one fixed `b` works for every `a in K`, then it works on the four vertices because the vertices are members of `K`; this is also consistent with the "if and only if" wording of Lemma 11.4.

### Theorem 11.5
Theorem 11.5 concerns a fixed Hurwitz denominator `a(s)=s^n+a_1s^{n-1}+...+a_n` and a candidate numerator `b(s)=x_0s^n+x_1s^{n-1}+...+x_n` in `P^n union P^{n-1}`. The source defines an even polynomial

```text
f(omega)=sum_{l=0}^n c_l omega^{2(n-l)},
c_l=sum_{k=0}^n a_k x_{2l-k} (-1)^{l+k},
a_0=1,
```

with out-of-range `a_i,x_i` set to zero, and states an SPR/WSPR membership criterion using the revised sign list of the discriminant sequence of `f`. The converted text around the final discriminant condition is not clean enough to use as a standalone certificate here. For this package, Theorem 11.5 is supporting source material only; the exact `SPR5` half-line polynomial used in current computation packets is owned by `routes/computation_spr5_encoding_1.md`.

## Quintic Kharitonov Vertex Signs
For

```text
a(s)=s^5+a_1 s^4+a_2 s^3+a_3 s^2+a_4 s+a_5,
a_i in [l_i,u_i],
```

the accepted fifth-order Kharitonov vertices in coefficient order `(a_1,a_2,a_3,a_4,a_5)` are:

```text
k_1=(l_1,u_2,u_3,l_4,l_5),
k_2=(u_1,l_2,l_3,u_4,u_5),
k_3=(u_1,u_2,l_3,l_4,u_5),
k_4=(l_1,l_2,u_3,u_4,l_5).
```

This matches the accepted pattern in `sketch/target_contract.md` and the computation packets. Source audit caveat: the general source display at lines 1762-1785 prints the final four coefficients explicitly and suppresses earlier coefficients with an ellipsis, so the `a_1` sign for the quintic is not literally printed in that display. The signs above are the standard Kharitonov alternation for the named vertices in Lemma 11.3, and they are consistent with the explicit fourth-order source display at lines 2396-2418 and the source's higher-order examples. If a later Verifier requires a literal converted-source line for the suppressed `a_1` sign, route that narrow convention check to Definition Auditor or Source Theorem Scout with an external Kharitonov source. No computation packet should silently change these signs.

## Preconditions
| Precondition | Needed here? | Where supplied | Status |
|--------------|--------------|----------------|--------|
| Monic interval family `K` of order five with real closed coefficient intervals | yes | `problem_5th_interval_family.md`; source interval notation lines 1748-1760 | supplied |
| Four Kharitonov vertices are formed in the accepted sign convention | yes | source Lemma 11.3 convention; ledger above | usable, with the ellipsis caveat recorded |
| Robust Hurwitz stability of `K` | yes for target applications | target hypothesis; source Lemma 11.3 reduces to vertex Hurwitz checks | supplied as hypothesis; checkable on vertices |
| One fixed numerator `b` is independent of the selected denominator | yes | Lemma 11.4 wording and later source use lines 3286-3292 | usable |
| `b(s) in P^5` for SPR5 | yes | Definition 11.1, lines 90-98 | usable |
| No monicity condition on `b` | yes | Definition 11.1 and Theorem 11.5 variable leading coefficient `x_0` | usable |
| Strict positivity `Re[b(j omega)/a(j omega)]>0` for every real `omega` | yes | Definition 11.1, lines 97-98 | usable |
| WSPR/lower-order evidence is not substituted for SPR5 | yes | Definition 11.2 separates WSPR as `P^{n-1}` | supplied warning |

## Component Bridge Ledger
| Component | Where justified | Status |
|-----------|-----------------|--------|
| Definition 11.1 exact `P^5`, Hurwitz denominator, strict real-part positivity | source lines 90-98 | usable |
| Definition 11.2 separation from WSPR/lower-order numerators | source lines 101-103 | usable |
| Kharitonov robust-stability reduction | Lemma 11.3, source lines 1792-1796 | usable |
| Fixed supplied `b`: vertices imply interval | Lemma 11.4, source lines 1800-1813; supplied-`b` use lines 3286-3292 | usable |
| Fixed supplied `b`: interval implies vertices | vertices are members of `K`; also Lemma 11.4 iff wording | usable |
| Quintic vertex signs | standard Kharitonov alternation named by Lemma 11.3; explicit last-four source display lines 1762-1785; explicit fourth-order display lines 2396-2418 | usable with recorded ellipsis caveat |
| Fixed-denominator `SPR5` polynomial encoding | Theorem 11.5 formula lines 1177-1218; exact audit in `routes/computation_spr5_encoding_1.md` | usable as supporting computation source, not this package's main theorem |
| Existence of a common `P^5` numerator for all four quintic vertices | not supplied by Lemma 11.4 | open; not a source-theorem result |

## Circularity and Strength Audit
- Equivalent to target: NO. The bridge reduces interval-family checking for a supplied `b`; it does not assert that such a `b` exists.
- Stronger than target: NO. The source bridge is all-order as a reduction, but it has a fixed-numerator premise and no nonempty-intersection conclusion.
- Independent warrant: PASS for the reduction and definitions. FAIL for any attempted use as a fifth-order existence theorem.

## Use in Current Proof
- Supported obligation: `bridge:fixed_b_vertices_to_interval_spr5`. If a future specialist supplies one fixed exact-order-five real numerator `b` and exact SPR certificates for all four accepted Kharitonov vertices, Lemma 11.4 supports using the same `b` for every denominator in the interval family.
- Supported obstruction reduction: if a future obstruction packet proves that no exact `P^5` numerator works for the four accepted vertices, then no exact `P^5` numerator works for the whole interval family. This uses the vertices as members of `K` and is also consistent with Lemma 11.4.
- Limitations: This package does not produce a numerator, a global cover, an obstruction endpoint box, or a no-common-`P^5` certificate. It does not make WSPR, lower-order, monic-only, common-storage, or common-`P` evidence terminal.
- Required next action: keep Generator blocked for the original target. After this usable source package, the next positive route needs a specialist-owned global certificate/cover or common-vertex construction; an obstruction route needs an explicit robust-Hurwitz interval family and exact no-common-`P^5` certificate.

## Classification
`usable`

The fixed-numerator Kharitonov `SPR5` bridge is usable as a non-terminal source theorem package. The quintic signs match the accepted pattern; the package records the converted-source ellipsis caveat so later proof or verification packets do not treat an unstated display coefficient as a silent assumption.

SOURCE_THEOREM_SCOUT_DONE output=routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
