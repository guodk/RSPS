# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- `routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- `routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- prior ranks 95-106 through status/regulator summaries; full prior packets read as needed: ranks 102, 104, 105, 106
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited. The active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace/routes`, so this artifact is returned for mechanical placement.

## Finite Universe

First requested probe:
```text
H_mid=94091/2000000
```
crosses the high-corner `k2` Hurwitz boundary. For
```text
k2=(25/4+H_mid, 15/2-H_mid, 15/2-H_mid, 25/4+H_mid, 5/4+H_mid),
```
the relevant determinant values include
```text
Delta4=-322688418225463270961/16000000000000000000000000 < 0
Delta5=-837083121522910242030491451/32000000000000000000000000000000 < 0.
```
Thus `H_mid` is a local Hurwitz failure, not target obstruction evidence.

Certified shell:
```text
r=1/4,
9409/200000 <= h_j <= 188181/4000000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 9409/200000 + x_j/4000000
    = (188180+x_j)/4000000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Upper face:
```text
l=(14811819/4000000,29811819/4000000,29811819/4000000,14811819/4000000,2811819/4000000),
u=(25188181/4000000,50188181/4000000,50188181/4000000,25188181/4000000,5188181/4000000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

Selector replayed from rank 106:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+9.
```

Selector ledger:
```text
b0=1, b1=255, b2=1000, b3=1000, b4=326, b5=9.
```
This is a fixed real exact `P^5` numerator. The normalization `b0=1>0` is a search chart; the fixed-`b` source bridge requires only the supplied exact-order real numerator.

## Exhaustiveness

The audit covers exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=9409/200000`, the upper face `h_j=188181/4000000`, `t=0`, and compactified infinity.

For disjoint ledgers, the shared lower face `h_j=9409/200000` is assigned first to rank 106 by overlap priority. This packet owns:
```text
9409/200000 < h_j <= 188181/4000000.
```

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables, because the audited `F_SPR5` is linear in denominator coefficients and each accepted vertex coefficient is affine in the heights. Thus all-frequency positivity reduces exactly to the 32 height corners plus exact univariate Bernstein coefficients on the listed `u`-slabs.

No symmetry or quotient reduction was introduced except the accepted `omega -> t=omega^2` and `u=t/(1+t)`. Missing cases: none for the declared shell. Missing work remains beyond `188181/4000000`, outside this local `r=1/4` all-large chart, in non-all-large `BND_(2,4)` regions, in other top-level leaves, and in the global 46-leaf atlas.

## Evidence

### Hurwitz Boundary Audit

At the high-corner `k2` diagonal,
```text
Delta4(h)=11975/256 - (15715/16)h - (2053/8)h^2 - 18h^3 - h^4,
```
and
```text
Delta4'(h)= -15715/16 - (2053/4)h - 54h^2 - 4h^3 < 0
```
for `h>=0`.

Exact signs:
```text
Delta4(9409/200000)=772893883661223039/1600000000000000000000 > 0
Delta4(188181/4000000)=59250007493953705484879/256000000000000000000000000 > 0
Delta4(94091/2000000)=-322688418225463270961/16000000000000000000000000 < 0
```

For a sharper restartable Hurwitz-only bracket, exact signs also give
```text
Delta4(301091/6400000)=18930817663962366741039/1677721600000000000000000000 > 0
Delta4(3010911/64000000)=-74527576033183751774106241/16777216000000000000000000000000 < 0.
```
This sharper bracket is not a selector or all-frequency certificate and gives no coverage beyond the certified shell.

At the certified upper endpoint, the high-corner `k2` determinants are:
```text
Delta1=25188181/4000000
Delta2=631658216911239/16000000000000
Delta3=337310185523629/6400000000000
Delta4=59250007493953705484879/256000000000000000000000000
Delta5=307399763129988229676245015099/1024000000000000000000000000000000.
```
All are positive.

### Selected Leaf

Let `Delta0=1` and
```text
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i).
```
`LOW(i,m)` is equivalent to `S_im<=0`.

Earlier priority tensor-Bernstein lower bounds:
```text
k1 S1,...,S5:
12811819/2000000
25650093804971/400000000000
1153258191531060045029/1600000000000000000
235176404142490900569246629279/128000000000000000000000000
230132225737280346295103394824984901/512000000000000000000000000000000

k2 S1,S2,S3:
1159409/100000
29064091154971/400000000000
65930791270659/1000000000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-6746144460465086046294515121/128000000000000000000000000,
 -42163027251566338776961/800000000000000000000].
```

Thus all earlier priority tests are not LOW, and the first LOW slot is exactly `(2,4)`. The shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz Certificates

Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `14811819/4000000, 27131275704971/800000000000, 1207520743341002045029/3200000000000000000, 283477234433405498547928629279/256000000000000000000000000, 797086745740582427904682364582984901/1024000000000000000000000000000000` |
| `k2` | `1259409/200000, 31582909154971/800000000000, 1686550877241783/32000000000000, 59250007493953705484879/256000000000000000000000000, 307399763129988229676245015099/1024000000000000000000000000000000` |
| `k3` | `1259409/200000, 2862254079281/40000000000, 63142617893054110719/160000000000000000, 83299000439216206464209484879/256000000000000000000000000, 432170291397733177269688829469015099/1024000000000000000000000000000000` |
| `k4` | `14811819/4000000, 240814543088761/16000000000000, 6726601873825786911239/64000000000000000000, 7665706923459243610167780931/12800000000000000000000000, 431091619563342951836341637576984901/1024000000000000000000000000000000` |

All are strictly positive, so all four accepted vertices are Hurwitz throughout the shell.

### All-Frequency `SPR5`

Using the audited encoding with
```text
b0=1,b1=255,b2=1000,b3=1000,b4=326,b5=9,
```
strict positivity of `F_SPR5(t)` on `t>=0` is certified by exact compactified Bernstein lower bounds for
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 25306371/4000000; [1/2,3/4]: 10094720613/51200000; [3/4,7/8]: 268514191601/4096000000; [7/8,15/16]: 4647141060771/262144000000; [15/16,1]: 419151/5000000` |
| `k2` | `[0,1/4]: 2334681/200000; [1/4,3/8]: 29494580697/3276800000; [3/8,7/16]: 268708839899/131072000000; [7/16,15/32]: 3288270015333/8388608000000; [15/32,31/64]: 13236240271939/268435456000000; [31/64,63/128]: 708906024243/1717986918400000; [63/128,1009/2048]: 551986460024799529/9007199254740992000000; [1009/2048,2019/4096]: 1367021025531542331/288230376151711744000000; [2019/4096,505/1024]: 495773182935723333/360287970189639680000000; [505/1024,253/512]: 7771793728182481/281474976710656000000; [253/512,507/1024]: 8029993529426437/8796093022208000000; [507/1024,127/256]: 863469619293622707/281474976710656000000; [127/256,509/1024]: 1784222632757623/274877906944000000; [509/1024,255/512]: 629481965436773473/56294995342131200000; [255/512,511/1024]: 150758700470343783/8796093022208000000; [511/1024,1/2]: 6857345275941467719/281474976710656000000; [1/2,1]: 2102363/64000000` |
| `k3` | `[0,1/16]: 53477236411/26214400000; [1/16,1/8]: 29563096209/65536000000; [1/8,1/4]: 34460539103/16384000000; [1/4,1/2]: 17643815903/512000000; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 25306371/4000000; [1/2,3/4]: 11794581213/204800000; [3/4,7/8]: 187071775029/16384000000; [7/8,15/16]: 91582458609/65536000000; [15/16,31/32]: 119146636407/8388608000000; [31/32,125/128]: 2253715872463/671088640000000; [125/128,63/64]: 365194192612283/8589934592000000; [63/64,1]: 58420896610653/268435456000000` |

Global strict compactified lower bound:
```text
551986460024799529/9007199254740992000000 > 0.
```

Strict endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=9 a_i5 >= 25306371/4000000 > 0
  k2,k3: F_i(0)=9 a_i5 >= 2334681/200000 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

### Reproducibility Notes

The replay used exact rational arithmetic only with Python standard-library `fractions.Fraction` through `uv run python -B -`. No script, table, route, proof, status, or log file was written.

The midpoint and boundary signs are exact rational evaluations of the high-corner `k2` Hurwitz determinant. The all-frequency certificate is exact Bernstein data; no numerical sampled-frequency evidence is used as proof evidence.

## Conclusion Mapping

Computation result:
```text
BND_2_4_BOUNDARY_SHELL_AFTER_9409_200000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `9409/200000<=h_j<=188181/4000000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz.
- The rank-106 fixed exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+326s+9`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 9409/200000

new certified shell:
9409/200000 <= h_j <= 188181/4000000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 188181/4000000.
```

With disjoint overlap priority, rank 106 owns the shared lower face `h_j=9409/200000`, and this packet owns:
```text
9409/200000 < h_j <= 188181/4000000.
```

Boundary status:
```text
188181/4000000 < high-corner k2 Hurwitz boundary < 94091/2000000.
```
A sharper Hurwitz-only restart bracket is:
```text
301091/6400000 < high-corner k2 Hurwitz boundary < 3010911/64000000.
```
No SPR coverage is claimed beyond `188181/4000000`.

Remaining proof obligations: coverage beyond `188181/4000000` up to the actual high-corner Hurwitz boundary if desired, full top-level `BND_(2,4)` coverage, non-all-large residual regions, other top-level boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal proof or obstruction for the original fifth-order interval-family target.

## Recommendation

PASS_AUDIT for the declared shell only:
```text
r=1/4, 9409/200000 <= h_j <= 188181/4000000, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the rest of the local all-large range up to the exact Hurwitz boundary, the full `BND_(2,4)` leaf, the global boundary-sector manifest, and the original target.

Restartable next owner/action: Computation Auditor may continue from `188181/4000000` toward the isolated high-corner `k2` Hurwitz boundary. The midpoint `94091/2000000` and any endpoint above the boundary must remain classified as local Hurwitz failure, not target obstruction. The sharper Hurwitz-only bracket above is restart data only; any further shell still needs exact selected-leaf, Hurwitz, selector, all-frequency, endpoint, infinity, overlap, and coverage ledgers.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_boundary_shell_after_9409_200000_1.md
