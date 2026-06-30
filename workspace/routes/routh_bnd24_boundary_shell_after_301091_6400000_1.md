# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- project `memory.md`; no `/home/gdk/guodk/RSPR/memory.md` or `/home/gdk/guodk/RSPR/workspace/memory.md` was present
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- `routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`
- `routes/routh_bnd24_new_selector_after_3010897_64000000_1.md`
- prior ranks 95-109 through status/regulator summaries and route packets as needed
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited. The active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace/routes`, so this artifact is returned for mechanical placement.

## Finite Universe

Certified residual shell:
```text
r=1/4,
301091/6400000 <= h_j <= 6021821/128000000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 301091/6400000 + x_j/128000000
    = (6021820+x_j)/128000000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Upper face:
```text
l=(473978179/128000000,953978179/128000000,953978179/128000000,
   473978179/128000000,89978179/128000000),
u=(806021821/128000000,1606021821/128000000,1606021821/128000000,
   806021821/128000000,166021821/128000000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

Selector replayed from rank 109:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125.
```

Selector ledger:
```text
b0=1, b1=255, b2=1000, b3=1000, b4=649/2, b5=963/125.
```
The normalization is `b0=1>0`; monicity is only the search chart. The supplied numerator is a real exact-order-five `P^5` numerator.

## Exhaustiveness

This audit covers exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=301091/6400000`, the upper face `h_j=6021821/128000000`, `t=0`, and compactified infinity.

For disjoint ledgers, the shared lower face is assigned first to rank 109 by overlap priority. This packet owns:
```text
301091/6400000 < h_j <= 6021821/128000000.
```

The requested midpoint endpoint is Hurwitz-feasible. At the high-corner `k2` diagonal:
```text
Delta4(301091/6400000)
=18930817663962366741039/1677721600000000000000000000 > 0

Delta4(6021821/128000000)
=918244809097903725811206319/268435456000000000000000000000000 > 0

Delta4(3010911/64000000)
=-74527576033183751774106241/16777216000000000000000000000000 < 0.
```
Thus the high-corner Hurwitz boundary remains strictly above the certified upper endpoint and below `3010911/64000000`.

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables, because the audited `F_SPR5` is linear in denominator coefficients and each accepted vertex coefficient is affine in the heights. Thus all-frequency positivity reduces exactly to the 32 height corners plus exact univariate Bernstein coefficients on the listed `u`-slabs.

No symmetry or quotient reduction was introduced except the accepted `omega -> t=omega^2` and `u=t/(1+t)`. Missing cases: none for the declared shell. Work above `6021821/128000000`, the full top-level `BND_(2,4)` leaf, non-all-large residual regions, other boundary-sector leaves, the complete 46-leaf atlas, and the original target remain open.

## Evidence

### Hurwitz Boundary Audit

At the certified upper endpoint, the high-corner `k2` determinants are:
```text
Delta1=806021821/128000000
Delta2=646818022119843959/16384000000000000
Delta3=345405429862283549/6553600000000000
Delta4=918244809097903725811206319/268435456000000000000000000000000
Delta5=152448675330231343841861175287086899/34359738368000000000000000000000000000000
```
All are positive.

### Selected Leaf

Let `Delta0=1` and
```text
S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i).
```
`LOW(i,m)` is equivalent to `S_im<=0`.

Earlier priority tensor-Bernstein lower bounds:
```text
k1 S1: 409978179/64000000
k1 S2: 26265695056693289/409600000000000
k1 S3: 37789965317394356778506711/52428800000000000000000
k1 S4: 246600365663263040357450018339886719/134217728000000000000000000000000
k1 S5: 7721947681634497268049013146712337352913101/17179869184000000000000000000000000000000

k2 S1: 37101091/3200000
k2 S2: 29761631227893289/409600000000000
k2 S3: 33756535174360317/512000000000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-7073902285334757985616274188793681/134217728000000000000000000000000,
 -44211876974816076837633258961/838860800000000000000000000].
```
Thus all earlier priority tests are not LOW, and the first LOW slot is exactly `(2,4)`. The shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz Certificates

Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `473978179/128000000, 27782425229493289/819200000000000, 39568040532491527274506711/104857600000000000000000, 297247457563112964617948595043886719/268435456000000000000000000000000, 26745785019294224116306423390501541768913101/34359738368000000000000000000000000000000` |
| `k2` | `40301091/6400000, 32340901051893289/819200000000000, 1727027147699374103/32768000000000000, 918244809097903725811206319/268435456000000000000000000000000, 152448675330231343841861175287086899/34359738368000000000000000000000000000000` |
| `k3` | `40301091/6400000, 2930948558190281/40960000000000, 2069057573633434539089719/5242880000000000000000, 87345247180817143768548301299206319/268435456000000000000000000000000, 14501216992654378476473191508150898935086899/34359738368000000000000000000000000000000` |
| `k4` | `473978179/128000000, 246594047000156041/16384000000000000, 220417239706098679079843959/2097152000000000000000000, 8038075386397596967365563637508849/13421772800000000000000000000000, 14465027731287789629225749607917533896913101/34359738368000000000000000000000000000000` |

All are strictly positive, so all four accepted vertices are Hurwitz throughout the shell.

### All-Frequency `SPR5`

Using the audited encoding with
```text
b0=1,b1=255,b2=1000,b3=1000,b4=649/2,b5=963/125,
```
strict positivity of `F_SPR5(t)` on `t>=0` is certified by exact compactified Bernstein lower bounds for
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 86648986377/16000000000; [1/2,3/4]: 20201133393237/102400000000; [3/4,7/8]: 17186881806384557/262144000000000; [7/8,15/16]: 148694524701828741/8388608000000000; [15/16,1]: 3353179/40000000` |
| `k2` | `[0,1/4]: 7993950633/800000000; [1/4,3/8]: 18718425702741/2097152000000; [3/8,7/16]: 17010677502485303/8388608000000000; [7/16,15/32]: 103252110188342403/268435456000000000; [15/32,31/64]: 404478920745875099/8589934592000000000; [31/64,63/128]: 534712425978087/2199023255552000000; [63/128,1009/2048]: 2702384594319457119493/288230376151711744000000000; [1009/2048,4037/8192]: 2971883941239390039217/14757395258967641292800000000; [4037/8192,2019/4096]: 897188956134161063501/2361183241434822606848000000; [2019/4096,16153/32768]: 102943841439743968355151/9223372036854775808000000000; [16153/32768,8077/16384]: 40974078071971665607760177/2417851639229258349412352000000; [8077/16384,16155/32768]: 226368668347462742571729569/9444732965739290427392000000000; [16155/32768,4039/8192]: 9739369473021040710922080327/302231454903657293676544000000000; [4039/8192,16157/32768]: 12312957805549516056690931/295147905179352825856000000000; [16157/32768,8079/16384]: 15851088106706961188270722993/302231454903657293676544000000000; [8079/16384,16159/32768]: 4866805039580279283405399/75557863725914323419136000000; [16159/32768,505/1024]: 23456857675377151527669848203/302231454903657293676544000000000; [505/1024,253/512]: 829100411216981583821/9007199254740992000000000; [253/512,507/1024]: 339562922489205789457/281474976710656000000000; [507/1024,127/256]: 32293527449004185790759/9007199254740992000000000; [127/256,509/1024]: 63577874341701879083/8796093022208000000000; [509/1024,255/512]: 874306063246824168613/72057594037927936000000; [255/512,511/1024]: 5151192628198057680363/281474976710656000000000; [511/1024,1/2]: 231744051515933985230699/9007199254740992000000000; [1/2,1]: 17621232869/512000000000` |
| `k3` | `[0,1/16]: 70785436021573/67108864000000; [1/16,5/64]: 1892990574892302921/8589934592000000000; [5/64,11/128]: 11509455156953446039/274877906944000000000; [11/128,3/32]: 175945539114069987/21474836480000000000; [3/32,1/8]: 7266921480548007/268435456000000000; [1/8,1/4]: 432849566751699/262144000000000; [1/4,1/2]: 283887313596149/8192000000000; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 86648986377/16000000000; [1/2,3/4]: 94414978982817/1638400000000; [3/4,7/8]: 2991906651581807/262144000000000; [7/8,15/16]: 11694325187771241/8388608000000000; [15/16,31/32]: 3505497133762493/268435456000000000; [31/32,125/128]: 51713352450810793/21474836480000000000; [125/128,63/64]: 11497015589685737743/274877906944000000000; [63/64,1]: 1866666778974466533/8589934592000000000` |

Global strict compactified lower bound:
```text
2971883941239390039217/14757395258967641292800000000 > 0.
```

Strict endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=(963/125) a_i5 >= 86648986377/16000000000 > 0
  k2,k3: F_i(0)=(963/125) a_i5 >= 7993950633/800000000 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

### Reproducibility Notes

Exact replay used rational arithmetic only, via Python standard-library `fractions.Fraction` run as `uv run python -B -u`. Scratch scripts were kept under `/tmp`; no RSPR workspace artifact, proof, status, or log file was written.

The midpoint Hurwitz test, selected-leaf placement, Hurwitz determinant bounds, and all-frequency certificate are exact tensor-Bernstein or compactified Bernstein data. No sampled or floating evidence is used as proof evidence.

## Conclusion Mapping

Computation result:
```text
BND_2_4_BOUNDARY_SHELL_AFTER_301091_6400000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `301091/6400000<=h_j<=6021821/128000000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz throughout the shell.
- The fixed exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 301091/6400000

new certified shell:
301091/6400000 <= h_j <= 6021821/128000000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 6021821/128000000.
```

With disjoint overlap priority, rank 109 owns the shared lower face, and this packet owns:
```text
301091/6400000 < h_j <= 6021821/128000000.
```

Remaining proof obligations: coverage between `6021821/128000000` and the exact high-corner Hurwitz boundary if desired, full top-level `BND_(2,4)` coverage, non-all-large residual regions, other boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal proof or obstruction for the original fifth-order interval-family target.

## Recommendation

PASS_AUDIT for the declared shell only:
```text
r=1/4, 301091/6400000 <= h_j <= 6021821/128000000, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the rest of the local all-large range up to the exact Hurwitz boundary, the full `BND_(2,4)` leaf, the global boundary-sector manifest, and the original target. No no-common-`P^5` evidence is claimed.

Restartable next owner/action: Computation Auditor may continue from `6021821/128000000` toward the isolated high-corner `k2` Hurwitz boundary below `3010911/64000000`, but any endpoint above the boundary must remain classified as a local Hurwitz failure, not a target obstruction.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_boundary_shell_after_301091_6400000_1.md
