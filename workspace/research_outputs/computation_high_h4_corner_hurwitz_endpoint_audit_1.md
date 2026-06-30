# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_wspr_high_h4_corner_farkas_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_direct_p5_high_h4_corner_selector_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  This packet is an
endpoint Hurwitz/sign audit only.  It does not claim a counterexample, an
obstruction, no-common-`P^5`, or any global coverage statement.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the target contract and alpha-exterior plan.
- Claim file: exact high-`h4` corner endpoint from the two prior endpoint packets.
- Computation artifacts: exact `Q(alpha)` endpoint expansion and Hurwitz determinant replay below.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_high_h4_corner_hurwitz_endpoint_audit_1.md`

## Finite Universe
- Field:
  ```text
  K=Q(alpha),
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0,
  alpha in I=(4817457/102400000,12043643/256000000).
  ```
- Endpoint:
  ```text
  q1=85/16384, q2=25/16384, q3=17/16384, q5=17/16384,
  h4=23/1000.
  ```
- Heights:
  ```text
  h1=(16299/16384) alpha + 1275/65536,
  h2=(16359/16384) alpha + 375/32768,
  h3=(16367/16384) alpha + 255/32768,
  h4=23/1000,
  h5=(16367/16384) alpha + 51/65536.
  ```
- Exact interval endpoints in `Q(alpha)`:
  ```text
  l1=(244485-65196 alpha)/65536,
  l2=(245385-32718 alpha)/32768,
  l3=(245505-32734 alpha)/32768,
  l4=3727/1000,
  l5=(49101-65468 alpha)/65536,

  u1=(410875+65196 alpha)/65536,
  u2=(409975+32718 alpha)/32768,
  u3=(409855+32734 alpha)/32768,
  u4=6273/1000,
  u5=(81971+65468 alpha)/65536.
  ```
- Accepted Kharitonov vertices:
  ```text
  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```

## Exhaustiveness
- Argument:
  - The finite universe is exactly one endpoint family and the four accepted
    Kharitonov vertices for that family.
  - For a monic quintic, the Hurwitz determinant checklist used is
    `Delta1>0`, `Delta2>0`, `Delta3>0`, `Delta4>0`, together with positive
    coefficients.  The displayed coefficients are positive on the accepted
    alpha interval.
  - The determinant replay below computes each `Delta_m(k_i)` exactly in
    `Q(alpha)` after reduction modulo `P(alpha)`.
  - The accepted Kharitonov robust-stability bridge would certify robust
    Hurwitz stability only if all four accepted vertices were Hurwitz.
- Symmetry or quotient reductions:
  - None beyond the accepted four-vertex Kharitonov family reduction.
- Missing cases:
  - NONE for the declared endpoint Hurwitz determinant audit.
  - This packet supplies no all-frequency `SPR5` certificate and no
    no-common-`P^5` certificate.

## Evidence

### Hurwitz Determinants

For coefficient vector `(a1,a2,a3,a4,a5)`, the determinants are

```text
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
         - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

After substituting the four vertices and reducing powers of `alpha` using
`P(alpha)=0`, the exact determinant table is:

```text
k1:
Delta1=(244485 - 65196 alpha)/65536
Delta2=(-2133082728 alpha^2 - 20874925294 alpha + 73372480595)/2147483648
Delta3=(-8728041252294000 alpha^3 - 218399188733748236 alpha^2 - 565247686131607480 alpha + 3327354438707004025)/8796093022208000
Delta4=(-2084483575029024680784000 alpha^3 + 26974820883995420929290704 alpha^2 + 349053238600240506320078720 alpha + 303527787862306755885223025)/288230376151711744000000

k2:
Delta1=(65196 alpha + 410875)/65536
Delta2=(-2133082728 alpha^2 + 4700367634 alpha + 84733146195)/2147483648
Delta3=(8728041252294000 alpha^3 - 130558511263947764 alpha^2 - 824708203605629000 alpha + 500451867803434375)/8796093022208000
Delta4=(9347672380429449303216000 alpha^3 + 58048906300970224725258704 alpha^2 + 47026246131986622590896000 alpha - 3283362083550390234559375)/288230376151711744000000

k3:
Delta1=(65196 alpha + 410875)/65536
Delta2=(2133082728 alpha^2 + 42316993774 alpha + 152359062445)/2147483648
Delta3=(-8728041252294000 alpha^3 - 131392635359028236 alpha^2 + 332317397184125000 alpha + 3456017990090965625)/8796093022208000
Delta4=(-5526737726716102568784000 alpha^3 - 44941479811878248108789296 alpha^2 - 41598445248663169257552000 alpha + 96674044406351953547840625)/288230376151711744000000

k4:
Delta1=(244485 - 65196 alpha)/65536
Delta2=(2133082728 alpha^2 - 26142436114 alpha + 33132694445)/2147483648
Delta3=(8728041252294000 alpha^3 - 43551957889227764 alpha^2 - 833540133535848520 alpha + 954126331893955975)/8796093022208000
Delta4=(12789926532116527191216000 alpha^3 + 30924639328779768835338704 alpha^2 + 157765995731625318790350720 alpha + 162707743144835878926503025)/288230376151711744000000
```

### Exact Sign Isolation

For each displayed determinant `N(alpha)/D`, with `D>0`, I substituted

```text
alpha = 4817457/102400000
        + x * (12043643/256000000 - 4817457/102400000),
0 <= x <= 1,
```

and converted `N` to the Bernstein basis on `[0,1]`.  Because all Bernstein
basis functions are nonnegative and sum to `1`, rational signs of all
Bernstein coefficients give a sign certificate for `N(alpha)` throughout the
isolating interval.  The resulting rational comparison ledger is:

```text
k1: Delta1>3, Delta2>33, Delta3>375, Delta4>1110.
k2: Delta1>6, Delta2>39, Delta3>52, Delta4<-3.
k3: Delta1>6, Delta2>71, Delta3>394, Delta4>328.
k4: Delta1>3, Delta2>14, Delta3>104, Delta4>590.
```

The only failing determinant is `k2,Delta4`.  Its numerator Bernstein
coefficients all have negative sign.  The exact largest coefficient is

```text
-987274247870510183323753482133687935186010143
/1048576000000000000000.
```

Therefore

```text
Delta4(k2)
 <= -987274247870510183323753482133687935186010143
    /302231454903657293676544000000000000000000000
 < -3,
```

since

```text
Delta4(k2)+3
 <= -80579883159538302294121482133687935186010143
    /302231454903657293676544000000000000000000000
 < 0.
```

All signs above are obtained from exact rational arithmetic in `Q(alpha)` and
the rational isolating interval.  No decimal root value is used in the
certificate.

## Conclusion Mapping
- Computation result:
  ```text
  HIGH_H4_CORNER_ENDPOINT_HURWITZ_STATUS = FAIL
  FIRST_FAILING_CERTIFICATE = k2_Delta4 < -3
  ROBUST_HURWITZ_BY_ACCEPTED_KHARITONOV_REDUCTION = NO
  ENDPOINT_NO_COMMON_P5_COUNTEREXAMPLE_CANDIDATE_STATUS = NO_FOR_THIS_ENDPOINT
  ```
- Mathematical claim supported:
  - The exact endpoint family specified in this task is not robustly Hurwitz
    stable.  The accepted vertex `k2=(u1,l2,l3,u4,u5)` fails the fifth-order
    Hurwitz determinant test because `Delta4(k2)<0`.
  - Conditional on the accepted Kharitonov robust-stability reduction, this
    single endpoint family cannot satisfy the target hypothesis.
  - Even without invoking the full reduction, one accepted vertex member is
    not Hurwitz, so the interval family cannot be used as a target
    counterexample family.
- Audit of a future endpoint-level no-common-`P^5` certificate:
  - For this same endpoint, a future no-common-`P^5` certificate would not be
    enough to become a counterexample candidate under the target contract,
    because the robust-Hurwitz hypothesis already fails.
  - For a repaired or different endpoint family, an endpoint-level
    no-common-`P^5` certificate could become a counterexample candidate only
    after the following obligations are supplied and verified:
    exact real interval endpoints; accepted Kharitonov vertex formation;
    exact robust Hurwitz stability of all four vertices; source/definition
    audit for Definition 11.1 and exact-order `P^5`; fixed-`b`
    Kharitonov SPR vertex-to-interval bridge; exact `SPR5` frequency
    encoding with strict positivity convention; exact infeasibility
    certificate ruling out every admissible fixed `b(s) in P^5`, not only
    monic WSPR or a search ansatz; and fresh structural plus detailed
    Verifier packets before any obstruction or counterexample claim.
- Remaining proof obligations:
  - Do not use the prior WSPR Farkas packet or direct-`P^5` search packet as
    target obstruction evidence for this endpoint.
  - If this local lane continues, route to a Hurwitz-empty bookkeeping packet
    or choose a different endpoint/subcell whose four accepted vertices are
    certified Hurwitz-open before running no-common-`P^5` obstruction work.

## Recommendation
PASS_AUDIT for the declared exact endpoint Hurwitz audit.

Route use should be limited to:

```text
HIGH_H4_CORNER_ENDPOINT_HURWITZ_EMPTY_BY_k2_Delta4
```

and should not be upgraded to no-common-`P^5`, target obstruction,
counterexample candidate, or branch exhaustion.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_high_h4_corner_hurwitz_endpoint_audit_1.md
