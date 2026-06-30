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
- Same-shell completed packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N21_certificate_1.md`.
- All-large/adaptive context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`.
- Prior same-role packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N23_certificate_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-162 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md`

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
cell N23 closed box:
  h1 in [H,G], h2 in [G,E], h3 in [0,H], h4,h5 in [0,E]
raw ownership:
  h2 > G, h3 < H, h1 in (H,G)
```

Normalized replay coordinates:
```text
h1 = 23/1000 + (961/40000) x1
   = (920+961 x1)/40000
h2 = 1881/40000 + (7/400000) x2
   = (18810+7 x2)/400000
h3 = (23/1000) x3
h4 = (18817/400000) x4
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
so there is no exact failing vertex, frequency slab, or Bernstein coefficient
to record. The adaptive selectors from the all-large context and exact
subdivision were not used.

Boundary cases included: all closed height-box faces, the lower shared high
face `h2=G`, the shell faces `h1=H`, `h1=G`, `h2=E`, `h3=H`, the zero/free
faces, the endpoint `t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the single rank-162 cell `N23` only.
- Certification is on the full closed ambient `N23` box. Therefore it covers
  the selected contribution `N23 cap {S_24<=0}` and all threshold faces used
  for overlap closure.
- The selected contribution is nonempty by the strict raw-interior selected
  witness in the selected-leaf ledger.
- Hurwitz and all-frequency positivity are checked for all four accepted
  Kharitonov vertices on the full closed box.

Symmetry or quotient reductions:
- No height-variable symmetry or cell quotient is used.
- The only frequency reductions are the accepted `omega -> t=omega^2` and
  compactification `u=t/(1+t)`.

Missing cases: NONE inside the declared closed `N23` box and overlap
convention. Other cells in the shell `[1881/40000,18817/400000]`, higher
mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full 46-leaf atlas,
final assembly, and the original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- As a replay sanity check, the same code reproduced the prior
  `[47/1000,1881/40000]` `N23` selected-leaf, Hurwitz, endpoint, and
  all-frequency ledgers exactly.
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N23` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[128119/20000, 3227/500]` |
| `S_12` | `[51338931839/800000000, 12959730959/200000000]` |
| `S_13` | `[11479001068839/16000000000, 580839450017/800000000]` |
| `S_14` | `[229404077808512615420271/128000000000000000000, 60167061496050246099951/32000000000000000000]` |
| `S_15` | `[22927486821648462684761503083/51200000000000000000000000, 710915186013775491/1280000000000000]` |
| `S_21` | `[5773/500, 231881/20000]` |
| `S_22` | `[14446360959/200000000, 58089691839/800000000]` |
| `S_23` | `[21408907947059303/320000000000000, 14785250631/200000000]` |
| `S_24` | `[-55432989940080876733443/1280000000000000000000, 6979150976047/640000000000]` |

Owned strict selected witness:
```text
h=(2801/80000, 18817/400000, 0, 18817/400000, 18817/400000)
```
has `h1 in (23/1000,1881/40000)`, `h2>1881/40000`, `h3<23/1000`, and
```text
S_24(k2) = -38064133033231299535179/1280000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N23` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `148119/40000, 54301311839/1600000000, 12022382187229/32000000000, 277598469928107722820271/256000000000000000000, 79410954596055574234621703083/102400000000000000000000000` |
| `k2` | `6273/1000, 15700960959/400000000, 34034335051519303/640000000000000, 13014851745117729266557/2560000000000000000000, 6752326337846744944887303069/1024000000000000000000000000` |
| `k3` | `6273/1000, 2848299513/40000000, 15714684948701/40000000000, 848606920666749746866557/2560000000000000000000, 440271696759561103420066503069/1024000000000000000000000000` |
| `k4` | `148119/40000, 241201844777/16000000000, 67189938132604463/640000000000000, 15198029002814506427/25600000000000000, 429634940437708530683614658601/1024000000000000000000000000` |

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
| `k1` | `380263/800000, 7775449/6400000, 49910719/32768000, 29092329/16384000, 5069983411/2621440000, 264537399/134217728, 632801/320000, 28453583/25600000, 30457049/64000000` |
| `k2` | `19309141/25600000, 11811464387/26214400000, 32999817/163840000, 1171302247/26214400000, 7869680259/838860800000, 3468697363/1073741824000, 2843913699/1048576000000, 15539/3200000, 5639249/6400000` |
| `k3` | `19868539/128000000, 4026907/25600000, 5927805837/26214400000, 13324143/32768000, 17410192453/26214400000, 679446903609/838860800000, 23750945882881/26843545600000, 3071983/3200000, 1` |
| `k4` | `281183/400000, 36649787/20971520, 32162799/20480000, 1076904497/819200000, 2454453801/2097152000, 1839640834279/1677721600000, 1635783/1600000, 7058489/25600000, 7036109/25600000` |

Global strict compactified lower bound:
```text
2843913699/1048576000000 > 0.
```

Independent focused replay located the tightest all-frequency coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 2843913699/1048576000000 > 0.
```

Thus the fixed selector has no exact failing vertex, slab, or coefficient in
this cell, and `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N23`
box:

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
- The lower shared high face `h2=G=1881/40000` belongs first to the prior
  mixed-shell closure `[47/1000,1881/40000]` or adjacent lower-priority
  coverage. This packet certifies the face but does not claim new raw
  ownership there.
- The faces `h1=H`, `h1=G`, and `h3=H` are threshold faces assigned by the
  deterministic first-high/first-low overlap convention to adjacent mixed
  cells or all-large/lower-priority coverage. This packet certifies those
  faces but does not claim them as new raw interiors.
- The raw owned part is `h2>1881/40000`, `h3<23/1000`, and
  `23/1000<h1<1881/40000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h2=E`, free-coordinate faces, or `h4,h5` faces is harmless under
  the stated priority convention.

Checksum:
```text
rank_162_cell: N23 only
newly_certified_cells: N23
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N23_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [23/1000,1881/40000],
h2 in [1881/40000,18817/400000],
h3 in [0,23/1000],
h4,h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 162 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the other active deterministic mixed cells in
the shell `[1881/40000,18817/400000]`, higher mixed-below-alpha shells,
off-chart or non-`BND_(2,4)` residuals, other top-level leaves, final atlas
assembly, and the final bridge to the original fifth-order interval-family
target remain open.

## Recommendation
PASS_AUDIT for the declared local `N23` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N23_certificate_1.md
