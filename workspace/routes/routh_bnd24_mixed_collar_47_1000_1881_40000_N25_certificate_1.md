PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no `memory.md` was present in `/home/gdk/guodk/RSPR/workspace`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-143 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 47/1000
E = 1881/40000
cell N25 closed box:
  h1 in [H,G], h2 in [G,E], h3,h4 in [H,E], h5 in [0,H]
raw ownership:
  h2 > G, h5 < H, h1 in (H,G), h3,h4 > H
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = 47/1000 + x2/40000
h3 = 23/1000 + (961/40000) x3
h4 = 23/1000 + (961/40000) x4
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
This is a fixed exact-order-five numerator. The fixed selector passed, so no
adaptive selector, WSPR selector, sampled-frequency evidence, pairwise segment
evidence, or subdivision is used.

Boundary cases included: all closed height-box faces, `t=0`, and compactified
infinity.

## Exhaustiveness
This packet certifies the single rank-143 cell `N25` only. The selected-leaf
ledger below has strictly positive lower bounds for all earlier priority tests
and a strictly negative upper bound for `S_24`; hence the whole closed cell is
in the selected `BND_(2,4)` leaf under the stated convention.

Missing cases:
- NONE inside the declared closed `N25` box and overlap convention.
- Other mixed cells in the shell `[47/1000,1881/40000]`, higher shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the rank-136 `N12` selected-leaf, Hurwitz,
  and fixed-selector all-frequency ledgers exactly before applying the same
  code path to `N25`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N25` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[4007877/62500, 1295050487/20000000]` |
| `S_13` | `[719259513/1000000, 581690895227007/800000000000]` |
| `S_14` | `[1436666670809741031/800000000000000, 14792256238048719/8000000000000]` |
| `S_15` | `[397929444382246501237/800000000000000000, 1768591352737399319/3200000000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[1445560487/20000000, 18165033/250000]` |
| `S_23` | `[52276298373657/800000000000, 8791500799/125000000]` |
| `S_24` | `[-1345744212623742823/32000000000000000, -1363328859621/250000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(7/200, 1881/40000, 2801/80000, 2801/80000, 0),
S_24(k2) = -476468952092230283/25600000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N25` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 8478629/250000, 376599027/1000000, 1738277576266721031/1600000000000000, 1274426017911423816737/1600000000000000000` |
| `k2` | `6273/1000, 1571020487/40000000, 83859025233657/1600000000000, 336070884049397177/64000000000000000, 427818235394882606321/64000000000000000000` |
| `k3` | `6273/1000, 71230331/1000000, 3922387623261/10000000000, 22139324338635239177/64000000000000000, 28183359883082659472321/64000000000000000000` |
| `k4` | `3703/1000, 602053657/40000000, 2102695437241/20000000000, 95152509179705727/160000000000000, 693561278674655025233/1600000000000000000` |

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
| `k1` | `192057/400000, 779617/640000, 1000859/655360, 364689/204800, 63570347/32768000, 414595443/209715200, 7933/4000, 2846197/2560000, 380119/800000` |
| `k2` | `1956511/2560000, 47888281/104857600, 3348181/16384000, 120114019/2621440000, 165447091/16777216000, 9265327063/2684354560000, 59593071/20971520000, 1557/320000, 564617/640000` |
| `k3` | `2085039/12800000, 420019/2560000, 4848501/20971520, 1344809/3276800, 1749728467/2621440000, 13640756851/16777216000, 2383092567991/2684354560000, 308119/320000, 1` |
| `k4` | `727/1000, 11486451/6553600, 3224907/2048000, 3375013/2560000, 246154071/209715200, 184490817637/167772160000, 164039/160000, 140789/512000, 3504701/12800000` |

Global strict compactified lower bound:
```text
59593071/20971520000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N25` box:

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
- The lower shared face `h2=G=47/1000` belongs first to prior mixed/all-large
  packets. This packet certifies the face but does not claim new raw ownership
  there.
- The threshold faces `h1=H`, `h1=G`, `h3=H`, `h4=H`, and `h5=H` belong to
  adjacent mixed cells or all-large/lower-priority coverage under the
  deterministic first-high / first-low convention. This packet certifies
  those faces but does not claim them as new raw interiors.
- The raw owned part is `h2>47/1000`, `h5<23/1000`,
  `23/1000<h1<47/1000`, and `h3,h4>23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h2=E`, `h3=E`, `h4=E`, or the `h5=0` boundary is harmless under
  the stated priority convention.

Checksum:
```text
rank_143_cell: N25 only
newly_certified_cells: N25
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
Computation result:
```text
BND24_MIXED_COLLAR_47_1000_1881_40000_N25_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,47/1000],
h2 in [47/1000,1881/40000],
h3,h4 in [23/1000,1881/40000],
h5 in [0,23/1000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 143 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N25` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md
