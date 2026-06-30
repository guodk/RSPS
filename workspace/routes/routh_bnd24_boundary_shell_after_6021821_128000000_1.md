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
- `routes/routh_bnd24_new_selector_after_3010897_64000000_1.md`
- `routes/routh_bnd24_boundary_shell_after_301091_6400000_1.md`
- prior ranks 95-110 as needed through route packets/status summaries
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited.

## Finite Universe

Requested midpoint:
```text
H_mid=12043643/256000000
```
crosses the high-corner `k2` Hurwitz boundary. For
```text
k2=(25/4+H_mid,15/2-H_mid,15/2-H_mid,25/4+H_mid,5/4+H_mid),
```
the determinant values include
```text
Delta4=-2193571242478752803743679601/4294967296000000000000000000000000 < 0
Delta5=-728361386532681431051515412940826443/1099511627776000000000000000000000000000000 < 0.
```
This is a local Hurwitz failure only, not target obstruction evidence.

Certified shrunken shell:
```text
r=1/4,
6021821/128000000 <= h_j <= 4817457/102400000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 6021821/128000000 + x_j/512000000
    = (24087284+x_j)/512000000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Upper face:
```text
l=(379182543/102400000,763182543/102400000,763182543/102400000,
   379182543/102400000,71982543/102400000),
u=(644817457/102400000,1284817457/102400000,1284817457/102400000,
   644817457/102400000,132817457/102400000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

Selector replayed from rank 109/110:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125.
```

Selector ledger:
```text
b0=1, b1=255, b2=1000, b3=1000, b4=649/2, b5=963/125.
```
The normalization is `b0=1>0`; monicity is only a search chart. The supplied numerator is a real exact-order-five `P^5` numerator.

## Exhaustiveness

This audit covers exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=6021821/128000000`, the upper face `h_j=4817457/102400000`, `t=0`, and compactified infinity.

For disjoint ledgers, the shared lower face is assigned first to rank 110 by overlap priority. This packet owns:
```text
6021821/128000000 < h_j <= 4817457/102400000.
```

At the high-corner `k2` diagonal:
```text
Delta4(6021821/128000000)>0
Delta4(4817457/102400000)
=159978825108230087861371199/109951162777600000000000000000000 > 0
Delta4(12043643/256000000)<0.
```
Since the recorded diagonal `Delta4'(h)<0` for `h>=0`, the high-corner Hurwitz boundary lies strictly between `4817457/102400000` and `12043643/256000000`.

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables, so all-frequency positivity reduces exactly to the 32 height corners plus exact univariate Bernstein coefficients on the listed `u`-slabs. One inherited `k2` slab was split once:
```text
[1009/2048,4037/8192]
=
[1009/2048,8073/16384] union [8073/16384,4037/8192].
```

Missing cases: none for this shell. Work above `4817457/102400000`, the full top-level `BND_(2,4)` leaf, non-all-large residual regions, other boundary-sector leaves, the complete 46-leaf atlas, and the original target remain open.

## Evidence

### Selected Leaf

Let `Delta0=1` and
```text
S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i).
```
`LOW(i,m)` is equivalent to `S_im<=0`.

Earlier priority tensor-Bernstein lower bounds:
```text
k1 S1: 327982543/51200000
k1 S2: 420251120952270803/6553600000000000
k1 S3: 2418557782837912756558129197/3355443200000000000000000
k1 S4: 12625938765904098264910530876930723667/6871947673600000000000000000000000
k1 S5: 2530327794236125939140118207674271455651057/5629499534213120000000000000000000000000

k2 S1: 742021821/64000000
k2 S2: 476186100299470803/6553600000000000
k2 S3: 216041823618794741/3276800000000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-2897470577736010000429112138628801/54975581388800000000000000000000,
 -7073902285334757985616274188793681/134217728000000000000000000000000].
```
Thus all earlier priority tests are not LOW, and the first LOW slot is exactly `(2,4)`.

### Hurwitz Certificates

Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `379182543/102400000`, `444518803704270803/13107200000000000`, `2532354596592759682126129197/6710886400000000000000000`, `15219069873048822026856195141378723667/13743895347200000000000000000000000`, `8764058818629514567469868432799401644451057/11258999068426240000000000000000000000000` |
| `k2` | `806021821/128000000`, `517454417534670803/13107200000000000`, `5526486848904981611/104857600000000000`, `159978825108230087861371199/109951162777600000000000000000000`, `21247980724722870040633891184220943/11258999068426240000000000000000000000000` |
| `k3` | `806021821/128000000`, `1172379425816156041/16384000000000000`, `3310492126007450048583843959/8388608000000000000000000`, `35776612943346045151309573096571199/109951162777600000000000000000000`, `4751758751208506788004117718442202070620943/11258999068426240000000000000000000000000` |
| `k4` | `379182543/102400000`, `157820189831146849/10485760000000000`, `564268132583929884465173151/5368709120000000000000000`, `82309891932462699606538349313973747/137438953472000000000000000000000`, `4739900269317913140749081362950264189756657/11258999068426240000000000000000000000000` |

All are strictly positive, so all four accepted vertices are Hurwitz throughout the shell.

At the certified upper endpoint, the high-corner `k2` determinant values are:
```text
Delta1=644817457/102400000
Delta2=413963534200853151/10485760000000000
Delta3=221059474007784661/4194304000000000
Delta4=159978825108230087861371199/109951162777600000000000000000000
Delta5=21247980724722870040633891184220943/11258999068426240000000000000000000000000.
```

### All-Frequency `SPR5`

Using the audited `F_SPR5` encoding and the selector above, strict positivity is certified by exact compactified Bernstein lower bounds.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 69319188909/12800000000; [1/2,3/4]: 404022668506347/2048000000000; [3/4,7/8]: 13749505459741169/209715200000000; [7/8,15/16]: 118955619807191097/6710886400000000; [15/16,1]: 2682543/32000000` |
| `k2` | `[0,1/4]: 159879013623/16000000000; [1/4,3/8]: 14974740173097/1677721600000; [3/8,7/16]: 13608540456949651/6710886400000000; [7/16,15/32]: 82601639798670351/214748364800000000; [15/32,31/64]: 323581613868610183/6871947673600000000; [31/64,63/128]: 427383710462979/1759218604441600000; [63/128,1009/2048]: 2111314375358461865881/230584300921369395200000000; [1009/2048,8073/16384]: 16518899346974816535669969/7555786372591432341913600000000; [8073/16384,4037/8192]: 6733628012922196339181/94447329657392904273920000000; [4037/8192,2019/4096]: 303353876981482646017/1888946593147858085478400000; [2019/4096,16153/32768]: 80736580244664512429067/7378697629483820646400000000; [16153/32768,8077/16384]: 32355000419833299141243509/1934281311383406679529881600000; [8077/16384,16155/32768]: 179437724264300783090891173/7555786372591432341913600000000; [16155/32768,4039/8192]: 7738466867277700750525561059/241785163922925834941235200000000; [4039/8192,16157/32768]: 9798582369026371138507327/236118324143482260684800000000; [16157/32768,8079/16384]: 12627845820276041384238875381/241785163922925834941235200000000; [8079/16384,16159/32768]: 3880188371379658589375283/60446290980731458735308800000; [16159/32768,505/1024]: 18712465523732343000965968951/241785163922925834941235200000000; [505/1024,253/512]: 661700251820650371457/7205759403792793600000000; [253/512,507/1024]: 271601021239157261269/225179981368524800000000; [507/1024,127/256]: 25833245783038635566403/7205759403792793600000000; [127/256,509/1024]: 50860762171156013911/7036874417766400000000; [509/1024,255/512]: 699432272997656980921/57646075230342348800000; [255/512,511/1024]: 4120905034316597755671/225179981368524800000000; [511/1024,1/2]: 185393673063973105055383/7205759403792793600000000; [1/2,1]: 14096897273/409600000000` |
| `k3` | `[0,1/16]: 56628342721241/53687091200000; [1/16,5/64]: 1514391529037746157/6871947673600000000; [5/64,11/128]: 9207532221981826163/219902325555200000000; [11/128,3/32]: 140753846242775279/17179869184000000000; [3/32,1/8]: 5813504144231619/214748364800000000; [1/8,1/4]: 346279615412383/209715200000000; [1/4,1/2]: 227109849619633/6553600000000; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 69319188909/12800000000; [1/2,3/4]: 1888299579922677/32768000000000; [3/4,7/8]: 2393525312706219/209715200000000; [7/8,15/16]: 9355459979187597/6710886400000000; [15/16,31/32]: 2804394681496881/214748364800000000; [31/32,125/128]: 41370461901067981/17179869184000000000; [125/128,63/64]: 9197610090991101131/219902325555200000000; [63/64,1]: 1493333372374125561/6871947673600000000` |

Global strict compactified lower bound:
```text
303353876981482646017/1888946593147858085478400000 > 0.
```

Strict endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=(963/125) a_i5 >= 69319188909/12800000000 > 0
  k2,k3: F_i(0)=(963/125) a_i5 >= 159879013623/16000000000 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

### Reproducibility Notes

Exact replay used rational arithmetic only, via Python standard-library `fractions.Fraction` run as `uv run python -B -`. No RSPR workspace artifact, proof, status, or log file was written.

The midpoint Hurwitz test, selected-leaf placement, Hurwitz determinant bounds, and all-frequency certificate are exact tensor-Bernstein or compactified Bernstein data. No sampled or floating evidence is used as proof evidence.

## Conclusion Mapping

Computation result:
```text
BND_2_4_BOUNDARY_SHELL_AFTER_6021821_128000000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `6021821/128000000<=h_j<=4817457/102400000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz throughout the shell.
- The fixed exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 6021821/128000000

new certified shell:
6021821/128000000 <= h_j <= 4817457/102400000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 4817457/102400000.
```

With disjoint overlap priority, rank 110 owns the shared lower face, and this packet owns:
```text
6021821/128000000 < h_j <= 4817457/102400000.
```

Boundary status:
```text
4817457/102400000 < high-corner k2 Hurwitz boundary < 12043643/256000000.
```
The failed midpoint is a local Hurwitz failure only, not target obstruction evidence.

Remaining proof obligations: coverage between `4817457/102400000` and the exact high-corner Hurwitz boundary if desired, full top-level `BND_(2,4)` coverage, non-all-large residual regions, other boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal proof or obstruction for the original fifth-order interval-family target.

## Recommendation

PASS_AUDIT for the declared shell only:
```text
r=1/4, 6021821/128000000 <= h_j <= 4817457/102400000, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the rest of the local all-large range up to the exact Hurwitz boundary, the full `BND_(2,4)` leaf, the global boundary-sector manifest, and the original target. No no-common-`P^5` evidence is claimed.

Restartable next owner/action: Computation Auditor may continue from `4817457/102400000` toward the isolated high-corner `k2` Hurwitz boundary, but the midpoint `12043643/256000000` and any endpoint above the boundary must remain classified as local Hurwitz failure only. Further extension needs either a smaller Hurwitz-feasible endpoint with exact selected-leaf/Hurwitz/all-frequency ledgers or a new exact `P^5` selector/certificate packet.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_boundary_shell_after_6021821_128000000_1.md
