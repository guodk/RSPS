PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace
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
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N32_certificate_1.md`
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role replay sanity packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N42_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-170 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md`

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
cell N42 closed box:
  h1 in [H,G], h2 in [0,H], h3 in [0,G], h4 in [G,E], h5 in [0,E]
raw ownership:
  h4 > G, h2 < H, h1 in (H,G), h3 < G
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
h2 = (23/1000) x2
h3 = (1881/40000) x3
h4 = 1881/40000 + (7/400000) x4
h5 = (18817/400000) x5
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
so there is no failing fixed-selector vertex, frequency slab, or Bernstein
coefficient to record. No adaptive selector and no subdivision were used.

Boundary cases included: all closed height-box faces, `t=0`, and
compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N42` box. Therefore it
  certifies the selected contribution `N42 cap {S_24<=0}` as a subset of that
  box, even though part of the closed ambient box lies outside the selected
  leaf.
- The selected contribution is nonempty by the strict raw-interior selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified polynomial
  `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
  variables. Hence the all-frequency tensor-Bernstein check is exhausted by
  the 32 height corners and exact univariate Bernstein coefficients on each
  declared `u`-slab.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases:
- NONE inside the declared closed `N42` box and overlap convention.
- Other active deterministic mixed cells in the shell
  `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
  non-`BND_(2,4)` leaves, the global atlas assembly, and the original
  fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the prior
  `routh_bnd24_mixed_collar_47_1000_1881_40000_N42_certificate_1.md` and
  current-shell `N32` selected-leaf, Hurwitz, and all-frequency ledgers before
  applying the same code path to the present `N42` box.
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
The table gives exact tensor-Bernstein ranges on the full closed `N42` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[1275547/20000, 32309721/500000]` |
| `S_13` | `[22865536161938841/32000000000000, 144991339130953/200000000000]` |
| `S_14` | `[228343861773492407420271/128000000000000000000, 1478222723718715219/800000000000000]` |
| `S_15` | `[22815107311805943002770300593/51200000000000000000000000, 70060675949790291/128000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[36266721/500000, 183131/2500]` |
| `S_23` | `[21582863779105663/320000000000000, 1487103309051/20000000000]` |
| `S_24` | `[-5760247029763823647329/128000000000000000000, 8790153919442831/800000000000000]` |

Owned strict selected witness:
```text
h=(7/200, 23/2000, 1881/80000, 18817/400000, 18817/400000)
```
has `23/1000<h1<1881/40000`, `h2<23/1000`,
`h3<1881/40000`, and `h4>1881/40000`, with
```text
S_24(k2) = -879339376032381/32000000000000 < 0.
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- The selected part `S_24<=0` is nonempty.
- No selected-cell emptiness certificate is claimed.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N42` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 2699213/80000, 23946726161938841/64000000000000, 276259642054087514820271/256000000000000000000, 79021720301732265022824500593/102400000000000000000000000` |
| `k2` | `6273/1000, 39403221/1000000, 34264425675105663/640000000000000, 1130555263473308952671/256000000000000000000, 586551290129431730897910207/102400000000000000000000000` |
| `k3` | `6273/1000, 5673/80, 3909867907131/10000000000, 83432364885981209112671/256000000000000000000, 43286129253050112968208630207/102400000000000000000000000` |
| `k4` | `148119/40000, 605604763/40000000, 67902168344104463/640000000000000, 1538444424310260538079/2560000000000000000, 434899660148196415096029217/1024000000000000000000000` |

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
| `k1` | `189651/400000, 31130647/25600000, 1597671943/1048576000, 5820723/3276800, 5072590477/2621440000, 6615545457/3355443200, 632801/320000, 28311893/25600000, 30428233/64000000` |
| `k2` | `19335511/25600000, 11732033937/26214400000, 1618281/8192000, 139303223/3276800000, 216720087/26214400000, 4480605619/1677721600000, 9767872901/4194304000000, 7773/1600000, 22643549/25600000` |
| `k3` | `4933533/32000000, 992317/6400000, 2915281131/13107200000, 2640513/6553600, 17332734583/26214400000, 677016710259/838860800000, 23672224958731/26843545600000, 3062373/3200000, 1` |
| `k4` | `281183/400000, 183373081/104857600, 51477789/32768000, 34507595971/26214400000, 39352187871/33554432000, 29507144505583/26843545600000, 3281183/3200000, 1779053/6400000, 8828829/32000000` |

Global strict compactified lower bound:
```text
9767872901/4194304000000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N42` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 3/4]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[5/4, 518817/400000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h4=G=1881/40000` belongs first to the prior
  `[47/1000,1881/40000]` mixed-shell closure, split there according to the
  deterministic first-high/first-low convention. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h2=H=23/1000` is not raw `N42` ownership. It
  belongs to adjacent deterministic mixed cells or all-large/lower-priority
  coverage under the first-high/first-low convention.
- The mid-coordinate faces `h1=H` and `h1=G` are certified faces only. They
  are assigned by the adjacent-cell and prior-shell priority convention, not
  claimed as new raw interior by this packet.
- The high-threshold face `h3=G=1881/40000` is a certificate face only,
  assigned to adjacent cells or prior coverage by the deterministic overlap
  convention.
- The raw owned part is `h4>1881/40000`, `h2<23/1000`,
  `23/1000<h1<1881/40000`, and `h3<1881/40000` inside the displayed closed
  box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h4=E`, `h5` faces, threshold faces, or free-coordinate faces is
  harmless under the stated priority convention.

Checksum:
```text
rank_170_cell: N42 only
newly_certified_cells: N42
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N42_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,1881/40000],
h2 in [0,23/1000],
h3 in [0,1881/40000],
h4 in [1881/40000,18817/400000],
h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 170 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
non-`BND_(2,4)` leaves, global atlas assembly, and the final bridge to the
original fifth-order interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N42` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full shell, the full top-level
`BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and
the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N42_certificate_1.md
