# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `memory.md`
- requested RSPR context through `routes/routh_bnd24_47_1000_frequency_refinement_1.md`

## Finite Universe
Attempted full shell:
```text
r = 1/4,
23/500 <= h_j <= 47/1000,  j=1,...,5.
```

Replay coordinates:
```text
h_j = 23/500 + x_j/1000, 0 <= x_j <= 1.
```

Fixed selector:
```text
b(s)=(s+1)^5.
```

The replay used the affine-in-height reduction for fixed `b`: it checked the 32 height corners, and on each corner used exact univariate Bernstein coefficients in the compactified frequency coordinate `u=t/(1+t)`.

## Exhaustiveness
The 32-corner/univariate replay does **not** certify the two blocked slabs for the full `47/1000` shell.

It finds an exact fixed-selector failure at the high corner:
```text
h_1=h_2=h_3=h_4=h_5=47/1000,
k2=(6297/1000, 7453/1000, 7453/1000, 6297/1000, 1297/1000).
```

At
```text
u=31/64,  t=u/(1-u)=31/33,
```
the compactified polynomial satisfies
```text
hat F_k2(u) = -1481159/67108864000 < 0.
```

Equivalently,
```text
F_k2(31/33) = -2962318/4891924125 < 0.
```

Thus `(s+1)^5` cannot certify the full shell through `47/1000`. This is a fixed-selector failure for this local packet only, not a target obstruction.

## Evidence

A smaller endpoint was tested and certified:
```text
H = 931/20000,
23/500 <= h_j <= 931/20000.
```

For the two previously blocked frequency regions, splitting each into four subslabs gives the following exact `k2` corner/univariate Bernstein lower bounds:

```text
[15/32,121/256]: 1090915110697/274877906944000
[121/256,61/128]: 96571772337/42949672960000
[61/128,123/256]: 278818569403/274877906944000
[123/256,31/64]: 358543643/1342177280000

[31/64,125/256]: 10302653841/1374389534720000
[125/256,63/128]: 14954518503/3435973836800000
[63/128,127/256]: 2025288143/8589934592000
[127/256,1/2]: 1308522648299/1374389534720000
```

All listed bounds are strictly positive. The minimum repaired bound is
```text
14954518503/3435973836800000 > 0.
```

Inherited nonblocked slabs remain positive from the prior full-shell ledger; the two repaired regions above are the only changes. Endpoint ledgers remain strict:
```text
t=0:       F_i(0)=a_i5 >= 3/4 - 931/20000 = 14069/20000 > 0.
infinity: b0=1.
```

## Conclusion Mapping
Computation result:
```text
FULL_47_1000_SHELL_NOT_CERTIFIED_FIXED_SELECTOR_FAILS
SUBSHELL_TO_931_20000_CERTIFIED_FOR_REPAIRED_BLOCKED_SLABS
```

Certified local extension:
```text
23/500 <= h_j <= 931/20000.
```

Remaining residual:
```text
931/20000 < h_j <= 47/1000
```
for this fixed selector and local `BND_(2,4)` all-large chart.

## Recommendation
`PASS_AUDIT` for the smaller subshell through `931/20000` only.

`ROUTE_REPAIR_NEEDED` for the attempted full shell through `47/1000`, because `(s+1)^5` has the exact negative value recorded above.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_47_1000_corner_frequency_replay_1.md
