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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-147 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N35_certificate_1.md`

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
cell N35 closed box:
  h1,h2 in [H,G], h3 in [G,E], h4 in [H,E], h5 in [0,H]
raw ownership:
  h3 > G, h5 < H, h1,h2 in (H,G), h4 > H
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = 23/1000 + (3/125) x2
h3 = 47/1000 + x3/40000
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

Boundary cases included: every closed height-box face, the threshold faces
`h1=H`, `h1=G`, `h2=H`, `h2=G`, `h3=G`, `h4=H`, `h5=H`, the frequency endpoint
`t=0`, and compactified infinity.

## Exhaustiveness
This packet certifies the single rank-147 cell `N35` only. The selected-leaf
ledger below has strictly positive lower bounds for all earlier priority tests
and a strictly negative upper bound for `S_24`; hence the whole closed cell is
in the selected `BND_(2,4)` leaf under the stated convention.

Missing cases:
- NONE inside the declared closed `N35` box and overlap convention.
- Other active or future mixed cells in the shell `[47/1000,1881/40000]`,
  higher shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas, final
  assembly, and the original fifth-order target remain open.

No height-variable symmetry or quotient reduction is used. The only frequency
reductions are the accepted `omega -> t=omega^2` and
`u=t/(1+t)` compactification.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the rank-145 `N32` selected-leaf,
  Hurwitz, and fixed-selector all-frequency ledgers exactly before applying
  the same code path to `N35`.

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
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[999192/15625, 32352169/500000]` |
| `S_13` | `[28726761/40000, 14542227481413/20000000000]` |
| `S_14` | `[1436256830460941031/800000000000000, 9245137140747387/5000000000000]` |
| `S_15` | `[397708533538509157237/800000000000000000, 11053667566856247/20000000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[36163169/500000, 18240597/250000]` |
| `S_23` | `[52278049689/800000000, 8859261799/125000000]` |
| `S_24` | `[-1345484912562847/32000000000000, -1733876529621/250000000000]` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed box.
An owned strict raw-interior selected witness is
```text
h=(7/200, 7/200, 1881/40000, 2801/80000, 0),
S_24(k2) = -2476842656475133/128000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N35` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 8456411/250000, 375997347/1000000, 1737386391917921031/1600000000000000, 1273718519306150472737/1600000000000000000` |
| `k2` | `6273/1000, 39299669/1000000, 83860902489/1600000000, 336367729217153/64000000000000, 428196119293435769/64000000000000000` |
| `k3` | `6273/1000, 71103779/1000000, 3911167020339/10000000000, 4427870590082167/12800000000000, 5636679261174598591/12800000000000000` |
| `k4` | `3703/1000, 7525717/500000, 4207864567791/40000000000, 297612236596059/500000000000, 433851804517055153/1000000000000000` |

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
| `k1` | `192057/400000, 3127111/2560000, 160578903/104857600, 365481/204800, 63641411/32768000, 414829227/209715200, 7933/4000, 2837557/2560000, 1520477/3200000` |
| `k2` | `1953631/2560000, 47835481/104857600, 334819/1638400, 12011887/262144000, 82744583/8388608000, 927290647/268435456000, 149137161/52428800000, 779/160000, 2261357/2560000` |
| `k3` | `1042529/6400000, 210011/1280000, 37879/163840, 1343081/3276800, 1745071507/2621440000, 13600364851/16777216000, 2375816337271/2684354560000, 307159/320000, 1` |
| `k4` | `727/1000, 11510739/6553600, 5174253/3276800, 3466360243/2621440000, 790058499/671088640, 2960643403039/2684354560000, 329039/320000, 351977/1280000, 1752367/6400000` |

Global strict compactified lower bound:
```text
149137161/52428800000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N35` box:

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
- The lower shared face `h3=G=47/1000` belongs first to prior lower-shell or
  all-large coverage. This packet certifies the face but does not claim new
  raw ownership there.
- The threshold faces `h1=H`, `h1=G`, `h2=H`, `h2=G`, `h4=H`, and `h5=H`
  belong to adjacent deterministic mixed cells, prior all-large packets, or
  lower-priority coverage under the first-high / first-low convention. This
  packet certifies those faces but does not claim them as new raw interiors.
- The raw owned part is `h3>47/1000`, `h5<23/1000`,
  `23/1000<h1,h2<47/1000`, and `h4>23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h3=E`, `h4=E`, the `h5=0` boundary, or other threshold faces is
  harmless under the stated priority convention.

Checksum:
```text
rank_147_cell: N35 only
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
Computation result:
```text
BND24_MIXED_COLLAR_47_1000_1881_40000_N35_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1,h2 in [23/1000,47/1000],
h3 in [47/1000,1881/40000],
h4 in [23/1000,1881/40000],
h5 in [0,23/1000],
```
the selected `BND_(2,4)` condition holds throughout the full closed cell. On
that closed cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity. The fixed-`b` Kharitonov bridge
packet supports the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 147 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N35` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global 46-leaf
atlas, and the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N35_certificate_1.md
