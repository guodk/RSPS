# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- project `memory.md`; no RSPR-workspace `memory.md` was present
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- `routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- prior packets read as needed: ranks 95, 98, 100, 104
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited.

## Finite Universe
First requested probe:
```text
H=941/20000
```
fails Hurwitz at the high-corner `k2`. For
```text
k2=(25/4+H, 15/2-H, 15/2-H, 25/4+H, 5/4+H),
```
the determinants are
```text
Delta1=125941/20000
Delta2=15791459519/400000000
Delta3=8432652209/160000000
Delta4=-727874270161361/160000000000000000
Delta5=-18881786442255865701/3200000000000000000000.
```
Thus `941/20000` is a local Hurwitz blocker, not a target obstruction.

Certified shell:
```text
r=1/4,
1881/40000 <= h_j <= 18817/400000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 1881/40000 + (7/400000) x_j
    = (18810+7x_j)/400000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Upper face:
```text
l=(1481183/400000,2981183/400000,2981183/400000,1481183/400000,281183/400000),
u=(2518817/400000,5018817/400000,5018817/400000,2518817/400000,518817/400000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5)
k2=(u1,l2,l3,u4,u5)
k3=(u1,u2,l3,l4,u5)
k4=(l1,l2,u3,u4,l5)
```

Selector replayed from ranks 102/104:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+8.
```
This is a fixed real exact `P^5` numerator with normalization `b0=1`.

## Exhaustiveness
The audit covers exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=1881/40000`, the upper face `h_j=18817/400000`, `t=0`, and compactified infinity.

For disjoint ledgers, the shared lower face `h_j=1881/40000` is assigned first to rank 104 by overlap priority; this packet owns the next shell above it.

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables, so all-frequency positivity reduces to the 32 height corners and exact univariate Bernstein checks on the listed `u`-slabs.

Missing cases: none for the declared shell. Missing work remains beyond `18817/400000`, outside this local `r=1/4` all-large chart, in non-all-large `BND_(2,4)` regions, in other top-level leaves, and in the global 46-leaf atlas.

## Evidence

### Hurwitz Boundary Audit
At the high-corner `k2` diagonal, the load-bearing determinant is
```text
Delta4(h)=11975/256 - (15715/16)h - (2053/8)h^2 - 18h^3 - h^4.
```
Its derivative is strictly negative for `h>=0`, so it has at most one positive crossing. Exact signs:
```text
Delta4(9409/200000)=772893883661223039/1600000000000000000000 > 0
Delta4(23523/500000)=-32712178697238477841/62500000000000000000000 < 0
Delta4(19/400)=-11712175121/25600000000 < 0.
```
The first high-corner `k2` Hurwitz boundary lies in
```text
9409/200000 < h < 23523/500000,
```
below `19/400`.

### Selected Leaf
Let `Delta0=1` and `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`. Earlier priority lower bounds:
```text
k1 S1,...,S5:
1281183/200000
513001265223/8000000000
2306508374129373439/3200000000000000
23517393622901653705774779/12800000000000000000000
2301346728579000363941978293857/5120000000000000000000000000

k2 S1,S2,S3:
231881/20000
581279555223/8000000000
2637252848539/40000000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-674548335853785024101121/12800000000000000000000,
 -67412763685388781921/1280000000000000000].
```
Thus all earlier priority tests are not LOW, and the first LOW slot is `(2,4)`. The shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz Certificates
Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 542624925223/16000000000, 2415033415173973439/6400000000000000, 28347464354176391868374779/25600000000000000000000, 7970875394873668863361754093857/10240000000000000000000000000` |
| `k2` | `251881/40000, 631655755223/16000000000, 16865592614667/320000000000, 76779270414975898879/25600000000000000000000, 39834390738886550928706143/10240000000000000000000000000` |
| `k3` | `251881/40000, 114489528161/1600000000, 252568778885426873/640000000000000, 8329999019812245703098879/25600000000000000000000, 4321745101461929878944651106143/10240000000000000000000000000` |
| `k4` | `1481183/400000, 2408150779489/160000000000, 6726618285101543577/64000000000000000, 1533139502020105620961047/2560000000000000000000, 4310936079008748368378248493857/10240000000000000000000000000` |

All are positive.

### All-Frequency `SPR5`
Using the audited `F_SPR5(t)` encoding and `u=t/(1+t)`, exact compactified Bernstein lower bounds are:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 281183/50000; [1/2,3/4]: 8075888121/40960000; [3/4,7/8]: 859205062793/13107200000; [7/8,15/16]: 7435150926049/419430400000; [15/16,1]: 83839/1000000` |
| `k2` | `[0,1/4]: 51881/5000; [1/4,3/8]: 23823467007/2621440000; [3/8,7/16]: 876310420327/419430400000; [7/16,15/32]: 5479339272447/13421772800000; [15/32,31/64]: 23617979304751/429496729600000; [31/64,63/128]: 3012540233091/2748779069440000; [63/128,505/1024]: 45348502212497929/450359962737049600000; [505/1024,253/512]: 11849290331356837/562949953421312000000; [253/512,507/1024]: 5334707809068413/14073748835532800000; [507/1024,127/256]: 869285323502151387/450359962737049600000; [127/256,509/1024]: 2090499439377487/439804651110400000; [509/1024,255/512]: 796888500304869401/90071992547409920000; [255/512,511/1024]: 200004586358857167/14073748835532800000; [511/1024,1/2]: 9387307121082671311/450359962737049600000; [1/2,1]: 367931/12800000` |
| `k3` | `[0,1/16]: 120829298189/83886080000; [1/16,1/8]: 32206923733/524288000000; [1/8,1/4]: 25145859801/13107200000; [1/4,1/2]: 14162556001/409600000; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 281183/50000; [1/2,3/4]: 94362279/1638400; [3/4,7/8]: 149620445793/13107200000; [7/8,15/16]: 585884520529/419430400000; [15/16,31/32]: 37926549693/2684354560000; [31/32,125/128]: 3550818708637/1073741824000000; [125/128,63/64]: 583946087858627/13743895347200000; [63/64,1]: 93472342544497/429496729600000` |

Global strict compactified lower bound:
```text
11849290331356837/562949953421312000000 > 0.
```

Endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=8 a_i5 >= 281183/50000 > 0
  k2,k3: F_i(0)=8 a_i5 >= 51881/5000 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

### Selector Failure Beyond Certified Endpoint
The current adaptive selector cannot be extended to all endpoints below the Hurwitz boundary without change. At
```text
H_fail=47043/1000000,
u=2021/4096,
```
for the high-corner `k2`, while
```text
Delta4(H_fail)=2495964195104277265199/1000000000000000000000000 > 0,
```
the compactified SPR polynomial satisfies
```text
hat F_k2(u)=-237153041080798441/46116860184273879040000 < 0.
```
This is a particular fixed-selector failure, not no-common-`P^5` evidence and not a target obstruction.

## Conclusion Mapping
Computation result:
```text
BND_2_4_NEXT_SHELL_AFTER_1881_40000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `1881/40000<=h_j<=18817/400000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz.
- The fixed adaptive exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+326s+8`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 1881/40000

new certified shell:
1881/40000 <= h_j <= 18817/400000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 18817/400000.
```

With disjoint overlap priority, rank 104 owns the shared lower face `h_j=1881/40000`, and this packet owns
```text
1881/40000 < h_j <= 18817/400000.
```

Remaining proof obligations: full top-level `BND_(2,4)` coverage, non-all-large residual regions, other top-level boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal proof or obstruction for the original fifth-order interval-family target.

## Recommendation
PASS_AUDIT for the declared shell only:
```text
r=1/4, 1881/40000 <= h_j <= 18817/400000, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the rest of the local all-large range up to the Hurwitz boundary, the full `BND_(2,4)` leaf, the global boundary-sector manifest, and the original target.

Restartable next owner/action: Computation Auditor should either search a new exact `P^5` selector for the residual beyond `18817/400000` and below the high-corner Hurwitz boundary, or produce exact no-common-selector evidence if such evidence is available. The current selector's failure at `H_fail=47043/1000000` must be recorded as fixed-selector evidence only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md
