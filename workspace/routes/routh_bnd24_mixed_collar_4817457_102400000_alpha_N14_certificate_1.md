# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N14_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: user-specified local/non-terminal algebraic `N14` mixed-collar certificate request.
- Computation artifacts: the route packets listed above and the exact algebraic replay ledgers below.
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N14_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log file, problem
file, sketch file, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
Certified cell:

```text
top-level leaf under test: selected BND_(2,4)
cell: algebraic sidecar N14
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000,12043643/256000000)
cell N14 closed ambient box:
  h1 in [G,alpha], h2,h3 in [H,alpha],
  h4 in [0,H], h5 in [0,alpha]
raw ownership:
  h1 > G, h2 > H, h3 > H, h4 < H,
  and h1,h2,h3,h4,h5 < alpha
closed-cell pattern:
  (Hi,NotLo,NotLo,Lo,Free)
```

Root isolation:

```text
P(4817457/102400000)
= -159978825108230087861371199/
   429496729600000000000000000000 < 0

P(12043643/256000000)
= 2193571242478752803743679601/
   16777216000000000000000000000000 > 0
```

Since

```text
P'(z)=1024z^3+13824z^2+131392z+251440 > 0
```

for `z>=0`, this isolates the unique positive root in the stated interval.

Normalized replay coordinates:

```text
h1 = G + (alpha-G)x1
h2 = H + (alpha-H)x2
h3 = H + (alpha-H)x3
h4 = H x4
h5 = alpha x5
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

The fixed-selector first test succeeds on the full closed ambient cell. The
rank-114 algebraic selector

```text
s^5+255s^4+1000s^3+1000s^2+beta s+963/125,  beta in Q(alpha),
```

was read as a fallback from the all-large residual packet but was not used. No
height-cell subdivision was used.

Boundary cases included in the closed auxiliary replay: all height-box faces,
the lower face `h1=G`, threshold faces `h2=H`, `h3=H`, `h4=H`, free faces
`h4=0`, `h5=0`, all faces with some `h_j=alpha`, `t=0`, and compactified
infinity. The overlap ledger below records which of these faces are raw-owned.

## Exhaustiveness
This packet certifies the single algebraic sidecar cell `N14` only. The
selected contribution is

```text
N14 cap {S_24 <= 0}.
```

The full closed ambient box is not asserted to lie in `BND_(2,4)`: the
selected-leaf ledger records both a selected witness and a closed-boundary
non-selected witness. The Hurwitz and all-frequency ledgers are stronger than
needed because they cover the full closed ambient box. Hence they cover the
selected `S_24<=0` contribution without requiring a new semialgebraic
subdivision.

For fixed `b`, the compactified frequency polynomial

```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```

is affine in the five height variables and degree five in `u`. Strict
positivity on each height/frequency slab is certified by exact
tensor-Bernstein lower bounds on the full unit height box and the stated
compactified frequency interval. The selected-leaf and Hurwitz ledgers are
exact tensor-Bernstein sign/range checks over `Q(alpha)` for the displayed
determinant formulas.

No symmetry or quotient reduction is used except the accepted
`omega -> t=omega^2` and `u=t/(1+t)` compactification.

Missing cases:
- NONE inside the declared closed auxiliary `N14` box and overlap convention.
- Other algebraic sidecar cells, alpha-exterior pieces, non-`BND_(2,4)`
  leaves, the full top-level `BND_(2,4)` cover, the 46-leaf atlas, final
  assembly, and the original fifth-order target remain open.

## Evidence
Replay method:
- Exact arithmetic with sparse polynomial dictionaries over `Q(alpha)`.
- Elements of `Q(alpha)` were reduced to cubic representatives modulo
  `P(alpha)=0`.
- Signs were certified by exact rational interval evaluation on the isolating
  interval `(4817457/102400000,12043643/256000000)`. This initial interval was
  already sufficient for every sign below; zero was accepted only for the
  exact zero representative.
- The replay was run through `uv run python -B -u -` using Python
  `fractions.Fraction`. No persistent scratch script was written.
- Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
  `routes/computation_spr5_encoding_1.md`.
- No sampled or floating evidence was used as proof evidence.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger
The table gives certified rational interval ranges enclosing all algebraic
tensor-Bernstein coefficients on the full closed `N14` box. The first eight
priority tests have strictly positive lower bounds.

| test | certified Bernstein range |
|---|---:|
| `S_11` | `[819956357/128000000, 327982543/51200000]` |
| `S_12` | `[8185235637211/128000000000, 841132580075724149/13107200000000000]` |
| `S_13` | `[93887190958884503533/131072000000000000, 2417514233464501220656714807/3355443200000000000000000]` |
| `S_14` | `[59232638319012598719780979/32768000000000000000000, 1605349721724029150725743016313281901/858993459200000000000000000000000]` |
| `S_15` | `[120980127833977397980119714721061/268435456000000000000000000000, 7408875159762088394134304421/13421772800000000000000000]` |
| `S_21` | `[593617457/51200000, 1484043643/128000000]` |
| `S_22` | `[951741862891724149/13107200000000000, 9339272140211/128000000000]` |
| `S_23` | `[1444079182697146313845817/21474836480000000000000, 7690003358347768827/104857600000000000]` |
| `S_24` | `[-23956964684173953620223977311/536870912000000000000000000, 398392603694583717/419430400000000000]` |

For `S_24`, the tensor-Bernstein sign count is:

```text
negative coefficients: 240
zero coefficients: 0
positive coefficients: 3
```

An owned strict selected witness is

```text
x=(1/2,1/2,1/2,0,0),
h1=(G+alpha)/2,
h2=h3=(H+alpha)/2,
h4=0,
h5=0.
```

It satisfies `h1>G`, `h2>H`, `h3>H`, `h4<H`, and all coordinates are below
`alpha`. At this point,

```text
S_24(k2)
= 29913832014305216421/1677721600000000000
  - 220765010761951/409600000000 alpha
  - 32605449287/819200000 alpha^2
  + 9/8 alpha^3
< -8175873929547233516042185971/
   1073741824000000000000000000 < 0.
```

A closed lower-boundary non-selected witness is

```text
x=(0,0,0,0,0),
h=(G,H,H,0,0),
S_24(k2)=398392603694583717/419430400000000000 > 0.
```

Thus the selected contribution is nonempty, and this packet certifies the
whole closed ambient box for the fixed numerator while assigning the
non-owned faces according to the overlap ledger.

### Four-Vertex Hurwitz Ledger
For each accepted vertex, the tuple lists certified rational lower bounds for
`Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N14` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `947956357/256000000, 8659213815711/256000000000, 98323860121744535533/262144000000000000, 71539163402632242118569479/65536000000000000000000, 419027513313592423904764406689061/536870912000000000000000000000` |
| `k2` | `644817457/102400000, 1034278497387724149/26214400000000000, 2291876500830918946237497/42949672960000000000000, 4850538357340771034065119189/1073741824000000000000000000, 98302365722840708321546493446997/16777216000000000000000000000000` |
| `k3` | `644817457/102400000, 7309404214011/102400000000, 1282379580441897903619/3276800000000000000, 569544529173622966042802536041665901/1717986918400000000000000000000000, 461703193742752472836817976145703/1073741824000000000000000000000` |
| `k4` | `947956357/256000000, 157820189580266849/10485760000000000, 4419624260279297021/41943040000000000, 2551921884722875182435148979/4294967296000000000000000, 1803475058121844549554652743669/4294967296000000000000000000` |

All entries are strictly positive, so all four accepted Kharitonov vertices
are Hurwitz throughout the closed auxiliary cell. In particular, this mixed
cell does not contain the all-large high-corner Hurwitz boundary because
`h4<=H<alpha`.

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

The table lists certified rational compactified tensor-Bernstein lower bounds
for `hat F_i` on the nine frequency slabs in the order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `1229149071/2560000000, 40063999997/32768000000, 410764022127/268435456000, 14948332473/8388608000, 13013227117003/6710886400000, 16965434596671/8589934592000, 1622327857/819200000, 18136424641/16384000000, 19467624349/40960000000` |
| `k2` | `12283961923/16384000000, 7480074601213/16777216000000, 10375097339/52428800000, 360824240939/8388608000000, 2303803756603/268435456000000, 24392430476411/8589934592000000, 206827383387/83886080000000, 2484357/512000000, 29055999991/32768000000` |
| `k3` | `1288587497/8192000000, 6436514199/40960000000, 467700924011/2097152000000, 8423979893/20971520000, 11046318338071/16777216000000, 431655823309331/536870912000000, 15097620426516523/17179869184000000, 1953757071/2048000000, 1` |
| `k4` | `179956357/256000000, 470579497473/268435456000, 330968902251/209715200000, 44416795872629/33554432000000, 10132663143933/8589934592000, 37988693690123153/34359738368000000, 4223999999/4096000000, 2258687927/8192000000, 11220642491/40960000000` |

Global strict compactified lower bound:

```text
206827383387/83886080000000 > 0.
```

Focused replay located this lower bound at:

```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index: (1,1,1,1,1,1)
degree vector: (1,1,1,1,1,5)
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed auxiliary cell.

### Endpoint And Infinity Ledger
At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed
algebraic `N14` box:

| vertices | `a5` certified range | endpoint consequence |
|---|---:|---|
| `k1,k4` | `[3/4-alpha, 3/4]`, and `3/4-alpha > 179956357/256000000` | `F_i(0)>0` |
| `k2,k3` | `[5/4, 5/4+alpha]` | `F_i(0)>=5/4>0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Overlap Priority And Checksum
Overlap priority:
- The lower shared high face `h1=G=4817457/102400000` is certified here only
  as an auxiliary closed face. It is assigned first to the prior rational
  shell/all-large overlap convention and is not new raw ownership in this
  packet.
- The threshold faces `h2=H=23/1000`, `h3=H=23/1000`, and
  `h4=H=23/1000` are certificate faces, not new raw ownership. They are
  assigned by the deterministic mixed-cell priority to the lower-window,
  all-large, or adjacent deterministic cell bookkeeping as appropriate.
- Every face with some `h_j=alpha` is certified here only as auxiliary local
  face evidence. Such faces are assigned to alpha-exterior bookkeeping and
  are not claimed as raw owned coverage by this packet.
- The raw owned part is `h1>G`, `h2>H`, `h3>H`, `h4<H`, and all coordinates
  below `alpha`, inside the displayed ambient box.
- Certification on the full closed ambient box is used only to avoid a new
  semialgebraic subdivision of the selected `S_24<=0` contribution.

Checksum:

```text
algebraic_sidecar_cell: N14 only
newly_certified_cells: N14
shell: [4817457/102400000,alpha]
selector: (s+1)^5
fixed_selector_first_test_passed: 1
rank_114_algebraic_selector_used: 0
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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N14_FIXED_SELECTOR_CERT_FOUND
```

Mathematical claim supported: for the single local algebraic sidecar cell

```text
r=1/4,
h1 in [4817457/102400000,alpha],
h2,h3 in [23/1000,alpha],
h4 in [0,23/1000],
h5 in [0,alpha],
```

with raw ownership restricted as above, the selected `BND_(2,4)` contribution
is nonempty. On the full closed auxiliary cell, all four accepted Kharitonov
vertices are Hurwitz and the same fixed exact `P^5` numerator `(s+1)^5`
satisfies strict all-frequency `F_SPR5(t)>0`, including `t=0` and infinity.

Local/non-terminal status: this is a local certificate for sidecar `N14` only.
It is not a proof of the original fifth-order target, not a full algebraic
mixed-shell batch, not a global `BND_(2,4)` cover, not a 46-leaf atlas cover,
not a theorem proof, not a counterexample, not an obstruction, and not branch
exhaustion.

Remaining proof obligations: certify, empty, subdivide, or block the other
algebraic mixed-below-alpha sidecar cells, respecting the active queue and
overlap priorities. Broader shell-to-global assembly and mathematical
verification remain separate obligations for the appropriate owner.

## Recommendation
PASS_AUDIT for the declared local algebraic `N14` mixed-collar sidecar cell
only.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N14_certificate_1.md
