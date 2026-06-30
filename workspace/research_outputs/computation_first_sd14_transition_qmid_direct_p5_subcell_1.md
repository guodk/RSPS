# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_point_selector_probe_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_low_slab_hurwitz_audit_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_small_epsilon_lift_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/sketch_first_sd14_transition_branch_queue_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: q-mid direct-`P^5` positive subcell attempt inside the remaining first-SD14 transition band.
- Computation artifacts: prior exact point-level certificate plus interrupted exact subbox attempts recorded below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_direct_p5_subcell_1.md`

## Finite Universe
- Field and alpha branch:
  ```text
  K = Q(alpha),
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975=0,
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- First SD14 q-box:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384].
  ```
- Remaining transition band:
  ```text
  11/2000 < h4 < tau,
  tau = 37320846802807/5368709120000000.
  ```
- Known q-mid point:
  ```text
  q1=169/32768, q2=49/32768, q3=33/32768, q5=33/32768,
  h4=249031/40000000.
  ```
- Fixed direct selector under test:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```

## Exhaustiveness
- Argument:
  - The prior point-level sidecar certifies the q-mid point as Hurwitz-open and direct-`P^5` positive for the displayed selector by exact `Q(alpha)` Hurwitz signs and exact Sturm checks.
  - This sidecar was narrowed by human instruction before a positive-width subbox certificate completed.
  - Therefore this artifact records a restartable incomplete subbox attempt, not a positive cell certificate.
- Symmetry or quotient reductions:
  - Accepted Kharitonov vertices are `k1,k2,k3,k4`.
  - Frequency quotient is the accepted compactified direct `SPR5` polynomial
    `hat F(u)=(1-u)^5 F(u/(1-u))`, `0<=u<=1`.
- Missing cases:
  - No positive-width Hurwitz-persistent subbox was certified before cutoff.
  - No positive-width direct-`P^5` all-frequency subbox was certified before cutoff.
  - No global theorem, shard, full SD14 child, or obstruction claim is made.

## Evidence

### Prior Exact Point Certificate

The previously audited q-mid point has

```text
P_MID_H4_MID_STATUS = HURWITZ_OPEN_AND_DIRECT_P5_POSITIVE
P_MID_DIRECT_SELECTOR =
  s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
```

The prior point-level Hurwitz audit identifies `k2,Delta4` as the small row,
with positive point margin; the recorded decimal enclosure was

```text
P_mid, k2, Delta4 in [0.019702604, 0.019702966].
```

The prior point-level direct-`P^5` audit used exact Sturm sequences over
`Q(alpha)[t]` for the four vertices. That is point evidence only and is not a
positive-width subbox certificate.

### Positive-Width Hurwitz Subbox Attempt

No positive-width Hurwitz-persistent subbox was certified before cutoff.

The best restartable small box attempted around the q-mid point was

```text
B_tiny:
alpha in [4817457/102400000, 12043643/256000000],
q1 in [5407/1048576, 5409/1048576],
q2 in [1567/1048576, 1569/1048576],
q3 in [1055/1048576, 1057/1048576],
q5 in [1055/1048576, 1057/1048576],
h4 in [249030/40000000, 249032/40000000].
```

This is a closed rational box of positive width in `q1,q2,q3,q5,h4`, centered
at the known q-mid point and contained in the remaining transition band.

The first Hurwitz row to certify on this box is

```text
k2, Delta4 =
a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
- a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

A completed exact lower-bound ledger for `k2,Delta4` on `B_tiny` was not
obtained before cutoff. Thus the status is not `HURWITZ_SUBBOX_ONLY`; it is an
incomplete Hurwitz-subbox attempt with a precise restart gate:

```text
HURWITZ_SUBBOX_FOUND = NO_CERTIFIED_SUBBOX_BEFORE_CUTOFF
FIRST_UNRESOLVED_HURWITZ_GATE = B_tiny, k2, Delta4
```

Two larger boxes were also queued before cutoff, but no completed determinant
ledger was captured:

```text
B_small:
alpha in [4817457/102400000, 12043643/256000000],
q1 in [1351/262144, 1353/262144],
q2 in [391/262144, 393/262144],
q3 in [263/262144, 265/262144],
q5 in [263/262144, 265/262144],
h4 in [249027/40000000, 249035/40000000].

B_wide_h:
same q-intervals as B_small,
h4 in [249021/40000000, 249041/40000000].
```

### Direct P5 Frequency Attempt

For a vertex `a=(a1,...,a5)`, the direct `SPR5` numerator used is

```text
F_a(t)
  = t^5
    + (a1 b1-a2-b2)t^4
    + (b4-a1 b3+a2 b2-a3 b1+a4)t^3
    + (a1 b5-a2 b4+a3 b3-a4 b2+a5 b1)t^2
    + (-a3 b5+a4 b4-a5 b3)t
    + a5 b5.
```

The intended exact replay was compactified Bernstein subdivision for

```text
hat F_a(u)=(1-u)^5 F_a(u/(1-u)),  0<=u<=1,
```

over `B_tiny` and all four accepted vertices. The frequency ledger was not
completed before cutoff.

Exact process blockers encountered before cutoff:

```text
uv run python -        blocked by read-only/default uv cache in the nested run
python                 not available in PATH
python3 + sympy        failed because sympy is not installed
in-memory Fraction poly run  interrupted by human cutoff before ledger output
```

No exact negative frequency row was captured. Therefore the direct selector is
not refuted on `B_tiny`; the subbox certification is simply incomplete.

```text
DIRECT_P5_SUBBOX_INCOMPLETE
FIRST_UNRESOLVED_FREQUENCY_GATE = B_tiny, all vertices, compactified Bernstein hat F_a(u)>0
NEXT_SPLIT = first certify k2,Delta4 on B_tiny; if positive, run compactified frequency subdivision starting at N=512 and N=1024, else halve q3,q5,h4 around the midpoint.
```

## Conclusion Mapping
- Computation result:
  ```text
  POINT_LEVEL_QMID_DIRECT_P5 = PASS by prior exact point sidecar
  HURWITZ_SUBBOX_FOUND = NO_CERTIFIED_SUBBOX_BEFORE_CUTOFF
  FIRST_UNRESOLVED_HURWITZ_GATE = B_tiny, k2, Delta4
  DIRECT_P5_SUBBOX_INCOMPLETE
  OVERALL_STATUS = INCONCLUSIVE/FAIL
  ```
- Mathematical claim supported:
  - The known q-mid point remains an exact point-level positive witness from the prior sidecar.
  - This artifact does not support any positive-width subbox, full transition-band, full SD14 child, shard, or global theorem claim.
- Remaining proof obligations:
  - Exact Bernstein lower-bound ledger for all Hurwitz rows on `B_tiny`, starting with `k2,Delta4`.
  - If Hurwitz passes, exact compactified frequency positivity ledger for the fixed selector over `B_tiny`.
  - If the fixed selector fails, record the exact failing Bernstein coefficient or row and then either shrink `B_tiny` or search a nearby rational selector.

## Recommendation
NEEDS_MORE_EVIDENCE.

Restart with the exact box `B_tiny` and the first unresolved determinant gate
`k2,Delta4`. Do not promote this artifact as `HURWITZ_SUBBOX_ONLY` or
`DIRECT_P5_SUBBOX_PASS`.

COMPUTATION_AUDITOR_DONE
