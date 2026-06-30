# Counterexample / Obstruction Search

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/counterexample_hunter.md`
- `/data/guodk/project/InformalProver/.agents/skills/target-reading/SKILL.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_6.md`
- `routes/brainstorm_after_synthesis_5_obstruction_first_1.md`
- `routes/brainstorm_after_synthesis_5_exact_computation_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/counterexample_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/projective_spr_region_tangency_obstruction_1.md`
- `routes/counterexample_degenerate_limit_spr5_obstruction_1.md`
- Companion activity log: `logs/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md`

## Accepted Reading Used
- Definitions: robustly Hurwitz stable monic quintic interval family; Definition 11.1 SPR; one fixed real exact-order-five numerator `b(s) in P^5`.
- Conventions: the normalized chart
  ```text
  b(s)=s^5+b1s^4+b2s^3+b3s^2+b4s+b5
  ```
  is only the audited positive-scaling chart after strict SPR forces `b0>0`. The accepted Kharitonov vertices are
  ```text
  k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
  k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
  ```
- Ambiguity remaining: NO for candidate generation. Terminal use would still need proof-review, fresh Verifier review, and the fixed-numerator vertex-to-interval SPR bridge.

## Search Universe

For a vertex `a=(a1,...,a5)`, the normalized LSIP row was kept in the audited form
```text
q_a(t)=t^5-a2 t^4+a4 t^3 = t^3 O_a(t),
v_a(t)=(
  a1 t^4-a3 t^3+a5 t^2,
  -t^4+a2 t^3-a4 t^2,
  -a1 t^3+a3 t^2-a5 t,
  t^3-a2 t^2+a4 t,
  a1 t^2-a3 t+a5),
```
with
```text
E_a(t)=a1 t^2-a3 t+a5,     O_a(t)=t^2-a2 t+a4.
```

The new multifrequency algebraic support signature tested here was a decoupled seven-row root circuit:
- four rows at exact roots of vertex-specific `O_i(t)`, where `q=0` and the row only affects the `(b1,b3,b5)` block;
- three rows at exact roots of vertex-specific `E_i(t)`, where the row only affects the `(b2,b4)` block and contributes `q=t^3O_i(t)`;
- support frequencies are algebraic quadratic roots over the rational endpoint field, with defining polynomials `O_i(t)` or `E_i(t)` and standard isolating intervals available by the quadratic formula.

A candidate would have required:
```text
sum lambda_j E_{i_j}(t_j)(t_j^2,-t_j,1)=0     for the four O-root rows,
sum mu_j O_{i_j}(s_j)(s_j,s_j^2)=0            for the three E-root rows,
sum mu_j s_j^3 O_{i_j}(s_j) <= 0,
lambda_j,mu_j >= 0, not all zero.
```
This is materially different from the prior rational finite-row replay, the fixed `Q(sqrt(5))` row pools, the same-frequency rectangle degeneration, one-pole tests, WSPR diagnostics, and Candidate 4.

Endpoint boxes screened:
- Prior exact robust boxes Candidates 1-3 from `routes/counterexample_after_synthesis_4_1.md`; Candidate 4 was not used.
- The two local positive anisotropic boxes `A` and `B` from `routes/algebraic_extreme_measure_or_cell_spr5_certificate_1.md`, only as stress controls.
- A deterministic rational endpoint family centered at `c(rho)=(5rho,10rho^2,10rho^3,5rho^4,rho^5)` with
  ```text
  rho in {1/2,3/4,1,5/4,3/2,2,3,5},
  delta in {1/50,1/25,1/10,3/20,1/5,3/10,2/5},
  p in {
    (1,1,1,1,1), (1,2,2,1,1), (1,3,4,2,1),
    (2,1,3,1,2), (1,4,1,4,1), (2,3,5,3,2)
  },
  l_i=c_i(1-delta p_i),  u_i=c_i(1+delta p_i),
  ```
  discarding nonpositive endpoint boxes and requiring exact Kharitonov Hurwitz determinants.

Deterministic finite-universe result:
```text
endpoint_boxes_checked = 272
robust_boxes = 144
boxes_with_O-root positive dependence for the (b1,b3,b5) block = 0
full seven-row decoupled root circuits = 0
```

The smallest determinant margin among the robust deterministic boxes occurred at
```text
rho=1/2, delta=3/20, p=(1,2,2,1,1),
l=(17/8,7/4,7/8,17/64,17/640),
u=(23/8,13/4,13/8,23/64,23/640).
```
Its exact Kharitonov determinant table is:
| vertex | coefficients `(a1,a2,a3,a4,a5)` | `Delta1,...,Delta5` |
|---|---|---|
| `k1` | `(17/8,13/4,13/8,17/64,17/640)` | `(17/8,169/32,152351/20480,10055551/6553600,170944367/4194304000)` |
| `k2` | `(23/8,7/4,7/8,23/64,23/640)` | `(23/8,133/32,15761/20480,334351/6553600,7690073/4194304000)` |
| `k3` | `(23/8,13/4,7/8,17/64,23/640)` | `(23/8,271/32,108911/20480,2946511/6553600,67769753/4194304000)` |
| `k4` | `(17/8,7/4,13/8,23/64,17/640)` | `(17/8,67/32,37601/20480,3814591/6553600,64848047/4194304000)` |

Additional non-evidentiary locator screen:
```text
random stable-center boxes tested = 50000
random boxes passing floating robust-Hurwitz filter = 27269
decoupled root-circuit locators found = 0
```
This random screen is recorded only to guide future search; it is not exact evidence and is not used as a proof of no obstruction.

## Candidates

### Candidate 1: decoupled quadratic-root LSIP circuit
- Object or obstruction: no accepted endpoint/support candidate was found. The intended object was a seven-row algebraic LSIP circuit using four exact `O_i`-root rows plus three exact `E_i`-root rows across multiple vertices and multiple frequencies.
- Hypotheses audit: the deterministic rational endpoint universe retained only boxes whose four accepted Kharitonov vertices had exact positive quintic Hurwitz determinants. The most stability-stressed retained box is tabulated above.
- Claimed conclusion failure: none. No nonnegative algebraic root-row multipliers were found, and no endpoint box is claimed to rule out common normalized exact `P^5` numerators.
- Boundary/degenerate dependence: no candidate was accepted from boundary, degenerate, same-frequency rectangle, WSPR-only, one-pole-only, common-`P` KYP, sampled phasor, solver-status, or Candidate 4 evidence.
- Confidence: low for this support signature as a productive obstruction route; no confidence assigned to a target obstruction because no candidate exists.
- Required verifier audit: none now. If a future Computation Auditor revives this exact root-row circuit, it must supply defining polynomials, isolating intervals, exact nonnegative multipliers, five cancellation identities, and a nonpositive constant before proof-review.

## No-Go or Risk Notes
- This packet is a restartable no-candidate packet, not a proof of the universal theorem.
- The failure is only for the declared decoupled quadratic-root support mechanism and finite deterministic endpoint universe, plus a non-evidentiary random locator screen.
- I did not reuse old rational finite-support rows, did not replay Candidate 4, and did not use same-frequency rectangle degeneration as target evidence.
- I did not produce exact algebraic multipliers, an LSIP obstruction certificate, an SOS/KYP/CAD certificate, or a global positive cover.
- A slower six-row screen over `Q(sqrt(2))` and `Q(sqrt(3))` fixed pools was started as a locator but stopped for runtime before a complete finite result; it is not used in this packet's conclusion.

## Recommendation
NO_CANDIDATE_FOUND.

Outcome marker: `MULTIFREQUENCY_ALGEBRAIC_LSIP_NO_CANDIDATE`.

Next owner recommendation: Computation Auditor, only if Synthesis wants to continue this obstruction lane, at `routes/lsip_algebraic_multifrequency_replay_1.md`. The next replay should move beyond the decoupled root-row template to a general algebraic active-set system with exact elimination or exact polyhedral-cone replay over algebraic fields, allowing mixed `E/O` rows and support size `6` or `7`. Regulator/Synthesis should otherwise reclassify the branch rather than treating this no-candidate packet as terminal.

COUNTEREXAMPLE_HUNTER_DONE output=routes/counterexample_multifrequency_algebraic_lsip_spr5_obstruction_1.md
