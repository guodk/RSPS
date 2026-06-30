# Counterexample / Obstruction Search

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/counterexample_hunter.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/brainstorm_after_synthesis_5_redesign_1.md`
- `routes/source_theorem_proper_position_spr5_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/sos_dual_common_spr5_obstruction_1.md`
- `routes/kyp_separate_pi_obstruction_dual_1.md`
- `routes/exact_conic_obstruction_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/one_pole_algebraic_cell_theorem_1.md`
- Additional route-history context: `routes/synthesis_5.md`,
  `recovery/branch_recovery_after_synthesis_4.md`,
  `routes/root_slot_sign_circuit_spr5_obstruction_1.md`.
- Supporting activity logs:
  `logs/counterexample_after_synthesis_4_replay_1.md`,
  `logs/projective_spr_region_tangency_obstruction_1.md`,
  `logs/one_pole_algebraic_cell_theorem_1.md`.
- Companion activity log for this packet:
  `logs/counterexample_degenerate_limit_spr5_obstruction_1.md`.

## Accepted Reading Used
- Definitions: Definition 11.1 SPR with one fixed real exact-order-five
  numerator `b(s) in P^5`; robustly Hurwitz stable means every polynomial in
  the interval family is Hurwitz, with the accepted Kharitonov four-vertex
  test available for certificates.
- Conventions: the normalized chart
  `b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5` is only a positive-scaling chart after
  strict SPR forces `b0>0`. Accepted Kharitonov vertices are
  ```text
  k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
  ```
  For a vertex `a`, the normalized row is
  ```text
  F_a(t)=E_a(t) B_e(t)+t O_a(t) B_o(t),
  E_a(t)=a1 t^2-a3 t+a5,
  O_a(t)=t^2-a2 t+a4,
  B_e(t)=b1 t^2-b3 t+b5,
  B_o(t)=t^2-b2 t+b4.
  ```
- Ambiguity remaining: NO for this search packet. Terminal use of any future
  obstruction still requires proof-review and fresh Verifier review before
  acceptance.

## Candidates

### Candidate 1: same-frequency `E/O` rectangle degeneration
- Object or obstruction:
  For a fixed frequency `t0>0`, define the interval endpoint extrema
  ```text
  E_-(t0)=l1 t0^2-u3 t0+l5,
  E_+(t0)=u1 t0^2-l3 t0+u5,
  O_-(t0)=t0^2-u2 t0+l4,
  O_+(t0)=t0^2-l2 t0+u4.
  ```
  The four Kharitonov rows at `t0` use the rectangle
  `(E_-,O_-)`, `(E_+,O_+)`, `(E_+,O_-)`, `(E_-,O_+)`. If
  `E_-<0<E_+` and `O_-<0<O_+`, positive rectangle weights cancel both
  `sum lambda E` and `sum lambda O`; hence they cancel all five normalized
  numerator variables in the LSIP row formula and leave constant `0`. This is
  an exact no-common normalized `P^5` certificate for those four rows, but
  only if the endpoint box also satisfies the robust-Hurwitz hypothesis.
- Hypotheses audit:
  The exact centered guide family
  ```text
  c=(5,10,10,5,1),
  l(r)=(1-r)c,  u(r)=(1+r)c
  ```
  has at `r=27/100`, `t0=1`,
  ```text
  E_-=-208/25, E_+=8/25, O_-=-161/20, O_+=1/20.
  ```
  It gives exact rectangle multipliers for `(k1,k2,k3,k4)`
  ```text
  lambda=(2/125, 8372/125, 52/125, 322/125),
  sum lambda E = 0,  sum lambda O = 0,  sum lambda q = 0.
  ```
  However this guide family is not robustly Hurwitz. For `k2` at `r=27/100`,
  ```text
  (Delta1,Delta2,Delta3,Delta4,Delta5)
  =(127/20, 7811/200, 59389/1600,
    -61425709/800000, -7801065043/80000000),
  ```
  so the target hypothesis fails.
- Claimed conclusion failure:
  Non-terminal guide only. The displayed LSIP cancellation would rule out all
  normalized `P^5` numerators for the invalid four-vertex set at `t0=1`, but
  it does not refute the accepted problem because a Kharitonov vertex is not
  Hurwitz.
- Boundary/degenerate dependence:
  YES. The same-frequency rectangle condition cannot be preserved inside the
  interval-family robust-Hurwitz hypothesis: if both `E` and `O` ranges
  straddle zero at one `t0`, independent interval choices give an interval
  member with `E(t0)=O(t0)=0`, hence an imaginary-axis root. The centered
  interior perturbation `r=257/1000` is robust and has an exact common
  one-pole witness `b(s)=(s+1)^5`; therefore it is positive stress data, not
  an obstruction candidate.
- Confidence: low as a target obstruction; medium as a pruned degenerate
  mechanism.
- Required verifier audit:
  None should be sent as terminal evidence. To revive this route, a later
  specialist must supply a different exact perturbation mechanism, such as
  multi-frequency algebraic LSIP support, Markov-Lukacs/SOS moment-dual data,
  separate-`P_i` KYP dual data, or CAD/resultant/Sturm no-interior data for an
  interior robust-Hurwitz endpoint box. Proof-review and fresh Verifier review
  are required before any terminal obstruction acceptance.

## No-Go or Risk Notes
- No explicit rational or algebraic interior robustly Hurwitz endpoint box
  with an exact no-common normalized `P^5` certificate was found.
- The only exact no-common signature found is tied to a same-frequency
  `E/O` rectangle straddle, and that straddle is incompatible with robust
  Hurwitz stability of the full interval family.
- The centered perturbation attempt does not support obstruction: at
  `r=257/1000`, all four Kharitonov vertices have positive exact Hurwitz
  determinants, and `rho=1` gives exact Sturm certificates for
  `b(s)=(s+1)^5`.
- Candidate 4 from `routes/counterexample_after_synthesis_4_1.md` is rejected
  as an obstruction because `routes/counterexample_after_synthesis_4_replay_1.md`
  gives the exact witness `rho=2393/5000`.
- Candidates 1-3 from the Synthesis-4 counterexample packet were not reused
  with the same already replayed rational rows. A future replay of those boxes
  needs new exact algebraic support data or materially stronger exact conic
  tooling.
- Boundary, degenerate, lower-order, WSPR-only, one-pole-only, sampled,
  phasor, common-`P` KYP, solver-unknown, or failed-search evidence remains
  non-terminal for the accepted target.

## Recommendation
NO_CANDIDATE_FOUND.

Outcome marker: `DEGENERATE_LIMIT_NO_INTERIOR_CERT`.

Next owner recommendation: Regulator or Synthesis if the workflow needs a
route reclassification after rank-4. If obstruction search continues, the
next smallest useful owner is Computation Auditor with genuinely new exact
multi-frequency algebraic support generation, SOS/KYP dual rationalization,
or CAD/resultant/Sturm tooling; do not retry the same same-frequency rectangle
straddle or Candidate 4.

COUNTEREXAMPLE_HUNTER_DONE output=routes/counterexample_degenerate_limit_spr5_obstruction_1.md
