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
- Same-shell completed packets through `N43`:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N34_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N43_certificate_1.md`
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role replay sanity packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N54_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-176 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N54_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N54 closed box:
  h1,h2,h3 in [H,G], h4 in [0,H], h5 in [G,E]
raw ownership:
  h5 > G, h4 < H, h1,h2,h3 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = 23/1000 + (961/40000) x2
h3 = 23/1000 + (961/40000) x3
h4 = (23/1000) x4
h5 = 1881/40000 + (7/400000) x5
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
so there is no fixed-selector failing vertex, frequency slab, or Bernstein
coefficient to record. The adaptive selectors from the all-large context were
read but not used, and no subdivision was used.

Boundary cases included: every closed height-box face, the threshold faces
`h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, `h3=G`, `h4=H`, `h5=G`, the upper
face `h5=E`, the zero face `h4=0`, the frequency endpoint `t=0`, and
compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N54` box.
- The selected-leaf ledger below has strictly positive lower bounds for all
  earlier priority tests and a strictly negative upper bound for `S_24`.
  Hence the whole closed cell is in the selected `BND_(2,4)` leaf under the
  stated convention.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. The replay checks all tensor-Bernstein coefficients over the full
  height box and each declared compactified-frequency slab.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N54` box and overlap
convention. Other active same-shell cells, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the prior
  `routh_bnd24_mixed_collar_47_1000_1881_40000_N54_certificate_1.md`
  selected-leaf range
  `S_24 in [-891293545261593/20000000000000,-5509651218599/500000000000]`
  and global all-frequency lower bound `417017193/167772160000` exactly
  before applying the same code path to this `N54` box.
- No script, table, route, proof, status, or log file was written by the
  replay.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N54` box.
The first eight priority tests have strictly positive lower bounds, and
`S_24` has a strictly negative upper bound.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[1278953737/20000000, 1295050487/20000000]` |
| `S_13` | `[57304600143199/80000000000, 580876523812247/800000000000]` |
| `S_14` | `[738092533349981621/400000000000000, 602889199970218489399/320000000000000000]` |
| `S_15` | `[1442225167421321494466091/3200000000000000000000, 588166549144610202971433/1280000000000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[1445560487/20000000, 1459254737/20000000]` |
| `S_23` | `[2170931206792721/32000000000000, 74544570539/1000000000]` |
| `S_24` | `[-570875818192754121897/12800000000000000000, -220608156623377/20000000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(7/200, 7/200, 7/200, 23/2000, 37627/800000),
S_24(k2) = -88706519730861/3200000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N54` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 1353013237/40000000, 60012548617199/160000000000, 888250081433229871/800000000000000, 4995247764322942509866091/6400000000000000000000` |
| `k2` | `6273/1000, 1571020487/40000000, 3434246243572721/64000000000000, 115974841055390078103/25600000000000000000, 60169719111834314151164151/10240000000000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 3905066276919/10000000000, 8487095411406365518103/25600000000000000000, 4403249380059616339005644151/10240000000000000000000000` |
| `k4` | `148119/40000, 24081848161/1600000000, 3371967642679/32000000000, 1529219631060227518079/2560000000000000000, 4299914134863151118286620249/10240000000000000000000000` |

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
| `k1` | `768221/1600000, 198619/160000, 2026955817/1310720000, 5877561/3276800, 5101286491/2621440000, 166073002263/83886080000, 634641/320000, 28338263/25600000, 3041863/6400000` |
| `k2` | `19193821/25600000, 11687783687/26214400000, 6484677/32768000, 1127788903/26214400000, 7206272259/838860800000, 76445401051/26843545600000, 4150212663/1677721600000, 15553/3200000, 35363/40000` |
| `k3` | `4026991/25600000, 4022983/25600000, 5846439937/26214400000, 2632539/6553600, 17260045813/26214400000, 674467386009/838860800000, 23590188880321/26843545600000, 3052763/3200000, 1` |
| `k4` | `281183/400000, 4638046009/2621440000, 6512199/4096000, 1090019/819200, 12418361361/10485760000, 74448143431/67108864000, 8273/8000, 7058573/25600000, 7013101/25600000` |

Global strict compactified lower bound:
```text
4150212663/1677721600000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein multi-index (x1,x2,x3,x4,x5,v): (1,1,1,1,1,1)
value: 4150212663/1677721600000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed
`N54` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 28119/40000]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[51881/40000, 518817/400000]` | `F_i(0) >= 51881/40000 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h5=G=1881/40000` belongs first to the prior
  `[47/1000,1881/40000]` mixed-shell closure or all-large overlap coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The low-threshold face `h4=H=23/1000` is not raw `N54` ownership. It belongs
  to adjacent deterministic mixed cells or all-large/lower-priority coverage
  under the first-high / first-low convention.
- The mid-coordinate threshold faces `h1=H`, `h1=G`, `h2=H`, `h2=G`,
  `h3=H`, and `h3=G` are certified faces only. They are assigned by adjacent
  cell and prior-shell priority conventions, not claimed as new raw interior
  by this packet.
- The raw owned part is `h5>1881/40000`, `h4<23/1000`, and
  `23/1000<h1,h2,h3<1881/40000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E`, the `h4=0` boundary, or threshold faces is harmless under
  the stated priority convention.

Checksum:
```text
rank_176_cell: N54 only
newly_certified_cells: N54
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
Computation result:
```text
BND24_MIXED_COLLAR_1881_40000_18817_400000_N54_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2,h3 in [23/1000,1881/40000],
h4 in [0,23/1000],
h5 in [1881/40000,18817/400000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 176 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: other active or future deterministic mixed cells
in the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N54` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N54_certificate_1.md
