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
- Prior format and convention packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_47_1000_1881_40000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_1881_40000_18817_400000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_after_18817_400000_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`, with current rank-178 dispatch in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N12_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 18817/400000
E = 9409/200000
cell N12 closed box:
  h1 in [G,E], h2 in [0,H], h3,h4,h5 in [0,E]
raw ownership:
  h1 > G, h2 < H
closed box pattern:
  (Hi,Lo,Free,Free,Free)
```

Normalized replay coordinates:

```text
h1 = 18817/400000 + x1/400000
h2 = (23/1000) x2
h3 = (9409/200000) x3
h4 = (9409/200000) x4
h5 = (9409/200000) x5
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

The requested first test succeeds. The rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and subdivision were not used.

Boundary cases included: all height-box faces, the lower face `h1=G`, the
upper shell face `h1=E`, the low threshold face `h2=H`, all zero/free faces,
`t=0`, and compactified infinity.

## Exhaustiveness
This packet certifies the single rank-178 cell `N12` only. The certificate is
on the full closed box above, so it covers the selected contribution
`N12 cap {S_24<=0}` even though part of the closed box lies outside the
selected leaf.

For fixed `b`, the compactified polynomial

```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```

is affine in the five height variables. Strict positivity on each
height/frequency slab is certified by exact tensor-Bernstein lower bounds on
the full unit height box and the stated compactified frequency interval.
The selected-leaf and Hurwitz ledgers are likewise exact tensor-Bernstein
ranges for the displayed polynomial formulas.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

Missing cases:
- NONE inside the declared closed `N12` box and overlap convention.
- Other cells in the shell `[18817/400000,9409/200000]`, higher shells,
  non-`BND_(2,4)` leaves, the full 46-leaf atlas, final assembly, and the
  original fifth-order target remain open.

## Evidence
Replay method:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run through `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each frequency slab.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The replay code path was checked against the prior
  `[1881/40000,18817/400000]` `N12` packet before applying it here.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives exact tensor-Bernstein ranges on the full closed `N12` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this is a nonempty selected contribution, not
a whole-selected box.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 1281183/200000]` |
| `S_12` | `[6377683/100000, 12808263209/200000000]` |
| `S_13` | `[57060276277909/80000000000, 11503842991256154401/16000000000000000]` |
| `S_14` | `[1427138183559340699723039/800000000000000000000, 74573077061601891563/40000000000000000]` |
| `S_15` | `[71295859815775357755546176049/160000000000000000000000000, 35240574788371239/64000000000000]` |
| `S_21` | `[2318817/200000, 1159409/100000]` |
| `S_22` | `[14573786209/200000000, 915659/12500]` |
| `S_23` | `[269775604971237671/4000000000000000, 24596881405999/320000000000]` |
| `S_24` | `[-36015578301082857463561/800000000000000000000, 889500051753/51200000000]` |

Owned strict selected witness:

```text
h=(7527/160000, 0, 0, 0, 9409/200000)
```

has `h1>18817/400000`, `h2<23/1000`, and

```text
S_24(k2) = -19415724649191/5120000000000 < 0.
```

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N12` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 13495957/400000, 59763231277909/160000000000, 1726609764518316192623039/1600000000000000000000, 246940361837837779857850076049/320000000000000000000000000` |
| `k2` | `2518817/400000, 15833194709/400000000, 428295806831237671/8000000000000000, 7050997967660909636439/1600000000000000000000, 1829092331792948907879004551/320000000000000000000000000` |
| `k3` | `2518817/400000, 2278817/32000, 249773858423869/640000000000, 521439094541395330036439/1600000000000000000000, 135265994075888821169422604551/320000000000000000000000000` |
| `k4` | `740591/200000, 3027989907/200000000, 848769151204445071/8000000000000000, 1919525237715207/3200000000000, 3391530288560594220464941/8000000000000000000000` |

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
| `k1` | `1896501/4000000, 31159489/25600000, 63987271/41943040, 58237353/32768000, 50689167643/26214400000, 66080533071/33554432000, 6318817/3200000, 14127683/12800000, 1901737/4000000` |
| `k2` | `9583049/12800000, 5837487319/13107200000, 809113/4096000, 3482039/81920000, 433113791/52428800000, 894124241/335544320000, 4871581947/2097152000000, 1941/400000, 22730099/25600000` |
| `k3` | `2466701/16000000, 248071/1600000, 1457600047/6553600000, 6572959/16384000, 8607624773/13107200000, 336263476153/419430400000, 11760153326849/13421772800000, 1521773/1600000, 1` |
| `k4` | `140591/200000, 1833464753/1048576000, 51564339/32768000, 34588170577/26214400000, 7891329561/6710886400, 29589787079773/26843545600000, 3290799/3200000, 444757/1600000, 176573/640000` |

Global strict compactified lower bound:

```text
4871581947/2097152000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N12` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[140591/200000, 3/4]` | `F_i(0) >= 140591/200000 > 0` |
| `k2,k3` | `[5/4, 259409/200000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has a strict positive infinity
ledger.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h1=G=18817/400000` belongs to the prior
  `[1881/40000,18817/400000]` mixed-shell closure. This packet certifies the
  face but does not claim new raw ownership there.
- The low threshold face `h2=H=23/1000` is not raw `N12` ownership. It is
  assigned by the deterministic first-low convention to all-large coverage or
  to adjacent mixed cells with a later strict low coordinate, as applicable.
- The raw owned part is `h1>18817/400000` and `h2<23/1000` inside the
  displayed closed box.
- The upper shell face `h1=E=9409/200000` is included in this shell under the
  lower-face-to-prior convention for future higher shells.
- Certification is on the full closed box for convenience, so adjacent-cell
  threshold overlaps are harmless under the stated priority convention.

Checksum:

```text
rank_178_cell: N12 only
newly_certified_cells: N12
selector: (s+1)^5
rank_106_all_large_selector_used: 0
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
BND24_MIXED_COLLAR_18817_400000_9409_200000_N12_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [18817/400000,9409/200000],
h2 in [0,23/1000],
h3,h4,h5 in [0,9409/200000],
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the fixed exact `P^5`
numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`, including
`t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 178 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

Remaining proof obligations: the next computation owner should certify,
empty, subdivide, or block the remaining deterministic mixed cells in the
shell `[18817/400000,9409/200000]`, beginning with `N13` if the orchestration
queue continues in lexical cell order. Higher shells, global assembly, and the
original target remain open.

## Recommendation
PASS_AUDIT for the declared local `N12` mixed-collar cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N12_certificate_1.md
