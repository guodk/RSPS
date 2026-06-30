PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_summary_1.md`
- Same-shell completed packets through `N32`:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N31_certificate_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`.
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`.
- Prior same-role format packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N35_certificate_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-168 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N35_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N35 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [H,E], h5 in [0,H]
raw ownership:
  h3 > G, h5 < H, h1,h2 in (H,G), h4 > H
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = 23/1000 + (961/40000) x2
h3 = 1881/40000 + (7/400000) x3
h4 = 23/1000 + (9617/400000) x4
h5 = (23/1000) x5
0 <= x1,x2,x3,x4,x5 <= 1.
```

Endpoints and accepted Kharitonov vertices:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
```

Selected `BND_(2,4)` convention:
```text
Delta_0=1,
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
S_11,...,S_15,S_21,S_22,S_23 > 0,  S_24 <= 0.
```

Primary selector tested first and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

This is a fixed exact-order-five real numerator. The fixed selector passed, so
there is no exact failing vertex, frequency slab, or Bernstein coefficient to
record. No adaptive selector, WSPR selector, sampled-frequency evidence,
edge-only evidence, obstruction evidence, or subdivision is used.

- Constraints:
  - Selected-leaf placement is checked on the full closed height box by exact
    tensor-Bernstein ranges for `S_11,...,S_15,S_21,S_22,S_23,S_24`.
  - Hurwitz stability is checked for all four accepted Kharitonov vertices by
    exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`.
  - Strict all-frequency positivity is checked for the same fixed numerator on
    all four accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
- Boundary cases:
  - All faces of the closed height box are included.
  - The overlap faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=G`, `h4=H`, and
    `h5=H` are certified but not newly owned raw interiors.
  - The lower face `h5=0`, upper shell faces `h3=E`, `h4=E`, the endpoint
    `t=0`, and compactified infinity are included in the ledgers below.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-168 cell `N35` only.
  - Certification is on the full closed ambient `N35` box displayed above.
  - The selected-leaf ledger has strictly positive lower bounds for all
    earlier priority tests and a strictly negative upper bound for `S_24`.
    Hence the whole closed cell lies in the selected `BND_(2,4)` leaf under
    the stated convention.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Positivity on each height/frequency slab is certified by exact
    tensor-Bernstein coefficients on the unit height box and the stated
    compactified frequency interval.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N35` box and overlap convention.
  - Other active deterministic mixed cells in the shell
    `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
    non-`BND_(2,4)` leaves, global atlas assembly, and the original
    fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run as `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - The replay sanity check reproduced the completed current-shell
    `N32` selected-leaf, Hurwitz, and fixed-selector all-frequency ledgers
    exactly before applying the same code path to this `N35` box.
  - No script, table, route, proof, status, or log file was written by the
    replay.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The selected-leaf ledger puts the full closed cell in `BND_(2,4)`.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Bernstein coefficient bounds are exact rational lower and upper bounds.
  - Numerical roots, floating SDP, sampled plots, or solver status are not
    used as evidence.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N35` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[1278953037/20000000, 1294089487/20000000]` |
| `S_13` | `[2298124526211/3200000000, 5816919048852699/8000000000000]` |
| `S_14` | `[229798148020155582160671/128000000000000000000, 14792278371086888543/8000000000000000]` |
| `S_15` | `[63632619314986784600672317/128000000000000000000000, 17685938774832258233/32000000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[1446521487/20000000, 1459255437/20000000]` |
| `S_23` | `[10454645600697/160000000000, 708724695297/10000000000]` |
| `S_24` | `[-2692922496056555437/64000000000000000, -69452094360419/10000000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.
An owned strict raw-interior selected witness is
```text
h=(2801/80000, 2801/80000, 18817/400000, 28017/800000, 0),
S_24(k2) = -39667469543221207278111/2048000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N35` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 1353012537/40000000, 2406365585171/6400000000, 277978559212654449560671/256000000000000000000, 203792573753283666981007817/256000000000000000000000` |
| `k2` | `6273/1000, 1571981487/40000000, 16771223584597/320000000000, 670591441662844563/128000000000000000, 853662905236801128699/128000000000000000000` |
| `k3` | `6273/1000, 17775951/250000, 312892470515269/800000000000, 8855490565123002443/25600000000000000, 11273039489401582109939/25600000000000000000` |
| `k4` | `148119/40000, 24081820161/1600000000, 67324214529932873/640000000000000, 38093564537590889583/64000000000000000, 347074126604747292181/800000000000000000` |

All entries are strictly positive, so all four accepted vertices are Hurwitz
throughout the closed cell.

### All-Frequency `SPR5` Ledger
For fixed `b=(s+1)^5`, the audited quintic formula is
```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

The table lists exact compactified tensor-Bernstein lower bounds for
`hat F_i` on the nine frequency slabs in the order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `1920549/4000000, 31271107/25600000, 1605792231/1048576000, 5847711/3276800, 5091323653/2621440000, 33186399717/16777216000, 634641/320000, 28375459/25600000, 15204489/32000000` |
| `k2` | `19536217/25600000, 2391747507/5242880000, 3348073/16384000, 120093733/2621440000, 826581533/83886080000, 9244680877/2684354560000, 1485827627/524288000000, 7773/1600000, 22613489/25600000` |
| `k3` | `10424803/64000000, 2100017/12800000, 151511809/655360000, 2686123/6553600, 17450555869/26214400000, 136002674461/167772160000, 23758013389657/26843545600000, 3071573/3200000, 1` |
| `k4` | `727/1000, 920861419/524288000, 51742641/32768000, 34663617991/26214400000, 7900579431/6710886400, 29606393244403/26843545600000, 3290383/3200000, 3519659/12800000, 17523069/64000000` |

Global strict compactified lower bound:
```text
1485827627/524288000000 > 0.
```

Thus `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout
the closed cell. Since the fixed selector passed, there is no fixed-selector
failing vertex, frequency slab, or Bernstein coefficient to record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N35`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[727/1000, 3/4]` | `F_i(0) >= 727/1000 > 0` |
| `k2,k3` | `[5/4, 1273/1000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h3=G=1881/40000` belongs first to the prior
  `[47/1000,1881/40000]` mixed-shell closure or all-large overlap coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The low-threshold face `h5=H=23/1000` is not raw `N35` ownership. It belongs
  to adjacent first-low cells, all-large coverage, or lower-priority coverage
  under the deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H`, `h1=G`, `h2=H`, and `h2=G` are certified
  faces only. They are assigned by adjacent-cell and prior-shell priority
  conventions, not claimed as new raw interior by this packet.
- The face `h4=H` is certified but not raw `N35` ownership; the raw owned part
  has `h4>H`.
- The raw owned part is
  `h3>1881/40000`, `h5<23/1000`,
  `23/1000<h1,h2<1881/40000`, and `h4>23/1000`
  inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, `h4=E`, `h5=0`, or threshold faces is harmless under the
  stated priority convention.

Checksum:
```text
rank_168_cell: N35 only
newly_certified_cells: N35
selected_BND24_whole_closed_cell: yes
selector: (s+1)^5
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:
  ```text
  BND24_MIXED_COLLAR_1881_40000_18817_400000_N35_FIXED_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported: for the single local cell
  ```text
  r=1/4,
  h1,h2 in [23/1000,1881/40000],
  h3 in [1881/40000,18817/400000],
  h4 in [23/1000,18817/400000],
  h5 in [0,23/1000],
  ```
  the selected `BND_(2,4)` condition holds throughout the full closed cell.
  On that closed cell, all four accepted Kharitonov vertices are Hurwitz and
  the same fixed exact `P^5` numerator `(s+1)^5` satisfies strict
  all-frequency `F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b`
  Kharitonov bridge packet supports the local interval-family step for this
  supplied numerator.
- Remaining proof obligations:
  - Other active deterministic mixed cells in the shell
    `[1881/40000,18817/400000]` remain open unless separately certified.
  - Higher mixed-below-alpha shells, non-`BND_(2,4)` leaves, global atlas
    assembly, and the final bridge to the original fifth-order interval-family
    target remain open.
- Local/non-terminal status:
  - This is a local certificate for rank 168 only.
  - It is not a proof of the original fifth-order target, not a full
    mixed-shell batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf
    atlas cover, not a counterexample, not an obstruction, and not branch
    exhaustion.

## Recommendation
PASS_AUDIT for the declared local `N35` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and the
original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N35_certificate_1.md
