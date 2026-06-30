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
- `routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`
- `routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- `routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`
- `routes/routh_bnd24_boundary_shell_after_188181_4000000_1.md`
- prior ranks 95-108 through status/regulator summaries as needed
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited.

## Finite Universe
Certified residual shell:
```text
r=1/4,
3010897/64000000 <= h_j <= 301091/6400000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 3010897/64000000 + 13 x_j/64000000
    = (3010897+13 x_j)/64000000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Upper face:
```text
l=(23698909/6400000,47698909/6400000,47698909/6400000,
   23698909/6400000,4498909/6400000),
u=(40301091/6400000,80301091/6400000,80301091/6400000,
   40301091/6400000,8301091/6400000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

New exact `P^5` selector:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125.
```

Selector ledger:
```text
b0=1, b1=255, b2=1000, b3=1000, b4=649/2, b5=963/125.
```
The normalization is `b0=1>0`; monicity is only a search chart.

## Exhaustiveness
The audit covers exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=3010897/64000000`, the upper face `h_j=301091/6400000`, `t=0`, and compactified infinity.

For disjoint ledgers, the shared lower face is assigned first to rank 108. This packet owns:
```text
3010897/64000000 < h_j <= 301091/6400000.
```

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables, so all-frequency positivity reduces exactly to the 32 height corners plus exact univariate Bernstein coefficients on the listed `u`-slabs.

No symmetry or quotient reduction was introduced except `omega -> t=omega^2` and `u=t/(1+t)`. Missing cases: none for this shell. Work outside this local all-large chart and the global 46-leaf atlas remains open.

## Evidence

### Hurwitz Boundary Audit
At the high-corner `k2` diagonal:
```text
Delta4(h)=11975/256 - (15715/16)h - (2053/8)h^2 - 18h^3 - h^4,
Delta4'(h)<0 for h>=0.
```

At the certified upper endpoint:
```text
Delta4(301091/6400000)
=18930817663962366741039/1677721600000000000000000000 > 0.
```

The next bracket point is outside the Hurwitz side:
```text
Delta4(3010911/64000000)
=-74527576033183751774106241/16777216000000000000000000000000 < 0.
```

High-corner `k2` determinants at `H=301091/6400000`:
```text
Delta1=40301091/6400000
Delta2=1617045054609719/40960000000000
Delta3=863513591906909/16384000000000
Delta4=18930817663962366741039/1677721600000000000000000000
Delta5=157146440132959026892738173549/10737418240000000000000000000000000
```

### Selected Leaf
Let `Delta0=1` and `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`. `LOW(i,m)` is equivalent to `S_im<=0`.

Earlier priority tensor-Bernstein lower bounds:
```text
k1 S1: 20498909/3200000
k1 S2: 13132847262011373/204800000000000
k1 S3: 9447490928602887664252151/13107200000000000000000
k1 S4: 1541252099306619856975930837728447/838860800000000000000000000000
k1 S5: 2413108658531004075487016628038594451/5368709120000000000000000000000000

k2 S1: 371010897/32000000
k2 S2: 14880814972411373/204800000000000
k2 S3: 13502614000709947/204800000000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-44211876974816076837633258961/838860800000000000000000000,
 -442115569531535445487255938562881/8388608000000000000000000000000].
```
Thus all earlier priority tests are not LOW, and the first LOW slot is `(2,4)`.

### Hurwitz Certificates
Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `23698909/6400000, 13891212350011373/409600000000000, 9892009726465651600252151/26214400000000000000000, 1857796413520895738607568629728447/1677721600000000000000000000000, 8358057617464395900132510045763394451/10737418240000000000000000000000000` |
| `k2` | `403010897/64000000, 16170449842811373/409600000000000, 10793919636879271/204800000000000, 18930817663962366741039/1677721600000000000000000000, 157146440132959026892738173549/10737418240000000000000000000000000` |
| `k3` | `403010897/64000000, 293094839308744609/4096000000000000, 103452871302022874426320083/262144000000000000000000, 545907813307637421069605141039/1677721600000000000000000000, 4531630435877709227304109609832573549/10737418240000000000000000000000000` |
| `k4` | `23698909/6400000, 616485121390281/40960000000000, 275521550581989044966347/2621440000000000000000, 10047593929626377827990042273813/16777216000000000000000000000, 4520321178471159560408898992200741651/10737418240000000000000000000000000` |

### All-Frequency `SPR5`
Using the audited `F_SPR5` encoding and the selector above, strict positivity is certified by exact compactified Bernstein lower bounds.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 4332449367/800000000; [1/2,3/4]: 202011325591479/1024000000000; [3/4,7/8]: 429672030574411/6553600000000; [7/8,15/16]: 7434725985226161/419430400000000; [15/16,1]: 167659/2000000` |
| `k2` | `[0,1/4]: 79939493811/8000000000; [1/4,3/8]: 935921382411/104857600000; [3/8,7/16]: 850534261383913/419430400000000; [7/16,15/32]: 5162617597418013/13421772800000000; [15/32,31/64]: 20224326719316229/429496729600000000; [31/64,63/128]: 26832178878777/109951162777600000; [63/128,1009/2048]: 147767554740248813403/14411518807585587200000000; [1009/2048,4037/8192]: 796109667285776873007/737869762948382064640000000; [4037/8192,2019/4096]: 148458769788169604371/118059162071741130342400000; [2019/4096,16153/32768]: 5551815298769863981521/461168601842738790400000000; [16153/32768,8077/16384]: 2154769413034591616629167/120892581961462917470617600000; [8077/16384,16155/32768]: 11732736020790489870209599/472236648286964521369600000000; [16155/32768,4039/8192]: 500225651435834990099129817/15111572745182864683827200000000; [4039/8192,16157/32768]: 628593859130786229545901/14757395258967641292800000000; [16157/32768,8079/16384]: 805810571607729951007961903/15111572745182864683827200000000; [8079/16384,16159/32768]: 246654167050155173507529/3777893186295716170956800000; [16159/32768,505/1024]: 1186098037911202131675969813/15111572745182864683827200000000; [505/1024,253/512]: 41850039849082803091/450359962737049600000000; [253/512,507/1024]: 16990475312512132047/14073748835532800000000; [507/1024,127/256]: 1615070416491387556089/450359962737049600000000; [127/256,509/1024]: 3179278042636466293/439804651110400000000; [509/1024,255/512]: 43718447562291796923/3602879701896396800000; [255/512,511/1024]: 257571898470364981173/14073748835532800000000; [511/1024,1/2]: 11587594612990220043829/450359962737049600000000; [1/2,1]: 881083899/25600000000` |
| `k3` | `[0,1/16]: 3539273325083/3355443200000; [1/16,5/64]: 94649761463639191/429496729600000000; [5/64,11/128]: 575480733742904969/13743895347200000000; [11/128,3/32]: 8797923217823677/1073741824000000000; [3/32,1/8]: 363354334079097/13421772800000000; [1/8,1/4]: 21642487834829/13107200000000; [1/4,1/2]: 28388731858733/819200000000; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 4332449367/800000000; [1/2,3/4]: 236037441091791/4096000000000; [3/4,7/8]: 149595334718897/13107200000000; [7/8,15/16]: 584716302145911/419430400000000; [15/16,31/32]: 175275613066403/13421772800000000; [31/32,125/128]: 2585722637435703/1073741824000000000; [125/128,63/64]: 574851374673659153/13743895347200000000; [63/64,1]: 93333351650085243/429496729600000000` |

Global strict compactified lower bound:
```text
796109667285776873007/737869762948382064640000000 > 0.
```

Endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=(963/125) a_i5 >= 4332449367/800000000 > 0
  k2,k3: F_i(0)=(963/125) a_i5 >= 79939493811/8000000000 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

### Old-Selector Failure Repair
The prior rank-106 selector
```text
s^5+255s^4+1000s^3+1000s^2+326s+9
```
fails at `H=301091/6400000`, `u=2019/4096`, high-corner `k2`:
```text
hat F=-9119705420920500759/461168601842738790400000 < 0.
```

The new selector gives at the same point:
```text
hat F=5551815298769863981521/461168601842738790400000000 > 0.
```

At `H=1505449/32000000`, `u=258459/524288`, high-corner `k2`, the new selector gives:
```text
hat F=3452293649399107706436892201663947/79228162514264337593543950336000000000 > 0.
```

### Reproducibility Notes
Exact replay used rational arithmetic only, via Python standard-library `fractions.Fraction` run as `uv run python -B -u`. Scratch scripts were kept under `/tmp`; no RSPR workspace artifact, proof, status, or log file was written.

A numerical LP suggested the selector, but no numerical value is used as certificate evidence. The recorded evidence is exact tensor-Bernstein and compactified univariate Bernstein data.

## Conclusion Mapping
Computation result:
```text
BND_2_4_NEW_SELECTOR_AFTER_3010897_64000000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `3010897/64000000<=h_j<=301091/6400000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz throughout the shell.
- The fixed exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 3010897/64000000

new certified shell:
3010897/64000000 <= h_j <= 301091/6400000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 301091/6400000.
```

With disjoint overlap priority, rank 108 owns the shared lower face, and this packet owns:
```text
3010897/64000000 < h_j <= 301091/6400000.
```

Remaining proof obligations: coverage between `301091/6400000` and the exact high-corner Hurwitz boundary if desired, full top-level `BND_(2,4)` coverage, non-all-large residual regions, other boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal proof or obstruction for the original fifth-order interval-family target.

## Recommendation
PASS_AUDIT for the declared shell only:
```text
r=1/4, 3010897/64000000 <= h_j <= 301091/6400000, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the rest of the local all-large range up to the exact Hurwitz boundary, the full `BND_(2,4)` leaf, the global boundary-sector manifest, and the original target. No no-common-`P^5` evidence is claimed.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_new_selector_after_3010897_64000000_1.md
