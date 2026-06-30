# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md`: not present
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- Same-shell completed packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N13_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N14_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N15_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N21_certificate_1.md`.
- Prior same-role and overlap packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N23_certificate_1.md` and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_summary_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected `BND_(2,4)` mixed-collar cell `N23`, with rank-204 active dispatch recorded in `STATUS.md`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N23_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:

```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
cell N23 closed box:
  h1 in [H,G], h2 in [G,E], h3 in [0,H], h4,h5 in [0,E]
closed box pattern:
  (Mid,Hi,Lo,Free,Free)
raw ownership:
  h2 > G, h3 < H, h1 in (H,G)
```

Normalized replay coordinates:

```text
h1 = 23/1000 + (4809/200000) x1
   = (4600+4809 x1)/200000
h2 = 9409/200000 + (1/4000000) x2
   = (188180+x2)/4000000
h3 = (23/1000) x3
h4 = (188181/4000000) x4
h5 = (188181/4000000) x5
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
b0=1,b1=5,b2=10,b3=10,b4=5,b5=1.
```

The requested fixed exact-order-five selector passes on the full closed
ambient `N23` box. The exact rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

Boundary cases included: all height-box faces, the lower shared high face
`h2=G`, the shell faces `h1=H`, `h1=G`, `h2=E`, `h3=H`, the zero/free faces,
the endpoint `t=0`, and compactified infinity.

## Exhaustiveness
Argument:
- This packet certifies the single rank-204 cell `N23` only.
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

Missing cases:
- NONE inside the declared closed `N23` box and overlap convention.
- Other cells in the shell `[9409/200000,188181/4000000]`, higher
  mixed-below-alpha shells, non-`BND_(2,4)` leaves, the full top-level
  `BND_(2,4)` cover, the full 46-leaf atlas, final assembly, and the original
  fifth-order target remain outside this local packet.

## Evidence
Scripts/tables:
- Exact rational arithmetic with sparse polynomial dictionaries over
  `fractions.Fraction`, run via `uv run python -B -`.
- Tensor-Bernstein lower and upper bounds on the unit height box, and on the
  unit height box times each compactified frequency slab.
- As a replay sanity check, the same code reproduced the prior
  `[18817/400000,9409/200000]` `N23` selected-leaf, Hurwitz, endpoint, witness,
  and all-frequency ledgers exactly.
- No script, table, route other than this assigned output, proof, status, or
  log file was written.

Representative checks:
- Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- The fixed-`b` Kharitonov bridge remains the non-terminal source bridge from
  the four accepted vertices to the interval family for this local cell.

Reproducibility notes:
- Bernstein coefficient lower bounds are exact rational lower bounds.
- For fixed `b`, `hat F_i(u;x)` is affine in the height variables, so the
  all-frequency table is equivalent to checking all 32 height corners with
  exact univariate Bernstein coefficients on the listed `u`-slabs.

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
displayed `S_24` Bernstein range straddles zero, so nonemptiness of the
selected contribution is supplied by the strict witness below.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[640591/100000, 3227/500]` |
| `S_12` | `[1283466620719/20000000000, 129597350587/2000000000]` |
| `S_13` | `[143486876810757/200000000000, 5808397082981/8000000000]` |
| `S_14` | `[573506869187197478051989159/320000000000000000000000, 60167149438364819370452707/32000000000000000000000]` |
| `S_15` | `[573176816626108119123769787729601/1280000000000000000000000000000, 71091538713351623259/128000000000000000]` |
| `S_21` | `[5773/500, 1159409/100000]` |
| `S_22` | `[144463540587/2000000000, 1452242820719/20000000000]` |
| `S_23` | `[5352106828820405539/80000000000000000, 147849062433/2000000000]` |
| `S_24` | `[-277233717353069701685927889/6400000000000000000000000, 174374443520287/16000000000000]` |

Owned strict selected witness:

```text
h=(14009/400000, 188181/4000000, 0, 188181/4000000, 188181/4000000)
```

has `h1 in (23/1000,9409/200000)`, `h2>9409/200000`, `h3<23/1000`, and

```text
S_24(k2) = -380728826262982281443694079/12800000000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N23` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `740591/200000, 1357525720719/40000000000, 9392444088397/25000000000, 693992324739637733773989159/640000000000000000000000, 1985257136564685854120782145729601/2560000000000000000000000000000` |
| `k2` | `6273/1000, 157009540587/4000000000, 8508474144317505539/160000000000000000, 65001223179862519874072111/12800000000000000000000000, 337238111078522308222783318920091/51200000000000000000000000000000` |
| `k3` | `6273/1000, 14241522657/200000000, 78573612356389/200000000000, 4242989669936378216850072111/12800000000000000000000000, 22013398388760188673475423974920091/51200000000000000000000000000000` |
| `k4` | `740591/200000, 12059964845029/800000000000, 16797305370068172139/160000000000000000, 7598938710545847206747/12800000000000000000, 21481454912797256598277067230023489/51200000000000000000000000000000` |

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
| `k1` | `3802619/8000000, 77754457/64000000, 998214259/655360000, 145461681/81920000, 25349936459/13107200000, 6613441707/3355443200, 3164009/1600000, 284535819/256000000, 304566457/640000000` |
| `k2` | `193091113/256000000, 118114057691/262144000000, 329992931/1638400000, 11712077821/262144000000, 78666302737/8388608000000, 34648301953/10737418240000, 28401608857/10485760000000, 155277/32000000, 56392457/64000000` |
| `k3` | `198682377/1280000000, 40268401/256000000, 59277313791/262144000000, 133240579/327680000, 174101489929/262144000000, 6794460303037/8388608000000, 237509270515333/268435456000000, 30719819/32000000, 1` |
| `k4` | `2811819/4000000, 183248979/104857600, 321627957/204800000, 21538082317/16384000000, 6136131417/5242880000, 9198198792461/8388608000000, 16357819/16000000, 70584027/256000000, 70359887/256000000` |

Global strict compactified lower bound:

```text
28401608857/10485760000000 > 0.
```

Independent focused replay located the tightest all-frequency coefficient at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 28401608857/10485760000000 > 0.
```

Thus the fixed selector has no exact failing vertex, slab, or coefficient in
this cell, and `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N23`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[2811819/4000000, 3/4]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[5/4, 5188181/4000000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h2=G=9409/200000` belongs first to the prior
  mixed-shell closure `[18817/400000,9409/200000]`, all-large coverage, or
  adjacent lower-priority closure under the accepted deterministic
  first-high/first-low convention. This packet certifies the face but does
  not claim new raw ownership there.
- The faces `h1=H`, `h1=G`, and `h3=H` are threshold faces assigned by the
  deterministic first-high/first-low overlap convention to adjacent mixed
  cells or all-large/lower-priority coverage. This packet certifies those
  faces but does not claim them as new raw interiors.
- The raw owned part is `h2>9409/200000`, `h3<23/1000`, and
  `23/1000<h1<9409/200000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so adjacent-cell
  overlap at `h2=E`, free-coordinate faces, or `h4,h5` faces is harmless
  under the stated priority convention.

Checksum:

```text
rank_204_cell: N23 only
newly_certified_cells: N23
selector: (s+1)^5
rank_106_all_large_selector_used: 0
exact_subdivision_used: 0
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
BND24_MIXED_COLLAR_9409_200000_188181_4000000_N23_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,9409/200000],
h2 in [9409/200000,188181/4000000],
h3 in [0,23/1000],
h4,h5 in [0,188181/4000000],
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed cell,
all four accepted Kharitonov vertices are Hurwitz and the same fixed exact
`P^5` numerator `(s+1)^5` satisfies strict all-frequency `F_SPR5(t)>0`,
including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for rank 204 only. It
is not a proof of the original fifth-order target, not a full mixed-shell
batch, not a full top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not
a theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

Remaining proof obligations: all cells and regions outside this single-cell
packet remain under their existing owners/status. In particular, higher
mixed-below-alpha shells, non-`BND_(2,4)` leaves, global atlas assembly, and
the final bridge to the original fifth-order interval-family target remain
open.

## Recommendation
PASS_AUDIT for the declared local `N23` mixed-below-alpha cell only.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N23_certificate_1.md
