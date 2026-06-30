# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/AGENTS.md`
- `/home/gdk/guodk/project/InformalProver/.agents/skills/informal-prover/SKILL.md`
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_selector_search_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_alpha_refine_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_000x_h4_width_bisect_1.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  No repository
scratch file, helper script, checkpoint, or log was written.  The exact replay
used stdin-only `Fraction` arithmetic via:

```text
UV_CACHE_DIR=/tmp/informalprover_uv_cache XDG_CACHE_HOME=/tmp \
uv run --no-project python -B -
```

The only repository file written by this audit is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_extension_1.md
```

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`.
- Claim file: qbit `0001` full q-half cell, upper h4 strip extension using
  the new rational selector.
- Computation artifacts: exact rational tensor-Bernstein Hurwitz replay,
  exact compactified direct-`P^5` frequency replay, and integer upper-endpoint
  bisection rows.
- Output file: this file.

## Finite Universe
- Alpha over-box: I kept the same accepted rational alpha over-box used by
  the previous new-selector pass:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
  The refined alpha interval from
  `computation_first_sd14_transition_qbits_000x_alpha_refine_1.md` was read
  but not used to sharpen this replay.
- Strict-coordinate map:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4).
  ```
  The coordinate `h4` is the direct rational subband variable.
- Accepted vertices:
  ```text
  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Full qbit `0001` q-half cell, qbit order `(q1,q2,q3,q5)`:

| coordinate | interval |
|---|---|
| `q1` | `[21/4096,169/32768]` |
| `q2` | `[3/2048,49/32768]` |
| `q3` | `[1/1024,33/32768]` |
| `q5` | `[33/32768,17/16384]` |

- Selector under audit:
  ```text
  b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7300s+9/100.
  ```
- Previously known pass:
  ```text
  h4 in [251892/40000000,251900/40000000].
  ```
- Best certified extension found here:
  ```text
  h4 in [251892/40000000,252222/40000000].
  ```
- First next failing/inconclusive closed range under this exact rational
  over-box and certificate route:
  ```text
  h4 in [251892/40000000,252223/40000000].
  ```
- Boundary cases:
  - All q/h4/alpha boxes are closed rational boxes.
  - Frequency is compactified by `t=u/(1-u)`, `0<=u<=1`.
  - `u=0` is `t=0`; `u=1` is the leading-coefficient boundary.  Since
    `b0=1`, the compactified value at infinity is exactly `1`.

## Exhaustiveness
- Argument:
  - I first replayed the previous known
    `[251892/40000000,251900/40000000]` certificate.  The exact worst rows
    matched the previous audit, including `k2,Delta4` and the `k2`
    compactified-frequency lower bound.
  - For every accepted h4 row, I substituted the accepted chart into the
    Hurwitz rows `a5, Delta1, Delta2, Delta3, Delta4`, mapped
    `(alpha,q1,q2,q3,q5,h4)` to the unit cube, and converted the exact
    rational polynomial to tensor-Bernstein form.
  - For direct `P^5` frequency, I formed
    ```text
    F_a(t)
      = t^5
        + (7520 a1-a2-10010)t^4
        + (7300-10010a1+10010a2-7520a3+a4)t^3
        + ((9/100)a1-7300a2+10010a3-10010a4+7520a5)t^2
        + (-(9/100)a3+7300a4-10010a5)t
        + (9/100)a5.
    ```
  - I checked `hat F_a(u)=(1-u)^5 F_a(u/(1-u))` by exact rational
    compactified tensor-Bernstein subdivision in variable order
    `(alpha,q1,q2,q3,q5,h4,v)`, where `u=r+(s-r)v` on each slab.
  - Per-slab compactified frequency degree vector:
    `(1,1,1,1,1,1,5)`, with `384` Bernstein coefficients per slab.
  - The final accepted h4 interval was checked on all four accepted vertices.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and the quotient
    `t=omega^2>=0` are used.
- Missing cases:
  - This audit covers only qbit `0001` on the displayed h4 strip.
  - No claim is made for other qbits, selected-leaf membership, transition
    band assembly, atlas coverage, source-theorem bridges, or a global theorem.

## Evidence

### Replay Validation

The stdin-only exact replay reproduced the previous known new-selector pass on
`[251892/40000000,251900/40000000]`:

```text
Hurwitz worst:
k2, Delta4, index (4,2,2,2,2,2),
3775146166421840955010016985586031533154754381687
/2475880078570760549798248448000000000000000000000000.

Frequency worst:
k2, slab [503/1024,1007/2048], depth 11,
index (1,1,1,1,1,1,2),
1281042850176832632430457059
/9444732965739290427392000000000.
```

### Upper Endpoint Ladder

All rows in this table use the full qbit `0001` q-half cell, lower h4 endpoint
`251892/40000000`, the original rational alpha over-box, and `b_new`.
The pass rows are full all-vertex Hurwitz and frequency replays; the displayed
values are the deciding worst lower bounds.

| upper h4 numerator | h4 interval | status | worst Hurwitz row | worst frequency row |
|---:|---|---|---|---|
| `251920` | `[251892,251920]/40000000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `708420361110147080626113693277557192473975983691/495176015714152109959649689600000000000000000000000` | `k2`, `[503/1024,1007/2048]`, depth `11`, idx `(1,1,1,1,1,1,2)`, `912933116885899451578642659/9444732965739290427392000000000` |
| `251940` | `[251892,251940]/40000000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `3309057395293662228547255972454894725093936613239/2475880078570760549798248448000000000000000000000000` | `k2`, `[503/1024,1007/2048]`, depth `11`, idx `(1,1,1,1,1,1,2)`, `544823383594966270726828259/9444732965739290427392000000000` |
| `251980` | `[251892,251980]/40000000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `568593685324322602253807812077035050213768695371/495176015714152109959649689600000000000000000000000` | `k2`, `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, `11797349497593603153335230549/30223145490365729367654400000000` |
| `252020` | `[251892,252020]/40000000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `475375852081138660635073249875374622215894994507/495176015714152109959649689600000000000000000000000` | `k2`, `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, `9442655637492960952068153429/30223145490365729367654400000000` |
| `252100` | `[251892,252100]/40000000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `1444700335342242414541652930544520833207911860087/2475880078570760549798248448000000000000000000000000` | `k2`, `[503/1024,2013/4096]`, depth `12`, idx `(1,1,1,1,1,1,3)`, `4733267917291676549533999189/30223145490365729367654400000000` |
| `252221` | `[251892,252221]/40000000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `869455244715618893932921847723536112889150503583/61897001964269013744956211200000000000000000000000000` | `k2`, `[4025/8192,8051/16384]`, depth `14`, idx `(1,1,1,1,1,1,4)`, `2904176821574696995178706313261/1237940039285380274899124224000000000` |
| `252222` | `[251892,252222]/40000000` | PASS | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `578148832143679799567759440610596329910060907167/61897001964269013744956211200000000000000000000000000` | `k2`, `[4025/8192,8051/16384]`, depth `14`, idx `(1,1,1,1,1,1,4)`, `492352695789323861685802049581/1237940039285380274899124224000000000` |
| `252223` | `[251892,252223]/40000000` | FAIL/INCONCLUSIVE | Hurwitz still passes: `k2,Delta4`, idx `(4,2,2,2,2,2)`, `286842416485117728783605535076741192775279508127/61897001964269013744956211200000000000000000000000000` | `k2`, slab `[128815/262144,515261/1048576]`, depth `20`, endpoint idx `(1,1,1,1,1,1,5)`, `-190284739574871258433853153648863791/4253529586511730793292182592897102643200000` |
| `252224` | `[251892,252224]/40000000` | HURWITZ_FAIL | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `-4464002260067318419539868878029298515193693537/61897001964269013744956211200000000000000000000000000` | not run after Hurwitz failure |
| `252500` | `[251892,252500]/40000000` | HURWITZ_FAIL | `k2,Delta4`, idx `(4,2,2,2,2,2)`, `-3216206142607241477554267599932200514006425778313/2475880078570760549798248448000000000000000000000000` | not run after Hurwitz failure |

The `252223` failing frequency row is an endpoint Bernstein coefficient:
all six parameter indices are at their upper endpoint and `v=5` is the upper
frequency endpoint of the displayed slab.  Thus it is the exact compactified
frequency value at the rational over-box endpoint

```text
alpha = 12043643/256000000,
q1 = 169/32768,
q2 = 49/32768,
q3 = 33/32768,
q5 = 17/16384,
h4 = 252223/40000000,
u = 515261/1048576,
vertex = k2.
```

This is a failure of the current rational-over-box certificate route, not a
global target obstruction and not a no-selector theorem.

### Hurwitz Bisection Rows

The integer bisection below used the exact `k2,Delta4` tensor-Bernstein row,
which was the deciding Hurwitz row throughout the high end of the search.

| upper h4 numerator | status of `k2,Delta4` lower bound | exact value |
|---:|---|---|
| `252300` | FAIL | `-885750434334118396313108597961556515845814859913/2475880078570760549798248448000000000000000000000000` |
| `252200` | PASS | `279475567828657292912571850474552989819409024887/2475880078570760549798248448000000000000000000000000` |
| `252250` | FAIL | `-303137278921581730750693452697734055228612786313/2475880078570760549798248448000000000000000000000000` |
| `252225` | FAIL | `-11830816963675013681667070850148605758454347913/2475880078570760549798248448000000000000000000000000` |
| `252212` | PASS | `3491212818965036804364766082798803222694825753247/61897001964269013744956211200000000000000000000000000` |
| `252218` | PASS | `1743374463911698318514460078536863336892268477087/61897001964269013744956211200000000000000000000000000` |
| `252221` | PASS | `869455244715618893932921847723536112889150503583/61897001964269013744956211200000000000000000000000000` |
| `252223` | PASS | `286842416485117728783605535076741192775279508127/61897001964269013744956211200000000000000000000000000` |
| `252224` | FAIL | `-4464002260067318419539868878029298515193693537/61897001964269013744956211200000000000000000000000000` |

The final usable certificate cutoff is therefore set by the frequency row at
`252223`, not by Hurwitz.  The next Hurwitz failure occurs at `252224`.

### Final Hurwitz Certificate For `[251892,252222]/40000000`

Certificate type: exact rational tensor-Bernstein lower-bound certificate on
variable order `(alpha,q1,q2,q3,q5,h4)`.  All twenty displayed lower bounds are
strictly positive.

| vertex | row | degree vector | power terms | Bernstein coeffs | min index | exact lower bound |
|---|---|---:|---:|---:|---:|---|
| `k1` | `a5` | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `2945345695019/4194304000000` |
| `k1` | `Delta1` | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `30902429281843/8388608000000` |
| `k1` | `Delta2` | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,0,1,0,0)` | `29649152414789923208886041/879609302220800000000000` |
| `k1` | `Delta3` | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,0,0,1,0)` | `2161471934539216046417788386426518480309/5764607523034234880000000000000000000` |
| `k1` | `Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(0,2,0,0,0,2)` | `345277936500613301059405149054650872598262883443024831/309485009821345068724781056000000000000000000000000` |
| `k2` | `a5` | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `870907570979/671088640000` |
| `k2` | `Delta1` | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `105965405491/16777216000` |
| `k2` | `Delta2` | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,1,0,0,0)` | `2226862226028399311505747/56294995342131200000000` |
| `k2` | `Delta3` | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,2,0,1)` | `156834349308139686871180494665864020408297/2951479051793528258560000000000000000000` |
| `k2` | `Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `578148832143679799567759440610596329910060907167/61897001964269013744956211200000000000000000000000000` |
| `k3` | `a5` | `(1,0,0,0,1,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `870907570979/671088640000` |
| `k3` | `Delta1` | `(1,1,0,0,0,0)` | 4 | 4 | `(0,0,0,0,0,0)` | `105965405491/16777216000` |
| `k3` | `Delta2` | `(2,1,1,1,0,0)` | 14 | 24 | `(0,0,0,0,0,0)` | `50574578371199361612683/703687441776640000000` |
| `k3` | `Delta3` | `(3,2,1,2,1,1)` | 53 | 288 | `(0,0,0,2,0,0)` | `4651106087677121138361705532005034727/11805916207174113034240000000000000` |
| `k3` | `Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,2,2,2)` | `20584845374620391051153374199404526479116819525420907167/61897001964269013744956211200000000000000000000000000` |
| `k4` | `a5` | `(1,0,0,0,1,0)` | 4 | 4 | `(1,0,0,0,1,0)` | `2945345695019/4194304000000` |
| `k4` | `Delta1` | `(1,1,0,0,0,0)` | 4 | 4 | `(1,1,0,0,0,0)` | `30902429281843/8388608000000` |
| `k4` | `Delta2` | `(2,1,1,1,0,0)` | 14 | 24 | `(2,1,1,1,0,0)` | `1045680152525859735192590769/70368744177664000000000000` |
| `k4` | `Delta3` | `(3,2,1,2,1,1)` | 53 | 288 | `(3,2,1,0,1,1)` | `9614815909408594017668367335576912345801/92233720368547758080000000000000000000` |
| `k4` | `Delta4` | `(4,2,2,2,2,2)` | 146 | 1215 | `(4,2,2,0,0,0)` | `73065112779070560913103996446575570693991320501114844559/123794003928538027489912422400000000000000000000000000` |

The global Hurwitz minimum on the final certified interval is the displayed
`k2,Delta4` row.

### Final Direct P5 Frequency Certificate

Certificate type: exact rational compactified tensor-Bernstein subdivision on
`[251892/40000000,252222/40000000]`, parameter variable order
`(alpha,q1,q2,q3,q5,h4,v)`, degree vector `(1,1,1,1,1,1,5)`, and `384`
Bernstein coefficients per slab.  All four accepted vertices pass.

| vertex | Bernstein checks | accepted slabs | worst accepted slab | depth | min index `(alpha,q1,q2,q3,q5,h4,v)` | exact lower bound |
|---|---:|---:|---|---:|---:|---|
| `k1` | 1 | 1 | `[0,1]` | 0 | `(1,0,0,0,1,0,0)` | `26508111255171/419430400000000` |
| `k2` | 29 | 15 | `[4025/8192,8051/16384]` | 14 | `(1,1,1,1,1,1,4)` | `492352695789323861685802049581/1237940039285380274899124224000000000` |
| `k3` | 11 | 6 | `[0,1/4]` | 2 | `(0,0,0,0,0,0,0)` | `7838168138811/67108864000000` |
| `k4` | 7 | 4 | `[0,1/2]` | 1 | `(1,0,0,0,1,0,0)` | `26508111255171/419430400000000` |

Accepted compactified-frequency slab schedule:

```text
k1:
  [0,1]

k2:
  [0,1/4], [1/4,3/8], [3/8,7/16], [7/16,15/32],
  [15/32,31/64], [31/64,125/256], [125/256,251/512],
  [251/512,503/1024], [503/1024,4025/8192],
  [4025/8192,8051/16384], [8051/16384,2013/4096],
  [2013/4096,1007/2048], [1007/2048,63/128],
  [63/128,1/2], [1/2,1]

k3:
  [0,1/4], [1/4,5/16], [5/16,11/32],
  [11/32,3/8], [3/8,1/2], [1/2,1]

k4:
  [0,1/2], [1/2,5/8], [5/8,3/4], [3/4,1]
```

The smallest accepted compactified-frequency lower bound is the displayed
`k2` row:

```text
492352695789323861685802049581
/1237940039285380274899124224000000000 > 0.
```

### Perturbation Check

No rational perturbation of `b_new` was attempted.  The contingency in the
task only applied if `b_new` failed quickly on the next strip
`[251900/40000000,251920/40000000]`; the larger certified interval
`[251892/40000000,252222/40000000]` contains that next strip.

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = QBITS_0001_UPPER_STRIP_BNEW_EXTENDED_TO_252222_BRACKETED_BY_252223
  QBITS_CERTIFIED = 0001
  Q_INTERVALS = full q-half cell listed above
  H4_CERTIFIED = [251892/40000000,252222/40000000]
  PREVIOUS_H4_CERTIFIED = [251892/40000000,251900/40000000]
  FIRST_NEXT_FAIL_OR_INCONCLUSIVE = [251892/40000000,252223/40000000]
  FIRST_NEXT_FAIL_ROW = k2 compactified direct-P5 frequency endpoint row
  NEXT_HURWITZ_FAIL = [251892/40000000,252224/40000000]
  SELECTOR = s^5+7520s^4+10010s^3+10010s^2+7300s+9/100
  CERTIFICATE = exact rational Hurwitz tensor-Bernstein plus compactified direct-P5 frequency tensor-Bernstein subdivision
  ALPHA_INTERVAL = [4817457/102400000,12043643/256000000]
  VERTICES = k1,k2,k3,k4
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - On the displayed certified qbit `0001` closed q/h4 box, all four accepted
    vertices satisfy the fifth-order Hurwitz rows.
  - The fixed selector `b_new` has positive direct-`P^5` compactified frequency
    numerator for every `t>=0` on all four accepted vertices throughout the
    same closed box.
  - The previous certified upper endpoint `251900/40000000` is extended to
    `252222/40000000` under the same rational alpha over-box and qbit cell.
- Remaining proof obligations:
  - This is local positive-selector evidence only.  It does not prove selected
    leaf membership, source-theorem bridges, transition-band assembly, other
    qbits, other SD14 children, the atlas, or the global target theorem.
  - The `252223` row is a rational-over-box certificate failure at the alpha
    upper endpoint.  It is not a counterexample on the actual algebraic-alpha
    branch and not a no-common-`P^5` obstruction.
  - Extension past `252222/40000000` would require a sharper alpha treatment,
    a changed box decomposition, a different selector, or another certified
    positive-frequency route.

## Recommendation
PASS_AUDIT for qbit `0001` on
`h4 in [251892/40000000,252222/40000000]` using
`b_new(s)=s^5+7520s^4+10010s^3+10010s^2+7300s+9/100`.

NEEDS_MORE_EVIDENCE for any extension past `252222/40000000`.

COMPUTATION_AUDITOR_DONE output=research_outputs/computation_first_sd14_transition_qbits_0001_upper_strip_extension_1.md
