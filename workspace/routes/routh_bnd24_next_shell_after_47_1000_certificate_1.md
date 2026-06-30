# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- project `memory.md`; no RSPR-workspace `memory.md` was present
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_routh_s4k2_residual_batch_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- ranks 95-102 route artifacts listed in the request
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No proof, status, route, or log file was edited.

## Finite Universe
Attempted endpoint:
```text
r=1/4, 47/1000 <= h_j <= 19/400, j=1,...,5.
```

This endpoint is blocked by an exact Hurwitz failure at the high corner for
```text
k2=(2519/400,2981/400,2981/400,2519/400,519/400),
```
where
```text
Delta1,...,Delta5 =
2519/400,
6316739/160000,
3369179/64000,
-11712175121/25600000000,
-6078618887799/10240000000000.
```
Thus `19/400` exits the robust-Hurwitz side of this local chart. This is a local Hurwitz blocker, not a target obstruction.

Certified smaller shell:
```text
r=1/4,
47/1000 <= h_j <= 1881/40000, j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 47/1000 + x_j/40000 = (1880+x_j)/40000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

At the lower face:
```text
l=(3703/1000,7453/1000,7453/1000,3703/1000,703/1000),
u=(6297/1000,12547/1000,12547/1000,6297/1000,1297/1000).
```

At the upper face:
```text
l=(148119/40000,298119/40000,298119/40000,148119/40000,28119/40000),
u=(251881/40000,501881/40000,501881/40000,251881/40000,51881/40000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Selector:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+8.
```
This is a fixed monic exact-order-five real numerator. Monicity is only normalization; the source bridge uses the supplied fixed `P^5` numerator.

## Exhaustiveness
The certified universe is exactly the declared local all-large `BND_(2,4)` shell. Boundary cases included: all height-box faces, the lower face `h_j=47/1000`, the upper face `h_j=1881/40000`, `t=0`, and compactified infinity.

For disjoint coverage ledgers, the shared lower face `h_j=47/1000` is assigned first to rank 102 by overlap priority; this packet supplies the next shell immediately above it.

No symmetry or quotient reduction was introduced except the accepted `omega -> t=omega^2` and `u=t/(1+t)` compactification. Missing cases remain outside this local `r=1/4` all-large chart, beyond `1881/40000`, in non-all-large `BND_(2,4)` regions, in other top-level leaves, and in the global 46-leaf atlas.

## Evidence

### Selected Leaf
Let `Delta_0=1` and
```text
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i).
```
`LOW(i,m)` is equivalent to `S_im<=0`.

Earlier priority tensor-Bernstein lower bounds:
```text
k1 S1,...,S5:
128119/20000,
1282508593/20000000,
576627473785657/800000000000,
2351731791544794324479/1280000000000000000,
23015457047831966305543401/51200000000000000000000

k2 S1,S2,S3:
5797/500,
1453195343/20000000,
6593598159/100000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein range:
[-67412763685388781921/1280000000000000000,
 -26309634568681/500000000000].
```

Thus all earlier priority tests are not LOW, and the first LOW slot is exactly `(2,4)`. The shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz
Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 1356568093/40000000, 603758855645657/1600000000000, 2834739433341283144479/2560000000000000000, 79710757079441687467123401/102400000000000000000000` |
| `k2` | `6297/1000, 1579135343/40000000, 168663322383/3200000000, 52766772611218079/2560000000000000000, 2737592929842605156599/102400000000000000000000` |
| `k3` | `6297/1000, 71555459/1000000, 3946363124379/10000000000, 833062886227340258079/2560000000000000000, 43220135600360639929396599/102400000000000000000000` |
| `k4` | `148119/40000, 24081848161/1600000000, 6726739109451839/64000000000000, 38328903528702631223/64000000000000000, 43110938011434358000063401/102400000000000000000000` |

All are strictly positive, so all four accepted vertices are Hurwitz throughout the shell.

### All-Frequency `SPR5`
Using the audited encoding with `b0=1,b1=255,b2=1000,b3=1000,b4=326,b5=8`,
```text
F_SPR5(t)>0, t>=0,
```
is certified through
```text
u=t/(1+t),  hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

For fixed `b`, `hat F_i(u;x)` is affine in the five height variables, so the height-box check reduces to the 32 height corners plus exact univariate Bernstein coefficients in `u`.

Exact compactified Bernstein lower bounds:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 28119/5000; [1/2,3/4]: 201896177/1024000; [3/4,7/8]: 85920354849/1310720000; [7/8,15/16]: 743518774857/41943040000; [15/16,1]: 16779/200000` |
| `k2` | `[0,1/4]: 1297/125; [1/4,3/8]: 2382890551/262144000; [3/8,7/16]: 87717449311/41943040000; [7/16,15/32]: 550638380471/1342177280000; [15/32,31/64]: 2446972957543/42949672960000; [31/64,63/128]: 841371555163/274877906944000; [63/128,1/2]: 47820441851/107374182400000; [1/2,1]: 39283/1280000` |
| `k3` | `[0,1/16]: 12091441877/8388608000; [1/16,1/8]: 3290370269/52428800000; [1/8,1/4]: 2516712193/1310720000; [1/4,1/2]: 1416327793/40960000; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 28119/5000; [1/2,3/4]: 23590703/409600; [3/4,7/8]: 14962523849/1310720000; [7/8,15/16]: 58598029497/41943040000; [15/16,31/32]: 3826540549/268435456000; [31/32,125/128]: 367405159141/107374182400000; [125/128,63/64]: 58527930841211/1374389534720000; [63/64,1]: 9350079356121/42949672960000` |

Global strict compactified lower bound:
```text
47820441851/107374182400000 > 0.
```

Strict endpoint ledgers:
```text
t=0:
  k1,k4: F_i(0)=a_i5*8 >= 28119/5000 > 0
  k2,k3: F_i(0)=a_i5*8 >= 1297/125 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

Replay used exact rational arithmetic only (`uv run python -B -` with standard-library `fractions.Fraction`). A replay sanity check reproduced the rank-102 `S_24` range and `k2` frequency slab bounds exactly.

## Conclusion Mapping
Computation result:
```text
BND_2_4_NEXT_SHELL_AFTER_47_1000_CERT_FOUND
```

Supported local claim:
- On `r=1/4`, `47/1000<=h_j<=1881/40000`, the selected manifest leaf is `BND_(2,4)`.
- The four accepted Kharitonov vertices are Hurwitz.
- The fixed adaptive exact-order-five numerator
  `s^5+255s^4+1000s^3+1000s^2+326s+8`
  gives strict all-frequency `SPR5` positivity on all four vertices.
- The fixed-`b` Kharitonov bridge packet supports the local interval-family step for this supplied numerator.

Coverage update:
```text
previous local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 47/1000

new certified shell:
47/1000 <= h_j <= 1881/40000

combined local all-large BND_(2,4) coverage:
23/1000 <= h_j <= 1881/40000
```

With disjoint overlap priority, rank 102 owns the shared lower face `h_j=47/1000`, and this packet owns `47/1000 < h_j <= 1881/40000`.

Remaining proof obligations: full top-level `BND_(2,4)` coverage, non-all-large residual regions, other top-level boundary-sector leaves, complete 46-leaf coverage, final assembly, and any terminal proof or obstruction for the original fifth-order interval-family target.

## Recommendation
PASS_AUDIT for the declared shell
```text
r=1/4, 47/1000 <= h_j <= 1881/40000, j=1,...,5
```
only.

NEEDS_MORE_EVIDENCE remains for the full `BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and the original target.

Next owner/action: Computation Auditor may continue from `1881/40000`, but should respect the exact `k2` Hurwitz failure at `19/400`; any further extension needs either a smaller endpoint, refined all-frequency certificate, or a new exact `P^5` selector with full ledgers.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md
