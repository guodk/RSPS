# Computation Audit

Classification: `restartable-local-computation-packet`.

This staged split-5 packet handles only the two R2 low highest-corner residuals
left by `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md`:
`HHHH_hL` and `HHHH_hH`.  It does not process the R3_A residuals, `R2_mid_*`,
`R2_top_*`, `R3_B*`, or `R3_C*`.

This is local first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
Positive boxes used

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

Frequency rows use `hat F(u)=(1-u)^5 F(u/(1-u))`, variables
`(alpha,q1,q2,q3,q5,h4,u)`, and degree `(1,1,1,1,1,1,5)`.
Hurwitz rows use `k2,Delta4` with degree `(4,2,2,2,2,2,0)`.

## Split Geometry

Each of the two imported residuals was split once in all four q-coordinates.

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000]
q1L=[2703/524288,5407/1048576], q1H=[5407/1048576,169/32768]
q2L=[783/524288,1567/1048576],  q2H=[1567/1048576,49/32768]
q3L=[527/524288,1055/1048576],  q3H=[1055/1048576,33/32768]
q5L=[543/524288,1087/1048576],  q5H=[1087/1048576,17/16384]
hL=[3941/625000,4035591/640000000]
hH=[4035591/640000000,2017799/320000000]
```

A label `ABCD_hX` has exact endpoints `q1A,q2B,q3C,q5D,hX`.

## Promoted Positive Boxes

For each h slice, the following 15 boxes were promoted positive with `b_7299`:

```text
LLLL_hL, LLLH_hL, LLHL_hL, LLHH_hL,
LHLL_hL, LHLH_hL, LHHL_hL, LHHH_hL,
HLLL_hL, HLLH_hL, HLHL_hL, HLHH_hL,
HHLL_hL, HHLH_hL, HHHL_hL.

LLLL_hH, LLLH_hH, LLHL_hH, LLHH_hH,
LHLL_hH, LHLH_hH, LHHL_hH, LHHH_hH,
HLLL_hH, HLLH_hH, HLHL_hH, HLHH_hH,
HHLL_hH, HHLH_hH, HHHL_hH.
```

Representative highest promoted rows:

```text
HHHL_hL:
  H row: k2,Delta4, idx (4,2,2,2,2,2,0), lower
  8523337250545868396732069702178216338317674367966295680219314746425263769/59029581035870565171200000000000000000000000000000000000000000000000000000000
  F row: k2,hatF, slab [4025/8192,2013/4096], depth 13,
  idx (1,1,1,1,1,1,2), lower
  27372128860090029514333973251802758033/967140655691703339764940800000000000000000,
  stats (46,25,21,13).

HHHL_hH:
  H row: k2,Delta4, idx (4,2,2,2,2,2,0), lower
  8401794734372888350799579008755431522552526443102663041964982432825263769/59029581035870565171200000000000000000000000000000000000000000000000000000000
  F row: k2,hatF, slab [4025/8192,2013/4096], depth 13,
  idx (1,1,1,1,1,1,2), lower
  26547427024714746625584163587802758033/967140655691703339764940800000000000000000,
  stats (46,25,21,13).
```

## Remaining R2 Residuals

Exactly two R2 residuals remain:

```text
HHHH_hL:
  q1=[5407/1048576,169/32768],
  q2=[1567/1048576,49/32768],
  q3=[1055/1048576,33/32768],
  q5=[1087/1048576,17/16384],
  h4=[3941/625000,4035591/640000000].
  empty row: k2,Delta4, idx (0,0,0,0,0,0,0), upper
  276102275415640564157755027209033867914069721980194255252199379824678360203185599/75557863725914323419136000000000000000000000000000000000000000000000000000000000000 > 0.
  blocker row: k2,Delta4, idx (4,2,2,2,2,2,0), lower
  -1585540964185750865000167536840899449165367412495022001511886950706793/922337203685477580800000000000000000000000000000000000000000000000000000000 < 0.

HHHH_hH:
  q1=[5407/1048576,169/32768],
  q2=[1567/1048576,49/32768],
  q3=[1055/1048576,33/32768],
  q5=[1087/1048576,17/16384],
  h4=[4035591/640000000,2017799/320000000].
  empty row: k2,Delta4, idx (0,0,0,0,0,0,0), upper
  275946701752530620636744384327962323083969155624422059412039602909223179403185599/75557863725914323419136000000000000000000000000000000000000000000000000000000000000 > 0.
  blocker row: k2,Delta4, idx (4,2,2,2,2,2,0), lower
  -3484642693957250944204086308872691605685271779705281974235829350706793/922337203685477580800000000000000000000000000000000000000000000000000000000 < 0.
```

## Current Local Ledger

Newly promoted in this packet:

```text
R2 highest-corner residuals: 30 positive selector boxes with b_7299.
```

Remaining exact local residuals introduced or carried by this packet:

```text
R2: HHHH_hL and HHHH_hH from the endpoint map above.
R3_A: unchanged from split 4.
R2_mid_*, R2_top_*, R3_B*, R3_C*: unchanged from earlier packets.
```

## Suggested Next Local Computation

Continue only from `HHHH_hL` and `HHHH_hH`, with another q-first split and the
same empty-before-selector gate.  The recurrence still isolates one highest-q
child per h slice; a later pass should test whether an h-tail split or a
`k2,Delta4` shape certificate can replace repeated q-only recursion.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_5.md
