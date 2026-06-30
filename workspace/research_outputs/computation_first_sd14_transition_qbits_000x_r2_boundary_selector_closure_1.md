# Computation / Certificate Audit

Classification: `r2-frequency-boundary-selector-closure`.

This packet closes the current R2 frequency-boundary residual ledger from
`research_outputs/synthesis_first_sd14_transition_branch_queue_34.md`.  It
uses exact `Fraction` arithmetic and tensor-Bernstein replay through
`tools/rspr_bernstein.py`.

It is local first-SD14 transition-band evidence for the R2 boundary residual.
It is not a global BND_(2,4) proof and it does not process the R2 mixed,
R3_A, 100x, or tail-lower ledgers.

## Selector

The selector is the small rational perturbation

```text
q(s) =
  s^5
  + 37599629/5000 s^4
  + 200199547/20000 s^3
  + 100100999/10000 s^2
  + 729900183/100000 s
  + 89999101/1000000000.
```

Equivalently, this is

```text
b_7299 + (1/100000) *
  ((s^5+100s^4+7745s^3+20000s^2+7482s+1/10000) - b_7299).
```

The selector-side Hurwitz quantities are all strictly positive:

```text
a1 = 37599629/5000
a2 = 200199547/20000
a3 = 100100999/10000
a4 = 729900183/100000
a5 = 89999101/1000000000
a1*a2-a3 =
  7526427683178063/100000000
Delta4(q) =
  1243031319263640584776411966183445221/
  500000000000000000000
```

## Boxes Replayed

The replay covers exactly the 34 R2 frequency residuals carried by queue 34:

```text
4  peel-2 frequency residuals outside the P11 hard core,
14 peel-3 residuals outside P11_q31_h41_q31_h41,
16 4-by-4 hardbox children replacing P11_q31_h41_q31_h41.
```

The 16 hardbox children are the 4-by-4 split in `q3` and `h4` of

```text
q3=[138412031/137438953472,33/32768],
h4=[516556537/81920000000,2017799/320000000].
```

All boxes use the fixed R2 boundary coordinates

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[1384447/268435456,2768895/536870912],
q2=[401407/268435456,802815/536870912],
q5=[69631/67108864,17/16384].
```

The exact reproducer is

```text
research_outputs/run_r2_boundary_selector_closure_1.py
```

Run from the RSPR workspace as:

```text
env UV_CACHE_DIR=.uv-cache XDG_CACHE_HOME=.cache PYTHONDONTWRITEBYTECODE=1 \
  uv run --no-project --python-preference only-system \
  python research_outputs/run_r2_boundary_selector_closure_1.py
```

## Result

Every replayed residual box is all-vertex Hurwitz-positive and
selector-frequency-positive at `max_depth=24`.

```text
boxes checked: 34
Hurwitz-positive and frequency-positive: 34
failures: 0
```

The final reproducer summary is:

```text
ok_count = 34
fail_count = 0
worst_hurwitz = hardbox_Q3_3_4_H4_3_4
worst_frequency = hardbox_Q3_3_4_H4_3_4
```

The global worst exact Hurwitz lower row over all 34 boxes is:

```text
box = hardbox_Q3_3_4_H4_3_4
vertex = k2
index = (4,2,2,2,2,2,0)
lower =
  608019230338762004886005834425292897547706810558413142314078781301945615654062689/
  4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000
```

The global worst exact frequency lower row over all 34 boxes is:

```text
box = hardbox_Q3_3_4_H4_3_4
vertex = k2
index = (1,1,1,1,1,1,2)
slab = [128813/262144,64407/131072]
depth = 18
stats = (56,30,26,18)
lower =
  2450171959521601617647062072657262736541368917640161/
  166153499473114484112975882535043072000000000000000000000000
```

The worst exact Hurwitz lower row over the 18 hardbox-exterior boxes is:

```text
box = P11_q31_h41_q30_h41
vertex = k2
index = (4,2,2,2,2,2,0)
lower =
  654337558138543088190866718474417358162194120642094060009791997107690352814062689/
  4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000
```

The worst exact frequency lower row over the 18 hardbox-exterior boxes is:

```text
box = P11_q31_h41_q30_h41
vertex = k2
index = (1,1,1,1,1,1,2)
slab = [128813/262144,64407/131072]
depth = 18
stats = (56,30,26,18)
lower =
  828384405268657841090635505224681609915965289927688831/
  42535295865117307932921825928971026432000000000000000000000000
```

Thus the current R2 boundary frequency residual ledger is closed:

```text
previous strict selector positives from peels 1-3: 6
new positives by this selector closure: 34
remaining R2 boundary frequency residuals: 0
```

## Route Impact

The prior R2 boundary hard core is no longer the leading blocker for the
BND_(2,4) leaf.  The unresolved R2 mass is now the mixed `k2,Delta4` ledger
from `r2_monotone_boundary_closure_10` through `_12`, plus the unrelated R3_A,
100x, and tail-lower ledgers.

R2_BOUNDARY_SELECTOR_CLOSURE_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_closure_1.md
