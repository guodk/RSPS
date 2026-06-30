# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/.codex/agents/computation-auditor.toml`
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_bwider_direct_p5_1.md`
- `/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_transition_qmid_btiny_enlarge_direct_p5_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/routh_bnd24_alpha_exterior_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`

No file under `/home/gdk/guodk/RSPR/workspace` was edited.  This packet is a
restartable boundary artifact from completed exact rational tensor-Bernstein
replays only; the later bisection was stopped before completion.

## Finite Universe
- Alpha interval:
  ```text
  alpha in [4817457/102400000, 12043643/256000000].
  ```
- Center point:
  ```text
  q1=169/32768, q2=49/32768, q3=33/32768, q5=33/32768,
  h4=249031/40000000.
  ```
- Fixed selector:
  ```text
  b(s)=s^5+7530s^4+10000s^3+10000s^2+7293s+9/100.
  ```
- Baseline `B_wide_h` widths:
  ```text
  q1 half-width = q2 half-width = q3 half-width = q5 half-width = 4/1048576,
  h4 half-width = 10/40000000.
  ```
- Unless explicitly changed, the boxes below keep
  ```text
  q1 in [1351/262144,1353/262144],
  q5 in [263/262144,265/262144],
  h4 in [249021/40000000,249041/40000000].
  ```
- Accepted Kharitonov vertices and Hurwitz rows are those recorded in the
  prior `B_wide_h` packet.  The controlling enlargement gate in every boundary
  test below is `k2,Delta4`.

## Exhaustiveness
- Argument:
  - Exact Hurwitz tensor-Bernstein checks were completed for q2-only and
    q3-only half-widths `4,5,6,7,8` in units of `1/1048576`.
  - All Hurwitz rows passed for q2-only and q3-only widths through
    `7/1048576`; the width `8/1048576` replay failed or was inconclusive at
    `k2,Delta4`.
  - Compactified direct-`P^5` frequency checks were completed for the listed
    promoted candidates.  A strictly positive frequency Bernstein ledger was
    completed for q2 width `13/2/1048576` and q3 width `25/4/1048576`.
  - Frequency replays at wider tested candidates produced a negative
    Bernstein coefficient at finite subdivision depth.  These are certificate
    failures/inconclusive rows, not counterexamples.
- Symmetry or quotient reductions:
  - Only the accepted four Kharitonov vertices and `t=omega^2>=0` quotient are
    used.
- Missing cases:
  - No full combined q2/q3 frequency pass was completed.
  - The requested combined test at the individual best-pass scale was not
    promoted; combined q2/q3 Hurwitz already had a `k2,Delta4` certificate
    failure/inconclusive row at width `6/1048576`.

## Evidence

### Individual q2 Boundary

For q2 half-width `w`, the q2 interval is

```text
q2 in [49/32768 - w, 49/32768 + w].
```

Completed exact `k2,Delta4` Hurwitz Bernstein lower bounds:

| q2 half-width | Hurwitz status | exact `k2,Delta4` lower bound |
|---:|---|---|
| `4/1048576` | PASS | `2555717497165035248056403481295336216863211077739550999/507060240091291760598681282150400000000000000000000000000` |
| `5/1048576` | PASS | `30403907998899551024192289654298859605620924795631321679/8112963841460668169578900514406400000000000000000000000000` |
| `6/1048576` | PASS | `4979082331008547948367083757069021520247085248348823231/2028240960365167042394725128601600000000000000000000000000` |
| `7/1048576` | PASS | `9428743930044486276730591822657058895913625837124729719/8112963841460668169578900514406400000000000000000000000000` |
| `8/1048576` | FAIL/INCONCLUSIVE | `-16544502860461961344077186914972217962550323018443249/126765060022822940149670320537600000000000000000000000000` |

Best completed full q2 pass:

```text
B_q2_width_13_2:
q1 in [1351/262144,1353/262144],
q2 in [3123/2097152,3149/2097152],
q3 in [263/262144,265/262144],
q5 in [263/262144,265/262144],
h4 in [249021/40000000,249041/40000000].
```

Frequency lower bound for `B_q2_width_13_2`:

```text
k2, slab [503/1024,2013/4096], depth 12,
index (1,1,1,1,1,1,1),
lower =
240470962349148081009105657/7555786372591432341913600000000 > 0.
```

Best q2 restart bracket:

```text
full Hurwitz+frequency PASS:        q2 half-width = (13/2)/1048576.
frequency FAIL/INCONCLUSIVE tested: q2 half-width = (27/4)/1048576,
  first row/vertex = k2 compactified frequency,
  slab [128771/262144,515085/1048576], depth 20,
  index (1,1,1,1,1,1,5),
  lower =
  -1899075496986903532392309025507568044119/
  17014118346046923173168730371588410572800000000.
Hurwitz PASS tested:                q2 half-width = 7/1048576.
Hurwitz FAIL/INCONCLUSIVE tested:   q2 half-width = 8/1048576 at k2,Delta4.
Next q2 split: test between (13/2)/1048576 and (27/4)/1048576.
```

### Individual q3 Boundary

For q3 half-width `w`, the q3 interval is

```text
q3 in [33/32768 - w, 33/32768 + w].
```

Completed exact `k2,Delta4` Hurwitz Bernstein lower bounds:

| q3 half-width | Hurwitz status | exact `k2,Delta4` lower bound |
|---:|---|---|
| `4/1048576` | PASS | `2555717497165035248056403481295336216863211077739550999/507060240091291760598681282150400000000000000000000000000` |
| `5/1048576` | PASS | `1796848100312708825628741660880950080630843908877261079/507060240091291760598681282150400000000000000000000000000` |
| `6/1048576` | PASS | `1037978382937455868933739767192451020443763017134971159/507060240091291760598681282150400000000000000000000000000` |
| `7/1048576` | PASS | `279108345039276377971397800229839036301968402512681239/507060240091291760598681282150400000000000000000000000000` |
| `8/1048576` | FAIL/INCONCLUSIVE | `-479762013381829647258284240006885871794539934989608681/507060240091291760598681282150400000000000000000000000000` |

Best completed full q3 pass:

```text
B_q3_width_25_4:
q1 in [1351/262144,1353/262144],
q2 in [391/262144,393/262144],
q3 in [4199/4194304,4249/4194304],
q5 in [263/262144,265/262144],
h4 in [249021/40000000,249041/40000000].
```

Frequency lower bound for `B_q3_width_25_4`:

```text
k2, slab [503/1024,4025/8192], depth 13,
index (1,1,1,1,1,1,2),
lower =
1211469796367126244417799921783/
38685626227668133590597632000000000 > 0.
```

Best q3 restart bracket:

```text
full Hurwitz+frequency PASS:        q3 half-width = (25/4)/1048576.
frequency FAIL/INCONCLUSIVE tested: q3 half-width = (13/2)/1048576,
  first row/vertex = k2 compactified frequency,
  slab [515055/1048576,32191/65536], depth 20,
  index (1,1,1,1,1,1,5),
  lower =
  -190315507035155954099778022758581/
  519229685853482762853049632922009600000.
Hurwitz PASS tested:                q3 half-width = 7/1048576.
Hurwitz FAIL/INCONCLUSIVE tested:   q3 half-width = 8/1048576 at k2,Delta4.
Next q3 split: test between (25/4)/1048576 and (13/2)/1048576.
```

### Combined q2/q3 Restart State

Combined tests use the same half-width for q2 and q3 and keep q1, q5, and h4
at the `B_wide_h` widths.

Completed exact `k2,Delta4` combined checks:

| combined q2/q3 half-width | status | exact `k2,Delta4` lower bound |
|---:|---|---|
| `4/1048576` | PASS | `2555717497165035248056403481295336216863211077739550999/507060240091291760598681282150400000000000000000000000000` |
| `(9/2)/1048576` | PASS | `118306977859237308083903111438094347767711034900175184791/32451855365842672678315602057625600000000000000000000000000` |
| `5/1048576` | PASS | `18262014376948266463602884632983877180326454858617602639/8112963841460668169578900514406400000000000000000000000000` |
| `(11/2)/1048576` | PASS | `27789158764229529187135104084425000740029862578216941231/32451855365842672678315602057625600000000000000000000000000` |
| `6/1048576` | FAIL/INCONCLUSIVE | `-1091857398215831369870386994027323511007302229286576449/2028240960365167042394725128601600000000000000000000000000` |
| `7/1048576` | FAIL/INCONCLUSIVE | `-26996851954794211860350842126554134203255614083458909321/8112963841460668169578900514406400000000000000000000000000` |

No combined compactified frequency pass was attempted after the combined
`k2,Delta4` bracket.  Restart from the combined bracket

```text
combined k2,Delta4 PASS:              (11/2)/1048576,
combined k2,Delta4 FAIL/INCONCLUSIVE: 6/1048576.
```

## Conclusion Mapping
- Computation result:
  ```text
  OUTPUT_STATUS = Q2Q3_BOUNDARY_PARTIAL
  BEST_Q2_FULL_PASS = (13/2)/1048576
  BEST_Q2_NEXT_BRACKET = [(13/2)/1048576, (27/4)/1048576]
  BEST_Q3_FULL_PASS = (25/4)/1048576
  BEST_Q3_NEXT_BRACKET = [(25/4)/1048576, (13/2)/1048576]
  Q2_HURWITZ_BRACKET = [7/1048576 pass, 8/1048576 fail_or_inconclusive]
  Q3_HURWITZ_BRACKET = [7/1048576 pass, 8/1048576 fail_or_inconclusive]
  COMBINED_Q2Q3_HURWITZ_BRACKET = [(11/2)/1048576 pass, 6/1048576 fail_or_inconclusive]
  SELECTOR = s^5+7530s^4+10000s^3+10000s^2+7293s+9/100
  LOCAL_ONLY = 1
  ```
- Mathematical claim supported:
  - The q2-only box `B_q2_width_13_2` passes all Hurwitz rows and the
    compactified direct-`P^5` frequency gate for the fixed selector.
  - The q3-only box `B_q3_width_25_4` passes all Hurwitz rows and the
    compactified direct-`P^5` frequency gate for the fixed selector.
  - The combined q2/q3 enlargement has only a Hurwitz restart bracket; no
    combined positive-selector box is promoted by this packet.
- Remaining proof obligations:
  - Further bisection is needed to decide q2 between `(13/2)/1048576` and
    `(27/4)/1048576`, q3 between `(25/4)/1048576` and `(13/2)/1048576`, and
    combined q2/q3 between `(11/2)/1048576` and `6/1048576`.
  - This packet is local computation evidence only.  It does not certify a
    full transition-band cover, source bridge, selected-leaf bridge, or global
    theorem.

## Recommendation
PASS_AUDIT for the two individual promoted boxes
`B_q2_width_13_2` and `B_q3_width_25_4`.

NEEDS_MORE_EVIDENCE for the combined q2/q3 enlargement and for the unresolved
individual upper brackets.

Output status: `Q2Q3_BOUNDARY_PARTIAL`.

COMPUTATION_AUDITOR_DONE
