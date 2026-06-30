# Computation / Sketch Diagnostic

Classification: `diagnostic-not-ledger-replacement`.

This packet records a targeted q3-only diagnostic on the 11 `k2,Delta4` mixed
R2 residuals left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_8.md`.
It is not used as the authoritative replacement ledger, because the gain was
small.  The authoritative R2 updates after queue 23 are:

```text
1. closure_8 for the 12-child residual ledger;
2. frequency_child_1 for the 15/16 closure of C_H_q1q2q3_001.
```

This diagnostic is local first-SD14 transition-band evidence only.  It is not
a global proof, not a counterexample, not an obstruction, and not branch
exhaustion.

## Diagnostic Split

Each of the 11 mixed R2 residuals from closure 8 was split once in q3 only.
The original selector was used:

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

Outcome:

```text
22 diagnostic children:
  2 positive,
  4 Hurwitz-positive but frequency-unclosed at depth 22,
  16 still k2,Delta4 mixed,
  0 Hurwitz-empty.
```

## Promoted If Adopted

The two positive diagnostic children were:

```text
C_H_110 q3-low:
  q3=[270335/268435456,1081341/1073741824].
  H lower =
    559479576805627254141723272379871665695485106130616170793126118980707/922337203685477580800000000000000000000000000000000000000000000000000000000.
  F lower =
    164502751286428749787129579684623510931974691/6646139978924579364519035301401722880000000000000000.

M_H_110 q3-low:
  q3=[540671/536870912,2162685/2147483648].
  H lower =
    2634077828470321070421831212756415593514832697542919167735719292695474393/3777893186295716170956800000000000000000000000000000000000000000000000000000000.
  F lower =
    4140599105783715773326171865337145657760593423/66461399789245793645190353014017228800000000000000000.
```

Both rows passed all-vertex `Delta4>0` and frequency positivity with
`b_7299`.  They are not adopted into the main ledger in this packet only to
avoid replacing 11 residuals by a larger mixed/frequency-unclosed list without
a strong closure advantage.

## Frequency-Unclosed Diagnostic Children

The following children became all-vertex `Delta4>0` but did not pass
`b_7299` frequency positivity by depth 22:

```text
C_L_02 q3-low:
  q3=[1081343/1073741824,4325373/4294967296],
  frequency lower =
    -84390154192174005259288464716627092444537645853141/3484491437270409865864955980101306485309440000000000000000.

M_L_03 q3-low:
  q3=[4325375/4294967296,8650751/8589934592],
  frequency lower =
    -763568961438448172025559235415990395540260063541121/223007451985306231415357182726483615059804160000000000000000.

C_H_101 q3-low:
  q3=[540671/536870912,1081343/1073741824],
  frequency lower =
    -4492759692174256157993662332416815337550234561639/223007451985306231415357182726483615059804160000000000000.

M_H_101 q3-low:
  q3=[1081343/1073741824,2162687/2147483648],
  frequency lower =
    -46352493433028467042649423516997293375886936771081/55751862996326557853839295681620903764951040000000000000000.
```

## Conclusion

A q3-only split is not the right main move for closure_9.  Future R2 work
should focus on:

```text
1. the boundary residual from frequency_child_1;
2. two-dimensional q3/h4 peeling for frequency-unclosed children;
3. a weak-SPR or WSPR-domain certificate at the repeated upper-boundary point;
4. high-corner mixed residuals using q1/q2/q3/h4 shape splits rather than q3
   alone.
```

DIAGNOSTIC_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_9.md
