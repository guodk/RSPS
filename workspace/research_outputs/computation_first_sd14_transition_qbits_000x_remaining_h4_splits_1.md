# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet records local first-SD14 transition-band computations for qbits
`0000` and `0001`. It is only a local qbit/h4 certificate ledger.

## Inputs Read

- `research_outputs/synthesis_first_sd14_transition_branch_queue_4.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_h4_width_bisect_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_alpha_refine_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_alpha_refine_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_extension_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`

No helper script, scratch file, checkpoint, or log was written. Exact checks
used stdin-only standard-library `Fraction` arithmetic through
`uv run --no-project python -B -`. The only workspace file written by this
audit is this file.

## Finite Universe

Alpha polynomial:

```text
P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
         +251440 alpha-11975.
```

The old-selector checks below use

```text
I_alpha_old_ref =
[47045479961/1000000000000,23522739981/500000000000].
```

The qbit `0001` new-selector upper checks and the Hurwitz-empty collar use

```text
I_alpha_new_ref =
[23522739980647/500000000000000,
 9409095992259/200000000000000].
```

Both are isolating rational intervals for the accepted positive root branch,
using the monotonicity `P'(x)>0` for `x>=0`. The sign checks are inherited
from the input packets.

Strict-coordinate map:

```text
h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
U=(15/4,15/2,15/2,15/4,3/4).
```

Accepted vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Qbit order is `(q1,q2,q3,q5)`.

| qbit | q1 | q2 | q3 | q5 |
|---|---|---|---|---|
| `0000` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[1/1024,33/32768]` |
| `0001` | `[21/4096,169/32768]` | `[3/2048,49/32768]` | `[1/1024,33/32768]` | `[33/32768,17/16384]` |

Selectors:

```text
b_old(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.

b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7300s+9/100.
```

Hurwitz rows checked for every accepted vertex:

```text
a5,
Delta1 = a1,
Delta2 = a1 a2 - a3,
Delta3 = a1 a2 a3 - a1^2 a4 - a3^2 + a1 a5,
Delta4 =
  a1 a2 a3 a4 - a1 a2^2 a5 + a2 a3 a5
  - a1^2 a4^2 - a3^2 a4 + 2 a1 a4 a5 - a5^2.
```

For the direct `P^5` gate, frequency was compactified by
`t=u/(1-u)`, `0<=u<=1`, and the tensor-Bernstein checks were run on
`hat F(u)=(1-u)^5 F(u/(1-u))`.

## New Local Coverage

### Lower h4 Gap For `0000` And `0001`

The full lower transition strip

```text
h4 in [11/2000,246170/40000000]
   = [220000/40000000,246170/40000000]
```

passes for both qbits with `b_old` over `I_alpha_old_ref`.

| qbit | status | worst Hurwitz row | worst frequency row |
|---|---|---|---|
| `0000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `477986569957979105949489395415007280866647521709086176154850907/14411518807585587200000000000000000000000000000000000000000000000` | `k2`, slab `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `5325699208167908432155281003/900719925474099200000000000000` |
| `0001` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `1026511606253370350602339573867528241086531920446677709357482327/36028797018963968000000000000000000000000000000000000000000000000` | `k2`, slab `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `1797435061684507118784978939/450359962737049600000000000000` |

Frequency subdivision counts for both rows were:

```text
k1: 1 check / 1 accepted slab
k2: 19 checks / 10 accepted slabs
k3: 15 checks / 8 accepted slabs
k4: 7 checks / 4 accepted slabs
```

The same lower strip was also replayed with `b_new` and passed, but the
restartable local cover uses `b_old` because it joins the already promoted
center strip with the same selector.

### qbit `0000` Upper Extension

For qbit `0000`, `b_old` passes on the closed upper strip

```text
alpha in I_alpha_old_ref,
h4 in [251892/40000000,252883/40000000].
```

The deciding rows at the final accepted upper endpoint are:

| gate | row |
|---|---|
| Hurwitz | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `22689291712890707109144914716122296468833970561265214772450907/14411518807585587200000000000000000000000000000000000000000000000` |
| frequency | `k2`, slab `[16097/32768,8049/16384]`, depth `15`, idx `(1,1,1,1,1,1,2)`, lower `19539167262751154290308662279278993/77371252455336267181195264000000000000000` |

The next integer upper endpoint is not promoted with `b_old`. For

```text
h4 in [251892/40000000,252884/40000000]
```

the Hurwitz gate still passes, but the direct-frequency endpoint at

```text
vertex = k2,
q1 = 169/32768,
q2 = 49/32768,
q3 = 33/32768,
q5 = 33/32768,
h4 = 252884/40000000,
u = 64389/131072
```

is negative throughout `I_alpha_old_ref`:

```text
hat F(47045479961/1000000000000)
= -37906081402654915717799599146279560643
  /126765060022822940149670320537600000000000000 < 0,

hat F(23522739981/500000000000)
= -18974248605007748433375637085425083903
  /63382530011411470074835160268800000000000000 < 0.
```

Thus the old selector certifies `0000` through upper h4 numerator `252883`,
and upper numerator `252884` is an actual fixed-selector frequency blocker
for this qbit and alpha interval.

### qbit `0001` One-Unit q Split Above `252223`

For qbit `0001`, split the full q-half cell once in each q coordinate:

| coordinate | `L` interval | `H` interval |
|---|---|---|
| `q1` | `[21/4096,337/65536]` | `[337/65536,169/32768]` |
| `q2` | `[3/2048,97/65536]` | `[97/65536,49/32768]` |
| `q3` | `[1/1024,65/65536]` | `[65/65536,33/32768]` |
| `q5` | `[33/32768,67/65536]` | `[67/65536,17/16384]` |

On the one-unit strip

```text
alpha in I_alpha_new_ref,
h4 in [252223/40000000,252224/40000000],
selector b_new,
```

15 of the 16 q-subcells pass. The subcell label order is
`q1 q2 q3 q5`.

| subcell | worst Hurwitz row | worst frequency row |
|---|---|---|
| `LLLL` | `k2,Delta4`, lower `1725483509884260287226545109327009916643945328044233608075103318880985989789/29514790517935282585600000000000000000000000000000000000000000000000000000000` | `k2`, `[125/256,63/128]`, depth `8`, idx `(1,1,1,1,1,1,4)`, lower `51245676402448365668285984501/18014398509481984000000000000000` |
| `LLLH` | `k2,Delta4`, lower `414120734083654571271575462907100186690527396609994607759255754068887498127/7378697629483820646400000000000000000000000000000000000000000000000000000000` | `k2`, `[125/256,63/128]`, depth `8`, idx `(1,1,1,1,1,1,4)`, lower `2113299320052569259837295961/1125899906842624000000000000000` |
| `LLHL` | `k2,Delta4`, lower `1018717826427796981777640036573242206044162966912227200579986320306905989789/29514790517935282585600000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `2264813003540518386042438247571/360287970189639680000000000000000` |
| `LLHH` | `k2,Delta4`, lower `237429246237132333151650422172357666643212175136426161980657304425367498127/7378697629483820646400000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `3832297701331592930880845320267/720575940379279360000000000000000` |
| `LHLL` | `k2,Delta4`, lower `278752033291993075477114784206395063321444079661706349202186706387934453949/7378697629483820646400000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `5501317062873211956886940338327/720575940379279360000000000000000` |
| `LHLH` | `k2,Delta4`, lower `65375667254087481268673701958155610108208376807525476722193148408547425007/1844674407370955161600000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `1200997189280942028920727290863/180143985094819840000000000000000` |
| `LHHL` | `k2,Delta4`, lower `102064507152324905950548095643035022176375950878548361822789610800094453949/7378697629483820646400000000000000000000000000000000000000000000000000000000` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `2027696196441866755322560858788741/461168601842738790400000000000000000` |
| `LHHH` | `k2,Delta4`, lower `21203768973824732303036659022052766628818459459730627062342274511587425007/1844674407370955161600000000000000000000000000000000000000000000000000000000` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `3162803967080065715009918076296907/922337203685477580800000000000000000` |
| `HLLL` | `k2,Delta4`, lower `693124003987071376552549880742292584807475669036001746961497505928024391189/14757395258967641292800000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `515241019848058689154495986799/45035996273704960000000000000000` |
| `HLLH` | `k2,Delta4`, lower `164655833448007731732110339085476861782153690530132874325963048569635478327/3689348814741910323200000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `7546528011819495185267904613909/720575940379279360000000000000000` |
| `HLHL` | `k2,Delta4`, lower `339736747267598963469106030077898125890429826126224853821846550745944391189/14757395258967641292800000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `1100308719391454972358209922379/720575940379279360000000000000000` |
| `HLHH` | `k2,Delta4`, lower `76308985776936422582399990146227950854207414207405229088640709774115478327/3689348814741910323200000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `25186275852625695697136171719/45035996273704960000000000000000` |
| `HHLL` | `k2,Delta4`, lower `96970932523587783032702440419447457680293608093199213982302419704907671349/3689348814741910323200000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `517999943795907539290068441391/180143985094819840000000000000000` |
| `HHLH` | `k2,Delta4`, lower `22086538633623999255281539008249831727828560417370441630997386048409293207/922337203685477580800000000000000000000000000000000000000000000000000000000` | `k2`, `[251/512,63/128]`, depth `9`, idx `(1,1,1,1,1,1,3)`, lower `1374671469434186315956242590689/720575940379279360000000000000000` |
| `HHHL` | `k2,Delta4`, lower `8626065722810327816127963845303772933874831242490868199663323733067671349/3689348814741910323200000000000000000000000000000000000000000000000000000000` | `k2`, `[503/1024,1007/2048]`, depth `11`, idx `(1,1,1,1,1,1,2)`, lower `13935601627033303966320714778912723/29514790517935282585600000000000000000` |

The remaining subcell is `HHHH`. Its Hurwitz gate passes on the one-unit
strip with worst row

```text
k2,Delta4, idx (4,2,2,2,2,2),
lower =
313560756782159140234467082493944662423628690678777836812055449293207
/922337203685477580800000000000000000000000000000000000000000000000000000000.
```

However, `b_new` has a negative compactified-frequency endpoint Bernstein
coefficient on `HHHH`:

```text
vertex = k2,
slab = [32203/65536,64407/131072],
depth = 17,
index = (1,1,1,1,1,1,5),
value =
-70362566046663010671343586930246030133
/101412048018258352119736256430080000000000000.
```

Coarse h4 splits of `HHHH` over
`[252223/40000000,252224/40000000]` were also tried with upper fractions
`1/2,3/4,7/8,15/16,31/32,63/64,127/128` of the one-unit h4 step. Each
already had a negative endpoint Bernstein coefficient for `b_new`; no h4-only
promotion of `HHHH` was obtained.

The previously recorded full-qbit actual rows remain the active blocker
around the next endpoints:

```text
h4 upper 252224/40000000:
  actual direct-frequency endpoint negative for b_new.

h4 upper 252225/40000000:
  actual k2,Delta4 endpoint negative.
```

### Hurwitz-Empty Collar Near `0001` Upper Endpoint

A small local Hurwitz-empty collar was certified inside the next strip
`[252224/40000000,252225/40000000]`. It uses the upper dyadic tail of depth
`15` in each q coordinate and in h4:

```text
q1 in [5537791/1073741824,169/32768],
q2 in [1605631/1073741824,49/32768],
q3 in [1081343/1073741824,33/32768],
q5 in [1114111/1073741824,17/16384],
h4 in [8264908799/1310720000000,10089/1600000].
```

Equivalently, the h4 interval is

```text
[252225/40000000 - 1/(40000000*2^15), 252225/40000000].
```

On this closed collar, `k2,Delta4` has a strictly negative tensor-Bernstein
upper bound over `I_alpha_new_ref`:

```text
degree vector = (4,2,2,2,2,2),
max index = (0,0,0,0,0,0),
max =
-66294778190170364900757011096659264476555298742891355885390842959088632351489780649951201
/83076749736557242056487941267521536000000000000000000000000000000000000000000000000000000000000 < 0.
```

The minimum on the same collar is the upper endpoint row:

```text
min index = (4,2,2,2,2,2),
min =
-4027243189794665470215890802397541046412962300465930562556955750706793
/922337203685477580800000000000000000000000000000000000000000000000000000000 < 0.
```

No coarser rectangular tail with common q-tail levels `1..12` and h-tail
levels `1..12` certified a negative Bernstein upper bound. Along the diagonal
tail search, levels `13` and `14` still had positive Bernstein upper bounds,
while level `15` is the first certified diagonal collar found in this run.

## Coverage Ledger After This Packet

For qbits `0000` and `0001`:

```text
[220000/40000000,246170/40000000]
  qbits 0000,0001 pass with b_old over I_alpha_old_ref.

[246170/40000000,251892/40000000]
  inherited promoted full-qbit pass for 0000,0001 with b_old.
```

Additional qbit `0000` upper coverage:

```text
[251892/40000000,252883/40000000]
  qbit 0000 passes with b_old over I_alpha_old_ref.
```

Additional qbit `0001` upper coverage:

```text
[251892/40000000,252223/40000000]
  inherited promoted full-qbit pass for 0001 with b_new over I_alpha_new_ref.

[252223/40000000,252224/40000000]
  qbit 0001 passes with b_new over I_alpha_new_ref on 15 first-level
  q-subcells: all labels except HHHH.
```

Local qbit `0001` empty collar:

```text
[252224/40000000,252225/40000000]
  the depth-15 upper q/h4 tail listed above is Hurwitz-empty by k2,Delta4<0.
```

## Remaining Local Obligations

- qbit `0000` beyond upper h4 numerator `252883`: `b_old` has an actual
  frequency blocker at `252884`; further progress needs a q/h4 split, a
  different selector, or a Hurwitz-empty split.
- qbit `0001` on the `HHHH` first-level q subcell of
  `[252223/40000000,252224/40000000]`: `b_new` was not promoted, and coarse
  h4-only splits also failed. Next prioritized local target is this subcell
  with a changed selector or a deeper q split.
- qbit `0001` on `[252224/40000000,252225/40000000]`: only the displayed
  depth-15 Hurwitz-empty collar is closed here. The complement of that collar
  remains a split/selector obligation.
- Any selected-leaf, overlap-ownership, source, vertex-to-interval, and final
  local assembly bridges remain outside this computation packet.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_remaining_h4_splits_1.md
