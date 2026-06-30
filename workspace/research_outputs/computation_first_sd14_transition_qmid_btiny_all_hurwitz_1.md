# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_hurwitz_gate_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_direct_p5_subcell_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No scratch file was
created.  The exact replay used
`UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp uv run python -B -`
with Python standard-library `Fraction` arithmetic.

Output file:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_all_hurwitz_1.md
```

## Finite Universe
- Exact target box `B_tiny`:
  ```text
  alpha in [4817457/102400000, 12043643/256000000],
  q1 in [5407/1048576, 5409/1048576],
  q2 in [1567/1048576, 1569/1048576],
  q3 in [1055/1048576, 1057/1048576],
  q5 in [1055/1048576, 1057/1048576],
  h4 in [249030/40000000, 249032/40000000].
  ```
- Accepted alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975,
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted vertex map:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Boundary cases:
  - The box is closed and rational.
  - The alpha interval is a rational over-approximation of the accepted
    algebraic alpha branch, so a rational interval certificate on the whole
    displayed alpha interval applies to the actual alpha.
  - This packet is local to all Hurwitz determinant rows requested on
    `B_tiny`.  It does not attempt or certify frequency positivity.

## Exhaustiveness
- Argument:
  - I substituted the accepted chart and each accepted Kharitonov vertex into
    the rows `a5`, `Delta1`, `Delta2`, `Delta3`, and `Delta4`.
  - I mapped `(alpha,q1,q2,q3,q5,h4)` affinely from `B_tiny` to the unit cube.
  - Each resulting exact rational polynomial was converted to tensor
    Bernstein form over the full degree vector listed below.
  - For each row, the minimum tensor Bernstein coefficient is strictly
    positive.  By the tensor-Bernstein convex-hull property, the row is
    strictly positive on the whole closed box.
  - The previously passed `k2,Delta4` gate is imported from
    `computation_first_sd14_transition_qmid_btiny_hurwitz_gate_1.md` and was
    also replayed here.  The replayed lower bound exactly matched the imported
    fraction.
- Symmetry or quotient reductions:
  - None beyond the accepted four-vertex convention recorded above.
- Missing cases:
  - NONE for the requested local Hurwitz rows on `B_tiny`.
  - Direct `P^5` frequency positivity remains unattempted in this packet.
  - No theorem, global cover, obstruction, full SD14 child, selector-cell, or
    atlas claim is made.

## Evidence

### Determinant Formulas

For a monic quintic

```text
a(s)=s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5,
```

the audited rows are

```text
a5,

Delta1 = a1,

Delta2 = a1 a2 - a3,

Delta3 = a1 a2 a3
         - a1^2 a4
         - a3^2
         + a1 a5,

Delta4 =
  a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
  - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

### Certificate Type

```text
exact rational tensor-Bernstein lower-bound certificate
box variable order = (alpha,q1,q2,q3,q5,h4)
normalization = affine map from B_tiny to [0,1]^6
certificate row = minimum Bernstein coefficient
positivity criterion = min_Bernstein(row) > 0
```

The power-to-Bernstein conversion used the exact identity

```text
x^j = sum_{i=j}^d binom(i,j)/binom(d,j) B_i^d(x)
```

in each tensor factor.  Thus the coefficient at tensor index `i` is the exact
rational sum over power exponents `j<=i` of the power coefficient times
`prod_m binom(i_m,j_m)/binom(d_m,j_m)`.

### Per-Row Lower-Bound Ledger

Every listed lower bound is the exact minimum tensor-Bernstein coefficient for
the corresponding row over `B_tiny`.

| vertex | row | degree vector | power terms | Bernstein coeffs | min index | exact lower bound | source |
|---|---:|---:|---:|---:|---:|---|---|
| k1 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `188507703128283/268435456000000` | replayed |
| k1 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `988876789062619/268435456000000` | replayed |
| k1 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,0,1,0,0)` | `2428913346839645710290823728153/72057594037927936000000000000` | replayed |
| k1 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,0,0,1,0)` | `7252957335553817314697104167627653778879070371/19342813113834066795298816000000000000000000` | replayed |
| k1 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(0,2,0,0,0,2)` | `92690623535583694649221729780624739250693929580946720544554481/83076749736557242056487941267521536000000000000000000000000` | replayed |
| k2 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `139345139374097/107374182400000` | replayed |
| k2 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `678190349801233/107374182400000` | replayed |
| k2 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,1,0,0,0)` | `456072799293586875777979521633/11529215046068469760000000000` | replayed |
| k2 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,2,0,1)` | `5139393220135485522304111553545834909398800721/96714065569170333976494080000000000000000000` | replayed |
| k2 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `2082626674656478334606762628843085332256492657607506978679/129807421463370690713262408230502400000000000000000000000000` | imported and replayed |
| k3 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `139345139374097/107374182400000` | replayed |
| k3 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `678190349801233/107374182400000` | replayed |
| k3 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,0,0,0,0)` | `828648327430692645457499127329/11529215046068469760000000000` | replayed |
| k3 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(0,0,0,2,0,0)` | `2438594906839965404988096073196004917422949941/6189700196426901374495621120000000000000000` | replayed |
| k3 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `43174215037064856206859099091388613762056484398760493906978679/129807421463370690713262408230502400000000000000000000000000` | replayed |
| k4 | a5 | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `188507703128283/268435456000000` | replayed |
| k4 | Delta1 | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `988876789062619/268435456000000` | replayed |
| k4 | Delta2 | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,1,1,0,0)` | `1070772183608773093754568033881/72057594037927936000000000000` | replayed |
| k4 | Delta3 | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,0,1,1)` | `10081978217437245167851663028977752253505485551/96714065569170333976494080000000000000000000` | replayed |
| k4 | Delta4 | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,0,0,0)` | `3064572592785604823720000272777809703380921734518995532492209/5192296858534827628530496329220096000000000000000000000000` | replayed |

All twenty exact lower bounds are strictly positive.

### Imported Gate Checksum

The imported `k2,Delta4` gate recorded the lower bound

```text
2082626674656478334606762628843085332256492657607506978679/
129807421463370690713262408230502400000000000000000000000000.
```

The replay in this packet produced the identical fraction at index
`(4,2,2,2,2,2)`.

## Conclusion Mapping
- Computation result:
  ```text
  BTINY_ALL_HURWITZ_PASS
  CERTIFICATE = exact rational tensor-Bernstein lower bounds
  ROWS = a5, Delta1, Delta2, Delta3, Delta4
  VERTICES = k1,k2,k3,k4
  FAILING_OR_INCONCLUSIVE_ROW = NONE
  LOCAL_ONLY = 1
  FREQUENCY_POSITIVITY_ATTEMPTED = NO
  ```
- Mathematical claim supported:
  - Locally on the declared `B_tiny`, all four accepted Kharitonov vertices
    have strictly positive `a5`, `Delta1`, `Delta2`, `Delta3`, and `Delta4`
    under the accepted alpha chart and vertex map.
- Remaining proof obligations:
  - This packet does not certify direct `P^5` frequency positivity.
  - Any promotion into a positive selector cell, SD14 child, atlas region, or
    final theorem still needs the corresponding frequency, source-bridge, and
    verifier packets.

## Recommendation
PASS_AUDIT for the requested local Hurwitz-row gate on `B_tiny`.

NEEDS_MORE_EVIDENCE for direct `P^5` frequency positivity and any larger
selector, SD14, shard, atlas, or global claim.

COMPUTATION_AUDITOR_DONE
