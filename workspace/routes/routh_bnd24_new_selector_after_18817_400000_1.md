# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- project `memory.md`; no `/home/gdk/guodk/RSPR/workspace/memory.md` was present
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- `routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`
- `routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- prior rank 95-103 packets as needed
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited.

## Finite Universe

Certified residual shell:
```text
r=1/4,
18817/400000 <= h_j <= 9409/200000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 18817/400000 + x_j/400000
    = (18817+x_j)/400000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Upper face:
```text
l=(740591/200000,1490591/200000,1490591/200000,740591/200000,140591/200000),
u=(1259409/200000,2509409/200000,2509409/200000,1259409/200000,259409/200000).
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
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+9.
```

Selector coefficient ledger:
```text
b0=1, b1=255, b2=1000, b3=1000, b4=326, b5=9.
```

The normalization is `b0=1>0`. Monicity is only a search normalization; Definition 11.1 requires an exact-order real `P^5` numerator and does not require monicity.

## Exhaustiveness

The audit covers exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=18817/400000`, the upper face `h_j=9409/200000`, `t=0`, and compactified infinity.

For disjoint ledgers, the shared lower face `h_j=18817/400000` is assigned first to rank 105 by overlap priority; this packet owns:
```text
18817/400000 < h_j <= 9409/200000.
```

The endpoint does not cross the high-corner `k2` Hurwitz boundary. At the high corner and `H=9409/200000`,
```text
Delta4(k2)=772893883661223039/1600000000000000000000 > 0.
```
Together with the prior sign
```text
Delta4(23523/500000)<0
```
and the recorded strictly negative derivative of the high-corner `Delta4(h)` for `h>=0`, the boundary remains strictly above `9409/200000` and below `23523/500000`.

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables because the audited `F_SPR5` is linear in denominator coefficients and each accepted vertex coefficient is affine in the heights. Thus all-frequency positivity reduces exactly to the 32 height corners plus exact univariate Bernstein coefficients on the listed `u`-slabs.

No symmetry or quotient reduction was introduced except `omega -> t=omega^2` and `u=t/(1+t)`. Missing cases: none for the declared shell. Missing work remains beyond `9409/200000`, outside this local `r=1/4` all-large chart, in non-all-large `BND_(2,4)` regions, in other top-level leaves, and in the global 46-leaf atlas.

## Evidence

### Hurwitz Boundary Audit

At the high-corner `k2` diagonal, the determinant values at `H=9409/200000` are:
```text
Delta1=1259409/200000
Delta2=1579145520719/40000000000
Delta3=843276002909/16000000000
Delta4=772893883661223039/1600000000000000000000
Delta5=200495629466674207323951/320000000000000000000000000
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
640591/100000
2565008900847/40000000000
11532576525319399153/16000000000000000
11758804006697414018546313/6400000000000000000000
71916381053096654868157526049/160000000000000000000000000

k2 S1,S2,S3:
2318817/200000
2906407650847/40000000000
2637233234417/40000000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-42163027251566338776961/800000000000000000000,
 -674548335853785024101121/12800000000000000000000].
```

Thus all earlier priority tests are not LOW, and the first LOW slot is exactly `(2,4)`. The shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz Certificates

Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 2713127100847/80000000000, 12075201985488799153/32000000000000000, 14173844682432465561546313/12800000000000000000000, 249089599384984646955461426049/320000000000000000000000000` |
| `k2` | `2518817/400000, 3158289350847/80000000000, 65880918049/1250000000, 772893883661223039/1600000000000000000000, 200495629466674207323951/320000000000000000000000000` |
| `k3` | `2518817/400000, 11449008379489/160000000000, 25257025613975420511/64000000000000000, 520619315108569860023039/1600000000000000000000, 135053335912998998818716523951/320000000000000000000000000` |
| `k4` | `740591/200000, 602036479281/40000000000, 1681650814126220719/16000000000000000, 1916426278431458271226007/3200000000000000000000, 134716181102582727963816863549/320000000000000000000000000` |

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
| `k1` | `[0,1/2]: 1265319/200000; [1/2,3/4]: 20189430969/102400000; [3/4,7/8]: 107405634187/1638400000; [7/8,15/16]: 464713953183/26214400000; [15/16,1]: 83831/1000000` |
| `k2` | `[0,1/4]: 4669353/400000; [1/4,3/8]: 1474733883/163840000; [3/8,7/16]: 26871269297/13107200000; [7/16,15/32]: 41106390603/104857600000; [15/32,31/64]: 331095957073/6710886400000; [31/64,63/128]: 18927215451/42949672960000; [63/128,505/1024]: 4904252467447/879609302220800000; [505/1024,253/512]: 391412405485117/7036874417766400000; [253/512,507/1024]: 206902240081809/219902325555200000; [507/1024,127/256]: 21783374279798199/7036874417766400000; [127/256,509/1024]: 44797351346611/6871947673600000; [509/1024,255/512]: 15776277258050061/1407374883553280000; [255/512,511/1024]: 3775089089614731/219902325555200000; [511/1024,1/2]: 171629269924116283/7036874417766400000; [1/2,1]: 105207/3200000` |
| `k3` | `[0,1/16]: 5347761133/2621440000; [1/16,1/8]: 1478222051/3276800000; [1/8,1/4]: 1723045817/819200000; [1/4,1/2]: 3528765583/102400000; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 1265319/200000; [1/2,3/4]: 737161143/12800000; [3/4,7/8]: 9353593031/819200000; [7/8,15/16]: 18316534479/13107200000; [15/16,31/32]: 2979044099/209715200000; [31/32,125/128]: 56370404241/16777216000000; [125/128,63/64]: 35664657851/838860800000; [63/64,1]: 730264382973/3355443200000` |

Global strict compactified lower bound:
```text
4904252467447/879609302220800000 > 0.
```

Strict endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=9 a_i5 >= 1265319/200000 > 0
  k2,k3: F_i(0)=9 a_i5 >= 4669353/400000 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

### Fixed-Selector Failure Repair Check

The prior selector
```text
s^5+255s^4+1000s^3+1000s^2+326s+8
```
failed at
```text
H_fail=47043/1000000,  u=2021/4096
```
for the high-corner `k2`:
```text
hat F_k2(u)=-237153041080798441/46116860184273879040000 < 0.
```

The new selector gives, at the same `H_fail` and `u`,
```text
hat F_k2(u)=68798164681854989/180143985094819840000 > 0.
```

At the certified upper endpoint `H=9409/200000` and the same `u`,
```text
hat F_k2(u)=45505226587072881/288230376151711744000 > 0.
```

This is a repaired fixed-selector certificate for the declared shell. It is not no-common-`P^5` evidence and not a target obstruction.

### Reproducibility Notes

The exact replay used rational arithmetic only with Python standard-library `fractions.Fraction` through `uv run python -B -`. No script, table, route, proof, status, or log file was written.

The selector was proposed by a bounded numerical scan, but all recorded evidence above is exact rational tensor-Bernstein or univariate Bernstein data. The numerical scan is not used as proof evidence.

## Conclusion Mapping

Computation result:
```text
BND_2_4_NEW_SELECTOR_AFTER_18817_400000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `18817/400000<=h_j<=9409/200000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz.
- The new fixed exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+326s+9`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 18817/400000

new certified shell:
18817/400000 <= h_j <= 9409/200000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 9409/200000.
```

With disjoint overlap priority, rank 105 owns the shared lower face `h_j=18817/400000`, and this packet owns:
```text
18817/400000 < h_j <= 9409/200000.
```

Remaining proof obligations:
```text
Coverage beyond 9409/200000 up to the actual high-corner Hurwitz boundary if desired,
full top-level BND_(2,4) coverage, non-all-large residual regions, other top-level
boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal
proof or obstruction for the original fifth-order interval-family target remain open.
```

## Recommendation

PASS_AUDIT for the declared shell only:
```text
r=1/4, 18817/400000 <= h_j <= 9409/200000, j=1,...,5.
```

NEEDS_MORE_EVIDENCE remains for the rest of the local all-large range up to the exact Hurwitz boundary, the full `BND_(2,4)` leaf, the global boundary-sector manifest, and the original target.

Next owner/action: Computation Auditor may continue from `9409/200000` toward the exact high-corner `k2` Hurwitz boundary, but must keep any endpoint above the Hurwitz boundary classified as local Hurwitz failure, not target obstruction. If selector search stalls, route to a restartable computation packet or Regulator; do not call fixed-selector evidence no-common-`P^5` evidence.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_new_selector_after_18817_400000_1.md
