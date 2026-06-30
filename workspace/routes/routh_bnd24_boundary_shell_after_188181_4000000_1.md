# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- project `memory.md`; no `/home/gdk/guodk/RSPR/workspace/memory.md` was present
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- `routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`
- prior ranks 95-107 through status/regulator summaries; full prior packets read as needed
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited.

## Finite Universe
First requested endpoint:
```text
H_req=301091/6400000
```
The replayed selector from rank 106,
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+9,
```
fails there at the high-corner `k2` vertex:
```text
u=2019/4096,
hat F_k2(u)=-9119705420920500759/461168601842738790400000 < 0.
```
This is a fixed-selector failure, not Hurwitz failure and not no-common-`P^5` evidence. The high-corner Hurwitz determinant is still positive at `H_req`:
```text
Delta4(301091/6400000)
=18930817663962366741039/1677721600000000000000000000 > 0.
```

The one-unit endpoint `1505449/32000000` also has an exact fixed-selector failure:
```text
u=258459/524288,
hat F_k2(u)
=-43086169875504137181246254829/79228162514264337593543950336000000 < 0.
```

Certified shrunken shell:
```text
r=1/4,
188181/4000000 <= h_j <= 3010897/64000000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 188181/4000000 + x_j/64000000
    = (3010896+x_j)/64000000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Upper face:
```text
l=(236989103/64000000,476989103/64000000,476989103/64000000,
   236989103/64000000,44989103/64000000),
u=(403010897/64000000,803010897/64000000,803010897/64000000,
   403010897/64000000,83010897/64000000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

Selector ledger:
```text
b0=1, b1=255, b2=1000, b3=1000, b4=326, b5=9.
```
No new selector is used in this packet.

## Exhaustiveness
This audit covers exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=188181/4000000`, the upper face `h_j=3010897/64000000`, `t=0`, and compactified infinity.

For disjoint ledgers, the shared lower face `h_j=188181/4000000` is assigned first to rank 107. This packet owns:
```text
188181/4000000 < h_j <= 3010897/64000000.
```

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables and degree five in `u`. Positivity is certified by exact tensor-Bernstein lower bounds on the 5-dimensional height box and listed `u`-slabs.

Missing cases: none for the declared shell. Work beyond `3010897/64000000`, the full `BND_(2,4)` leaf, non-all-large residual regions, other boundary-sector leaves, the global 46-leaf atlas, and the original target remains open.

## Evidence

### Hurwitz Boundary Audit
At the high-corner `k2` diagonal:
```text
Delta4(h)=11975/256 - (15715/16)h - (2053/8)h^2 - 18h^3 - h^4,
Delta4'(h)<0 for h>=0.
```

At `H=3010897/64000000`, high-corner determinant values are:
```text
Delta1=403010897/64000000
Delta2=161704503667255391/4096000000000000
Delta3=86351404043809301/1638400000000000
Delta4=3619172768175632744061437119/16777216000000000000000000000000
Delta5=300430777884232327627111318357285743/1073741824000000000000000000000000000000
```
All are positive.

The sharper Hurwitz-only bracket remains:
```text
301091/6400000 < high-corner k2 Hurwitz boundary < 3010911/64000000.
```

### Selected Leaf
Let `Delta0=1` and `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`. `LOW(i,m)` is equivalent to `S_im<=0`.

Earlier priority tensor-Bernstein lower bounds:
```text
k1 S1: 204989103/32000000
k1 S2: 8208030202391643/128000000000000
k1 S3: 5904682236288411734608357/8192000000000000000000
k1 S4: 15412523047010235000545830615963071/8388608000000000000000000000000
k1 S5: 241311120201987407561798289343286410714257/536870912000000000000000000000000000000

k2 S1: 23188181/2000000
k2 S2: 9300509653391643/128000000000000
k2 S3: 6751312893644233/102400000000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-442115569531535445487255938562881/8388608000000000000000000000000,
 -6746144460465086046294515121/128000000000000000000000000].
```
Thus all earlier priority tests are not LOW, and the first LOW slot is `(2,4)`. The shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz Certificates
Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `236989103/64000000`, `8682008408391643/256000000000000`, `6182506505484944310608357/16384000000000000000000`, `18577966380101122888625136887963071/16777216000000000000000000000000`, `835806047716504541037261934445274218714257/1073741824000000000000000000000000000000` |
| `k2` | `25188181/4000000`, `10106531445391643/256000000000000`, `431757019413024711/8192000000000000`, `3619172768175632744061437119/16777216000000000000000000000000`, `300430777884232327627111318357285743/1073741824000000000000000000000000000000` |
| `k3` | `25188181/4000000`, `1144901711088761/16000000000000`, `404112789600143804661239/1024000000000000000000`, `5459082924233918956172915453437119/16777216000000000000000000000000`, `453163370338040650377217398894976981285743/1073741824000000000000000000000000000000` |
| `k4` | `236989103/64000000`, `61648522252744609/4096000000000000`, `27552160982759312531255391/262144000000000000000000`, `627974731181420738731105193902587/1048576000000000000000000000000`, `452032318589807902535229087448240586714257/1073741824000000000000000000000000000000` |

All are strictly positive.

### All-Frequency `SPR5`
Using the audited encoding with the selector above, strict positivity of `F_SPR5(t)` on `t>=0` is certified by exact compactified Bernstein lower bounds for
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 404901927/64000000`; `[1/2,3/4]: 201894422517/1024000000`; `[3/4,7/8]: 134257101291/2048000000`; `[7/8,15/16]: 74354259801687/4194304000000`; `[15/16,1]: 1676603/20000000` |
| `k2` | `[0,1/4]: 46693629/4000000`; `[1/4,3/8]: 471913194189/52428800000`; `[3/8,7/16]: 4299337585313/2097152000000`; `[7/16,15/32]: 52612079012421/134217728000000`; `[15/32,31/64]: 211772246340043/4294967296000000`; `[31/64,63/128]: 11294313794091/27487790694400000`; `[63/128,1009/2048]: 8579319963818933873/144115188075855872000000`; `[1009/2048,2019/4096]: 13795951364382556947/4611686018427387904000000`; `[2019/4096,16153/32768]: 45568453106407588335781/30223145490365729367654400000`; `[16153/32768,8077/16384]: 111050351500048281833113/94447329657392904273920000000`; `[8077/16384,16155/32768]: 5972258490345619136029/4722366482869645213696000000`; `[16155/32768,4039/8192]: 341871977003549991931179/151115727451828646838272000000`; `[4039/8192,16157/32768]: 664177341416989837607/147573952589676412928000000`; `[16157/32768,8079/16384]: 1205845341578249907106541/151115727451828646838272000000`; `[8079/16384,16159/32768]: 11994071305586113839747/944473296573929042739200000`; `[16159/32768,505/1024]: 2819731991469943607221343/151115727451828646838272000000`; `[505/1024,253/512]: 116463997159697497/4503599627370496000000`; `[253/512,507/1024]: 128233800396977069/140737488355328000000`; `[507/1024,127/256]: 13807648556799658059/4503599627370496000000`; `[127/256,509/1024]: 28539890703015151/4398046511104000000`; `[509/1024,255/512]: 10070142322103146601/900719925474099200000`; `[255/512,511/1024]: 2411894344411255071/140737488355328000000`; `[511/1024,1/2]: 109709698894040299903/4503599627370496000000`; `[1/2,1]: 33636031/1024000000` |
| `k3` | `[0,1/16]: 855635407657/419430400000`; `[1/16,1/8]: 473008194533/1048576000000`; `[1/8,1/4]: 551368248411/262144000000`; `[1/4,1/2]: 282301043021/8192000000`; `[1/2,1]: 1` |
| `k4` | `[0,1/2]: 404901927/64000000`; `[1/2,3/4]: 943566525237/16384000000`; `[3/4,7/8]: 2993148314873/262144000000`; `[7/8,15/16]: 732659561979/524288000000`; `[15/16,31/32]: 1906331054959/134217728000000`; `[31/32,125/128]: 36058353662231/10737418240000000`; `[125/128,63/64]: 5843095178014571/137438953472000000`; `[63/64,1]: 934734091743261/4294967296000000` |

Global strict compactified lower bound:
```text
111050351500048281833113/94447329657392904273920000000 > 0.
```

Strict endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=9 a_i5 >= 404901927/64000000 > 0
  k2,k3: F_i(0)=9 a_i5 >= 46693629/4000000 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

### Reproducibility Notes
The replay used exact rational arithmetic only with Python standard-library `fractions.Fraction` through `uv run python -B -`. The all-frequency certificate is exact Bernstein data; no sampled or floating evidence is used as proof evidence.

## Conclusion Mapping
Computation result:
```text
BND_2_4_BOUNDARY_SHELL_AFTER_188181_4000000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `188181/4000000<=h_j<=3010897/64000000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz.
- The fixed exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+326s+9`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 188181/4000000

new certified shell:
188181/4000000 <= h_j <= 3010897/64000000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 3010897/64000000.
```

With disjoint overlap priority, rank 107 owns the shared lower face `h_j=188181/4000000`, and this packet owns:
```text
188181/4000000 < h_j <= 3010897/64000000.
```

Fixed-selector failure status:
```text
The rank-106 selector fails at H_req=301091/6400000.
This is fixed-selector evidence only, not no-common-P^5 evidence and not a target obstruction.
```

Remaining proof obligations: coverage beyond `3010897/64000000` up to the actual high-corner Hurwitz boundary if desired, full top-level `BND_(2,4)` coverage, non-all-large residual regions, other top-level boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal proof or obstruction for the original fifth-order interval-family target.

## Recommendation
PASS_AUDIT for the declared shell only:
```text
r=1/4, 188181/4000000 <= h_j <= 3010897/64000000, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the rest of the local all-large range up to the exact Hurwitz boundary, the full `BND_(2,4)` leaf, the global boundary-sector manifest, and the original target.

Restartable next owner/action: Computation Auditor may continue from `3010897/64000000` toward the isolated high-corner `k2` Hurwitz boundary. The old selector has exact fixed-selector failures above this endpoint; a further packet should either supply a new exact `P^5` selector with full ledger and certificates, shrink again with exact replay, or return a precise selector/certificate blocker. Endpoints above the Hurwitz boundary remain local Hurwitz failures only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md
