# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Current-shell calibration packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N15_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N21_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N24_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N25_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N31_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N32_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N34_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N41_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N42_certificate_1.md`,
  and `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N43_certificate_1.md`
- Prior same-cell calibration packet:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N51_certificate_1.md`
- All-large/boundary context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected
  `BND_(2,4)` mixed-collar cell `N51`
- Computation artifacts: the route packets listed above and the exact rational
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N51_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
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
h2 = (9409/200000) x2
h3 = (9409/200000) x3
h4 = (9409/200000) x4
h5 = 9409/200000 + (1/4000000) x5
   = (188180+x5)/4000000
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
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision are not used.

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
  - Other cells in the shell `[9409/200000,188181/4000000]`, higher
    mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
    `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the
    original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run via `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and on the
    unit height box times each compactified frequency slab.
  - The replay first reproduced the prior same-cell packet
    `routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N51_certificate_1.md`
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
| `S_12` | `[6435391/100000, 5228227/80000]` |
| `S_13` | `[1438321714413/2000000000, 58598243172091/80000000000]` |
| `S_14` | `[36723436361139894351/20000000000000000, 607525584708769466471/320000000000000000]` |
| `S_15` | `[35938410074405643501578669/80000000000000000000000, 1481634422259483489603429/3200000000000000000000]` |
| `S_21` | `[23/2, 5773/500]` |
| `S_22` | `[1150591/16000, 7291609/100000]` |
| `S_23` | `[1343659665526513/20000000000000, 25338181/320000]` |
| `S_24` | `[-3472978206122811694713/80000000000000000000, 272029158219/20000000000]` |

Corner check for the selected slot:

```text
S_24 Bernstein minimum = -3472978206122811694713/80000000000000000000
  at x=(1,1,1,1,1),
S_24 Bernstein maximum = 272029158219/20000000000
  at x=(0,0,0,0,0).
```

Owned strict raw-interior selected witness:

```text
h=(23/2000, 9409/400000, 9409/400000, 9409/400000, 376361/8000000)
```

It has `h5>9409/200000`, `h1<23/1000`, and
`h2,h3,h4<9409/200000`, with

```text
S_24(k2) = -18822694900565437977303/1280000000000000000000 < 0.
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
| `k1` | `3727/1000, 6808091/200000, 1506496714413/4000000000, 44268989550575994351/40000000000000000, 124476397173514295803578669/160000000000000000000000` |
| `k2` | `25/4, 1250591/32000, 2129648299826513/40000000000000, 786318518990214305287/160000000000000000000, 4079562800173169044618212947/640000000000000000000000000` |
| `k3` | `25/4, 565/8, 15533509095719/40000000000, 52141426542486806143287/160000000000000000000, 270519158500625740383284890947/640000000000000000000000000` |
| `k4` | `3727/1000, 3046023657/200000000, 21223033445789/200000000000, 4825167193872558320383/8000000000000000000, 271349943602602338195044095593/640000000000000000000000000` |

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
| `k1` | `7586003/16000000, 3158227/2560000, 20178194601/13107200000, 1170769/655360, 25396074059/13107200000, 826733625607/419430400000, 3159409/1600000, 283419279/256000000, 1930591/4000000` |
| `k2` | `191949493/256000000, 117252261591/262144000000, 65421511/327680000, 11481833989/262144000000, 75184073737/8388608000000, 812894656753/268435456000000, 1087376301/419430400000, 155279/32000000, 11246501/12800000` |
| `k3` | `39236357/256000000, 39691333/256000000, 58674269591/262144000000, 5292991/13107200, 172958373829/262144000000, 6751389257737/8388608000000, 236029649166193/268435456000000, 30531639/32000000, 1` |
| `k4` | `2811819/4000000, 23107094201/13107200000, 129620309/81920000, 17322247067/13107200000, 492923366407/419430400000, 14769218988671/13421772800000, 1640591/1600000, 71000543/256000000, 71161119/256000000` |

Global strict compactified lower bound:

```text
1087376301/419430400000 > 0.
```

Independent focused replay located the tightest coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
Bernstein coefficient index on the slab: 2
value: 1087376301/419430400000 > 0.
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
| `k1,k4` | `[2811819/4000000, 140591/200000]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[259409/200000, 5188181/4000000]` | `F_i(0) >= 259409/200000 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h5=G=9409/200000` belongs first to the prior
  mixed-shell closure through `[18817/400000,9409/200000]`, all-large
  coverage, or adjacent lower-priority coverage. This packet certifies the
  face but does not claim new raw ownership there.
- The low-threshold face `h1=H=23/1000` is not raw `N51` ownership. It belongs
  to adjacent deterministic first-low cells, all-large packets, or
  lower-priority coverage under the accepted deterministic first-high/first-low
  convention.
- The high-threshold faces `h2=G`, `h3=G`, and `h4=G` are not raw `N51`
  ownership. They are assigned to adjacent first-high cells, prior-shell
  closure, all-large coverage, or lower-priority coverage under the same
  overlap convention.
- The raw owned part is
  `h5>9409/200000`, `h1<23/1000`, and
  `h2,h3,h4<9409/200000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlap at `h5=E=188181/4000000`, zero faces, or threshold faces is harmless
  under the stated priority convention.

Checksum:

```text
local_packet_cell: N51 only
newly_certified_cells: N51
shell: [9409/200000,188181/4000000]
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
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N51_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [0,23/1000],
h2,h3,h4 in [0,9409/200000],
h5 in [9409/200000,188181/4000000],
closed-box pattern (Lo,NotHi,NotHi,NotHi,Hi),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `SPR5` positivity on
all four vertices, including `t=0` and infinity.

Local/non-terminal status: this certificate covers only the single selected
`N51` mixed-collar cell in the declared shell. It is not a full
`[9409/200000,188181/4000000]` mixed-shell batch, not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

- Remaining proof obligations: other mixed-collar cells in
  `[9409/200000,188181/4000000]`, higher mixed-below-alpha shells, local
  alpha-exterior and off-chart `BND_(2,4)` residuals, other top-level leaves,
  final atlas assembly, and the final bridge to the original fifth-order
  interval-family target remain open.

## Recommendation
PASS_AUDIT for the declared local `N51` mixed-below-alpha cell only.

NEEDS_MORE_EVIDENCE remains for the full mixed shell, full top-level
`BND_(2,4)` leaf, full boundary-sector manifest, global 46-leaf atlas, and the
original target.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N51_certificate_1.md
