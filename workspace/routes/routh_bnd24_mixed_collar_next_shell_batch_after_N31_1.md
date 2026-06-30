PARTIAL_AUDIT

# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- Completed same-lane certificates:
  `M12`, first-shell continuation, `N12`, `N13`, `N14`, `N15`, `N21`, and `N31`.
- Local-papers route-impact sidecars:
  `sketch/local_papers_algorithmic_route_implications_1.md` and
  `routes/synthesis_local_papers_route_impact_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_remaining_atlas_after_bnd24_algebraic_closure_1.md`
- Computation artifacts: prior same-shell certificates and exact rational replay tables below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_next_shell_batch_after_N31_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log, sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Parameters:

```text
top-level leaf: selected BND_(2,4)
r=1/4
H=23/1000, G=3/80, E=9/200
current shell: 0 <= h_j <= E, some h_p>G, some h_q<H
```

Bands:

```text
Lo=[0,H], Mid=[H,G], Hi=[G,E],
Free=[0,E], NotLo=[H,E], NotHi=[0,G].
```

Endpoints and Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
```

Selected `BND_(2,4)`:

```text
S_11,...,S_15,S_21,S_22,S_23 > 0, S_24 <= 0,
S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i), Delta_0=1.
```

Primary selector tested:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

## Deterministic Enumeration
Use the first-high/first-low convention in the current shell:

```text
p = first index with h_p > G,
q = first index with h_q < H.
```

Raw ownership for `Npq`:

```text
h_p>G, h_q<H,
h_i<G for i<p,
h_i>H for i<q.
```

Previously certified current-shell cells:

```text
N12, N13, N14, N15, N21,
N31_low = (Lo,Lo,Hi,Free,Free).
```

Remaining refined deterministic cells enumerated in this packet:

| cell | closed box `(h1,h2,h3,h4,h5)` | raw/open convention | status from replay |
|---|---|---|---|
| `N31_neutral_h2` | `(Lo,Mid,Hi,Free,Free)` | `h3>G, h1<H, h1,h2<G` | certified |
| `N41` | `(Lo,NotHi,NotHi,Hi,Free)` | `h4>G, h1<H, h1,h2,h3<G` | certified |
| `N51` | `(Lo,NotHi,NotHi,NotHi,Hi)` | `h5>G, h1<H, h1,h2,h3,h4<G` | certified |
| `N23_neutral_prefix` | `(Mid,Hi,Lo,Free,Free)` | `h2>G, h3<H, h1 in (H,G)` | certified |
| `N24_neutral_prefix` | `(Mid,Hi,NotLo,Lo,Free)` | `h2>G, h4<H, h1 in (H,G), h3>H` | certified |
| `N25_neutral_prefix` | `(Mid,Hi,NotLo,NotLo,Lo)` | `h2>G, h5<H, h1 in (H,G), h3,h4>H` | certified |
| `N32_neutral_prefix` | `(Mid,Lo,Hi,Free,Free)` | `h3>G, h2<H, h1 in (H,G)` | certified |
| `N34_neutral_prefix` | `(Mid,Mid,Hi,Lo,Free)` | `h3>G, h4<H, h1,h2 in (H,G)` | certified |
| `N35_neutral_prefix` | `(Mid,Mid,Hi,NotLo,Lo)` | `h3>G, h5<H, h1,h2 in (H,G), h4>H` | certified |
| `N42_neutral_prefix` | `(Mid,Lo,NotHi,Hi,Free)` | `h4>G, h2<H, h1 in (H,G), h3<G` | certified |
| `N43_neutral_prefix` | `(Mid,Mid,Lo,Hi,Free)` | `h4>G, h3<H, h1,h2 in (H,G)` | certified |
| `N45_neutral_prefix` | `(Mid,Mid,Mid,Hi,Lo)` | `h4>G, h5<H, h1,h2,h3 in (H,G)` | certified |
| `N52_neutral_prefix` | `(Mid,Lo,NotHi,NotHi,Hi)` | `h5>G, h2<H, h1 in (H,G), h3,h4<G` | certified |
| `N53_neutral_prefix` | `(Mid,Mid,Lo,NotHi,Hi)` | `h5>G, h3<H, h1,h2 in (H,G), h4<G` | certified |
| `N54_neutral_prefix` | `(Mid,Mid,Mid,Lo,Hi)` | `h5>G, h4<H, h1,h2,h3 in (H,G)` | certified |

Boundary convention:
- Designated high faces `h_p=G` go to first-shell/lower-window or earlier adjacent same-shell cells.
- Designated low faces `h_q=H` go to lower/all-large or earlier adjacent same-shell cells.
- The shared `N31` face `h2=H` goes to the prior `N31_low` certificate.
- Faces with all coordinates `>=H` go to all-large packets before mixed cells.

## Exhaustiveness
Under the first-high/first-low convention, these 15 cells plus the six prior current-shell cells cover all full-dimensional deterministic current-shell mixed cells:

```text
N12,N13,N14,N15,N21,N31_low,
N31_neutral_h2,N41,N51,
N23,N24,N25,N32,N34,N35,N42,N43,N45,N52,N53,N54.
```

Argument:
- If `p=1`, prior packets cover `q=2,3,4,5`.
- If `q=1,p=2`, prior `N21` covers the cell.
- If `q=1,p=3`, prior `N31_low` covers `h2 in Lo`; `N31_neutral_h2` covers the remaining `h2 in Mid`.
- If `q=1,p=4,5`, the new `N41,N51` cells cover the not-high prefix with `NotHi=[0,G]`.
- If `p,q>1`, every earlier coordinate before `min(p,q)` is in `Mid`; the twelve neutral-prefix cells cover all such ordered pairs.

Missing cases:
- NONE for this current-shell deterministic enumeration, subject to the overlap convention above.
- This is still partial/non-terminal relative to the full proof: higher mixed shells, alpha-exterior pieces, off-chart `BND_(2,4)`, other top-level leaves, and atlas assembly remain open.

## Evidence
Replay method:
- Exact rational arithmetic (`Fraction`) and sparse polynomial dictionaries.
- Hurwitz determinants and `F_SPR5(t)` as in `routes/computation_spr5_encoding_1.md`.
- Compactification:
  ```text
  t=omega^2, u=t/(1+t), hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
  ```
- Frequency slabs:
  ```text
  [0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
  [7/16,1/2], [1/2,3/4], [3/4,1].
  ```
- The replay was run inline by adapting the prior exact same-shell audit code to the cell-bound list above. No new script file was written.

### Selected-Leaf Ledger
`early_min` is a common exact Bernstein lower bound for `S_11,...,S_15,S_21,S_22,S_23`. `S24_range` is the exact Bernstein range for `S_24`.

| cell | `early_min` | `S24_range` | strict selected witness `h` | witness `S_24` |
|---|---:|---:|---|---:|
| `N31_neutral_h2` | `3227/500` | `[-3039453913921/80000000000, 1628383/128000]` | `(0,23/1000,9/200,0,9/200)` | `-805728353/80000000` |
| `N41` | `3227/500` | `[-43844703289/1250000000, 46335/2048]` | `(0,0,3/160,9/200,9/200)` | `-18157299/2560000` |
| `N51` | `3227/500` | `[-208591303817/6400000000, 57141/3200]` | `(0,0,3/160,1/40,9/200)` | `-1713663/2560000` |
| `N23_neutral_prefix` | `257/40` | `[-119670780089/3200000000, 35862967/2560000]` | `(121/4000,9/200,0,0,9/200)` | `-87456893667/8000000000` |
| `N24_neutral_prefix` | `257/40` | `[-123588143033/3200000000, 1651024257/320000000]` | `(121/4000,9/200,9/200,0,0)` | `-5397066039/640000000` |
| `N25_neutral_prefix` | `257/40` | `[-116057638953/3200000000, -1176615104891/500000000000]` | `(121/4000,9/200,9/200,9/200,0)` | `-7476802616841/320000000000` |
| `N32_neutral_prefix` | `257/40` | `[-623029149901/16000000000, 3731903/320000]` | `(121/4000,0,9/200,0,9/200)` | `-361968843/25600000` |
| `N34_neutral_prefix` | `257/40` | `[-231932358577/6400000000, 3402740921/800000000]` | `(121/4000,121/4000,9/200,0,0)` | `-94019366813/25600000000` |
| `N35_neutral_prefix` | `257/40` | `[-8663600259/256000000, -3249290215157/1000000000000]` | `(121/4000,121/4000,9/200,9/200,0)` | `-474689828741/25600000000` |
| `N42_neutral_prefix` | `257/40` | `[-288034385933/8000000000, 45111951719/3200000000]` | `(121/4000,0,0,9/200,9/200)` | `-3581019111021/320000000000` |
| `N43_neutral_prefix` | `257/40` | `[-223918948249/6400000000, 20938178183/3200000000]` | `(121/4000,121/4000,0,9/200,0)` | `-662467009067/640000000000` |
| `N45_neutral_prefix` | `257/40` | `[-1978741377/64000000, -190904400283/80000000000]` | `(121/4000,121/4000,121/4000,9/200,0)` | `-81912586122471/6400000000000` |
| `N52_neutral_prefix` | `257/40` | `[-2144691162139/64000000000, 3011807/320000]` | `(121/4000,0,0,3/160,9/200)` | `-544297749129/204800000000` |
| `N53_neutral_prefix` | `257/40` | `[-83175903973/2560000000, 83515083049/40000000000]` | `(121/4000,121/4000,0,0,9/200)` | `-39914893419299/6400000000000` |
| `N54_neutral_prefix` | `257/40` | `[-26658539909/800000000, -271977348131/40000000000]` | `(121/4000,121/4000,121/4000,0,9/200)` | `-114776402398149/6400000000000` |

Consequences:
- Every newly enumerated selected contribution is nonempty.
- `N25`, `N35`, `N45`, and `N54` neutral-prefix cells are wholly selected because the `S_24` upper bound is negative.
- All other newly enumerated cells are mixed ambient boxes, but the fixed selector was certified on the full closed ambient box, so no `S_24=0` subdivision is needed.

### Hurwitz Ledger
Each entry is a positive lower bound that is no larger than all five exact Bernstein lower bounds for `Delta1,...,Delta5` at that vertex on the closed cell.

| cell | `k1` | `k2` | `k3` | `k4` |
|---|---:|---:|---:|---:|
| `N31_neutral_h2`, `N41`, `N51` | `3727/1000` | `25/4` | `25/4` | `3727/1000` |
| all twelve `Npq_neutral_prefix` cells | `297/80` | `6273/1000` | `6273/1000` | `297/80` |

### All-Frequency Ledger
Each entry is the minimum of the exact compactified tensor-Bernstein lower bounds over the seven slabs for the fixed selector `(s+1)^5`.

| cell | `k1` | `k2` | `k3` | `k4` | cell global |
|---|---:|---:|---:|---:|---:|
| `N31_neutral_h2` | `1901/4000` | `1409/640000` | `99423/640000` | `178749/640000` | `1409/640000` |
| `N41` | `761/1600` | `1027/320000` | `49959/320000` | `89457/320000` | `1027/320000` |
| `N51` | `191/400` | `2639/640000` | `100953/640000` | `179259/640000` | `2639/640000` |
| `N23_neutral_prefix` | `9527/20000` | `1557/640000` | `100387/640000` | `177401/640000` | `1557/640000` |
| `N24_neutral_prefix` | `76537/160000` | `1381/640000` | `101701/640000` | `176873/640000` | `1381/640000` |
| `N25_neutral_prefix` | `15303/32000` | `329/128000` | `839/5120` | `35357/128000` | `329/128000` |
| `N32_neutral_prefix` | `1901/4000` | `1293/640000` | `99771/640000` | `178017/640000` | `1293/640000` |
| `N34_neutral_prefix` | `9569/20000` | `121/40000` | `101911/640000` | `22171/80000` | `121/40000` |
| `N35_neutral_prefix` | `7653/16000` | `11/3200` | `2629/16000` | `277/1000` | `11/3200` |
| `N42_neutral_prefix` | `761/1600` | `969/320000` | `50133/320000` | `89151/320000` | `969/320000` |
| `N43_neutral_prefix` | `9527/20000` | `33/10000` | `1573/10000` | `22237/80000` | `33/10000` |
| `N45_neutral_prefix` | `30627/64000` | `569/128000` | `21131/128000` | `35513/128000` | `569/128000` |
| `N52_neutral_prefix` | `191/400` | `2523/640000` | `101301/640000` | `178407/640000` | `2523/640000` |
| `N53_neutral_prefix` | `19129/40000` | `2697/640000` | `101707/640000` | `178001/640000` | `2697/640000` |
| `N54_neutral_prefix` | `153179/320000` | `2581/640000` | `102631/640000` | `177653/640000` | `2581/640000` |

Global lower bound over the newly processed cells:

```text
1293/640000 > 0.
```

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_{i5}b5=a_{i5}`. Exact endpoint ranges:

| cells | `k1,k4 a5` | `k2,k3 a5` |
|---|---:|---:|
| `N31_neutral_h2`, `N41`, `N23`, `N24`, `N32`, `N34`, `N42`, `N43` | `[141/200,3/4]` | `[5/4,259/200]` |
| `N51`, `N52`, `N53`, `N54` | `[141/200,57/80]` | `[103/80,259/200]` |
| `N25`, `N35`, `N45` | `[727/1000,3/4]` | `[5/4,1273/1000]` |

All endpoint ranges are strictly positive. At infinity, `b0=1`, so `hat F_i(1)=1` for all four vertices. The numerator is exact order five because `b0=1`.

## Checksum And Blockers
```text
already_certified_current_shell_cells:
  N12, N13, N14, N15, N21, N31_low
newly_certified_cells:
  N31_neutral_h2, N41, N51,
  N23_neutral_prefix, N24_neutral_prefix, N25_neutral_prefix,
  N32_neutral_prefix, N34_neutral_prefix, N35_neutral_prefix,
  N42_neutral_prefix, N43_neutral_prefix, N45_neutral_prefix,
  N52_neutral_prefix, N53_neutral_prefix, N54_neutral_prefix
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
pending_current_shell_cells: 0 under this enumeration
new_selector_count: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

Precise remaining blockers/next subtargets:
- Adopt or revise the first-high/first-low plus `N31`-refinement enumeration convention. If revised, the coarser certified boxes `N41` and `N51` can be split mechanically, and each child inherits the same fixed-selector certificate.
- Continue above `E=9/200` in the mixed-below-alpha collar.
- Handle alpha-exterior pieces, off-chart `BND_(2,4)`, residual `INF_(1,1)`, the other 44 top-level leaves, and final atlas assembly.

## Conclusion Mapping
- Computation result:
  ```text
  CURRENT_SHELL_REFINED_ENUMERATION_FIXED_SELECTOR_CERTS_RECORDED
  ```
- Mathematical claim supported:
  - The exact deterministic cells listed above have replayable local fixed-selector certificates for their selected `BND_(2,4)` contributions.
  - This supports local same-shell bookkeeping only.
- Non-terminal warning:
  - This artifact is local and non-terminal.
  - It is not a proof of the original fifth-order target.
  - It is not a full top-level `BND_(2,4)` cover.
  - It is not a 46-leaf atlas cover.
  - It is not a counterexample, obstruction, or branch exhaustion.

## Recommendation
PARTIAL_AUDIT, restartable from the checksum and blocker list above.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_next_shell_batch_after_N31_1.md
