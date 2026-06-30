# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_direct_p5_subcell_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qupper_hurwitz_subcell_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No repository
scratch file was created.  The exact replay used
`UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp uv run python -`
with Python `Fraction` arithmetic.

Output file:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_hurwitz_gate_1.md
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
- Determinant gate:
  ```text
  k2=(u1,l2,l3,u4,u5),

  Delta4 =
    a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
    - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
  ```
- Boundary cases:
  - The box is closed and rational.
  - The alpha interval is a rational over-approximation of the accepted
    algebraic alpha branch, so a rational interval certificate on the whole
    displayed alpha interval applies to the actual alpha.
  - This packet is local to the single determinant gate `B_tiny, k2,Delta4`.

## Exhaustiveness
- Argument:
  - I substituted the accepted chart and `k2=(u1,l2,l3,u4,u5)` into the
    displayed `Delta4` formula.
  - I then mapped `(alpha,q1,q2,q3,q5,h4)` affinely from `B_tiny` to the unit
    cube and converted the resulting exact rational polynomial to tensor
    Bernstein form.
  - The exact rational polynomial has degree vector `(4,2,2,2,2,2)`, 146
    power-basis terms, and 1215 tensor Bernstein coefficients.
  - The minimum tensor Bernstein coefficient is an exact lower bound for
    `Delta4(k2)` on the whole closed box.
- Symmetry or quotient reductions:
  - None beyond the accepted vertex convention recorded above.
- Missing cases:
  - The remaining Hurwitz rows on `B_tiny` were not audited here.
  - The compactified direct-`P^5` frequency positivity rows for the fixed
    selector were not audited here.
  - No theorem, global cover, obstruction, full SD14 child, or selector-cell
    claim is made.

## Evidence

### Exact Tensor-Bernstein Certificate

Certificate type:

```text
exact rational tensor-Bernstein lower-bound certificate
row = k2,Delta4
box variable order = (alpha,q1,q2,q3,q5,h4)
degree vector = (4,2,2,2,2,2)
power-basis terms = 146
Bernstein coefficients = 1215
```

The minimum Bernstein coefficient on `B_tiny` is attained at
index `(4,2,2,2,2,2)` and equals

```text
2082626674656478334606762628843085332256492657607506978679/
129807421463370690713262408230502400000000000000000000000000
```

This rational number is strictly positive.  Hence the tensor-Bernstein
convex-hull property certifies

```text
Delta4(k2) >=
2082626674656478334606762628843085332256492657607506978679/
129807421463370690713262408230502400000000000000000000000000
> 0
```

on all of `B_tiny`.

For orientation only, the maximum Bernstein coefficient in the same replay is
attained at `(0,0,0,0,0,0)` and equals

```text
77635326599556218496703224456119275992002854928020598951/
3323069989462289682259517650700861440000000000000000000000.
```

### Reproducibility Notes

The exact replay was checksum-tested against the earlier q-upper packet
`computation_first_sd14_transition_qupper_hurwitz_subcell_1.md`.  It reproduced
that packet's degree vector `(4,2,2,2,2,2)`, 146 power-basis terms, 1215
Bernstein coefficients, and the recorded q-upper extremal coefficients.

## Conclusion Mapping
- Computation result:
  ```text
  BTINY_K2_DELTA4_PASS
  CERTIFICATE = exact rational tensor-Bernstein lower bound
  LOWER_BOUND =
    2082626674656478334606762628843085332256492657607506978679/
    129807421463370690713262408230502400000000000000000000000000
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - Locally on the declared `B_tiny`, the single determinant row
    `k2,Delta4` is strictly positive under the accepted alpha chart and vertex
    map.
- Remaining proof obligations:
  - The next gate is all remaining Hurwitz rows on `B_tiny`.
  - If those pass, the next gate is compactified direct-`P^5` frequency
    positivity for all four accepted vertices with the fixed selector
    `s^5+7530s^4+10000s^3+10000s^2+7293s+9/100`.

## Recommendation
PASS_AUDIT for this determinant gate only.

NEEDS_MORE_EVIDENCE for any larger Hurwitz, selector, SD14, shard, atlas, or
global claim.

COMPUTATION_AUDITOR_DONE
