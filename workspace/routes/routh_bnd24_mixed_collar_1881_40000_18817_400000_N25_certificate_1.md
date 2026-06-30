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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_summary_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role packet `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md` for replay format and overlap convention.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-164 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md`

No subagents were spawned. Final filesystem state: no `STATUS.md`,
`proof.tex`, problem file, log, sketch artifact, verifier artifact, or
unrelated route artifact is edited by this packet.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N25 closed box:
  h1 in [H,G], h2 in [G,E], h3,h4 in [H,E], h5 in [0,H]
raw ownership:
  h2 > G, h5 < H, h1 in (H,G), h3,h4 > H
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = 1881/40000 + (7/400000) x2
h3 = 23/1000 + (9617/400000) x3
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

This is a fixed exact-order-five real numerator. The fixed selector passed,
so no adaptive selector, WSPR selector, sampled-frequency evidence, pairwise
segment evidence, or subdivision is used.

Boundary cases included: all closed height-box faces, the lower high face
`h2=G`, the upper shell face `h2=E`, the threshold faces `h1=H`, `h1=G`,
`h3=H`, `h4=H`, `h5=H`, the zero face `h5=0`, `t=0`, and compactified
infinity.

## Exhaustiveness
- Argument:
  - This packet certifies the single rank-164 cell `N25` only.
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
  - NONE inside the declared closed `N25` box and overlap convention.
  - Other active and future mixed cells in the shell
    `[1881/40000,18817/400000]`, higher shells, non-`BND_(2,4)` leaves, the
    full 46-leaf atlas, final assembly, and the original fifth-order target
    remain open.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- No script, table, route, proof, status, or log file was written by the
  replay.

Representative checks:
- The selected-leaf ledger certifies the whole closed cell as selected
  `BND_(2,4)`.
- The four-vertex Hurwitz ledger has strict positive lower bounds for
  `Delta1,...,Delta5`.
- The fixed-selector all-frequency ledger has strict positive compactified
  Bernstein lower bounds on every accepted vertex and every frequency slab.

Reproducibility notes:
- The exact frequency compactification is
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)`.
- Since the fixed selector passed, there is no fixed-selector failing vertex,
  frequency slab, or Bernstein coefficient to record.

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
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[51300463839/800000000, 12950530959/200000000]` |
| `S_13` | `[2301617728537/3200000000, 58169316206643703/80000000000000]` |
| `S_14` | `[229863791040886210360671/128000000000000000000, 59169216560456679/32000000000000]` |
| `S_15` | `[63668001927368342024228317/128000000000000000000000, 176859705691535319431/320000000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[14455560959/200000000, 58128159839/800000000]` |
| `S_23` | `[209088008323853439/3200000000000000, 1406596361119/20000000000]` |
| `S_24` | `[-53865710372413307481137/1280000000000000000000, -436918183352177/80000000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(7/200, 37627/800000, 28017/800000, 28017/800000, 0),
S_24(k2) = -953408028522442825429/51200000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N25` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 54262843839/1600000000, 482044070443/1280000000, 278121297574265077760671/256000000000000000000, 203905891635228126218563817/256000000000000000000000` |
| `k2` | `6273/1000, 15710160959/400000000, 335419215368453439/6400000000000000, 13403517117277380318863/2560000000000000000000, 17062677290294105145912599/2560000000000000000000000` |
| `k3` | `6273/1000, 2849219513/40000000, 6275821033786979/16000000000000, 885548255306379393358863/2560000000000000000000, 1127302929005020967745832599/2560000000000000000000000` |
| `k4` | `148119/40000, 240817164777/16000000000, 67284822246719303/640000000000000, 76120589666258304879/128000000000000000, 2774193387162050097696361/6400000000000000000000` |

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
| `k1` | `1920549/4000000, 7796149/6400000, 100085823/65536000, 29175129/16384000, 5085632611/2621440000, 6633535503/3355443200, 634641/320000, 28461949/25600000, 7602241/16000000` |
| `k2` | `19565047/25600000, 2394390257/5242880000, 33480667/163840000, 1200903373/26214400000, 1652868541/167772160000, 92393752921/26843545600000, 593898497/209715200000, 15539/3200000, 5646149/6400000` |
| `k3` | `20849473/128000000, 4200013/25600000, 1212092547/5242880000, 13447913/32768000, 17497173979/26214400000, 136407015211/167772160000, 23830851490927/26843545600000, 3081183/3200000, 1` |
| `k4` | `727/1000, 183783271/104857600, 32249049/20480000, 2160003469/1638400000, 307691607/262144000, 922450665227/838860800000, 1640383/1600000, 1407851/5120000, 35045907/128000000` |

Global strict compactified lower bound:
```text
593898497/209715200000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient multi-index: (2,1,1,1,1,1)
value: 593898497/209715200000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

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
- The lower shared high face `h2=G=1881/40000` belongs first to the prior
  mixed-shell closure through `[47/1000,1881/40000]` or adjacent lower-priority
  coverage. This packet certifies the face but does not claim new raw
  ownership there.
- The threshold faces `h1=H`, `h1=G`, `h3=H`, `h4=H`, and `h5=H` belong to
  adjacent mixed cells or all-large/lower-priority coverage under the
  deterministic first-high / first-low convention. This packet certifies
  those faces but does not claim them as new raw interiors.
- The raw owned part is `h2>1881/40000`, `h5<23/1000`,
  `23/1000<h1<1881/40000`, and `h3,h4>23/1000` inside the displayed closed
  box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h2=E`, `h3=E`, `h4=E`, or the `h5=0` boundary is harmless under
  the stated priority convention.

Checksum:
```text
rank_164_cell: N25 only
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N25_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,1881/40000],
h2 in [1881/40000,18817/400000],
h3,h4 in [23/1000,18817/400000],
h5 in [0,23/1000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 164 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha
shells, off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and
final assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N25` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md
