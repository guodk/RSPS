# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_positive_search_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_bwider_direct_p5_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No repository script was used.  The replay was a stdin-only Python
standard-library `Fraction` computation with `python3 -B -`.  No log, helper
script, temp file, or scratch artifact was written.  The only written path is:

```text
/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qbits_100x_enlarge_positive_1.md
```

## Finite Universe
- Alpha interval:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- Height chart and accepted vertices:
  ```text
  h_j = alpha + (U_j-alpha) q_j,  j in {1,2,3,5},
  U=(15/4,15/2,15/2,15/4,3/4),

  l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
  u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

  k1=(l1,u2,u3,l4,l5),
  k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5),
  k4=(l1,l2,u3,u4,l5).
  ```
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- The starting qbit-side boxes were the certified `B1000_qmid_adjacent` and
  `B1001_qmid_adjacent` boxes from
  `computation_first_sd14_transition_qbits_100x_positive_search_1.md`.
- The q-half cells used for the outward enlargement are:
  ```text
  q2_0=[3/2048,49/32768],
  q3_0=[1/1024,33/32768],
  q5_0=[1/1024,33/32768],
  q5_1=[33/32768,17/16384].
  ```
- Doubling away from the q-mid boundary means:
  ```text
  q2: [391/262144,49/32768] -> [390/262144,49/32768],
  q3: [263/262144,33/32768] -> [262/262144,33/32768],
  q5 in 1000: [263/262144,33/32768] -> [262/262144,33/32768],
  q5 in 1001: [33/32768,265/262144] -> [33/32768,266/262144].
  ```
- The same-h4 interval requested in the first pass is
  `[249021/40000000,249041/40000000]`.  The h4-doubled interval from
  `B_h4_doubled_old_q` is `[249011/40000000,249051/40000000]`.

## Exhaustiveness
- Argument:
  - I first replayed exact tensor-Bernstein Hurwitz lower-bound certificates
    for the one-coordinate q2-lower, q3-lower, and q5-away doubled boxes.
  - Since all one-coordinate q enlargements passed, I replayed the combined
    q2/q3/q5 outward-doubled boxes for qbits `1000` and `1001`.
  - For the combined boxes, I checked every accepted vertex and every Hurwitz
    row `a5, Delta1, Delta2, Delta3, Delta4` on the same closed rational box.
  - I then checked compactified fixed-selector frequency positivity on the
    same closed boxes using `t=u/(1-u)`, `0<=u<=1`, and the established dyadic
    slab schedule from the prior direct-`P^5` packets.
  - I also replayed the h4-doubled interval on the combined q-enlarged boxes.
    This was not needed as a fallback, because q2 and q3 did not fail, but it
    gives a stronger closed-box certificate.
- Symmetry or quotient reductions:
  - Only the four accepted Kharitonov vertices and the even-frequency quotient
    `t=omega^2>=0` are used.
- Missing cases:
  - NONE for the two displayed combined q2/q3/q5 outward-doubled boxes, with
    either the original h4 interval or the h4-doubled interval.
  - This audit does not cover other qbits, further outward doublings, full
    transition-band assembly, selected-leaf assembly, source bridges, or the
    global theorem.

## Evidence

### One-Coordinate Start Checks

All required one-coordinate start checks passed the exact Hurwitz
tensor-Bernstein gate.  The first failing or inconclusive row is `NONE`.

| box | Hurwitz result | worst row | min index | exact lower bound |
|---|---|---|---:|---|
| `B1000_q2_lower_doubled` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `16620011352046471389516589758473576605111415834819567/990352031428304219919299379200000000000000000000000000` |
| `B1001_q2_lower_doubled` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `128329646820524228136964965388842479764691067264850311/7922816251426433759354395033600000000000000000000000000` |
| `B1000_q3_lower_doubled` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `16620011352046471389516589758473576605111415834819567/990352031428304219919299379200000000000000000000000000` |
| `B1001_q3_lower_doubled` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `128329646820524228136964965388842479764691067264850311/7922816251426433759354395033600000000000000000000000000` |
| `B1000_q5_lower_doubled` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `16620011352046471389516589758473576605111415834819567/990352031428304219919299379200000000000000000000000000` |
| `B1001_q5_upper_doubled` | PASS | `k2,Delta4` | `(4,2,2,2,2,2)` | `61849601355367296372106261290798401465845403925572043/3961408125713216879677197516800000000000000000000000000` |

### Promoted Passing Boxes

The combined q-enlarged boxes with the original h4 interval are:

```text
B1000_q235_away_doubled:
q1 [169/32768,1353/262144],
q2 [390/262144,49/32768],
q3 [262/262144,33/32768],
q5 [262/262144,33/32768],
h4 [249021/40000000,249041/40000000].

B1001_q235_away_doubled:
q1 [169/32768,1353/262144],
q2 [390/262144,49/32768],
q3 [262/262144,33/32768],
q5 [33/32768,266/262144],
h4 [249021/40000000,249041/40000000].
```

Both pass all Hurwitz rows and compactified fixed-selector frequency positivity
on the same closed box:

| box | worst Hurwitz row | exact Hurwitz lower bound | worst frequency slab | exact frequency lower bound |
|---|---|---|---|---|
| `B1000_q235_away_doubled` | `k2,Delta4`, index `(4,2,2,2,2,2)` | `16620011352046471389516589758473576605111415834819567/990352031428304219919299379200000000000000000000000000` | `k2`, `[503/1024,63/128]`, depth `10`, index `(1,1,1,1,1,1,1)` | `27495206610815417038144924401/4722366482869645213696000000000` |
| `B1001_q235_away_doubled` | `k2,Delta4`, index `(4,2,2,2,2,2)` | `61849601355367296372106261290798401465845403925572043/3961408125713216879677197516800000000000000000000000000` | `k2`, `[503/1024,63/128]`, depth `10`, index `(1,1,1,1,1,1,1)` | `25226553335398417271093814851/4722366482869645213696000000000` |

The stronger h4-doubled boxes also pass on the same closed-box certificate:

```text
B1000_q235_away_doubled_h4_doubled:
q1 [169/32768,1353/262144],
q2 [390/262144,49/32768],
q3 [262/262144,33/32768],
q5 [262/262144,33/32768],
h4 [249011/40000000,249051/40000000].

B1001_q235_away_doubled_h4_doubled:
q1 [169/32768,1353/262144],
q2 [390/262144,49/32768],
q3 [262/262144,33/32768],
q5 [33/32768,266/262144],
h4 [249011/40000000,249051/40000000].
```

| box | worst Hurwitz row | exact Hurwitz lower bound | worst frequency slab | exact frequency lower bound |
|---|---|---|---|---|
| `B1000_q235_away_doubled_h4_doubled` | `k2,Delta4`, index `(4,2,2,2,2,2)` | `16573403477254751730564932584527161599897930339073007/990352031428304219919299379200000000000000000000000000` | `k2`, `[503/1024,63/128]`, depth `10`, index `(1,1,1,1,1,1,1)` | `27403282388799690158900636401/4722366482869645213696000000000` |
| `B1001_q235_away_doubled_h4_doubled` | `k2,Delta4`, index `(4,2,2,2,2,2)` | `61663169923295369297846212424521504557221554742585803/3961408125713216879677197516800000000000000000000000000` | `k2`, `[503/1024,63/128]`, depth `10`, index `(1,1,1,1,1,1,1)` | `25134629113382690391849526851/4722366482869645213696000000000` |

Certificate details:

```text
Hurwitz variable order = (alpha,q1,q2,q3,q5,h4)
Hurwitz degree vectors:
  a5      (1,0,0,0,1,0)
  Delta1  (1,1,0,0,0,0)
  Delta2  (2,1,1,1,0,0)
  Delta3  (3,2,1,2,1,1)
  Delta4  (4,2,2,2,2,2)

Frequency variable order = (alpha,q1,q2,q3,q5,h4,v)
Frequency degree vector = (1,1,1,1,1,1,5)
Per-slab Bernstein coefficients = 384
```

The compactified frequency numerator is

```text
F_a(t)
  = t^5
    + (7530 a1-a2-10000)t^4
    + (7293-10000a1+10000a2-7530a3+a4)t^3
    + ((9/100)a1-7293a2+10000a3-10000a4+7530a5)t^2
    + (-(9/100)a3+7293a4-10000a5)t
    + (9/100)a5,
```

with `hat F_a(u)=(1-u)^5 F_a(u/(1-u))` on `0<=u<=1`.

## Conclusion Mapping
- Computation result:
  ```text
  Output status: QBITS_100X_ENLARGED_PASS
  CERTIFIED_PROMOTED_BOXES =
    B1000_q235_away_doubled,
    B1001_q235_away_doubled
  CERTIFIED_STRONGER_H4_DOUBLED_BOXES =
    B1000_q235_away_doubled_h4_doubled,
    B1001_q235_away_doubled_h4_doubled
  FIRST_FAILING_OR_INCONCLUSIVE_ROW = NONE
  CERTIFICATE = exact rational tensor-Bernstein Hurwitz rows plus compactified direct-P5 frequency subdivision
  VERTICES = k1,k2,k3,k4
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - The two qbits `1000` and `1001` positive boxes can be enlarged away from
    the q-mid boundary by one dyadic unit in q2, q3, and the appropriate q5
    direction while staying inside the same q-half cells.
  - The stronger h4-doubled interval also passes on those q-enlarged boxes.
- Remaining proof obligations:
  - This is a local positive-selector audit only.  It does not prove qbit
    coverage beyond the displayed boxes, selected-leaf assembly, transition
    band assembly, source theorem bridges, or the global theorem.

## Recommendation
QBITS_100X_ENLARGED_PASS

COMPUTATION_AUDITOR_DONE
