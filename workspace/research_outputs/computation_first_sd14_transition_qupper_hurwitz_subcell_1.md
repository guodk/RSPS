# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_2.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/sketch_first_sd14_transition_branch_queue_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_joint_decomp_probe_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No scratch file
was created.  The only written file is this assigned output:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qupper_hurwitz_subcell_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first SD14 child, q-upper local Hurwitz-empty subcell inside the remaining transition band.
- Computation artifacts: exact rational tensor Bernstein replay for `k2,Delta4`.
- Output file: this file.

## Finite Universe
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in [4817457/102400000,12043643/256000000].
  ```
- Parent first-SD14 q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Remaining h4 transition band:
  ```text
  h4 in (11/2000, tau),
  tau = 37320846802807/5368709120000000.
  ```
- Certified q-upper subbox:
  ```text
  q1 in [10827/2097152,85/16384],
  q2 in [3147/2097152,25/16384],
  q3 in [2123/2097152,17/16384],
  q5 in [2123/2097152,17/16384],
  h4 in [24903/4000000,55037586898807/8589934592000000].
  ```
  This is a one-sided q-collar ending at the q-upper point
  `(85/16384,25/16384,17/16384,17/16384)`.  It contains the known h4 point
  `249031/40000000`, and the whole h4 interval lies strictly inside
  `(11/2000,tau)`.
- Strict-coordinate map:
  ```text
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
  - The certified subbox is closed and has positive width in `q1,q2,q3,q5,h4`.
  - The alpha interval is a closed rational over-approximation for the accepted algebraic alpha.
  - The output is local coverage evidence for this subcell only.

## Exhaustiveness
- Argument:
  - I substituted the displayed chart and the accepted vertex
    `k2=(u1,l2,l3,u4,u5)` into the fifth-order Hurwitz row
    ```text
    Delta4 =
      a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
      - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
    ```
  - I mapped `(alpha,q1,q2,q3,q5,h4)` affinely from the certified rational box
    to the unit cube.
  - The resulting exact rational polynomial has degree list
    `(4,2,2,2,2,2)`, 146 power-basis terms, and 1215 tensor Bernstein
    coefficients.
  - The maximum tensor Bernstein coefficient is an exact upper bound for
    `Delta4(k2)` on the whole closed subbox.  Since the maximum coefficient
    below is strictly negative, `Delta4(k2)<0` throughout the subbox.
  - Therefore the accepted vertex `k2` fails the strict Hurwitz determinant
    checklist throughout the subbox, so the subbox is locally Hurwitz-empty.
- Symmetry or quotient reductions:
  - None beyond the accepted four-vertex convention already recorded in the inputs.
- Missing cases:
  - This packet does not decompose the full transition band.
  - This packet does not certify any positive-selector cell.
  - This packet does not certify any other SD14 child, shard, atlas region, source bridge, or final assembly step.

## Evidence

### Exact Certificate

Certificate type:

```text
exact rational tensor Bernstein upper-bound certificate
row = k2,Delta4
box variable order = (alpha,q1,q2,q3,q5,h4)
degree vector = (4,2,2,2,2,2)
power-basis terms = 146
Bernstein coefficients = 1215
```

The maximum Bernstein coefficient on the certified subbox is attained at
index `(0,0,0,0,0,0)` and equals

```text
-32927601844661730800742664057651480871671697569197721/
 85070591730234615865843651857942052864000000000000000000
```

This is strictly negative, hence it certifies `Delta4(k2)<0` on the whole
closed subbox.

For orientation only, the minimum Bernstein coefficient in the same replay is
attained at `(4,2,2,2,2,2)` and equals

```text
-170543436992944541744660672705909369455931880658042343649/
 1298074214633706907132624082305024000000000000000000000000.
```

### Search Notes

The nearest dyadic q-width widening tested with the same h4 interval was not
certified.  Replacing the q-collar width `53/2097152` by `107/4194304` gives

```text
q1 in [21653/4194304,85/16384],
q2 in [6293/4194304,25/16384],
q3 in [4245/4194304,17/16384],
q5 in [4245/4194304,17/16384],
h4 in [24903/4000000,55037586898807/8589934592000000],
```

and the same exact tensor Bernstein replay has positive maximum coefficient

```text
447798789478381392390192270316226229940298424422603767031/
850705917302346158658436518579420528640000000000000000000000.
```

This is only a failure of that rational alpha-interval Bernstein certificate
for the widened box; it is not positive-selector evidence and not a statement
about any global region.

## Conclusion Mapping
- Computation result:
  ```text
  Q_UPPER_HURWITZ_EMPTY_SUBCELL = PASS
  FAILING_ACCEPTED_VERTEX = k2
  FAILING_ROW = Delta4
  CERTIFICATE = exact rational tensor Bernstein, max coefficient < 0
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - The displayed q-upper subbox inside the remaining first-SD14 transition band is locally Hurwitz-empty because `k2,Delta4<0` on its closure.
- Remaining proof obligations:
  - Certify or otherwise dispose of the rest of the transition band.
  - Any promotion into a larger cover still needs deterministic overlap ownership, source bridges, and final verification.

## Recommendation
PASS_AUDIT for the displayed q-upper Hurwitz-empty subcell.

NEEDS_MORE_EVIDENCE for the rest of the remaining transition band.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qupper_hurwitz_subcell_1.md
