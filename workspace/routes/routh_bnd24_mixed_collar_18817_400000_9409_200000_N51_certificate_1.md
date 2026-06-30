PASS_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no workspace-local `memory.md` was present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md` active-dispatch context
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Calibration and current-shell context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N51_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N51_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N41_certificate_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N43_certificate_1.md`
- All-large fallback context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`
- Replay-template reference read for calibration only:
  `/tmp/rspr_bnd24_cert.py`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected `BND_(2,4)` mixed collar `N51`, scoped by `sketch/target_contract.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N51_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000
cell N51 closed box:
  h1 in [0,H], h2,h3,h4 in [0,G], h5 in [G,E]
closed box pattern:
  (Lo,NotHi,NotHi,NotHi,Hi)
raw ownership:
  h5 > G, h1 < H, h2 < G, h3 < G, h4 < G
```

Normalized replay coordinates:

```text
h1 = (23/1000) x1
h2 = (18817/400000) x2
h3 = (18817/400000) x3
h4 = (18817/400000) x4
h5 = 18817/400000 + (1/400000) x5
   = (18817+x5)/400000
0 <= x1,x2,x3,x4,x5 <= 1.
```

Endpoints and accepted Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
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
b0=1,b1=5,b2=10,b3=10,b4=5,b5=1.
```

The requested fixed exact-order-five selector passes on the full closed
ambient `N51` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision are not used as
proof evidence.

- Constraints:
  - Selected-leaf placement is checked by exact tensor-Bernstein ranges for
    `S_11,...,S_15,S_21,S_22,S_23,S_24`.
  - Hurwitz stability is checked for all four accepted Kharitonov vertices by
    exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`.
  - Strict all-frequency positivity is checked for the same fixed numerator on
    all four accepted Kharitonov vertices using the audited `F_SPR5(t)`
    encoding.
- Boundary cases:
  - All height faces of the closed `N51` box are included.
  - The overlap faces `h5=G`, `h1=H`, and `h2=G`, `h3=G`, `h4=G` are certified
    but not newly owned raw interiors.
  - The upper face `h5=E`, zero faces, the endpoint `t=0`, and compactified
    infinity are included.

## Exhaustiveness
- Argument:
  - This packet certifies the single local cell `N51` only.
  - Certification is on the full closed ambient `N51` box. Therefore it
    certifies the selected contribution `N51 cap {S_24<=0}` as a subset of
    that box.
  - The selected contribution is nonempty by the strict raw-owned selected
    witness in the selected-leaf ledger.
  - Hurwitz and all-frequency positivity are checked for all four accepted
    Kharitonov vertices on the full closed box.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus the all-frequency replay is exhausted by the 32 height
    corners and exact univariate Bernstein coefficients on the declared
    compactified-frequency slabs.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N51` box and overlap convention.
  - Other cells in the shell `[18817/400000,9409/200000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
    `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the
    original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - The replay first reproduced the earlier-shell
    `routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N51_certificate_1.md`
    selected-leaf, Hurwitz, and all-frequency ledgers exactly, then substituted
    the current shell endpoints.
  - No script file, table file, route other than this assigned output, proof,
    status, or log file was written by the replay.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Bernstein coefficient bounds are exact rational lower and upper bounds.
  - No numerical root finder, floating SDP, sampled-frequency check,
    WSPR-only evidence, adaptive selector, no-common-selector claim, or
    black-box solver status is used.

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
a whole-selected closed box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[3227/500, 13/2]` |
| `S_12` | `[12870783/200000, 10456451/160000]` |
| `S_13` | `[71916085907/100000000, 234392847974379/320000000000]` |
| `S_14` | `[146893718902752146319/80000000000000000, 121505047637193332011/64000000000000000]` |
| `S_15` | `[7187695552422574912372529/16000000000000000000000, 23706410737954456347987669/51200000000000000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[2301183/32000, 14583217/200000]` |
| `S_23` | `[5374682278068297/80000000000000, 1266909/16000]` |
| `S_24` | `[-1389104499034330017897/32000000000000000000, 1088205795511/80000000000]` |

Corner check for the selected slot:

```text
S_24 Bernstein minimum = -1389104499034330017897/32000000000000000000
  at x=(1,1,1,1,1),
S_24 Bernstein maximum = 1088205795511/80000000000
  at x=(0,0,0,0,0).
```

Owned strict raw-interior selected witness:

```text
h=(23/2000, 18817/800000, 18817/800000, 18817/800000, 7527/160000)
```

It has `h5>18817/400000`, `h1<23/1000`, and
`h2,h3,h4<18817/400000`, with

```text
S_24(k2) = -3764054146097410322723/256000000000000000000 < 0.
```

Consequences:
- `S_11,...,S_15,S_21,S_22,S_23>0` on the full closed ambient box.
- On the selected part `S_24<=0`, the first LOW slot is exactly `(2,4)`.
- No selected-cell emptiness certificate and no whole-selected-box certificate
  is claimed.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N51` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `3727/1000, 13616183/400000, 75324835907/200000000, 177075929627790746319/160000000000000000, 24895304511114341344272529/32000000000000000000000` |
| `k2` | `25/4, 2501183/64000, 8518637869868297/160000000000000, 314623576779329382103/64000000000000000000, 81616187428749055681957127/12800000000000000000000000` |
| `k3` | `25/4, 565/8, 62134059170511/160000000000, 20856668990728489604103/64000000000000000000, 5410407646215886759710755127/12800000000000000000000000` |
| `k4` | `3727/1000, 6092052041/400000000, 42446127742307/400000000000, 38601368307473856899951/64000000000000000000, 2713503258304692453621216657/6400000000000000000000000` |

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
| `k1` | `237063/500000, 6316451/5120000, 40356368313/26214400000, 2341537/1310720, 50792134267/26214400000, 1653466902391/838860800000, 6318817/3200000, 28341931/25600000, 3861183/8000000` |
| `k2` | `19194961/25600000, 11725240183/26214400000, 32710867/163840000, 229641329/5242880000, 7519198841/838860800000, 16263047213/5368709120000, 543890457/209715200000, 15531/3200000, 22493013/25600000` |
| `k3` | `19618313/128000000, 3969157/25600000, 5867445383/26214400000, 2646499/6553600, 17295849541/26214400000, 675139268441/838860800000, 23602975039201/26843545600000, 610633/640000, 1` |
| `k4` | `140591/200000, 46214163113/26214400000, 259240517/163840000, 34644491371/26214400000, 985846832791/838860800000, 29538443886223/26843545600000, 3281183/3200000, 35500363/128000000, 7116127/25600000` |

Global strict compactified lower bound:

```text
543890457/209715200000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
Bernstein coefficient index on the slab: 2
value: 543890457/209715200000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell. Since the fixed selector passed, there is no
fixed-selector failing vertex, frequency slab, Bernstein coefficient,
rank-106 selector replay, or subdivision to record.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N51`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 281183/400000]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[518817/400000, 259409/200000]` | `F_i(0) >= 518817/400000 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h5=G=18817/400000` belongs first to the prior
  mixed-shell closure through `[1881/40000,18817/400000]`, all-large coverage,
  or adjacent lower-priority coverage. This packet certifies the face but does
  not claim new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N51` ownership. It
  belongs to adjacent deterministic first-low cells, all-large packets, or
  lower-priority coverage under the accepted deterministic first-high/first-low
  convention.
- The high-threshold faces `h2=G`, `h3=G`, and `h4=G` are not raw `N51`
  ownership. They are assigned to adjacent first-high cells, prior-shell
  closure, all-large coverage, or lower-priority coverage under the same
  overlap convention.
- The raw owned part is
  `h5>18817/400000`, `h1<23/1000`, and
  `h2,h3,h4<18817/400000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E=9409/200000`, zero faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:

```text
local_packet_cell: N51 only
newly_certified_cells: N51
closed_box_pattern: (Lo,NotHi,NotHi,NotHi,Hi)
selector: (s+1)^5
selected_BND24_whole_closed_cell: no
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_18817_400000_9409_200000_N51_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [0,23/1000],
h2,h3,h4 in [0,18817/400000],
h5 in [18817/400000,9409/200000],
closed-box pattern (Lo,NotHi,NotHi,NotHi,Hi),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed
ambient cell, all four accepted Kharitonov vertices are Hurwitz and the fixed
exact `P^5` numerator `(s+1)^5` satisfies strict all-frequency
`F_SPR5(t)>0`, including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for `N51` only. It is
not a proof of the original fifth-order target, not a full mixed-shell batch,
not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not a
theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

- Remaining proof obligations: other active deterministic mixed cells in the
  shell `[18817/400000,9409/200000]`, higher mixed-below-alpha shells,
  non-`BND_(2,4)` leaves, global atlas assembly, and the final bridge to the
  original fifth-order interval-family target remain open.

## Recommendation

PASS_AUDIT for the declared local `N51` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the shell, the full top-level
`BND_(2,4)` cover, the full boundary-sector manifest, the global cover, final
assembly, and the original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N51_certificate_1.md
