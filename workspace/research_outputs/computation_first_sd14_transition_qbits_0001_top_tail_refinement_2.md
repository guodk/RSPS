# Computation Audit

Classification: `restartable-local-computation-refinement`.

This packet closes the remaining `R1_final` top-corner residual from
`research_outputs/computation_first_sd14_transition_qbits_0001_top_tail_refinement_1.md`.
Together with
`research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md`
and the first refinement packet, it locally closes qbit `0001` on

```text
h4 in [252223/40000000,252224/40000000].
```

This is local first-SD14 transition-band evidence only. It is not a global
proof, not a counterexample, and not branch exhaustion.

## Inputs Read

- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_top_tail_refinement_1.md`
- `tools/rspr_bernstein.py`
- `routes/computation_spr5_encoding_1.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`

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

The parent residual from the first refinement packet is

```text
R1_final:
q1 in [10815/2097152,169/32768],
q2 in [3135/2097152,49/32768],
q3 in [4223/4194304,33/32768],
q5 in [4351/4194304,17/16384],
h4 in [1008895/160000000,252224/40000000].
```

Frequency certificates use `hat F(u)=(1-u)^5 F(u/(1-u))` with degree vector
`(1,1,1,1,1,1,5)` in variable order
`(alpha,q1,q2,q3,q5,h4,u)`.

## h4 Prefix Closure

The prefix

```text
R1_final_h_prefix:
q1 in [10815/2097152,169/32768],
q2 in [3135/2097152,49/32768],
q3 in [4223/4194304,33/32768],
q5 in [4351/4194304,17/16384],
h4 in [1008895/160000000,258277331/40960000000]
```

passes with

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

The deciding rows at the promoted upper endpoint are

```text
Hurwitz: k2,Delta4, idx (4,2,2,2,2,2),
lower =
504318741660682950472558747144372960321219478710702316143701449293207
/922337203685477580800000000000000000000000000000000000000000000000000000000.

Frequency: k2, slab [32203/65536,128813/262144], depth 18,
idx (1,1,1,1,1,1,1),
lower =
28006488289713819510312267883426552533
/507060240091291760598681282150400000000000000000.
```

The next tested dyadic upper endpoint

```text
8071167/1280000000
```

was not promoted with `b_7299`; its compactified-frequency blocker was
negative on the same `k2` slab. This is only a fixed-selector barrier.

## Remaining h4 Suffix q Split

For the suffix

```text
h4 in [258277331/40960000000,252224/40000000],
```

split all four q coordinates of `R1_final` once. The child labels are
`(q1,q2,q3,q5)`, with `0` the lower half and `1` the upper half.

All 15 children except `(1,1,1,1)` pass with `b_7299`. The smallest frequency
rows among those children include

```text
(1,1,1,0):
k2, slab [4025/8192,8051/16384], depth 14,
lower =
1130767657595839445747116838523485088681
/495176015714152109959649689600000000000000000.

(0,1,1,1):
k2, slab [4025/8192,2013/4096], depth 13,
lower =
166434113112132556929831679228459252433
/3868562622766813359059763200000000000000000.
```

The remaining upper child is

```text
R1_terminal:
q1 in [21631/4194304,169/32768],
q2 in [6271/4194304,49/32768],
q3 in [8447/8388608,33/32768],
q5 in [8703/8388608,17/16384],
h4 in [258277331/40960000000,252224/40000000].
```

The selector `b_7299` fails on this box with the local row

```text
k2, slab [257625/524288,515251/1048576], depth 20,
idx (1,1,1,1,1,1,5),
value =
-39506920687681758902603408223833045207719
/664613997892457936451903530140172288000000000000.
```

This failure is not terminal and not an obstruction. A nearby selector closes
the box.

## Terminal Top-Child Closure

The terminal child `R1_terminal` passes with

```text
b_top(s)=s^5+7517s^4+10010s^3+10012s^2+7295s+9/100.
```

The exact certificate rows are

```text
Hurwitz: k2,Delta4, idx (4,2,2,2,2,2),
lower =
313560756782159140234467082493944662423628690678777836812055449293207
/922337203685477580800000000000000000000000000000000000000000000000000000000.

Frequency: k2, slab [32203/65536,64407/131072], depth 17,
idx (1,1,1,1,1,1,3),
lower =
197523603796572384731346981972958183489
/3169126500570573503741758013440000000000000000.

Frequency subdivision stats:
total checks = 54,
accepted terminal slabs = 29,
splits = 25,
maximum depth = 17.
```

Several neighboring selectors also passed this final child, including

```text
s^5+7516s^4+10011s^3+10011s^2+7296s+9/100,
s^5+7516s^4+10009s^3+10009s^2+7296s+11/100,
s^5+7516s^4+10009s^3+10009s^2+7296s+9/100,
s^5+7517s^4+10010s^3+10012s^2+7295s+11/100.
```

The promoted terminal certificate uses `b_top` above because it has the
largest recorded exact frequency lower bound among these tested candidates.

## Local Closure Consequence

The local strip

```text
qbit = 0001,
h4 in [252223/40000000,252224/40000000],
alpha in I_alpha_new_ref
```

is now covered as follows:

```text
1. The first-level split from
   computation_first_sd14_transition_qbits_000x_remaining_h4_splits_1.md
   covers the 15 non-HHHH q-subcells.
2. computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md
   covers most of HHHH and isolates R1.
3. computation_first_sd14_transition_qbits_0001_top_tail_refinement_1.md
   recursively reduces R1 to R1_final.
4. This packet covers R1_final by a h4 prefix, 15 q-suffix children, and the
   terminal top-child selector `b_top`.
```

This is still only local computation evidence. It must be included in a later
overlap/checksum ledger before proof-level use.

## Remaining 000x Obligations

This packet closes only `R1_final`. The remaining 000x obligations are now:

```text
R2a-R2e:
  qbit 0001 on [252224/40000000,252225/40000000] outside the known depth-15
  Hurwitz-empty collar.

R3:
  qbit 0000 beyond h4 numerator 252883.
```

## Conclusion Mapping

```text
OUTPUT_STATUS = LOCAL_R1_FINAL_CLOSED
NEW_POSITIVE_BOXES =
  R1_final_h_prefix,
  15 q-split suffix children,
  R1_terminal
NEW_EMPTY_BOXES = 0
LOCAL_0001_STRIP_[252223,252224]_STATUS = closed_by_local_certificates
GLOBAL_PROOF_CLAIM = 0
TARGET_COUNTEREXAMPLE_CLAIM = 0
LOCAL_ONLY = 1
```

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_0001_top_tail_refinement_2.md
