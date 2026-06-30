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
- Prior same-shell packets through `N43`:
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
- All-large adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
  and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_47_1000_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with rank-152 `N51` dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N51_certificate_1.md`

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
cell N51 closed box:
  h1 in [0,H], h2,h3,h4 in [0,G], h5 in [G,E]
raw ownership:
  h5 > G, h1 < H, h1,h2,h3,h4 < G
```

Normalized replay coordinates:
```text
h1 = (23/1000) x1
h2 = (47/1000) x2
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
This is a fixed exact-order-five real numerator. The fixed selector passes,
so there is no failing fixed-selector vertex, frequency slab, or Bernstein
coefficient to record. The adaptive selector
`s^5+255s^4+1000s^3+1000s^2+326s+8` was read from the all-large context but
was not used, and no subdivision was used.

Boundary cases included:
- All height faces of the closed `N51` box.
- The overlap faces `h5=G`, `h1=H`, and `h2=G`, `h3=G`, `h4=G`, which are
  certified but not newly owned.
- The frequency endpoint `t=0` and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the full closed ambient `N51` box. Therefore it
  certifies the selected contribution `N51 cap {S_24<=0}` as a subset of that
  box, even though part of the closed ambient box lies outside the selected
  leaf.
- The selected contribution is nonempty by the strict raw-owned selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.
- For fixed `b`, the compactified all-frequency polynomial is affine in the
  height variables, and the replay checks all tensor-Bernstein coefficients
  over the full height box and the listed frequency slabs.

Symmetry or quotient reductions:
- No height-variable symmetry or quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N51` box and overlap
convention. Other active and future mixed cells in the shell
`[47/1000,1881/40000]`, higher shells, non-`BND_(2,4)` leaves, the full
46-leaf atlas, final assembly, and the original fifth-order target remain
open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- A replay sanity check reproduced the same-shell `N43` packet's `S_24` range
  `[-34616071952377489/800000000000000, 1710504644189/500000000000]` and
  fixed-selector global all-frequency lower bound `17857849/6553600000`
  exactly before applying the same code path to `N51`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N51` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[32177/500, 26141/400]` |
| `S_13` | `[14383220163/20000000, 1464942049/2000000]` |
| `S_14` | `[918082923060939/500000000000, 151878808465319/80000000000]` |
| `S_15` | `[4492776611758668583/10000000000000000, 926204309019759/2000000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[5753/80, 18229/250]` |
| `S_23` | `[8399099611/125000000, 253381/3200]` |
| `S_24` | `[-867129878458497/20000000000000, 27243039/2000000]` |

Corner check for the selected slot:
```text
S_24 corner min = -867129878458497/20000000000000
  at x=(1,1,1,1,1),
S_24 corner max = 27243039/2000000
  at x=(0,0,0,0,0).
```

Owned strict selected witness:
```text
h=(23/2000, 47/2000, 47/2000, 47/2000, 3761/80000)
```
has `h5>47/1000`, `h1<23/1000`, and `h1,h2,h3,h4<47/1000`, with
```text
S_24(k2) = -4693649760830907/320000000000000 < 0.
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- On the selected part `S_24<=0`, the first LOW slot is exactly `(2,4)`.
- No selected-cell emptiness certificate is claimed.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N51` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 68081/2000, 15064970163/40000000, 1106721524117439/1000000000000, 15560091827323808583/20000000000000000` |
| `k2` | `25/4, 6253/160, 3327889559/62500000, 197797916921503/40000000000000, 10261953727804497143/1600000000000000000` |
| `k3` | `25/4, 565/8, 388340291/1000000, 13036998937819503/40000000000000, 676372541893013635143/1600000000000000000` |
| `k4` | `3727/1000, 15230331/1000000, 26529491053/250000000, 603154549408571/1000000000000, 678406042217597052177/1600000000000000000` |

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
| `k1` | `75863/160000, 15791/12800, 100890033/65536000, 29269/16384, 126979747/65536000, 4133652431/2097152000, 15797/8000, 2834199/2560000, 9653/20000` |
| `k2` | `1919533/2560000, 1172563791/2621440000, 654271/3276800, 114868909/2621440000, 753485137/83886080000, 8181468793/2684354560000, 10955637/4194304000, 1559/320000, 56233/64000` |
| `k3` | `392429/2560000, 396973/2560000, 586791791/2621440000, 264659/655360, 1729614349/2621440000, 67514729137/83886080000, 2360320847833/2684354560000, 305319/320000, 1` |
| `k4` | `28119/40000, 115534333/65536000, 648097/409600, 86611111/65536000, 2464621331/2097152000, 73846360843/67108864000, 8203/8000, 710039/2560000, 711639/2560000` |

Global strict compactified lower bound:
```text
10955637/4194304000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, or Bernstein coefficient to
record.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N51` box:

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
  all-large/mixed coverage. This packet certifies the face but does not claim
  new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N51` ownership and
  belongs to adjacent deterministic mixed cells or all-large/lower-priority
  coverage under the first-high/first-low convention.
- The high-threshold faces `h2=G=47/1000`, `h3=G=47/1000`, and
  `h4=G=47/1000` are not raw `N51` ownership and are assigned to adjacent
  first-high cells or prior coverage by the deterministic overlap convention.
- The raw owned part is `h5>47/1000`, `h1<23/1000`, and
  `h1,h2,h3,h4<47/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E`, low-coordinate zero faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:
```text
rank_152_cell: N51 only
newly_certified_cells: N51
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
BND24_MIXED_COLLAR_47_1000_1881_40000_N51_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [0,23/1000],
h2,h3,h4 in [0,47/1000],
h5 in [47/1000,1881/40000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet supports
the local interval-family step for this supplied numerator.

Local/non-terminal status: this is a local certificate for rank 152 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active and future deterministic mixed
cells in the shell `[47/1000,1881/40000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, and final
assembly remain open.

## Recommendation
PASS_AUDIT for the declared local `N51` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N51_certificate_1.md
