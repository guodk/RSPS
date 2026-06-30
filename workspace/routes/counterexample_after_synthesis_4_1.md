# Counterexample / Obstruction Search

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/counterexample_hunter.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/regulator_after_synthesis_4_1.md`
- `routes/exact_conic_obstruction_after_synthesis_4_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/direct_hb_two_quadratic_cell_audit_1.md`
- `routes/brainstorm_after_recovery_obstruction_1.md`
- `routes/computation_spr5_encoding_1.md`
- Companion activity log: `logs/counterexample_after_synthesis_4_1.md`

## Accepted Reading Used
- Definitions: Definition 11.1 SPR with one fixed real exact-order-five numerator `b(s) in P^5`; robustly Hurwitz stable means every interval member is Hurwitz, checked for interval polynomials by the four accepted Kharitonov vertices.
- Conventions: normalized search chart `b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5` is only a positive-scaling chart; strict SPR forces `b0>0`. Accepted vertices are
  ```text
  k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
  ```
- Ambiguity remaining: NO for candidate generation. Terminal use still needs the tracked source bridge for fixed-numerator vertex-to-interval SPR.

All boxes below are rational and pass exact Kharitonov Hurwitz determinant checks. None is a terminal counterexample: no exact LSIP, SOS/Markov-Lukacs, or separate-`P_i` KYP no-common-`P^5` certificate is supplied here.

## Candidates

### Candidate 1: high-frequency LSIP/SOS replay box
- Object or obstruction:
  ```text
  l=(243/10, 253, 7154/5, 15153/10, 349/2)
  u=(328/5, 3761/5, 24257/10, 15077/5, 1206/5)
  ```
  Vertices:
  ```text
  k1=(243/10, 3761/5, 24257/10, 15153/10, 349/2)
  k2=(328/5, 253, 7154/5, 15077/5, 1206/5)
  k3=(328/5, 3761/5, 7154/5, 15153/10, 1206/5)
  k4=(243/10, 253, 24257/10, 15077/5, 349/2)
  ```
- Hypotheses audit: exact Hurwitz determinants `(Delta1,...,Delta5)`:
  ```text
  k1: 243/10, 396319/25, 7512702157/200, 109691134010103/2000, 38282205769525947/4000
  k2: 328/5, 15166, 1092372972/125, 15921063383124/625, 19200802440047544/3125
  k3: 328/5, 1197838/25, 7756200716/125, 53346690594726/625, 64336108857239556/3125
  k4: 243/10, 18611/5, 906577168/125, 13573730433461/625, 4737231921277889/1250
  ```
- Claimed conclusion failure: non-terminal candidate only. Intended obstruction format is LSIP finite-support or SOS moment dual. A dense heuristic one-pole probe found no positive `(s+rho)^5` grid witness; best sampled value was about `-0.033543289397020754` at vertex `k4`, `t approximately 59.56621435290109`, `rho approximately 3.801893963205613`.
- Obstruction signature: heuristic compactified LSIP near-circuit, not a certificate because some multipliers are negative:
  ```text
  weighted qhat sum approximately -11.319051251075662
  minimum lambda approximately -0.0039900085668207515

  (k1, t=49.911523)  lambda= 0.6500939786421953   qhat=-12.191189164566708
  (k1, t=2.679752)   lambda=-0.0039900085668207515 qhat=-14.06821905021257
  (k3, t=54.912658)  lambda= 0.3493120568688797   qhat=-11.143321966197606
  (k2, t=1.917506)   lambda= 0.00529684649280146  qhat= 84.51797271491645
  (k3, t=1/200)      lambda=-0.00019389932078614004 qhat=0.00018428885363321583
  (k4, t=1/5)        lambda=-0.0005189741162696143 qhat=9.532021604938278
  ```
  Phasor-sector diagnostic: maximum sampled denominator phase span was about `1.9413583081484607` radians at `t=34`.
- Boundary/degenerate dependence: not a Hurwitz-boundary box; minimum listed determinant is `243/10`.
- Confidence: medium as an exact dual replay candidate; low as a counterexample until an exact dual certificate exists.
- Required verifier audit: Computation Auditor should replay rational/algebraic supports near `t=49.911523` and `t=54.912658`, try to remove the small negative low-frequency multipliers, then attempt the SOS moment-dual format from `routes/sos_dual_common_spr5_obstruction_1.md`.

### Candidate 2: wide LSIP near-circuit box
- Object or obstruction:
  ```text
  l=(16479/1000, 146601/1000, 523753/1000, 330261/1000, 55171/1000)
  u=(34517/1000, 192069/500, 344391/250, 675979/1000, 11232/125)
  ```
  Vertices:
  ```text
  k1=(16479/1000, 192069/500, 344391/250, 330261/1000, 55171/1000)
  k2=(34517/1000, 146601/1000, 523753/1000, 675979/1000, 11232/125)
  k3=(34517/1000, 192069/500, 523753/1000, 330261/1000, 11232/125)
  k4=(16479/1000, 146601/1000, 344391/250, 675979/1000, 55171/1000)
  ```
- Hypotheses audit: exact Hurwitz determinants:
  ```text
  k1: 16479/1000, 2476323051/500000, 6733811305742427/1000000000, 2119249669173709309451/1000000000000, 116921123497982716311721121/1000000000000000
  k2: 34517/1000, 4536473717/1000000, 157371615477697/100000000, 503064356268460926839/500000000000, 176575589050229785320489/1953125000000
  k3: 34517/1000, 6367769173/500000, 6279897328036109/1000000000, 1635427518297981574161/1000000000000, 574035058922591532530511/3906250000000
  k4: 16479/1000, 1038273879/1000000, 1247630753350017/1000000000, 417793016286032387467/500000000000, 23050058501516692848941857/500000000000000
  ```
- Claimed conclusion failure: non-terminal candidate only. Dense heuristic one-pole probe found no positive `(s+rho)^5` grid witness; best sampled value was about `-12.327808530791037` at vertex `k4`, `t approximately 13.33521432163324`, `rho approximately 1.9952623149688797`.
- Obstruction signature: heuristic LSIP near-circuit:
  ```text
  weighted qhat sum approximately -1.5845634327308806
  minimum lambda approximately -0.0005097384337091778

  (k1, t=0.861679)  lambda=-0.0005097384337091778 qhat=-4.491799522957634e-06
  (k2, t=0.040069)  lambda=-0.0002860662112762989 qhat=0.035420814974877764
  (k1, t=144)       lambda= 0.9866848855845957    qhat=-1.5955231442525077
  (k2, t=1.829743)  lambda= 0.0013946799865482385 qhat=13.879273594969057
  (k4, t=25.999596) lambda= 0.011800338028192615  qhat=-3.012863838680962
  (k4, t=3)         lambda= 0.0009159010456492006 qhat=6.4646015625
  ```
  Phasor-sector diagnostic: maximum sampled phase span about `1.864305825050426` radians at `t=34`.
- Boundary/degenerate dependence: not a Hurwitz-boundary box; minimum determinant is `16479/1000`.
- Confidence: medium-low. This is a stress endpoint box for exact finite-support replay, not an obstruction.
- Required verifier audit: Computation Auditor should replay the finite-support rows over exact rational frequencies or replace the rounded root-derived frequencies by algebraic root data, then test SOS and separate-`P_i` KYP duals if LSIP support repair fails.

### Candidate 3: mid-frequency phasor-sector box
- Object or obstruction:
  ```text
  l=(733/50, 10411/100, 2858/25, 5287/50, 2119/50)
  u=(1099/50, 14071/100, 953/2, 29579/100, 2677/50)
  ```
  Vertices:
  ```text
  k1=(733/50, 14071/100, 953/2, 5287/50, 2119/50)
  k2=(1099/50, 10411/100, 2858/25, 29579/100, 2677/50)
  k3=(1099/50, 14071/100, 2858/25, 5287/50, 2677/50)
  k4=(733/50, 10411/100, 953/2, 29579/100, 2119/50)
  ```
- Hypotheses audit: exact Hurwitz determinants:
  ```text
  k1: 733/50, 7931543/5000, 183443040789/250000, 1704833746571879/25000000, 3612542708985811601/1250000000
  k2: 1099/50, 10870089/5000, 5340417049/50000, 123874865165393/6250000, 331613014047757061/312500000
  k3: 1099/50, 14892429/5000, 7264803869/25000, 210250579573517/25000000, 562840801518305009/1250000000
  k4: 733/50, 5248763/5000, 27328657461/62500, 3122174341783409/25000000, 6615887430239043671/1250000000
  ```
- Claimed conclusion failure: non-terminal candidate only. Dense heuristic one-pole probe found no positive `(s+rho)^5` grid witness; best sampled value was about `-0.010427505015852122` at vertex `k4`, `t approximately 21.134890398366476`, `rho approximately 1.9952623149688797`.
- Obstruction signature: phasor sector is the main signature. Maximum sampled denominator phase span was about `2.26187206896107` radians at `t=7/5`, with angle samples approximately `(-2.966139474191338, 1.9098556150150405, -2.1114576232034756, 2.848523137577636)`. Heuristic LSIP near-circuit:
  ```text
  weighted qhat sum approximately -0.3215102650647895
  minimum lambda approximately -0.0011238493652174094

  (k4, t=17.198546) lambda= 0.11909080992585025 qhat=-3.055601180221421
  (k1, t=144)       lambda= 0.8798496059735487  qhat=0.026996092367131592
  (k4, t=1/10)      lambda=-0.0006522412878521323 qhat=0.17720411546652926
  (k4, t=3/10)      lambda=-0.0011238493652174094 qhat=1.9244825515159185
  (k3, t=1/10)      lambda=-0.001049834801606924 qhat=0.05692544597674028
  (k2, t=7/10)      lambda= 0.003885509555277535 qhat=5.396827215698482
  ```
- Boundary/degenerate dependence: not a Hurwitz-boundary box; minimum determinant is `733/50`.
- Confidence: medium-low; best suited to phasor-sector or SOS moment-dual replay rather than direct one-pole testing.
- Required verifier audit: Computation Auditor should test whether exact support rows near the phase-widest frequency `t=7/5` and high rows near `t=17.198546,144` yield a repaired LSIP or Markov-Lukacs dual certificate.

### Candidate 4: near-boundary strictness/KYP stress box
- Object or obstruction:
  ```text
  l=(2479/1000, 2511/1000, 61/50, 59/250, 19/1000)
  u=(853/250, 612/125, 1109/500, 497/1000, 19/500)
  ```
  Vertices:
  ```text
  k1=(2479/1000, 612/125, 1109/500, 59/250, 19/1000)
  k2=(853/250, 2511/1000, 61/50, 497/1000, 19/500)
  k3=(853/250, 612/125, 61/50, 59/250, 19/500)
  k4=(2479/1000, 2511/1000, 1109/500, 497/1000, 19/1000)
  ```
- Hypotheses audit: exact Hurwitz determinants:
  ```text
  k1: 2479/1000, 619949/62500, 5149381759/250000000, 49363113051/12500000000, 937899147969/12500000000000
  k2: 853/250, 1836883/250000, 103365571/31250000, 125729283101/125000000000, 2388856378919/62500000000000
  k3: 853/250, 483911/31250, 127141327/7812500, 386272837/390625000, 7339183903/195312500000
  k4: 2479/1000, 4006769/1000000, 1175966093/200000000, 688541248971/250000000000, 13082283730449/250000000000000
  ```
- Claimed conclusion failure: none. This box is included as a near-boundary strictness stress box, not as a likely counterexample. Dense heuristic one-pole probe did find a tiny positive sampled margin about `0.00022468735088263192` at `rho approximately 0.4786300923226384`.
- Obstruction signature: near-boundary determinant `7339183903/195312500000` and sampled phasor span about `2.014582574428447` radians at `t=1/10`. Heuristic near-circuit did not produce a negative weighted constant; it is useful mainly for separate-`P_i` KYP margin-dual strictness replay.
- Boundary/degenerate dependence: YES, this candidate deliberately sits close to the robust-Hurwitz boundary. Any obstruction use must audit strictness carefully and must not confuse weak boundary feasibility with failure of strict SPR.
- Confidence: low as obstruction; medium as KYP/SOS strictness stress data.
- Required verifier audit: Computation Auditor should first try to certify the apparent one-pole witness exactly. If it certifies positive, this box should be removed from obstruction consideration and retained only as near-boundary positive test data.

## No-Go or Risk Notes
- NONE of the candidates is a terminal counterexample. Each lacks an exact no-common-`P^5` certificate.
- Heuristic one-pole failure is not target evidence; it only rejects a narrow numerator subfamily on a sampled grid.
- The listed LSIP multipliers are heuristic and not valid certificates because each near-circuit still has at least one negative multiplier.
- Rounded frequencies such as `49.911523` or `17.198546` should be treated as search locators. A replay packet should replace them by exact rational rows or algebraic root-derived rows with isolating data.
- A finite-grid feasible numerator, floating primal status, or SDP/LP solver result must not be treated as terminal evidence.
- Candidate 4 may be exactly positive; it is included only because it stresses strictness and the separate-`P_i` KYP margin-dual format.

## Recommendation
OBSTRUCTION_CANDIDATE.

Outcome marker for the queued Synthesis-4 branch: `OBSTRUCTION_CANDIDATE_FOUND`.

Next owner recommendation: Computation Auditor for exact dual replay, starting with Candidate 1 and Candidate 2. Preferred replay order:
1. exact LSIP finite-support repair around the listed high-frequency rows;
2. Markov-Lukacs/SOS moment-dual replay if LSIP repair fails;
3. separate-`P_i` KYP margin-dual replay, especially for Candidate 4 if it is not first certified positive.

COUNTEREXAMPLE_HUNTER_DONE output=routes/counterexample_after_synthesis_4_1.md
