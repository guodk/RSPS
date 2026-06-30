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
- Prior same-shell packets through `N43`:
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N34_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N35_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N41_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N42_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N43_certificate_1.md`
- All-large adaptive context:
  `routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`,
  `routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-155 `N54` dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N54_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 47/1000
E = 1881/40000
cell N54 closed box:
  h1,h2,h3 in [H,G], h4 in [0,H], h5 in [G,E]
raw ownership:
  h5 > G, h4 < H, h1,h2,h3 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = 23/1000 + (3/125) x2
h3 = 23/1000 + (3/125) x3
h4 = (23/1000) x4
h5 = 47/1000 + x5/40000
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
coefficient to record. The adaptive selector
`s^5+255s^4+1000s^3+1000s^2+326s+8` was read from the all-large context but
was not used, and no subdivision was used.

Boundary cases included: every closed height-box face, the threshold faces
`h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=H`, `h3=G`, `h4=H`, `h5=G`, the
frequency endpoint `t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N54` box.
- The selected-leaf ledger below has strictly positive lower bounds for all
  earlier priority tests and a strictly negative upper bound for `S_24`.
  Hence the whole closed cell is in the selected `BND_(2,4)` leaf under the
  stated convention.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial is affine in the
  height variables, and the replay checks all tensor-Bernstein coefficients
  over the full height box and the listed frequency slabs.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N54` box and overlap
convention. Other active or future mixed cells in the shell
`[47/1000,1881/40000]`, higher shells, non-`BND_(2,4)` leaves, the full
46-leaf atlas, final assembly, and the original fifth-order target remain
open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the rank-150 `N43` selected-leaf, Hurwitz,
  and fixed-selector all-frequency ledgers exactly before applying the same
  code path to `N54`.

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
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[31974169/500000, 32376169/500000]` |
| `S_13` | `[179078451531/250000000, 18152312193/25000000]` |
| `S_14` | `[922613469023727/500000000000, 37680117465786783/20000000000000]` |
| `S_15` | `[360588178265658325073/800000000000000000, 229777754201014663/500000000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[36139169/500000, 36481169/500000]` |
| `S_23` | `[8480799379/125000000, 9318043873/125000000]` |
| `S_24` | `[-891293545261593/20000000000000, -5509651218599/500000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
box. An owned strict raw-interior selected witness is
```text
h=(7/200, 7/200, 7/200, 23/2000, 1881/40000),
S_24(k2) = -886941133451/32000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N54` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 33825669/1000000, 187540868781/500000000, 1110312074495727/1000000000000, 1248845791926597665073/1600000000000000000` |
| `k2` | `6273/1000, 39275669/1000000, 3353904251/62500000, 181958963558407/40000000000000, 9440212988373713567/1600000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 390508062137/1000000000, 13261980501256407/40000000000000, 688044810385683651567/1600000000000000000` |
| `k4` | `3703/1000, 15051459/1000000, 4215056097/40000000, 597362821707069/1000000000000, 671891704697257524753/1600000000000000000` |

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
| `k1` | `76823/160000, 79447/64000, 101347193/65536000, 183673/102400, 15941477/8192000, 259488521/131072000, 7933/4000, 2833839/2560000, 4753/10000` |
| `k2` | `1919413/2560000, 1168812791/2621440000, 648511/3276800, 112812589/2621440000, 721661137/83886080000, 7676679673/2684354560000, 417017193/167772160000, 1559/320000, 56581/64000` |
| `k3` | `402733/2560000, 402333/2560000, 584679791/2621440000, 1316311/3276800, 1726033429/2621440000, 67447562137/83886080000, 2359043448193/2684354560000, 305279/320000, 1` |
| `k4` | `28119/40000, 57975259/32768000, 651217/409600, 17440259/13107200, 2483668811/2097152000, 74448089443/67108864000, 8273/8000, 705879/2560000, 140267/512000` |

Global strict compactified lower bound:
```text
417017193/167772160000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N54` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[28119/40000, 703/1000]` | `F_i(0) >= 28119/40000 > 0` |
| `k2,k3` | `[1297/1000, 51881/40000]` | `F_i(0) >= 1297/1000 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared face `h5=G=47/1000` belongs first to prior lower-shell,
  all-large, or adjacent mixed coverage. This packet certifies the face but
  does not claim new raw ownership there.
- The threshold face `h4=H=23/1000` is not raw `N54` ownership. It belongs to
  adjacent deterministic mixed cells or all-large/lower-priority coverage
  under the first-high / first-low convention.
- The mid-coordinate threshold faces `h1=H`, `h1=G`, `h2=H`, `h2=G`,
  `h3=H`, and `h3=G` are certified faces only. They are assigned by adjacent
  cell and prior-shell priority conventions, not claimed as new raw interior
  by this packet.
- The raw owned part is `h5>47/1000`, `h4<23/1000`, and
  `23/1000<h1,h2,h3<47/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E`, the `h4=0` boundary, or threshold faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_155_cell: N54 only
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N54_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2,h3 in [23/1000,47/1000],
h4 in [0,23/1000],
h5 in [47/1000,1881/40000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 155 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: other active or future deterministic mixed cells
in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
atlas assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N54` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N54_certificate_1.md
