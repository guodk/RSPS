# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `memory.md`
- requested RSPR context files through `routes/routh_bnd24_next_shell_after_9_200_certificate_1.md`

## Finite Universe
Attempted next shell:
```text
r = 1/4,
23/500 <= h_j <= 47/1000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 23/500 + x_j/1000 = (46+x_j)/1000,
0 <= x_j <= 1.
```

Fixed selector tested:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

Accepted vertices:
```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

## Exhaustiveness
No shell beyond `23/500` was certified before the stop request. The only attempted new shell was `23/500 <= h_j <= 47/1000`.

## Evidence

### Selected Leaf
For `S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i)`:

```text
k1 S1,...,S5 lower bounds:
3203/500, 16029669/250000, 90078796853/125000000,
918090538526271/500000000000,
224748250687178757/500000000000000

k2 S1,S2,S3 lower bounds:
1449/125, 4540261/62500, 13186099/200000

S_24(k2) Bernstein range:
[-26309634568681/500000000000, -99104829201/1953125000]
```

Thus the attempted shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz
Exact Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 16955419/500000, 94317776603/250000000, 1106734799336771/1000000000000, 778315370606338257/1000000000000000` |
| `k2` | `787/125, 4933761/125000, 26352259/500000, 45772931319/1000000000000, 59367491920743/1000000000000000` |
| `k3` | `787/125, 1117744/15625, 49312109673/125000000, 325450336909319/1000000000000, 422109086971386743/1000000000000000` |
| `k4` | `3703/1000, 15051459/1000000, 105105579541/1000000000, 37424559321337/62500000000, 420998519501450257/1000000000000000` |

All are positive.

### Frequency Blocker
Using the inherited nine slabs:
```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1]
```

The attempted shell failed the current Bernstein certificate format for `k2`:

```text
k2 slab lower bounds:
48469/64000,
29391727/65536000,
80707/409600,
2670973/65536000,
12328049/2097152000,
-1481159/67108864000,
-45579/104857600,
3/1600,
3549/4000
```

Endpoint ledgers remain strict:
```text
t=0:       F_i(0)=a_i5 >= 703/1000 > 0.
infinity: b0=1.
```

The negative Bernstein coefficients are certificate-format blockers only. No exact fixed-selector failure and no target obstruction was found.

## Conclusion Mapping
Computation result:
```text
NO_NEW_SHELL_CERTIFIED_BEYOND_23_500
```

Combined certified all-large local coverage remains:
```text
23/1000 <= h_j <= 23/500
```

The attempted next shell `23/500 <= h_j <= 47/1000` has exact `BND_(2,4)` placement and Hurwitz positivity, but lacks an accepted all-frequency Bernstein certificate because of the two `k2` negative control coefficients above.

## Recommendation
`ROUTE_REPAIR_NEEDED` for the certificate format on the attempted shell.

Next owner/action: Computation Auditor should resume with a narrower exact task: refine the two blocked frequency slabs `[15/32,31/64]` and `[31/64,1/2]`, or shrink the height endpoint below `47/1000`, still using fixed `(s+1)^5`. Do not route to Generator, Verifier, or Counterexample Hunter from this packet.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_next_shell_after_23_500_certificate_1.md
