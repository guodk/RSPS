# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/regulator_after_routh_local_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_manifest_local_positive_embedding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_height_frontier_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_adjacent_leaf_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_boundary_sector_leaf_certification_batch_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_centered_ray_full_range_thickening_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: `/home/gdk/guodk/RSPR/workspace/sketch/routh_s4k2_boundary_manifest_refinement_plan_1.md`
- Computation artifacts: the listed `BND_(2,4)` local certificates, exact `SPR5` encoding, boundary manifest, and fixed-`b` Kharitonov bridge
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_s4k2_bnd24_upper_shell_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch file, proof candidate, verifier artifact, or unrelated route artifact was edited. The active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace`, so no workspace log was written.

## Finite Universe
Constants:
```text
H0=3/200,  L=1/50,  C=9/400,  H=23/1000.
```

Height chart:
```text
r=1/4,
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5)
  =(15/4-h1,25/2+h2,25/2+h3,15/4-h4,3/4-h5),

k2=(u1,l2,l3,u4,u5)
  =(25/4+h1,15/2-h2,15/2-h3,25/4+h4,5/4+h5),

k3=(u1,u2,l3,l4,u5)
  =(25/4+h1,25/2+h2,15/2-h3,15/4-h4,5/4+h5),

k4=(l1,l2,u3,u4,l5)
  =(15/4-h1,15/2-h2,25/2+h3,25/4+h4,3/4-h5).
```

Fixed exact `P^5` selector:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

Upper-shell cells:
```text
U_p:
  L <= h_i <= C      for i<p,
  C <= h_p <= H,
  L <= h_i <= H      for i>p,
p=1,...,5.
```

Normalized variables on every `U_p` use `x1,...,x5 in [0,1]`:
```text
i<p:  h_i=(8+x_i)/400
i=p:  h_p=(45+x_p)/2000
i>p:  h_i=(20+3x_i)/1000.
```

Explicit normalized cells:
```text
U_1: h1=(45+x1)/2000; h2=(20+3x2)/1000; h3=(20+3x3)/1000; h4=(20+3x4)/1000; h5=(20+3x5)/1000.
U_2: h1=(8+x1)/400;   h2=(45+x2)/2000;   h3=(20+3x3)/1000; h4=(20+3x4)/1000; h5=(20+3x5)/1000.
U_3: h1=(8+x1)/400;   h2=(8+x2)/400;     h3=(45+x3)/2000;   h4=(20+3x4)/1000; h5=(20+3x5)/1000.
U_4: h1=(8+x1)/400;   h2=(8+x2)/400;     h3=(8+x3)/400;     h4=(45+x4)/2000;   h5=(20+3x5)/1000.
U_5: h1=(8+x1)/400;   h2=(8+x2)/400;     h3=(8+x3)/400;     h4=(8+x4)/400;     h5=(45+x5)/2000.
```

Endpoint ordering is strict throughout all five cells:
```text
u1-l1 >= 127/50,  u2-l2 >= 126/25,  u3-l3 >= 126/25,
u4-l4 >= 127/50,  u5-l5 >= 27/50.
```

Boundary cases included: all height-cell faces, shared `C` faces with the prior core, `t=0`, and compactified infinity.

## Exhaustiveness
The prior certified core is `[L,C]^5` from `routes/routh_boundary_sector_leaf_certification_batch_1.md`.

The first-large priority rule gives:
```text
[L,H]^5 = [L,C]^5 union U_1 union U_2 union U_3 union U_4 union U_5.
```

Overlaps occur only on shared boundary faces such as `h_p=C`; the overlap rule is the one in the Sketcher plan: prior certified core first, then first-large `U_p`.

Coverage checksum inside the local height window:
```text
certified core cells:       1  ([L,C]^5, prior packet)
certified upper-shell cells: 5  (U_1,...,U_5, this packet)
empty upper-shell cells:     0
subdivided upper-shell cells:0
pending upper-shell cells:   0
uncovered remainder:         NONE
```

This is only the residual `R_upper` checksum in the local `BND_(2,4)` height window. It does not cover the transition collar `R_mix`, the full top-level `BND_(2,4)` leaf, the full 46-leaf boundary-sector manifest, or the original universal target.

Symmetry or quotient reductions used: only `omega -> t=omega^2`, compactification `u=t/(1+t)`, and the already recorded fixed-`b` Kharitonov bridge. No denominator scaling quotient, WSPR replacement, lower-order numerator, monic-only restriction, or frequency-dependent numerator is used.

## Evidence

Exact rational tensor-Bernstein bounds were computed on the normalized height boxes. For a polynomial on `[0,1]^n`, a positive minimum Bernstein control coefficient proves strict positivity, and a negative maximum Bernstein control coefficient proves strict negativity. The replay command used locally was:
```text
uv run python /tmp/rspr_bnd24_upper_shell_audit.py
```
The script used exact `sympy.Rational` arithmetic, the Hurwitz determinant formulas from `routes/computation_spr5_encoding_1.md`, and the compactified `SPR5` polynomial
```text
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).
```

For all-frequency positivity, the refined slabs were:
```text
[0,1/4], [1/4,3/8], [3/8,1/2], [1/2,3/4], [3/4,1].
```
No additional dyadic frequency split and no height subdivision was needed, because all refined-slab lower bounds below are strictly positive.

### Selected-Leaf Ledger
Let `Delta_0=1` and
```text
S_im=2 Delta_m(k_i)-Delta_{m-1}(k_i).
```
The selected `BND_(2,4)` leaf requires
```text
S_11,...,S_15,S_21,S_22,S_23>0,  S_24<=0.
```

Exact Bernstein bounds:

| cell | `k1: S1,...,S5` lower bounds | `k2: S1,S2,S3` lower bounds | `S_24(k2)` range |
|---|---|---|---|
| `U_1` | `3227/500, 1613777/25000, 36128517663/50000000, 918688599209259/500000000000, 251764911553218093/500000000000000` | `2309/200, 14513293/200000, 72395171/1000000` | `[-3913700160841/500000000000, -2561195499/800000000]` |
| `U_2` | `1291/200, 5166539/80000, 1156668461/1600000, 18381420035167/10000000000, 80599202507341599/160000000000000` | `577/50, 3626579/50000, 28968172757/400000000` | `[-611198932749/80000000000, -2458441517/800000000]` |
| `U_3` | `1291/200, 645631/10000, 1156487031/1600000, 147046292430611/80000000000, 40297288494627957/80000000000000` | `577/50, 1450857/20000, 579713561/8000000` | `[-1914656717/256000000, -647410681/200000000]` |
| `U_4` | `1291/200, 645641/10000, 23128423573/32000000, 147014722007971/80000000000, 40289143607816677/80000000000000` | `577/50, 1450757/20000, 11599462919/160000000` | `[-582813796299/80000000000, -2464985417/800000000]` |
| `U_5` | `1291/200, 645641/10000, 5781550123/8000000, 23552457262439/12800000000, 32236100144575713/64000000000000` | `577/50, 1450757/20000, 1451347/20000` | `[-227904714417/32000000000, -42219717/12500000]` |

Thus every `U_p` has exact nonempty intersection with the selected leaf `BND_(2,4)`, and every point in the cell is placed there by the priority rule.

### Hurwitz Certificates
Exact Bernstein lower bounds for `Delta1,...,Delta5`:

| cell | vertex | lower bounds |
|---|---|---|
| `U_1` | `k1` | `3727/1000, 213369/6250, 37835619663/100000000, 1107893123817759/1000000000000, 806313174886297593/1000000000000000` |
| `U_1` | `k2` | `2509/400, 15767793/400000, 6988837/125000, 24051057339159/1000000000000, 30616995992749407/1000000000000000` |
| `U_1` | `k3` | `2509/400, 710517/10000, 31399039287/80000000, 358930304501159/1000000000000, 456918277629975407/1000000000000000` |
| `U_1` | `k4` | `3727/1000, 15343779/1000000, 107715913663/1000000000, 60847017348191/100000000000, 442509326454386093/1000000000000000` |
| `U_2` | `k1` | `1491/400, 5464739/160000, 1211320651/3200000, 44334651444459/40000000000, 258130485563160099/320000000000000` |
| `U_2` | `k2` | `627/100, 3940079/100000, 44737165757/800000000, 3864023042951/160000000000, 4918901333676623/160000000000000` |
| `U_2` | `k3` | `627/100, 2841443/40000, 15699397871/40000000, 57430083753351/160000000000, 73108496618015823/160000000000000` |
| `U_2` | `k4` | `1491/400, 6139007/400000, 17238352343/160000000, 6086012898027/10000000000, 177041878123883919/400000000000000` |
| `U_3` | `k1` | `1491/400, 341453/10000, 1211120311/3200000, 177328529427111/160000000000, 129057835839623457/160000000000000` |
| `U_3` | `k2` | `627/100, 1576257/40000, 895118511/16000000, 12412056739/512000000, 15800548228747/512000000000` |
| `U_3` | `k3` | `627/100, 710229/10000, 490459681/1250000, 22972535038391/64000000000, 29244037103871743/64000000000000` |
| `U_3` | `k4` | `1491/400, 2455901/160000, 34486435519/320000000, 487031858713/800000000, 28335472997893631/64000000000000` |
| `U_4` | `k1` | `1491/400, 170729/5000, 24221169173/64000000, 177292633844471/160000000000, 129031750673492177/160000000000000` |
| `U_4` | `k2` | `627/100, 1576157/40000, 17907481919/320000000, 3895562083451/160000000000, 4959050532233123/160000000000000` |
| `U_4` | `k3` | `627/100, 177551/2500, 1962489/5000, 57451573740851/160000000000, 73135853372103323/160000000000000` |
| `U_4` | `k4` | `1491/400, 2455981/160000, 17242085807/160000000, 15585031211539/25600000000, 56670988659938567/128000000000000` |
| `U_5` | `k1` | `1491/400, 170729/5000, 6054736523/16000000, 28396714953039/25600000000, 103240726013685213/128000000000000` |
| `U_5` | `k2` | `627/100, 1576157/40000, 3583759/64000, 1564075145583/64000000000, 1991067660327159/64000000000000` |
| `U_5` | `k3` | `627/100, 177551/2500, 1569660771/4000000, 22988760794383/64000000000, 29264692491249559/64000000000000` |
| `U_5` | `k4` | `1491/400, 2455981/160000, 6897278939/64000000, 15587983328439/25600000000, 28332776758693541/64000000000000` |

All displayed lower bounds are positive, so all four accepted Kharitonov vertices are Hurwitz throughout every `U_p`.

### All-Frequency `SPR5` Positivity
Exact compactified Bernstein lower bounds for `hat F_i` on the refined frequency slabs:

| cell | vertex | `[0,1/4]` | `[1/4,3/8]` | `[3/8,1/2]` | `[1/2,3/4]` | `[3/4,1]` |
|---|---|---:|---:|---:|---:|---:|
| `U_1` | `k1` | `9747/20000` | `157523/128000` | `292537/163840` | `71191/64000` | `9677/20000` |
| `U_1` | `k2` | `49093/64000` | `87163/409600` | `267/32000` | `27/1600` | `113513/128000` |
| `U_1` | `k3` | `55201/320000` | `11077/64000` | `34139/81920` | `7721/8000` | `1` |
| `U_1` | `k4` | `727/1000` | `1295621/819200` | `16533/16000` | `727/2560` | `90691/320000` |
| `U_2` | `k1` | `9747/20000` | `39377/32000` | `292501/163840` | `35609/32000` | `77441/160000` |
| `U_2` | `k2` | `24551/32000` | `174371/819200` | `2691/320000` | `271/16000` | `28367/32000` |
| `U_2` | `k3` | `110409/640000` | `22157/128000` | `8537/20480` | `1931/2000` | `1` |
| `U_2` | `k4` | `727/1000` | `323849/204800` | `1033/1000` | `36359/128000` | `181451/640000` |
| `U_3` | `k1` | `9747/20000` | `39389/32000` | `292567/163840` | `142391/128000` | `38721/80000` |
| `U_3` | `k2` | `98189/128000` | `8719/40960` | `677/80000` | `17/1000` | `28373/32000` |
| `U_3` | `k3` | `27607/160000` | `277/1600` | `68287/163840` | `15443/16000` | `1` |
| `U_3` | `k4` | `727/1000` | `64789/40960` | `8267/8000` | `2273/8000` | `45371/160000` |
| `U_4` | `k1` | `3899/8000` | `157511/128000` | `292507/163840` | `142409/128000` | `154889/320000` |
| `U_4` | `k2` | `98243/128000` | `34891/163840` | `2731/320000` | `273/16000` | `113477/128000` |
| `U_4` | `k3` | `110461/640000` | `22169/128000` | `68317/163840` | `15449/16000` | `1` |
| `U_4` | `k4` | `727/1000` | `259081/163840` | `16529/16000` | `36371/128000` | `181503/640000` |
| `U_5` | `k1` | `39/80` | `31531/25600` | `292617/163840` | `71197/64000` | `15489/32000` |
| `U_5` | `k2` | `49099/64000` | `17447/81920` | `11/1280` | `137/8000` | `22697/25600` |
| `U_5` | `k3` | `11053/64000` | `11089/64000` | `34151/81920` | `3861/4000` | `1` |
| `U_5` | `k4` | `727/1000` | `259209/163840` | `3307/3200` | `18187/64000` | `18151/64000` |

Global strict lower bounds by cell:
```text
U_1: 267/32000
U_2: 2691/320000
U_3: 677/80000
U_4: 2731/320000
U_5: 11/1280
```

Therefore `hat F_i(u)>0` for every `u in [0,1]`, every height point in every `U_p`, and every accepted vertex `i=1,...,4`. Hence `F_i(t)>0` for every `t>=0`.

Strict endpoint ledgers:
```text
t=0:       F_i(0)=a_{i5}*b5=a_{i5}; uniformly a_{i5} >= 727/1000 > 0.
infinity: b0=1, so hat F_i(1)=1 for all four vertices.
```

The numerator has exact order five because `b0=1`.

## Conclusion Mapping
- Computation result:
  ```text
  BND_2_4_UPPER_SHELL_FIXED_SELECTOR_CERT_FOUND
  ```
- Mathematical claim supported:
  - On each exact upper-shell cell `U_1,...,U_5`, the four accepted Kharitonov vertices are Hurwitz.
  - The fixed exact `P^5` numerator `(s+1)^5` has strict all-frequency `SPR5` positivity for all four accepted vertices.
  - Under the boundary-sector priority rule, all five `U_p` cells are selected as `BND_(2,4)`.
  - With the recorded fixed-`b` Kharitonov bridge, this is a local interval-family certificate for the declared `R_upper` height-window cells.
- Coverage statement:
  - The previously certified core `[L,C]^5` plus the five certified upper-shell cells covers all of `[L,H]^5`.
  - No upper-shell cell is empty, subdivided, or pending.
  - This does not cover `R_mix`, the full top-level `BND_(2,4)` leaf, the full boundary-sector manifest, or the original universal fifth-order interval-family target.
- Remaining proof obligations:
  - Certify, empty, or subdivide the transition/mixed collar cells `T_pq`.
  - Continue the remaining boundary-sector manifest coverage outside this local height window.
  - Supply a complete global coverage checksum and fresh specialist verification before any proof route can use this as global evidence.
  - Do not claim proof, counterexample, obstruction, Verifier readiness, or branch exhaustion from this local upper-shell packet.

## Recommendation
PASS_AUDIT for the declared `BND_(2,4)` upper-shell batch only.

NEEDS_MORE_EVIDENCE remains for the transition collar, the full `BND_(2,4)` leaf, the full boundary-sector manifest, and the original fifth-order interval-family target.

COMPUTATION_AUDITOR_DONE output=routes/routh_s4k2_bnd24_upper_shell_certificate_1.md
