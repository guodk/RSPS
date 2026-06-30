# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/source_theorem_wspr_region_first_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/sketch_wspr_region_first_route_plan_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_common_region_oracle_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_pilot_alpha_exterior_sd13_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_alpha_exterior_strict_taxonomy_seed_sd13_shard_2_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited. This packet is a
fixed-seed cell-certificate attempt for one SD14 child only.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the target contract and alpha-exterior plan.
- Claim file: first SD14 child recorded in the point pilot and shard packet.
- Computation artifacts: exact rational/algebraic negative witness below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_sd14_cell_certificate_attempt_1.md`

## Finite Universe
- Cell:
  ```text
  family = AX_1235__StrictStrictStrictLoStrict
  h1:q=[21/4096,85/16384]
  h2:q=[3/2048,25/16384]
  h3:q=[1/1024,17/16384]
  h5:q=[1/1024,17/16384]
  0 <= h4 <= H,  H=23/1000.
  ```
- Alpha chart:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0,
  alpha in (4817457/102400000,12043643/256000000),
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5}.
  ```
- Endpoint map and accepted Kharitonov vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Fixed WSPR seed from the point pilot:
  ```text
  x=(125/34,229/51,67/76,5/12),
  c_x(s)=s^4+(125/34)s^3+(229/51)s^2+(67/76)s+5/12.
  ```
- Fixed lift tested at the same witness:
  ```text
  epsilon=1/100,
  b(s)=(1/100)s^5+c_x(s).
  ```

## Exhaustiveness
- Argument:
  - For fixed `x`, the WSPR oracle polynomial
    `W_i(h,t)=W_{k_i(h)}(x,t)` is affine in the five cell parameters
    `(q1,q2,q3,q5,h4)` for every fixed `t>=0`.
  - Therefore a whole-cell positivity certificate for this constant seed would
    imply positivity at every closed cell corner.
  - One closed corner and one rational frequency already give strict
    negativity, so the whole-cell constant-seed WSPR certificate is impossible.
  - The same corner and frequency also give strict negativity for the fixed
    `epsilon=1/100` lift.
- Symmetry or quotient reductions:
  - Only the accepted frequency quotient `t=omega^2>=0` is used.
- Missing cases:
  - No WSPR certificate for the whole SD14 child is supplied, because the fixed
    seed is exactly refuted on that child.
  - No lift certificate for the whole SD14 child is supplied, because the fixed
    lift is exactly refuted at the same witness.
  - No claim is made for a different WSPR seed, an adaptive selector, a
    subdivided selector list, the whole SD13 parent, the whole shard, or the
    target theorem.

## Evidence

### Exact Negative Witness For The Fixed WSPR Seed

Use the closed upper corner in the strict coordinates and the high `h4` face:

```text
q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384, h4=23/1000.
```

At this corner,

```text
h1=(16299/16384) alpha + 1275/65536,
h2=(16359/16384) alpha + 375/32768,
h3=(16367/16384) alpha + 255/32768,
h4=23/1000,
h5=(16367/16384) alpha + 51/65536.
```

For the accepted vertex `k2=(u1,l2,l3,u4,u5)`, the denominator coefficients are

```text
a1=(16299/16384) alpha + 410875/65536,
a2=-(16359/16384) alpha + 245385/32768,
a3=-(16367/16384) alpha + 245505/32768,
a4=6273/1000,
a5=(16367/16384) alpha + 81971/65536.
```

Evaluate the WSPR polynomial at the rational frequency `t=1`. Exact rational
arithmetic gives

```text
W_2(1)
  = (-98213/8192) alpha + 2732541037/5292032000.
```

Using the certified isolating interval for `alpha`,

```text
W_2(1)
  <= -12917119007743/270952038400000
  < 0.
```

Thus the fixed point-pilot WSPR seed is not in the common WSPR region over the
closed first SD14 child. This is an exact negative witness, not a weak
interval/Bernstein bound.

Diagnostic numerical corner/root scanning, not used as proof, found the same
failure class: vertex `k2` at high `h4` has negative minima near `t=1.03`;
the all-upper corner has approximate minimum `-0.0487245`.

### Exact Negative Witness For The Fixed `epsilon=1/100` Lift

For the SPR lift formula from the WSPR oracle,

```text
F_{2,epsilon}(t)=W_2(t)+epsilon t^3(t^2-a2 t+a4).
```

At the same closed corner and `t=1`,

```text
t^2-a2 t+a4
  = (16359/16384) alpha - 882917/4096000,
```

and with `epsilon=1/100`,

```text
F_{2,1/100}(1)
  = (-19626241/1638400) alpha + 34014171867/66150400000.
```

The same isolating interval gives

```text
F_{2,1/100}(1)
  <= -2674779191344851/54190407680000000
  < 0.
```

Therefore the fixed lifted numerator
`(1/100)s^5+c_x(s)` is also refuted on the whole closed first SD14 child.

## Conclusion Mapping
- Computation result:
  ```text
  FIRST_SD14_FIXED_SEED_WHOLE_CELL_WSPR_CERTIFICATE = REFUTED_BY_EXACT_WITNESS
  FIRST_SD14_FIXED_EPSILON_1_100_LIFT_CERTIFICATE = REFUTED_BY_EXACT_WITNESS
  BLOCKER_CLASSIFICATION = (a) exact negative witness
  ```
- Mathematical claim supported:
  - The point pilot remains point evidence only.
  - The constant WSPR seed `x=(125/34,229/51,67/76,5/12)` does not cover the
    closed first SD14 child.
  - The fixed lift with `epsilon=1/100` also does not cover the closed first
    SD14 child.
- Remaining proof obligations:
  - A different selector, an `h4`-dependent selector, or a subdivided selector
    list is required for this SD14 child.
  - This fixed-seed failure is not an obstruction to common WSPR with another
    seed and is not an obstruction to the original common `P^5` SPR target.

## Recommendation
ROUTE_REPAIR_NEEDED for the constant seed on this SD14 child.

Do not spend further effort trying to certify this whole cell with the point
pilot seed or its `epsilon=1/100` lift. Use a subcell strategy or return to
selector search. The diagnostic scans indicate the failure is driven by the
high-`h4` side of `k2`; a practical next computation is to split first in
`h4` and search/certify separate WSPR selectors for the high-`h4` subcells,
while treating any lower-`h4` positive diagnostics as non-terminal until they
receive their own exact certificates.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_sd14_cell_certificate_attempt_1.md
