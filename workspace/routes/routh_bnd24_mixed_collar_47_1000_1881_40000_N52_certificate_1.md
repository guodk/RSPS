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
- Prior same-shell packets through `N43` present in the workspace:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N32_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N34_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N42_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N43_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-153 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N52_certificate_1.md`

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
cell N52 closed box:
  h1 in [H,G], h2 in [0,H], h3,h4 in [0,G], h5 in [G,E]
raw ownership:
  h5 > G, h2 < H, h1 in (H,G), h3,h4 < G
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (3/125) x1
h2 = (23/1000) x2
h3 = (47/1000) x3
h4 = (47/1000) x4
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
This is a fixed exact-order-five numerator. The fixed selector passed, so
there is no fixed-selector failing vertex, frequency slab, or Bernstein
coefficient to record. The adaptive selector
`s^5+255s^4+1000s^3+1000s^2+326s+8` was read from the all-large context but
was not used, and no subdivision was used.

Boundary cases included: all closed height-box faces, the overlap threshold
faces `h1=H`, `h1=G`, `h2=H`, `h3=G`, `h4=G`, `h5=G`, the upper shell face
`h5=E`, the frequency endpoint `t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N52` box. Therefore it
  certifies the selected contribution `N52 cap {S_24<=0}` as a subset of that
  box.
- The selected contribution is nonempty by the strict raw-owned selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial is affine in the
  height variables. Thus the all-frequency check reduces exactly to the 32
  height corners plus exact univariate Bernstein coefficients on the listed
  compactified frequency slabs.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N52` box and overlap
convention. Other active and future mixed cells in the shell
`[47/1000,1881/40000]`, higher mixed-below-alpha shells, non-`BND_(2,4)`
leaves, the full 46-leaf atlas, final assembly, and the original fifth-order
target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run as `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and
  univariate Bernstein lower bounds on each height corner times each
  compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the same-shell `N32` packet's `S_24` range
  `[-35982866213645503/800000000000000, 63789207/8000000]`, all four Hurwitz
  lower-bound rows, and fixed-selector global all-frequency lower bound
  `1960102089/838860800000` exactly before applying the same code path to
  `N52`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N52` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3203/500, 3227/500]` |
| `S_12` | `[31889/500, 32309721/500000]` |
| `S_13` | `[14265293307/20000000, 724604073/1000000]` |
| `S_14` | `[910706406657819/500000000000, 37588806291256623/20000000000000]` |
| `S_15` | `[4456525754847932143/10000000000000000, 229200445980856903/500000000000000]` |
| `S_21` | `[5773/500, 5797/500]` |
| `S_22` | `[36266721/500000, 18313/250]` |
| `S_23` | `[8505584371/125000000, 1561117263/20000000]` |
| `S_24` | `[-899207568234633/20000000000000, 41260133/8000000]` |

Owned strict selected witness:
```text
h=(7/200, 1/100, 1/100, 1/100, 3761/80000)
```
has `h5>47/1000`, `h2<23/1000`, `23/1000<h1<47/1000`, and
`h3,h4<47/1000`, with
```text
S_24(k2) = -383285334501/40000000000 < 0.
```
At the same witness, the earlier priority tests are strictly positive:
```text
S_11=643/100, S_12=642143/10000,
S_13=5742567417/8000000,
S_14=74277439999899/40000000000,
S_15=1450356267897017361/3200000000000000,
S_21=1157/100, S_22=728843/10000,
S_23=601132137/8000000.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N52` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 67481/2000, 14941043307/40000000, 1097791731194319/1000000000000, 15434542148117872143/20000000000000000` |
| `k2` | `6273/1000, 39403221/1000000, 3364823249/62500000, 177539019945367/40000000000000, 9210901893785585327/1600000000000000000` |
| `k3` | `6273/1000, 5673/80, 1557731003/4000000, 13037609298107367/40000000000000, 676404207995108307327/1600000000000000000` |
| `k4` | `3703/1000, 15140331/1000000, 26524743463/250000000, 603093335069939/1000000000000, 678337190601657143193/1600000000000000000` |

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

The table lists exact compactified Bernstein lower bounds for `hat F_i` on
the nine frequency slabs in the order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `75863/160000, 9887/8000, 12630401/8192000, 18319/10240, 7948279/4096000, 129371833/65536000, 791/400, 2825559/2560000, 9509/20000` |
| `k2` | `1916653/2560000, 1167547791/2621440000, 647359/3276800, 111482029/2621440000, 694733137/83886080000, 7207245433/2684354560000, 393092073/167772160000, 1559/320000, 3541/4000` |
| `k3` | `394733/2560000, 396973/2560000, 583095791/2621440000, 262931/655360, 1721570509/2621440000, 67254017137/83886080000, 2352070393753/2684354560000, 304359/320000, 1` |
| `k4` | `28119/40000, 28913627/16384000, 162337/102400, 21730063/16384000, 618979139/524288000, 3711296687/3355443200, 33/32, 711639/2560000, 706327/2560000` |

Global strict compactified lower bound:
```text
393092073/167772160000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N52` box:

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
- The lower shared face `h5=G=47/1000` belongs first to prior lower-shell or
  all-large coverage. This packet certifies the face but does not claim new
  raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N52` ownership. It belongs
  to adjacent first-low cells or all-large/lower-priority coverage under the
  deterministic first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by adjacent-cell and prior-shell priority, not claimed as new
  raw interior by this packet.
- The threshold faces `h3=G` and `h4=G` are certified faces only because raw
  `N52` ownership has `h3,h4<G`; these faces are assigned by adjacent-cell or
  prior-shell priority.
- The raw owned part is `h5>47/1000`, `h2<23/1000`,
  `23/1000<h1<47/1000`, and `h3,h4<47/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E`, the zero faces of `h2,h3,h4`, or other threshold faces is
  harmless under the stated priority convention.

Checksum:
```text
rank_153_cell: N52 only
newly_certified_cells: N52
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N52_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,47/1000],
h2 in [0,23/1000],
h3,h4 in [0,47/1000],
h5 in [47/1000,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet supports
the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 153 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
other top-level leaves, global atlas assembly, and any terminal proof or
obstruction for the original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N52` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level `BND_(2,4)`
leaf, the full boundary-sector manifest, the global cover, and the original
target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N52_certificate_1.md
