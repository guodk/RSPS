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
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_next_shell_after_1881_40000_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md`
- Prior same-role packet `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N14_certificate_1.md` for replay format and overlap convention.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-159 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 1881/40000
E = 18817/400000
cell N14 closed box:
  h1 in [G,E], h2,h3 in [H,E], h4 in [0,H], h5 in [0,E]
raw ownership:
  h1 > G, h4 < H, h2 > H, h3 > H
```

Normalized replay coordinates:
```text
h1 = 1881/40000 + (7/400000) x1
h2 = 23/1000 + (9617/400000) x2
h3 = 23/1000 + (9617/400000) x3
h4 = (23/1000) x4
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

Primary selector tested and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This is a fixed exact-order-five numerator. The adaptive selectors read from
the all-large context were not needed. No WSPR, sampled-frequency, edge-only,
pairwise, or obstruction evidence is used.

## Exhaustiveness
This packet certifies the single rank-159 cell `N14` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N14 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

Missing cases:
- NONE inside the declared closed `N14` box and overlap convention.
- Other mixed cells in the shell `[1881/40000,18817/400000]`, higher shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The computation was run with `uv run python -B -`; no script, table, route,
  proof, status, or log file was written by the replay.

Compactification and frequency slabs:
```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N14` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[1281183/200000, 128119/20000]` |
| `S_12` | `[12789446209/200000000, 513390355223/8000000000]` |
| `S_13` | `[1146085087158561/1600000000000, 2305536257401483191/3200000000000000]` |
| `S_14` | `[144611078652732067419/80000000000000000, 2392169667032846444001047/1280000000000000000000]` |
| `S_15` | `[7211083032523463666711277/16000000000000000000000, 7065699058294563573/12800000000000000]` |
| `S_21` | `[231881/20000, 2318817/200000]` |
| `S_22` | `[580895155223/8000000000, 14592603209/200000000]` |
| `S_23` | `[2151865170350645713/32000000000000000, 5867086683341/80000000000]` |
| `S_24` | `[-571120086721412825841521/12800000000000000000000, 306387519153/320000000000]` |

Owned strict selected witness:
```text
h=(37627/800000, 18817/400000, 18817/400000, 0, 0)
```
has `h1>1881/40000`, `h2>23/1000`, `h3>23/1000`, `h4<23/1000`, and
```text
S_24(k2) = -2068261608240781573/128000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N14` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1481183/400000, 13530037709/400000000, 1200243705994561/3200000000000, 174656336898265715919/160000000000000000, 24976090564946418390511277/32000000000000000000000` |
| `k2` | `251881/40000, 631271355223/16000000000, 3415181414452845713/64000000000000000, 115707922528276316758479/25600000000000000000000, 60031237242352733831683799343/10240000000000000000000000000` |
| `k3` | `251881/40000, 2855225763/40000000, 6261606578471229/16000000000000, 8486962578747332206358479/25600000000000000000000, 4403180464217954653306286999343/10240000000000000000000000000` |
| `k4` | `1481183/400000, 2408150779489/160000000000, 67438300599181/640000000000, 152106793871303703539/256000000000000000, 4299848175817149161844519493857/10240000000000000000000000000` |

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
| `k1` | `1920549/4000000, 31299979/25600000, 320909063/209715200, 1167837/655360, 5083284979/2621440000, 6627113991/3355443200, 633721/320000, 28338179/25600000, 30418231/64000000` |
| `k2` | `19193737/25600000, 11687666647/26214400000, 16211241/81920000, 563810441/13107200000, 3600372057/419430400000, 38134072409/13421772800000, 1293480837/524288000000, 3883/800000, 22699937/25600000` |
| `k3` | `2013443/12800000, 10057181/64000000, 730789159/3276800000, 13162527/32768000, 17259911749/26214400000, 674463330489/838860800000, 23590064679937/26843545600000, 3052749/3200000, 1` |
| `k4` | `281183/400000, 36763989/20971520, 258569097/163840000, 34700558923/26214400000, 7916127291/6710886400, 29678605582711/26843545600000, 3299993/3200000, 3529213/12800000, 17532329/64000000` |

Global strict compactified lower bound:
```text
1293480837/524288000000 > 0.
```
Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N14` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[281183/400000, 3/4]` | `F_i(0) >= 281183/400000 > 0` |
| `k2,k3` | `[5/4, 518817/400000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h1=G=1881/40000` belongs to the prior closed
  mixed shell `[47/1000,1881/40000]` or adjacent lower-priority coverage.
  This packet certifies the face but does not claim new raw ownership there.
- The threshold faces `h2=H=23/1000`, `h3=H=23/1000`, and
  `h4=H=23/1000` belong to all-large coverage or adjacent deterministic
  mixed cells under the first-high/first-low convention. This packet certifies
  those faces but does not claim raw ownership there.
- The raw owned part is `h1>1881/40000`, `h2>23/1000`,
  `h3>23/1000`, and `h4<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so any future
  adjacent-cell overlap at `h1=E`, free-coordinate faces, or `h5` threshold
  faces is harmless under the stated priority convention.

Checksum:
```text
rank_159_cell: N14 only
newly_certified_cells: N14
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
BND24_MIXED_COLLAR_1881_40000_18817_400000_N14_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell
```text
r=1/4,
h1 in [1881/40000,18817/400000],
h2,h3 in [23/1000,18817/400000],
h4 in [0,23/1000],
h5 in [0,18817/400000],
```
the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 159 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a counterexample, not an obstruction, and not branch exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the other deterministic mixed cells in the shell
`[1881/40000,18817/400000]`, respecting the active queue and overlap
priorities.

## Recommendation
PASS_AUDIT for the declared local `N14` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N14_certificate_1.md
