# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- requested prior `BND_(2,4)` route packets through the fixed-selector failure replay
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. I stopped expansion as requested. The active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace`, so this artifact is returned for mechanical placement.

## Finite Universe

High-corner interval family:
```text
r = 1/4,
h1=h2=h3=h4=h5=47/1000.
```

Endpoints:
```text
l=(3703/1000, 7453/1000, 7453/1000, 3703/1000, 703/1000),
u=(6297/1000, 12547/1000, 12547/1000, 6297/1000, 1297/1000).
```

Accepted Kharitonov vertices:
```text
k1=(3703/1000,12547/1000,12547/1000,3703/1000,703/1000)
k2=(6297/1000,7453/1000,7453/1000,6297/1000,1297/1000)
k3=(6297/1000,12547/1000,7453/1000,3703/1000,1297/1000)
k4=(3703/1000,7453/1000,12547/1000,6297/1000,703/1000)
```

Exact `P^5` selector found:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+8.
```

This is monic exact order five. Monicity is a search normalization/convenience only; Definition 11.1 does not require it. The strict infinity ledger is `b0=1>0`; the strict `t=0` ledger is `F_i(0)=a_{i5}*8>0`.

## Evidence

Hurwitz determinants `Delta1,...,Delta5` for the four denominators:

```text
k1:
3703/1000,
33914541/1000000,
75470529/200000,
1107337718975319/1000000000000,
778458416439649257/1000000000000000

k2:
6297/1000,
39478541/1000000,
10542163/200000,
45772931319/1000000000000,
59367491920743/1000000000000000

k3:
6297/1000,
71555459/1000000,
78927583/200000,
325450336909319/1000000000000,
422109086971386743/1000000000000000

k4:
3703/1000,
15051459/1000000,
21021617/200000,
598902306997319/1000000000000,
421028321819115257/1000000000000000
```

All are positive.

Using `u=t/(1+t)` and `hat F_i(u)=(1-u)^5 F_i(u/(1-u))`, exact Bernstein lower bounds certifying `hat F_i(u)>0` on `0<=u<=1` are:

```text
k1:
[0,1/2]       703/125
[1/2,3/4]     201896177/1024000
[3/4,7/8]     2148016713/32768000
[7/8,15/16]   18588224729/1048576000
[15/16,1]     3359/40000

k2:
[0,1/4]       1297/125
[1/4,3/8]     59591687/6553600
[3/8,7/16]    2196022207/1048576000
[7/16,15/32]  13862547127/33554432000
[15/32,31/64] 64216289191/1073741824000
[31/64,63/128] 40324200731/6871947673600
[63/128,1/2]  8716096687/2684354560000
[1/2,1]       1071/32000

k3:
[0,1/16]      302590049/209715200
[1/16,1/8]    84747753/1310720000
[1/8,1/4]     62993741/32768000
[1/4,1/2]     35410801/1024000
[1/2,1]       1

k4:
[0,1/2]       703/125
[1/2,3/4]     58977557/1024000
[3/4,7/8]     374080213/32768000
[7/8,15/16]   1465292789/1048576000
[15/16,31/32] 96873713/6710886400
[31/32,125/128] 9625246417/2684354560000
[125/128,63/64] 1467959773007/34359738368000
[63/64,1]     233853594677/1073741824000
```

Global certified lower bound:
```text
8716096687/2684354560000 > 0.
```

## Conclusion Mapping

Computation result:
```text
HIGH_CORNER_ADAPTIVE_P5_SELECTOR_FOUND
```

The fixed-selector failure at `(s+1)^5` is repaired at the high corner by the exact selector above. This is not a global cover and not a target proof. A partial residual-shell replay for `931/20000 <= h_j <= 47/1000` was started and looked compatible with the same selector, but expansion was stopped before packaging it as accepted coverage.

## Recommendation

`PASS_AUDIT` for the high-corner four-vertex interval family only.

Next owner/action: Computation Auditor can resume from this artifact to package the same selector over the residual shell `931/20000 <= h_j <= 47/1000`, with overlap priority after the prior fixed-selector shell through `931/20000`.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_adaptive_p5_after_fixed_selector_failure_1.md
