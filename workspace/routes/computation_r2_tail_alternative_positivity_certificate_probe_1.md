# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/memory/index.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_r2_tail_structural_escape_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/r2_frequency_tail_recursion_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_selector_repair_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_r2_q2_side1_repeated_tail_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_split_all_depth38_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_split_all_depth42_audit_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py`

This packet probes Brainstormer Route 1 only: an exact alternative positivity
sidecar for the common `k2/hatF/(1,1,1,1,1,1,5)` blocker on the latest q2
side-1 tail. It does not modify `proof.tex` or lemma proof files. It is not a
proof, not a counterexample, not a no-common-`P^5` obstruction, not full R2
closure, and not branch exhaustion.

## Finite Universe
- Parameters: the finite universe is exactly the latest `4096` depth42 q2
  side-1 residual parents in
  `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md`,
  i.e. ledger rows with `kind=frequency_residual`, `direction=q2`,
  `side=1`, `upstream_direction=q2`, and `upstream_side=1`.
- Constraints: this is not the full `24573` depth42 residual set and is not
  another q2 side-1 bisection. The latest q2 side-1 row count is `4096`; all
  `4096` have `H=CheckResult(ok=True, ...)` and
  `B=CheckResult(ok=False, ...)` at index `(1,1,1,1,1,1,5)` with a negative
  recorded `Fraction`.
- Boundary cases: side-0 sibling closures, q1 exceptions, and depth38/depth40
  ancestry are reused only from accepted diagnostic ledgers. No new child list
  or bisection generation is created here.

Accepted/reused source spans and checksums:

```text
depth38 adaptive split report:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_adaptive_bundle_20260612/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md
  sha256=836370cdd834cb56cfd1c225a5f6e5922c34b4fe3e433234e4aaa51a7fe34904
  lines=41062

depth40 q2-side1 split report:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md
  sha256=1cb0cd124240ac34493186bd048e8c6ac76eed00fcce14e8637ec711bf2b5026
  lines=41065

depth42 q2-side1 iter2 split report:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md
  sha256=8db0340504b5a38d4d5cfb088f99b76a1e0197b53e61e25ea6203bcad11ac92f
  lines=41065
  frequency-residual ledger heading: line 16479
  latest q2 side-1 row count by text scan: 4096
  latest q2 side-1 negative common-index blocker count by text scan: 4096

prior diagnostic packet:
  path=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_highside_residual_diagnostic_certificate_1.md
  sha256=1b5b5965e98947b0cf1be0f54d6562b9936d56b1d3774128ac6b68e4cf20f606

runner:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py
  sha256=7fac8ce74a1fa96ddecc64b7bb6a1b0b9052f7f7c384c9cbe9ff342c53a8c793
  lines=650

exact helper:
  path=/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613/tools/rspr_bernstein.py
  sha256=668f5c80a1b41d172f4082ec5b238ae13eed484fe764176d2624947ed8ba8db2
  lines=360
```

## Exhaustiveness
- Argument: the finite-universe and ancestry bookkeeping are accepted from the
  prior diagnostic packet and the fresh depth42 audit. The present local probe
  did not re-audit all `4096` rows by an alternative positivity method. It
  performed an exact representative endpoint-sign probe on serials
  `1`, `2049`, `2248`, `3947`, and `4096`.
- Symmetry or quotient reductions: none. The sample was diagnostic: first row,
  median-order row, prior least-negative representative, prior most-negative
  representative, and last row.
- Missing cases: the full `4096`-row alternative positivity sidecar is missing.
  This packet therefore does not give a complete finite positivity certificate
  and does not give an exact finite positive stratification.

## Evidence

### Extractable polynomial/row/slab data

The current helper is strong enough to reconstruct the exact row data in
memory:

- `RSPRContext.frequency_poly(ctx.vertices["k2"], sel)` constructs the exact
  `k2/hatF` polynomial in variables
  `(alpha,q1,q2,q3,q5,h4,u)` for any listed selector.
- `substitute_box(row, box + [slab])` substitutes a rational parameter box and
  rational frequency slab into that polynomial.
- `bernstein_coefficients(..., degree=(1,1,1,1,1,1,5))` gives the exact
  Bernstein coefficient table used by `frequency_positive`.
- `frequency_positive` records the failing vertex, row, Bernstein index,
  rational slab, depth, and stats in `CheckResult`.

The current report is not a complete extraction sidecar:

- For residual rows, `result_line` omits the selector name whose failed
  `CheckResult` was selected as the least-bad failure.
- The report does not emit the polynomial coefficient table, a polynomial hash,
  or the full Bernstein table.
- Therefore the exact polynomial for a residual row cannot be uniquely
  reconstructed from the report alone. It can be reconstructed by rerunning the
  helper against the row box and selector list.

Full extraction requires new local sidecar code, not another q2 side-1
bisection. The sidecar should emit, for each of the `4096` rows, the recovered
best current selector, exact row/slab identifiers, the top-index endpoint
coefficient, and a checksum/hashing convention for the extracted polynomial or
coefficient table. A high-core server packet is not needed for this endpoint
witness extraction. A server packet may be justified only if a later full
selector-atlas replay or large exact SOS/Markov-Lukacs computation is requested.

### Exact endpoint-sign probe

The common degree is `(1,1,1,1,1,1,5)`. The repeated blocker index is the top
index `(1,1,1,1,1,1,5)`. For this degree, that Bernstein coefficient is the
exact value of the extracted row polynomial at the upper endpoint of every
parameter interval and at the right endpoint of the recorded frequency slab.
Thus a negative value at this coefficient is an exact endpoint witness against
positivity of that same extracted row polynomial on the recorded closed slab.

The following local command was run with exact rational arithmetic:

```text
cd /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_r2_tail_q2_side1_iter2_bundle_20260613
PYTHONDONTWRITEBYTECODE=1 uv run python - <<'PY'
  # imported the iter2 runner/helper
  # loaded the 4096 depth40 q2-side1 residual inputs
  # reconstructed the latest q2 side-1 child for serials 1,2049,2248,3947,4096
  # recomputed frequency_positive at max_depth=42 for every listed selector
  # selected the same least-bad failure rule used by the runner
  # compared B.value to the exact top Bernstein coefficient after substitution
PY
```

Local exact results:

```text
input_count 4096

serial 1, source line 16483:
  best_selector=r2_mixed_d_1_50000
  B.index=(1,1,1,1,1,1,5)
  B.slab=[2161129920039/4398046511104,270141240005/549755813888]
  B.stats=(67,24,42,42)
  B.value=-137542912624113004865712987148938661847367613216595233762408223554207564329929/1766847064778384329583297500742918515827483896875618958121606201292619776000000000000000000000
  exact top endpoint coefficient equals B.value: True

serial 2049, source line 28769:
  best_selector=r2_boundary_new
  B.index=(1,1,1,1,1,1,5)
  B.slab=[2161127008041/4398046511104,1080563504021/2199023255552]
  B.stats=(67,24,42,42)
  B.value=-341839151941139144206554630919739292092470638773299036544231407779821792046455934313/144740111546645244279463731260859884816587480832050705049321980009891412049920000000000000000000000
  exact top endpoint coefficient equals B.value: True

serial 2248, source line 29963:
  best_selector=b_7299
  B.index=(1,1,1,1,1,1,5)
  B.slab=[540277777983/1099511627776,2161111111933/4398046511104]
  B.stats=(66,23,42,42)
  B.value=-12179611795831740745338930234512901263589354862935309139911860879660637037/57896044618658097711785492504343953926634992332820282019728792003956564819968000000000000000
  exact top endpoint coefficient equals B.value: True

serial 3947, source line 40157:
  best_selector=r2_mixed_d_1_50000
  B.index=(1,1,1,1,1,1,5)
  B.slab=[2161127616367/4398046511104,135070476023/274877906944]
  B.stats=(73,30,42,42)
  B.value=-901981841135208618918331361581210351725658518156194119840193700069431765522079/110427941548649020598956093796432407239217743554726184882600387580788736000000000000000000000
  exact top endpoint coefficient equals B.value: True

serial 4096, source line 41051:
  best_selector=r2_boundary_new
  B.index=(1,1,1,1,1,1,5)
  B.slab=[2161126073065/4398046511104,1080563036533/2199023255552]
  B.stats=(68,25,42,42)
  B.value=-66043203762018381318917923330607484612306157677065056066150519481582498853748499/22085588309729804119791218759286481447843548710945236976520077516157747200000000000000000000000
  exact top endpoint coefficient equals B.value: True
```

This is an exact interval-positivity probe. Sturm or Markov-Lukacs was not the
right next test for these sampled current-selector polynomials because exact
endpoint evaluation already gives a negative value in the recorded rational
slab. A positivity certificate for the same extracted polynomial on the same
closed slab is therefore impossible for these sampled rows.

### Comparison with Bernstein failure

The sample does not look like a Bernstein-depth artifact for the extracted
current-selector blockers. The negative coefficient is not merely an internal
loose Bernstein bound; at the common top index it is the exact endpoint value.
Since the endpoint is preserved by high-side bisection, continuing the same
kind of high-side q2 side-1 refinement would not address this top-corner
negative value for the same selector.

The evidence instead points to a selector-family gap or missing selector-atlas
data:

- The report's residual `B` field comes from the current finite selector list.
- The sampled least-bad selectors vary (`r2_mixed_d_1_50000`,
  `r2_boundary_new`, and `b_7299`), so a one-selector explanation is not yet
  available.
- The residual report omits selector identity for all `4096` rows, preventing a
  complete exact stratification without a new extraction sidecar.

This does not rule out a different exact selector or exact selector stratum for
the same q2 side-1 boxes. It only rules out a pure certificate-format repair
for the sampled current-selector polynomials.

## Conclusion Mapping
- Computation result: local exact sample probe only. For five representative
  latest q2 side-1 rows, the common `k2/hatF/(1,1,1,1,1,1,5)` blocker is an
  exact negative endpoint value for the recovered least-bad current selector.
  The current reports also record all `4096` latest q2 side-1 rows as negative
  `B` failures at this same top index, but they do not record enough data to
  make a complete extracted-polynomial stratification.
- Mathematical claim supported: the repeated q2 side-1 blocker is not
  explained, in this sample, by insufficient Bernstein depth for the existing
  current-selector polynomial. It is more consistent with a selector-family gap
  or missing active-row selector synthesis data.
- Remaining proof obligations:
  - Full `4096`-row extraction sidecar: recover best current selector, exact
    `k2/hatF` row/slab, top endpoint coefficient, and `matches_report_B` flag
    for every latest q2 side-1 parent.
  - Finite stratification: classify the `4096` rows by best current selector,
    source/base label, `B.stats`, endpoint/slab class, and top-corner
    inequality shape.
  - If new selectors are proposed, replay the full local `frequency_positive`
    check or supply an exact positivity certificate for every row/stratum.
  - If no selector is found, record only a local selector-family failure or
    obstruction-risk template. Do not claim no common `P^5`.

Full packet requirements for a future complete `4096`-row sidecar:

```text
for each latest q2 side-1 row:
  row id, source line, stable base label, exact box endpoints
  H.ok and H row/index ledger
  report B.value, B.slab, B.depth, B.stats, B.index
  recovered best current selector name
  exact top-index endpoint coefficient for k2/hatF on the report slab
  equality check against report B.value
  active linear inequality in selector coefficients at the endpoint
  stratum keys: source family, best selector, B.stats, q2 endpoint, slab bucket

for each stratum:
  member count and checksum-backed member list
  proposed exact selector or certificate template, if any
  full replay/certificate status
  first exact blocker if the stratum remains open
```

Resource expectation: the endpoint-witness and active-row extraction should be
a local non-bisection computation using the existing helper. A server packet is
not justified unless the next step attempts a full `4096`-row replay with newly
synthesized selectors or a heavy exact SOS/Markov-Lukacs certificate.

## Recommendation
NEEDS_MORE_EVIDENCE

Next owner/action: ComputationAuditor should run a non-bisection `4096`-row
endpoint-witness and active-row selector-synthesis sidecar for this exact
latest q2 side-1 universe. The sidecar should first emit the missing selector
and top-corner inequality table, then either produce an exact selector
stratification with full replay or route to Sketcher/Brainstormer with a
precise selector-family gap ledger.

No proof, no counterexample, no no-common-`P^5` obstruction, no full R2
closure, and no branch exhaustion are claimed.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/computation_r2_tail_alternative_positivity_certificate_probe_1.md
