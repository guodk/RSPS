# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_h4_decomposition_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`, via the alpha-exterior plan and SPR5 encoding sidecar.
- Claim file: first SD14 child, high-`h4` Hurwitz-empty threshold refinement.
- Computation artifacts: exact rational tensor Bernstein replay for `k2,Delta4`.
- Output file: `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_2.md`

## Finite Universe
- Parameters:
  ```text
  q1 in [21/4096,85/16384],
  q2 in [3/2048,25/16384],
  q3 in [1/1024,17/16384],
  q5 in [1/1024,17/16384],
  h4 in [sigma,H],  H=23/1000.
  ```
- Alpha interval:
  ```text
  P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975,
  alpha in (4817457/102400000,12043643/256000000).
  ```
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
- Accepted `k2` vertex:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),
  k2=(u1,l2,l3,u4,u5).
  ```
- Boundary cases:
  - Closed slabs `[sigma,H]` were audited.
  - The alpha interval is used as a closed rational over-approximation for the actual algebraic alpha.
  - `PASS` means the exact maximum tensor Bernstein coefficient for `Delta4(k2)` is `<=0` on the closed box.

## Exhaustiveness
- Argument:
  - I substituted the displayed affine chart into the fifth-order Hurwitz determinant
    ```text
    Delta4 = a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
             - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
    ```
  - For each tested `sigma`, I mapped
    `(alpha,q1,q2,q3,q5,h4)` to the unit cube by exact rational affine substitutions.
  - The resulting polynomial had degree list `(4,2,2,2,2,2)` and 146 power-basis terms. Its tensor Bernstein conversion had 1215 coefficients.
  - The maximum Bernstein coefficient is an exact upper bound for `Delta4(k2)` on the full closed slab. Therefore a nonpositive maximum certifies `k2,Delta4<=0`, hence local Hurwitz emptiness for this first SD14 child slab.
- Symmetry or quotient reductions:
  - None beyond the accepted Kharitonov vertex convention already recorded in the inputs.
- Missing cases:
  - The interval below the newly certified high slab remains open.
  - This packet does not audit selected-leaf conditions, WSPR/SPR selectors, any other SD14 child, any shard, the full alpha-exterior chart, a global theorem, a counterexample, an obstruction, or branch exhaustion.

## Evidence

### Reproducibility Notes

The replay was run with `uv run python` using exact rational arithmetic and `sympy 1.14.0`. As a check against the prior packet, the old threshold reproduced exactly:

```text
sigma = 139031/20000000
max Bernstein index = (0,0,0,0,0,0)
max upper bound =
  -208948782903714228902397073308968771709/
   1934281311383406679529881600000000000000000000
status = PASS
```

### Requested Threshold Ladder

The table preserves the requested labels. Repeated labels that reduce to `139/20000` have the same exact bound.

| requested sigma | reduced sigma | exact maximum Bernstein upper bound | status |
|---|---:|---:|---|
| `13903/2000000` | `13903/2000000` | `719996184816352787307824226232870739963/77371252455336267181195264000000000000000000` | FAIL |
| `6951/1000000` | `6951/1000000` | `8003536697350421440329391849077147541499/77371252455336267181195264000000000000000000` | FAIL |
| `13901/2000000` | `13901/2000000` | `15287075666628226617682534983179573239803/77371252455336267181195264000000000000000000` | FAIL |
| `3475/500000` | `139/20000` | `180564904741198146554938029028321182679/618970019642690137449562112000000000000000` | FAIL |
| `278/40000` | `139/20000` | `180564904741198146554938029028321182679/618970019642690137449562112000000000000000` | FAIL |
| `2779/400000` | `2779/400000` | `11797655414782704938552895904843050852351/15474250491067253436239052800000000000000000` | FAIL |
| `139/20000` | `139/20000` | `180564904741198146554938029028321182679/618970019642690137449562112000000000000000` | FAIL |

Every requested ladder value below the old threshold fails.

For the closest requested failing value, the same endpoint row gives a true positive actual-alpha witness, not merely a loose Bernstein coefficient:

```text
sigma = 13903/2000000,
q1=21/4096, q2=3/2048, q3=1/1024, q5=1/1024, h4=sigma.
```

At this corner, a separate exact univariate Bernstein replay over the full
recorded alpha interval has positive lower bound

```text
Delta4(k2) =
4666105668932178905888470156420780039759/
604462909807314587353088000000000000000000000
> 0.
```

Thus `sigma=13903/2000000` and the lower requested ladder entries cannot certify a high Hurwitz-empty slab by `k2,Delta4<=0`.

### Bisection Around The Sign Change

The old pass at `139031/20000000` and the closest requested fail at `13903/2000000` define the bisection bracket. In every row below, the maximum Bernstein index is `(0,0,0,0,0,0)`.

| step | sigma | exact maximum Bernstein upper bound | status |
|---:|---:|---:|---|
| 1 | `278061/40000000` | `8895477966979310960511242556529582710659/1934281311383406679529881600000000000000000000` | FAIL |
| 2 | `556123/80000000` | `4343264604094487924208082307928602681219/1934281311383406679529881600000000000000000000` | FAIL |
| 3 | `1112247/160000000` | `2067157913609559237253757508889390882691/1934281311383406679529881600000000000000000000` | FAIL |
| 4 | `444899/64000000` | `37164182644258624063036357627404181499/77371252455336267181195264000000000000000000` | FAIL |
| 5 | `4448991/640000000` | `360077891789761460686813114411791253379/1934281311383406679529881600000000000000000000` | FAIL |
| 6 | `8897983/1280000000` | `75564554490120059479722315732342083459/1934281311383406679529881600000000000000000000` | FAIL |
| 7 | `17795967/2560000000` | `-66692114195022973814458804993080633469/1934281311383406679529881600000000000000000000` | PASS |
| 8 | `35591933/5120000000` | `4436220150492070556851398818438902659/1934281311383406679529881600000000000000000000` | FAIL |
| 9 | `71183867/10240000000` | `-31127947021529569697748792225118820989/1934281311383406679529881600000000000000000000` | PASS |
| 10 | `142367733/20480000000` | `-13345863435334779087684968987789448061/1934281311383406679529881600000000000000000000` | PASS |
| 11 | `56947093/8192000000` | `-178192865695014465789034126231505797/77371252455336267181195264000000000000000000` | PASS |
| 12 | `569470929/81920000000` | `-9300745930147388764494186452464189/1934281311383406679529881600000000000000000000` | PASS |
| 13 | `1138941857/163840000000` | `2213459702283836122836635561548695971/1934281311383406679529881600000000000000000000` | FAIL |
| 14 | `455576743/65536000000` | `44083179127102520069374659957479403/77371252455336267181195264000000000000000000` | FAIL |
| 15 | `4555767431/655360000000` | `546389366123887465159510109089477739/1934281311383406679529881600000000000000000000` | FAIL |
| 16 | `9111534863/1310720000000` | `268544310096914952866151449530311099/1934281311383406679529881600000000000000000000` | FAIL |
| 17 | `18223069727/2621440000000` | `16202722760424376339748687948984317/241785163922925834941235200000000000000000000` | FAIL |
| 18 | `7289227891/1048576000000` | `9625682892260258902966060253270871/309485009821345068724781056000000000000000000` | FAIL |
| 19 | `72892278911/10485760000000` | `406878177171845063699510393096781119/30948500982134506872478105600000000000000000000` | FAIL |
| 20 | `145784557823/20971520000000` | `516132484578984915602367691767659271/123794003928538027489912422400000000000000000000` | FAIL |
| 21 | `291569115647/41943040000000` | `-158230509900884701983359610327146569/495176015714152109959649689600000000000000000000` | PASS |
| 22 | `583138231293/83886080000000` | `3812598856830121149519383185539932111/1980704062856608439838598758400000000000000000000` | FAIL |
| 23 | `1166276462587/167772160000000` | `6359353634453175911839050360515642751/7922816251426433759354395033600000000000000000000` | FAIL |
| 24 | `93302117007/13421772800000` | `61242647616624420711022032500924371/253530120045645880299340641075200000000000000000` | FAIL |
| 25 | `4665105850351/671088640000000` | `-4942843363157125447447361124590717001/126765060022822940149670320537600000000000000000000` | PASS |
| 26 | `9330211700701/1342177280000000` | `51356960890310181044794471123795888079/507060240091291760598681282150400000000000000000000` | FAIL |
| 27 | `18660423401403/2684354560000000` | `63171174875363369738677214122918991231/2028240960365167042394725128601600000000000000000000` | FAIL |
| 28 | `37320846802807/5368709120000000` | `-31828637870301263612293966869012010489/8112963841460668169578900514406400000000000000000000` | PASS |
| 29 | `74641693605613/10737418240000000` | `441712123262304441913496940117380859951/32451855365842672678315602057625600000000000000000000` | FAIL |
| 30 | `149283387211227/21474836480000000` | `628795143562198786157309306154718587071/129807421463370690713262408230502400000000000000000000` | FAIL |

Final bisection bracket in this replay:

```text
last tested FAIL = 149283387211227/21474836480000000
selected tested PASS = 37320846802807/5368709120000000
bracket width = 1/21474836480000000
```

The last tested FAIL is not an actual-alpha positive witness. Refining the algebraic alpha bracket for the root of `P` gives

```text
alpha in
[19353387919418301192893158634513342902417414161043517471468194134927/
 411376139330301510538742295639337626245683966408394965837152256000000,
 7741355167767320477157263453805337160966965664417406988587277653971/
 164550455732120604215496918255735050498273586563357986334860902400000],
```

and an exact univariate Bernstein replay of the same endpoint row at
`sigma=149283387211227/21474836480000000` over this refined alpha bracket has
negative maximum coefficient

```text
-23662613019569400963423188053217849591297812032571752415834186148255235770068481882651700391099035456670214058233947056494689297273866664242211960065460717112497045443580145515033329975995023246469963370870389249915714130514966195856493683756230138011423387355685691131808313031941/
20152837033678636411756125828419365177873509446568356404417446480814891912716860178925218806749618068491912650804791590838712599163157865037938651217000563694320170745811656347989330966050202982064217869118163620153351909360945195725952030134850939807492774234685440000000000000000000000
```

The remaining positive Bernstein maximum is therefore caused by the deliberately
conservative alpha-interval endpoint `alpha_lo=4817457/102400000`, not by tensor
Bernstein relaxation on the rational box.

This last failing bisection row is therefore classified only as alpha-interval
certificate weakness for the current rational-over-approximation format; it is
not used here as an actual-alpha positive witness.

## Conclusion Mapping
- Computation result:
  ```text
  OLD_HIGH_HURWITZ_EMPTY_THRESHOLD = 139031/20000000
  REQUESTED_LADDER_BELOW_OLD_THRESHOLD = all FAIL
  REFINED_HIGH_HURWITZ_EMPTY_THRESHOLD_CERTIFIED =
    37320846802807/5368709120000000
  HIGH_HURWITZ_EMPTY_SLAB =
    [37320846802807/5368709120000000,23/1000]
  REMAINING_H4_INTERVAL =
    (1/200,37320846802807/5368709120000000)
  CERTIFICATE = k2,Delta4 <= 0 by exact rational tensor Bernstein upper bound
  ```
- Mathematical claim supported:
  - Only this first SD14 child is locally Hurwitz-empty on the high slab displayed above.
  - The new threshold is strictly smaller than `139031/20000000`.
- Remaining proof obligations:
  - The interval `(1/200,37320846802807/5368709120000000)` remains open.
  - Any use in a proof still requires the accepted source bridge and final assembly verification.
  - No claim is made beyond the first SD14 child.

## Recommendation
PASS_AUDIT for the narrowed local high-`h4` Hurwitz-empty slab of the first SD14 child:

```text
FIRST_SD14_CHILD_HURWITZ_EMPTY_HIGH_SLAB =
  [37320846802807/5368709120000000,23/1000]
```

NEEDS_MORE_EVIDENCE for the whole first SD14 child because the remaining middle interval is still open.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_2.md
