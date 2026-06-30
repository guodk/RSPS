# Computation Audit

Classification: `restartable-local-computation-refinement`.

This packet records a local refinement of the remaining qbit `0001` upper
top-corner residual from
`research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md`.
It is local first-SD14 transition-band evidence only. It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Inputs Read

- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `tools/rspr_bernstein.py`

No network query was used. Exact checks used standard-library `Fraction`
arithmetic and tensor-Bernstein conversion through
`tools/rspr_bernstein.py`.

## Finite Universe

The alpha isolating interval is

```text
I_alpha_new_ref =
[23522739980647/500000000000000,
 9409095992259/200000000000000].
```

The refined parent is the remaining `0001 HHHH` top-corner box

```text
R1:
q1 in [675/131072,169/32768],
q2 in [195/131072,49/32768],
q3 in [131/131072,33/32768],
q5 in [135/131072,17/16384],
h4 in [252223/40000000,252224/40000000].
```

The accepted vertices, Hurwitz rows, and compactified direct-`P^5` frequency
row are the same as in the input packet. Frequency certificates use
`hat F(u)=(1-u)^5 F(u/(1-u))` with `0<=u<=1`, variable order
`(alpha,q1,q2,q3,q5,h4,u)`, and degree vector `(1,1,1,1,1,1,5)`.

Selectors used in this refinement are

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100,
b_dir1(s)=s^5+7519s^4+10009s^3+10011s^2+7299s+9/100,
b_dir2(s)=s^5+7518s^4+10008s^3+10012s^2+7300s+9/100,
b_dir3(s)=s^5+7517s^4+10007s^3+10013s^2+7301s+9/100.
```

## Refined Coverage Pattern

Inside `R1`, split all four q coordinates at their midpoints. The 16 children
are indexed by `(q1,q2,q3,q5)` with `0` the lower half and `1` the upper half.

At the first q-tail refinement level, all children except `(1,1,1,1)` pass
with `b_dir1`. The remaining child is

```text
R1^1:
q1 in [1351/262144,169/32768],
q2 in [391/262144,49/32768],
q3 in [263/262144,33/32768],
q5 in [271/262144,17/16384],
h4 in [252223/40000000,252224/40000000].
```

At the second q-tail refinement level, split all four q coordinates of `R1^1`.
All children except `(1,1,1,1)` pass. Most pass with `b_dir2`; the child
`(1,1,1,0)` passes with `b_dir1`. The remaining child is

```text
R1^2:
q1 in [2703/524288,169/32768],
q2 in [783/524288,49/32768],
q3 in [1055/1048576,33/32768],
q5 in [1087/1048576,17/16384],
h4 in [252223/40000000,252224/40000000].
```

For `R1^2`, an h4 split gives

```text
R1^2_hL:
h4 in [252223/40000000,504447/80000000],
```

which passes with `b_7299`. The deciding frequency row is

```text
k2, slab [32203/65536,8051/16384], depth 16,
idx (1,1,1,1,1,1,1),
lower =
288880666002494983479368836820776644557
/495176015714152109959649689600000000000000000.
```

The high h4 half

```text
R1^2_hH:
h4 in [504447/80000000,252224/40000000]
```

does not pass with `b_7299,b_dir1,b_dir2,b_dir3` as a whole. The least
negative recorded row among these trials is still the `b_7299` row from the
input packet:

```text
k2, slab [32203/65536,128813/262144], depth 18,
idx (1,1,1,1,1,1,5),
value =
-43403146285956483992372971831876573447467
/507060240091291760598681282150400000000000000000.
```

Next, split all four q coordinates of `R1^2` over the full h4 unit. All
children except `(1,1,1,1)` pass. The pass selectors are:

```text
children with at least one lower q-coordinate: b_dir3, except
  (0,1,1,0), (0,1,1,1), and (1,1,0,1), which pass with b_dir2,
  (1,1,1,0), which passes with b_dir1.
```

The remaining child is

```text
R1^3:
q1 in [5407/1048576,169/32768],
q2 in [1567/1048576,49/32768],
q3 in [2111/2097152,33/32768],
q5 in [2175/2097152,17/16384],
h4 in [252223/40000000,252224/40000000].
```

For `R1^3`, an h4 split gives a new lower-half pass:

```text
R1^3_hL:
q1 in [5407/1048576,169/32768],
q2 in [1567/1048576,49/32768],
q3 in [2111/2097152,33/32768],
q5 in [2175/2097152,17/16384],
h4 in [252223/40000000,1008895/160000000],
selector b_7299.
```

The deciding rows are

```text
Hurwitz: k2,Delta4, idx (4,2,2,2,2,2),
lower =
1398761736239761150831314388249919726423871733129069112654308249293207
/922337203685477580800000000000000000000000000000000000000000000000000000000.

Frequency: k2, slab [32203/65536,8051/16384], depth 16,
idx (1,1,1,1,1,1,1),
lower =
47596483805674599996102637268776644557
/495176015714152109959649689600000000000000000.
```

The remaining high h4 half is

```text
R1^3_hH:
q1 in [5407/1048576,169/32768],
q2 in [1567/1048576,49/32768],
q3 in [2111/2097152,33/32768],
q5 in [2175/2097152,17/16384],
h4 in [1008895/160000000,252224/40000000].
```

This high half still does not pass with `b_7299,b_dir2,b_dir3,b_dir4`, where

```text
b_dir4(s)=s^5+7516s^4+10006s^3+10014s^2+7302s+9/100.
```

The least negative whole-box frequency row remains

```text
b_7299:
k2, slab [32203/65536,128813/262144], depth 18,
idx (1,1,1,1,1,1,5),
value =
-43403146285956483992372971831876573447467
/507060240091291760598681282150400000000000000000.
```

Finally, split all four q coordinates of `R1^3_hH`. All children except
`(1,1,1,1)` pass with `b_7299`. The smallest frequency margins among the
new children are:

```text
(1,1,1,0):
k2, slab [4025/8192,8051/16384], depth 14,
lower =
2438031509362293226460126651041305150633
/247588007857076054979824844800000000000000000.

(0,1,1,1):
k2, slab [503/1024,2013/4096], depth 12,
lower =
136004464240564593868873763820856881
/3022314549036572936765440000000000000000.
```

## Remaining Local Residual

After this refinement, the remaining top-corner residual is

```text
R1_final:
alpha in I_alpha_new_ref,
q1 in [10815/2097152,169/32768],
q2 in [3135/2097152,49/32768],
q3 in [4223/4194304,33/32768],
q5 in [4351/4194304,17/16384],
h4 in [1008895/160000000,252224/40000000].
```

This is the upper q-tail child after four consecutive all-coordinate upper
q splits, together with the upper h4 half of the third tail refinement.

The local Hurwitz-positive gate still passes on the larger parent tested above.
No Hurwitz-empty certificate is promoted for `R1_final` in this packet.

Recommended next action:

```text
1. Try one more h4 split of R1_final before q splitting.  The previous two
   h4 lower halves passed with b_7299.
2. If the h4 upper half still fails, split q3 then q2 first, because tail-lower
   diagnostics elsewhere identify q3/q2 as load-bearing high-tail coordinates.
3. If fixed selectors keep failing, search a two-parameter selector family
   near b_7299 with b3 down and b2 up, but keep each promoted child backed by
   exact Bernstein rows.
```

## Conclusion Mapping

```text
OUTPUT_STATUS = PARTIAL_LOCAL_REFINEMENT
NEW_POSITIVE_PATTERN =
  R1 first q refinement: 15/16 children pass,
  R1^1 second q refinement: 15/16 children pass,
  R1^2 lower h4 half passes,
  R1^2 q refinement: 15/16 children pass,
  R1^3 lower h4 half passes,
  R1^3_hH q refinement: 15/16 children pass.
NEW_EMPTY_BOXES = 0
REMAINING_LOCAL_RESIDUAL = R1_final
GLOBAL_PROOF_CLAIM = 0
TARGET_COUNTEREXAMPLE_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_0001_top_tail_refinement_1.md
