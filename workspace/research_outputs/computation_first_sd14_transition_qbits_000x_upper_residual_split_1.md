# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet records local exact rational tensor-Bernstein progress on the
upper residual first-SD14 transition-band boxes for qbits `0000` and `0001`.
It is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Inputs Read

- `research_outputs/computation_first_sd14_transition_qbits_000x_remaining_h4_splits_1.md`
- `research_outputs/synthesis_first_sd14_transition_branch_queue_4.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_extension_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_upper_alpha_refine_1.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_1.md`
- `research_outputs/computation_first_sd14_transition_qupper_hurwitz_subcell_1.md`

No network was used. No helper script, scratch file, checkpoint, or log was
written. Exact checks used stdin-only standard-library `Fraction` arithmetic
through `uv run --no-project python -B -`. The only workspace file written by
this continuation is this packet.

## Finite Universe

Alpha polynomial:

```text
P(alpha)=256 alpha^4+4608 alpha^3+65696 alpha^2
         +251440 alpha-11975.
```

The qbit `0001` upper residual checks use the refined isolating interval

```text
I_alpha_new_ref =
[23522739980647/500000000000000,
 9409095992259/200000000000000].
```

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

Frequency was compactified by `t=u/(1-u)`, `0<=u<=1`, and
`hat F(u)=(1-u)^5 F(u/(1-u))`. Per-slab frequency Bernstein degree vector is
`(1,1,1,1,1,1,5)` in variable order `(alpha,q1,q2,q3,q5,h4,v)`.

Selectors tested on the remaining `0001 HHHH` residual have the form

```text
b_B(s)=s^5+7520s^4+10010s^3+10010s^2+B*s+9/100,
B in {7298,7299,7300,7301,7302}.
```

Here `B=7300` is the previously used `b_new`; `B=7299` is `b_center`.

The active h4 strip for the `0001 HHHH` residual is

```text
h4 in [252223/40000000,252224/40000000].
```

The parent `HHHH` first-level q subcell is

```text
q1 in [337/65536,169/32768],
q2 in [97/65536,49/32768],
q3 in [65/65536,33/32768],
q5 in [67/65536,17/16384].
```

## New Positive Boxes

All boxes below are local positive-selector boxes: all four accepted vertices
pass the Hurwitz rows and direct compactified `P^5` frequency row over the
closed rational box. These are local certificates only.

### First `q3/q5` Split Of `0001 HHHH`

The following three quarters of the `q3/q5` split pass with `b_new`
(`B=7300`). The fourth quarter, `q3H q5H`, is handled separately below.

| id | q1 | q2 | q3 | q5 | h4 | worst Hurwitz row | worst frequency row |
|---|---|---|---|---|---|---|---|
| `A_q3L_q5L` | `[337/65536,169/32768]` | `[97/65536,49/32768]` | `[65/65536,131/131072]` | `[67/65536,135/131072]` | `[252223/40000000,252224/40000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `96972352981211331230197518690019542852965046723664945908651267926704844177/7378697629483820646400000000000000000000000000000000000000000000000000000000` | `k2`, slab `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `947869311769844140105067101321107/230584300921369395200000000000000000` |
| `A_q3L_q5H` | `[337/65536,169/32768]` | `[97/65536,49/32768]` | `[65/65536,131/131072]` | `[135/131072,17/16384]` | `[252223/40000000,252224/40000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `11043444754317519075102333315900239903652049713492768204417099051929293207/922337203685477580800000000000000000000000000000000000000000000000000000000` | `k2`, slab `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `6690366068355085325205333169288281/1844674407370955161600000000000000000` |
| `A_q3H_q5L` | `[337/65536,169/32768]` | `[97/65536,49/32768]` | `[131/131072,33/32768]` | `[67/65536,135/131072]` | `[252223/40000000,252224/40000000]` | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `8627320178071142486496098694740408374170923197253583311010571954864844177/7378697629483820646400000000000000000000000000000000000000000000000000000000` | `k2`, slab `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, lower `75467487155030597880725087237182233/188894659314785808547840000000000000000` |

### `q3H q5H` Split In `q1/q2`

For the remaining quarter

```text
q3 in [131/131072,33/32768],
q5 in [135/131072,17/16384],
h4 in [252223/40000000,252224/40000000],
```

the `q1/q2` split gives three new positive boxes. All five selectors
`B=7298,7299,7300,7301,7302` were tried on each of these three boxes and all
five passed. The promoted coverage below uses `b_new` (`B=7300`) to keep the
selector consistent with the adjacent boxes.

| id | q1 | q2 | q3 | q5 | h4 | promoted selector | worst Hurwitz row | worst frequency row |
|---|---|---|---|---|---|---|---|---|
| `A_q3H_q5H_q1L_q2L` | `[337/65536,675/131072]` | `[97/65536,195/131072]` | `[131/131072,33/32768]` | `[135/131072,17/16384]` | `[252223/40000000,252224/40000000]` | `B=7300` | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `949733012866594384568702266128217105491832858918494876684707367495699388069/59029581035870565171200000000000000000000000000000000000000000000000000000000` | `k2`, slab `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `9836092206174774294404990859814011/1844674407370955161600000000000000000` |
| `A_q3H_q5H_q1L_q2H` | `[337/65536,675/131072]` | `[195/131072,49/32768]` | `[131/131072,33/32768]` | `[135/131072,17/16384]` | `[252223/40000000,252224/40000000]` | `B=7300` | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `21204511351069558453276800940465742670385247339359098613075098622486011421/3689348814741910323200000000000000000000000000000000000000000000000000000000` | `k2`, slab `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1936124985433354142088425643853911/1844674407370955161600000000000000000` |
| `A_q3H_q5H_q1H_q2L` | `[675/131072,169/32768]` | `[97/65536,195/131072]` | `[131/131072,33/32768]` | `[135/131072,17/16384]` | `[252223/40000000,252224/40000000]` | `B=7300` | `k2,Delta4`, idx `(4,2,2,2,2,2)`, lower `152620871149220850671760543290891764096662506684690037678977001822068792623/14757395258967641292800000000000000000000000000000000000000000000000000000000` | `k2`, slab `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1361652314361999251618395087768527/461168601842738790400000000000000000` |

The full selector trial rows for these three pass boxes were:

| subbox | B | worst frequency row |
|---|---:|---|
| `q1L q2L q3H q5H` | `7298` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `9899080713352194500366594457282211/1844674407370955161600000000000000000` |
| `q1L q2L q3H q5H` | `7299` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `9867586459763484397385792658548111/1844674407370955161600000000000000000` |
| `q1L q2L q3H q5H` | `7300` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `9836092206174774294404990859814011/1844674407370955161600000000000000000` |
| `q1L q2L q3H q5H` | `7301` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `9804597952586064191424189061079911/1844674407370955161600000000000000000` |
| `q1L q2L q3H q5H` | `7302` | `k3`, `[5/16,11/32]`, depth `5`, idx `(1,1,1,1,1,1,4)`, lower `1086207533828804324220663801/219902325555200000000000000000` |
| `q1L q2H q3H q5H` | `7298` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1992449065715777774417156279475511/1844674407370955161600000000000000000` |
| `q1L q2H q3H q5H` | `7299` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1964287025574565958252790961664711/1844674407370955161600000000000000000` |
| `q1L q2H q3H q5H` | `7300` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1936124985433354142088425643853911/1844674407370955161600000000000000000` |
| `q1L q2H q3H q5H` | `7301` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1907962945292142325924060326043111/1844674407370955161600000000000000000` |
| `q1L q2H q3H q5H` | `7302` | `k3`, `[5/16,11/32]`, depth `5`, idx `(1,1,1,1,1,1,4)`, lower `172474736241738319442701101/219902325555200000000000000000` |
| `q1H q2L q3H q5H` | `7298` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1377399441156354303108795987135577/461168601842738790400000000000000000` |
| `q1H q2L q3H q5H` | `7299` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `342381469439794194340898884363013/115292150460684697600000000000000000` |
| `q1H q2L q3H q5H` | `7300` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `1361652314361999251618395087768527/461168601842738790400000000000000000` |
| `q1H q2L q3H q5H` | `7301` | `k2`, `[503/1024,63/128]`, depth `10`, idx `(1,1,1,1,1,1,1)`, lower `676889375482410862936597319042501/230584300921369395200000000000000000` |
| `q1H q2L q3H q5H` | `7302` | `k3`, `[5/16,11/32]`, depth `5`, idx `(1,1,1,1,1,1,4)`, lower `109504311895496500277243397/54975581388800000000000000000` |

## Remaining `0001 HHHH` Blocker

The last `q1/q2` child inside `q3H q5H` remains unresolved:

```text
q1 in [675/131072,169/32768],
q2 in [195/131072,49/32768],
q3 in [131/131072,33/32768],
q5 in [135/131072,17/16384],
h4 in [252223/40000000,252224/40000000].
```

Its Hurwitz rows still pass over `I_alpha_new_ref`. The common worst Hurwitz
row for all selector trials is

```text
k2,Delta4, idx (4,2,2,2,2,2),
lower =
313560756782159140234467082493944662423628690678777836812055449293207
/922337203685477580800000000000000000000000000000000000000000000000000000000.
```

However, every tested selector has a negative compactified-frequency
Bernstein coefficient at depth `21`:

| B | status | blocker row |
|---:|---|---|
| `7298` | `FREQ_FAIL` | `k2`, slab `[128807/262144,1030457/2097152]`, depth `21`, idx `(1,1,1,1,1,1,5)`, value `-5704631283354634599377045248040532731366219/21267647932558653966460912964485513216000000000000` |
| `7299` | `FREQ_FAIL` | `k2`, slab `[257625/524288,1030501/2097152]`, depth `21`, idx `(1,1,1,1,1,1,5)`, value `-449854660425811570905366443930780358261130721/13292279957849158729038070602803445760000000000000000` |
| `7300` | `FREQ_FAIL` | `k2`, slab `[257627/524288,1030509/2097152]`, depth `21`, idx `(1,1,1,1,1,1,5)`, value `-119246613386151485540091416091343012718704719/2658455991569831745807614120560689152000000000000000` |
| `7301` | `FREQ_FAIL` | `k2`, slab `[257627/524288,1030509/2097152]`, depth `21`, idx `(1,1,1,1,1,1,5)`, value `-788667233173981790556312879655734047432384649/2658455991569831745807614120560689152000000000000000` |
| `7302` | `FREQ_FAIL` | `k2`, slab `[257627/524288,1030509/2097152]`, depth `21`, idx `(1,1,1,1,1,1,5)`, value `-1458087852961812095572534343220125082146064579/2658455991569831745807614120560689152000000000000000` |

The least negative blocker among these fixed selector trials is `B=7299`.
This is still only a fixed-selector local failure, not an obstruction to the
original target.

## Remaining Unclosed Local Obligations

### R1: `0001 HHHH` Top Corner

The unresolved subblock after this packet is exactly

```text
qbit = 0001,
q1 in [675/131072,169/32768],
q2 in [195/131072,49/32768],
q3 in [131/131072,33/32768],
q5 in [135/131072,17/16384],
h4 in [252223/40000000,252224/40000000],
alpha in I_alpha_new_ref.
```

Next suggested local retry: split this box asymmetrically near the upper q
corner, starting with `q1/q2` or a narrow upper-frequency-aware q collar, and
reuse `B=7299` as the first selector trial before testing a wider adaptive
selector family.

### R2: `0001` Next h4 Unit Minus The Known Empty Collar

The next h4 unit remains open outside the previously certified depth-15
Hurwitz-empty collar. Full parent box:

```text
qbit = 0001,
q1 in [21/4096,169/32768],
q2 in [3/2048,49/32768],
q3 in [1/1024,33/32768],
q5 in [33/32768,17/16384],
h4 in [252224/40000000,252225/40000000],
alpha in I_alpha_new_ref.
```

Previously certified empty collar, excluded by priority:

```text
q1 in [5537791/1073741824,169/32768],
q2 in [1605631/1073741824,49/32768],
q3 in [1081343/1073741824,33/32768],
q5 in [1114111/1073741824,17/16384],
h4 in [8264908799/1310720000000,10089/1600000].
```

A restartable disjoint-priority list for the complement is:

```text
R2a:
  q1 in [21/4096,169/32768],
  q2 in [3/2048,49/32768],
  q3 in [1/1024,33/32768],
  q5 in [33/32768,17/16384],
  h4 in [252224/40000000,8264908799/1310720000000].

R2b:
  q1 in [21/4096,5537791/1073741824],
  q2 in [3/2048,49/32768],
  q3 in [1/1024,33/32768],
  q5 in [33/32768,17/16384],
  h4 in [8264908799/1310720000000,10089/1600000].

R2c:
  q1 in [5537791/1073741824,169/32768],
  q2 in [3/2048,1605631/1073741824],
  q3 in [1/1024,33/32768],
  q5 in [33/32768,17/16384],
  h4 in [8264908799/1310720000000,10089/1600000].

R2d:
  q1 in [5537791/1073741824,169/32768],
  q2 in [1605631/1073741824,49/32768],
  q3 in [1/1024,1081343/1073741824],
  q5 in [33/32768,17/16384],
  h4 in [8264908799/1310720000000,10089/1600000].

R2e:
  q1 in [5537791/1073741824,169/32768],
  q2 in [1605631/1073741824,49/32768],
  q3 in [1081343/1073741824,33/32768],
  q5 in [33/32768,1114111/1073741824],
  h4 in [8264908799/1310720000000,10089/1600000].
```

Closed boundary overlaps in this list should be assigned by the displayed
priority order. The excluded sixth box with all four q tails and the h-tail is
the known Hurwitz-empty collar.

Next suggested local retry: first expand the `k2,Delta4<=0` collar by
non-diagonal q-tail levels and h-tail levels; if that stalls, test selector
boxes on `R2a` before the high q-tail complement boxes.

### R3: qbit `0000` Beyond h4 Numerator `252883`

This continuation did not process the qbit `0000` upper residual. The current
remaining local box is

```text
qbit = 0000,
q1 in [21/4096,169/32768],
q2 in [3/2048,49/32768],
q3 in [1/1024,33/32768],
q5 in [1/1024,33/32768],
h4 in [252883/40000000,37320846802807/5368709120000000].
```

The first unit may be isolated as

```text
h4 in [252883/40000000,252884/40000000],
```

followed by the remaining tail

```text
h4 in [252884/40000000,37320846802807/5368709120000000].
```

The old selector has a recorded fixed-selector frequency blocker at
`h4=252884/40000000`; this packet did not retry that known failed route.
Next suggested local retry: use a changed selector or a q/h4 split on the
first unit, then separately test whether the later part admits a Hurwitz-empty
tail.

## Conclusion Mapping

```text
OUTPUT_STATUS = PARTIAL_LOCAL_PROGRESS
NEW_POSITIVE_BOXES = 6
NEW_EMPTY_BOXES = 0
NEWLY_CLOSED_REGION =
  qbit 0001, HHHH over h4 [252223/40000000,252224/40000000],
  except the remaining top subblock R1.
REMAINING_LOCAL_OBLIGATIONS = R1, R2a-R2e, R3
GLOBAL_PROOF_STATUS = open
GLOBAL_COUNTEREXAMPLE_STATUS = none
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md
