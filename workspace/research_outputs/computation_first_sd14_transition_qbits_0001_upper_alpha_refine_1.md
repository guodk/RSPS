# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_extension_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_alpha_refine_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No helper script,
scratch file, checkpoint, or log was written.  The exact replay used
stdin-only standard-library `Fraction` arithmetic via:

```text
UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp \
uv run --no-project python -B -
```

The only repository file written by this audit is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_0001_upper_alpha_refine_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and `SPR5` encoding sidecar.
- Claim file: qbit `0001` full q-half cell, upper h4 boundary for the new selector.
- Computation artifacts: exact root isolation signs, exact rational tensor-Bernstein Hurwitz replay, exact compactified direct-`P^5` frequency replay, and endpoint actual-value diagnostics.
- Output file: this file.

## Finite Universe
- Alpha polynomial:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
           +251440 alpha-11975.
  ```
- Previous rational alpha over-box:
  ```text
  [4817457/102400000, 12043643/256000000].
  ```
- Refined isolating interval used here:
  ```text
  I_alpha =
  [23522739980647/500000000000000,
   9409095992259/200000000000000]
  = [0.047045479961294, 0.047045479961295].
  ```
- Root isolation signs:
  ```text
  P(23522739980647/500000000000000)
  = -17268656637900324718884463150101028738288345119
    /244140625000000000000000000000000000000000000000000000000 < 0,

  P(9409095992259/200000000000000)
  = 1168248031760732115251460768141661531572532561
    /6250000000000000000000000000000000000000000000000000000 > 0.
  ```
  Since
  `P'(x)=1024x^3+13824x^2+131392x+251440>0` for `x>=0`, this interval
  contains the unique positive root on the accepted branch.
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
  The coordinate `h4` is the direct rational subband variable.
- Accepted vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Full qbit `0001` q-half cell, qbit order `(q1,q2,q3,q5)`:

| coordinate | interval |
|---|---|
| `q1` | `[21/4096,169/32768]` |
| `q2` | `[3/2048,49/32768]` |
| `q3` | `[1/1024,33/32768]` |
| `q5` | `[33/32768,17/16384]` |

- Selector under audit:
  ```text
  b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7300s+9/100.
  ```
- Boundary cases:
  - All q/h4/alpha boxes are closed rational boxes.
  - Frequency is compactified by `t=u/(1-u)`, `0<=u<=1`.
  - `u=0` is `t=0`; `u=1` is the leading-coefficient boundary.  Since
    `b0=1`, the compactified value at infinity is exactly `1`.

## Exhaustiveness
- Argument:
  - I replayed the full qbit `0001` closed boxes with alpha restricted to
    `I_alpha`, not to the previous wider rational over-box.
  - For every accepted vertex, I substituted the accepted chart into the
    Hurwitz rows `a5, Delta1, Delta2, Delta3, Delta4`, mapped
    `(alpha,q1,q2,q3,q5,h4)` to the unit cube, and converted the exact
    rational polynomial to tensor-Bernstein form.
  - For direct `P^5` frequency, I used the audited numerator
    ```text
    F_a(t)
      = t^5
        + (7520 a1-a2-10010)t^4
        + (7300-10010a1+10010a2-7520a3+a4)t^3
        + ((9/100)a1-7300a2+10010a3-10010a4+7520a5)t^2
        + (-(9/100)a3+7300a4-10010a5)t
        + (9/100)a5.
    ```
  - I checked `hat F_a(u)=(1-u)^5 F_a(u/(1-u))` by exact rational
    compactified tensor-Bernstein subdivision in variable order
    `(alpha,q1,q2,q3,q5,h4,v)`, where `u=r+(s-r)v` on each slab.
  - Per-slab compactified frequency degree vector:
    `(1,1,1,1,1,1,5)`, with `384` Bernstein coefficients per slab.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient
    `t=omega^2>=0` are used.
- Missing cases:
  - This audit covers only qbit `0001` on the displayed h4 upper strip.
  - No claim is made for other qbits, selected-leaf membership, transition
    band assembly, atlas coverage, source-theorem bridges, a global theorem,
    a counterexample, or no-common-`P^5` evidence.

## Evidence

### Endpoint Diagnostics

The old frequency failure at h4 upper numerator `252223` was exactly the
endpoint

```text
alpha = 12043643/256000000,
q1 = 169/32768,
q2 = 49/32768,
q3 = 33/32768,
q5 = 17/16384,
h4 = 252223/40000000,
u = 515261/1048576,
vertex = k2.
```

For this endpoint, the compactified value is affine in alpha:

```text
hat F_252223(alpha)
= 32854279131515437863811853024973961452753
  /2076918743413931051412198531688038400000

- alpha *
  27934057764593469069100575892609830225
  /83076749736557242056487941267521536.
```

It reproduces the old rational-over-box failure but is positive throughout
`I_alpha`:

```text
hat F_252223(12043643/256000000)
= -190284739574871258433853153648863791
   /4253529586511730793292182592897102643200000 < 0,

hat F_252223(23522739980647/500000000000000)
= 209176127943356783472866148659116861773777
   /1661534994731144841129758825350430720000000000000 > 0,

hat F_252223(9409095992259/200000000000000)
= 83670227704880596641393906659039603830869
   /664613997892457936451903530140172288000000000000 > 0.
```

Thus the old `252223` frequency row was a rational-alpha-overbox artifact.

The old Hurwitz failure at h4 upper numerator `252224` was the exact endpoint
row `k2,Delta4` at all upper q/h coordinates.  Its endpoint polynomial is

```text
Delta4_252224(alpha)
= 343088179906414027442391803947
  /9007199254740992000000000000

- alpha *
  9088403077679231690318529696527
  /11258999068426240000000000000

- alpha^2 *
  2957102611066766586726459537193
  /56294995342131200000000000000

+ alpha^3 *
  262700617227186965238727
  /18014398509481984000000

- alpha^4 *
  571180541496623513
  /576460752303423488.
```

It also reproduces the old rational-over-box failure but is positive on
`I_alpha`:

```text
Delta4_252224(12043643/256000000)
= -4464002260067318419539868878029298515193693537
   /61897001964269013744956211200000000000000000000000000 < 0,

Delta4_252224(23522739980647/500000000000000)
= 12248496319290671682071562152073290764300502730259185044296474954183047
   /36028797018963968000000000000000000000000000000000000000000000000000000000000 > 0,

Delta4_252224(9409095992259/200000000000000)
= 313560756782159140234467082493944662423628690678777836812055449293207
   /922337203685477580800000000000000000000000000000000000000000000000000000000 > 0.
```

The univariate Bernstein coefficients of this polynomial on `I_alpha` have
positive minimum equal to the last displayed endpoint value.  Therefore the
old `252224` Hurwitz failure was also a rational-alpha-overbox artifact.

### Promoted Replay At h4 Upper `252223`

For

```text
h4 in [251892/40000000,252223/40000000],
alpha in I_alpha,
```

all twenty Hurwitz tensor-Bernstein rows are strictly positive.  The global
minimum is `k2,Delta4` at index `(4,2,2,2,2,2)`.

| vertex | row | degree vector | min index | exact lower bound |
|---|---|---:|---:|---|
| `k1` | `a5` | `(1,0,0,0,1,0)` | `(1,0,0,0,1,0)` | `2301051325894696947/3276800000000000000` |
| `k1` | `Delta1` | `(1,1,0,0,0,0)` | `(1,1,0,0,0,0)` | `24142522879748348859/6553600000000000000` |
| `k1` | `Delta2` | `(2,1,1,1,0,0)` | `(2,1,0,1,0,0)` | `18096406505841308520391569003652334729/536870912000000000000000000000000000` |
| `k1` | `Delta3` | `(3,2,1,2,1,1)` | `(3,2,0,0,1,0)` | `41226805395768286464764896420297034579443043339390655653/109951162777600000000000000000000000000000000000000000` |
| `k1` | `Delta4` | `(4,2,2,2,2,2)` | `(0,2,0,0,0,2)` | `2512227613419997488885401639283226947399725556557594090929362015480347564667/2251799813685248000000000000000000000000000000000000000000000000000000000` |
| `k2` | `a5` | `(1,0,0,0,1,0)` | `(0,0,0,0,0,0)` | `4252478378653295909/3276800000000000000` |
| `k2` | `Delta1` | `(1,1,0,0,0,0)` | `(0,0,0,0,0,0)` | `517409206616845461/81920000000000000` |
| `k2` | `Delta2` | `(2,1,1,1,0,0)` | `(0,0,1,0,0,0)` | `53092532782530490214491827396494097027/1342177280000000000000000000000000000` |
| `k2` | `Delta3` | `(3,2,1,2,1,1)` | `(3,2,1,2,0,1)` | `2991377763875938652903315240559913841577861469415022259353/56294995342131200000000000000000000000000000000000000000` |
| `k2` | `Delta4` | `(4,2,2,2,2,2)` | `(4,2,2,2,2,2)` | `4654364657364717241784075108397293646723229567673816962581066649293207/922337203685477580800000000000000000000000000000000000000000000000000000000` |
| `k3` | `a5` | `(1,0,0,0,1,0)` | `(0,0,0,0,0,0)` | `4252478378653295909/3276800000000000000` |
| `k3` | `Delta1` | `(1,1,0,0,0,0)` | `(0,0,0,0,0,0)` | `517409206616845461/81920000000000000` |
| `k3` | `Delta2` | `(2,1,1,1,0,0)` | `(0,0,0,0,0,0)` | `1205791911872416831928521577885446203/16777216000000000000000000000000000` |
| `k3` | `Delta3` | `(3,2,1,2,1,1)` | `(0,0,0,2,0,0)` | `21658400484800491219536855837245674332432962504540516473/54975581388800000000000000000000000000000000000000000` |
| `k3` | `Delta4` | `(4,2,2,2,2,2)` | `(4,2,2,2,2,2)` | `306738093789005313421695458794511866067664242972058306644170626581066649293207/922337203685477580800000000000000000000000000000000000000000000000000000000` |
| `k4` | `a5` | `(1,0,0,0,1,0)` | `(1,0,0,0,1,0)` | `2301051325894696947/3276800000000000000` |
| `k4` | `Delta1` | `(1,1,0,0,0,0)` | `(1,1,0,0,0,0)` | `24142522879748348859/6553600000000000000` |
| `k4` | `Delta2` | `(2,1,1,1,0,0)` | `(2,1,1,1,0,0)` | `638232515232697502263906623397308704161/42949672960000000000000000000000000000` |
| `k4` | `Delta3` | `(3,2,1,2,1,1)` | `(3,2,1,0,1,1)` | `916940296419039090687616413144737533537276537967402762077/8796093022208000000000000000000000000000000000000000000` |
| `k4` | `Delta4` | `(4,2,2,2,2,2)` | `(4,2,2,0,0,0)` | `217751004715603939428498200422995086979828001477744570711308685458537937816987/368934881474191032320000000000000000000000000000000000000000000000000000000` |

The direct-`P^5` compactified-frequency certificate also passes on the same
closed box.

| vertex | Bernstein checks | accepted slabs | worst slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---:|---:|---|---:|---:|---|
| `k1` | `1` | `1` | `[0,1]` | `0` | `(1,0,0,0,1,0,0)` | `20709461933052272523/327680000000000000000` |
| `k2` | `35` | `18` | `[64407/131072,8051/16384]` | `17` | `(1,1,1,1,1,1,4)` | `210411096153425451580007265024650091/15474250491067253436239052800000000000000000` |
| `k3` | `11` | `6` | `[0,1/4]` | `2` | `(0,0,0,0,0,0,0)` | `38272305407879663181/327680000000000000000` |
| `k4` | `7` | `4` | `[0,1/2]` | `1` | `(1,0,0,0,1,0,0)` | `20709461933052272523/327680000000000000000` |

Thus h4 upper numerator `252223` is promoted for the new selector under the
refined alpha interval.

### Replay At h4 Upper `252224`

For

```text
h4 in [251892/40000000,252224/40000000],
alpha in I_alpha,
```

the Hurwitz tensor-Bernstein replay passes.  The global Hurwitz minimum is:

```text
vertex = k2
row = Delta4
degree vector = (4,2,2,2,2,2)
power terms = 146
Bernstein coefficients = 1215
min index = (4,2,2,2,2,2)
lower =
313560756782159140234467082493944662423628690678777836812055449293207
/922337203685477580800000000000000000000000000000000000000000000000000000000 > 0.
```

However, the compactified-frequency replay fails for `b_new` at an endpoint
row:

```text
vertex = k2
failed slab = [4122035/8388608,8244071/16777216]
depth = 24
checks before stop = 40
accepted slabs before stop = 15
index = (1,1,1,1,1,1,5)
Bernstein value =
-51244781761006501684861475078147343052728771429
/3484491437270409865864955980101306485309440000000000000 < 0.
```

This index is the endpoint

```text
q1 = 169/32768,
q2 = 49/32768,
q3 = 33/32768,
q5 = 17/16384,
h4 = 252224/40000000,
u = 8244071/16777216,
vertex = k2.
```

At this endpoint the compactified value is affine in alpha:

```text
hat F_252224(alpha)
= 34451604903183077313163486516367934160907455251
  /2177807148294006166165597487563316553318400000

- alpha *
  29292170013829087872776658860576506490923155
  /87112285931760246646623899502532662132736.
```

It is negative throughout `I_alpha`:

```text
hat F_252224(23522739980647/500000000000000)
= -128109025185514871303366410029482299981172836257
   /8711228593176024664662389950253266213273600000000000000 < 0,

hat F_252224(9409095992259/200000000000000)
= -51244781761006501684861475078147343052728771429
   /3484491437270409865864955980101306485309440000000000000 < 0.
```

Therefore `252224` is not a Hurwitz-empty barrier under the actual alpha
branch, but it is an actual-alpha direct-`P^5` frequency barrier for this fixed
new selector.

### One-Step Probe At h4 Upper `252225`

The next integer h4 step has an actual endpoint Hurwitz failure.  At the same
upper q endpoint and `h4=252225/40000000`, the `k2,Delta4` endpoint
polynomial is negative throughout `I_alpha`:

```text
Delta4_252225(23522739980647/500000000000000)
= -157314157843866390179270605336257629700541241529714067326482661045816953
   /36028797018963968000000000000000000000000000000000000000000000000000000000000 < 0,

Delta4_252225(9409095992259/200000000000000)
= -4027243189794665470215890802397541046412962300465930562556955750706793
   /922337203685477580800000000000000000000000000000000000000000000000000000000 < 0.
```

The full closed-box Hurwitz tensor-Bernstein replay on
`[251892/40000000,252225/40000000]` has the same global failing row:

```text
vertex = k2
row = Delta4
degree vector = (4,2,2,2,2,2)
min index = (4,2,2,2,2,2)
Bernstein value =
-4027243189794665470215890802397541046412962300465930562556955750706793
/922337203685477580800000000000000000000000000000000000000000000000000000000 < 0.
```

This one-step probe is local restart data only.  It shows that the `252225`
upper endpoint has an actual algebraic-alpha Hurwitz obstruction; it is not a
global theorem, counterexample, or no-selector claim.

### Local Boundary Table

All rows use the full qbit `0001` q-half cell, lower h4 endpoint
`251892/40000000`, `alpha in I_alpha`, and `b_new`.

| upper h4 numerator | Hurwitz status | direct-`P^5` frequency status | conclusion |
|---:|---|---|---|
| `252222` | PASS inherited from previous wider-overbox certificate | PASS inherited from previous wider-overbox certificate | already certified |
| `252223` | PASS, global row `k2,Delta4` lower `4654364657364717241784075108397293646723229567673816962581066649293207/922337203685477580800000000000000000000000000000000000000000000000000000000` | PASS, worst row `k2`, slab `[64407/131072,8051/16384]`, lower `210411096153425451580007265024650091/15474250491067253436239052800000000000000000` | promoted |
| `252224` | PASS; old Hurwitz failure is alpha-overbox artifact | FAIL by actual negative endpoint value | not promoted |
| `252225` | FAIL by actual negative `k2,Delta4` endpoint | not run after Hurwitz failure | diagnostic barrier |

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_0001_UPPER_ALPHA_REFINED_BNEW_PROMOTE_252223
  ALPHA_REFINED = [23522739980647/500000000000000,9409095992259/200000000000000]
  QBIT = 0001
  Q_INTERVALS = full q-half cell listed above
  SELECTOR = s^5+7520s^4+10010s^3+10010s^2+7300s+9/100
  H4_CERTIFIED = [251892/40000000,252223/40000000]
  H4_252223_OLD_FREQUENCY_FAILURE = rational_alpha_overbox_artifact
  H4_252224_OLD_HURWITZ_FAILURE = rational_alpha_overbox_artifact
  H4_252224_ACTUAL_STATUS = frequency_endpoint_negative_for_b_new
  H4_252225_ACTUAL_STATUS = k2_Delta4_endpoint_negative
  CERTIFICATE_252223 = exact rational Hurwitz tensor-Bernstein plus compactified direct-P5 frequency tensor-Bernstein subdivision
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On the displayed closed qbit `0001` h4 strip ending at
    `252223/40000000`, all four accepted vertices satisfy the fifth-order
    Hurwitz rows.
  - The new rational exact-order-five selector has positive direct-`P^5`
    compactified frequency numerator for every `t>=0` on all four accepted
    vertices throughout the same closed box.
  - The old failures at `252223` frequency and `252224` Hurwitz are artifacts
    of the previous wider rational alpha over-box.
  - The same fixed selector does not certify upper h4 numerator `252224`,
    because the displayed frequency endpoint is actually negative on the
    algebraic-alpha branch.
- Remaining proof obligations:
  - Do not promote `252224` with this fixed `b_new` selector.
  - Extending past `252223` needs a different selector, a split, or a separate
    algebraic-alpha certificate route.
  - Any promotion into a selected leaf, transition-band cover, shard, atlas
    region, or final theorem still requires the corresponding source,
    interval-family, selected-leaf, and final verification bridges.

## Recommendation
PASS_AUDIT for qbit `0001` on
`h4 in [251892/40000000,252223/40000000]` using the new rational selector
`s^5+7520s^4+10010s^3+10010s^2+7300s+9/100`.

ROUTE_REPAIR_NEEDED for extending this same unsplit fixed-selector certificate
to upper h4 numerator `252224`: the Hurwitz gate is not the actual blocker,
but the direct-`P^5` endpoint value is actually negative on the algebraic-alpha
branch.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_0001_upper_alpha_refine_1.md
