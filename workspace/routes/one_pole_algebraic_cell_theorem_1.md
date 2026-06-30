# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/data/guodk/project/InformalProver/.agents/skills/target-reading/SKILL.md`
- `/data/guodk/project/InformalProver/memory.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_5.md`
- `recovery/branch_recovery_after_synthesis_4.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/positive_basis_spr5_constructor_1.md`
- `routes/positive_basis_spr5_cell_audit_1.md`
- `routes/direct_spr_exact_lp_or_qe_2.md`
- `routes/exact_conic_obstruction_after_synthesis_4_1.md`
- `routes/counterexample_after_synthesis_4_replay_1.md`
- `routes/source_theorem_pr_interpolation_hb_slots_1.md`
- Supporting logs read for exact replay context:
  `logs/positive_basis_spr5_cell_audit_1.md`,
  `logs/source_theorem_pr_interpolation_hb_slots_1.md`.

Filled computation-audit paths:
- Problem file: `problem_5th_interval_family.md`
- Claim file: `routes/synthesis_5.md`, rank-2 branch
- Computation artifacts: the route packets and logs listed above
- Output file: `routes/one_pole_algebraic_cell_theorem_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, proof candidate, or canonical decomposition was edited. The companion
activity log is `logs/one_pole_algebraic_cell_theorem_1.md`.

## Finite Universe
- Parameters:
  - Endpoint variables `l_j<=u_j`, `j=1,...,5`, for the accepted monic
    quintic interval family.
  - Accepted Kharitonov vertices
    ```text
    k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
    k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
    ```
  - One-pole exact-order-five numerator
    ```text
    b_rho(s)=(s+rho)^5,  rho>0.
    ```
  - Frequency variable `t=omega^2>=0`.
- Constraints:
  - The endpoint robust-Hurwitz domain `H` is the semialgebraic set
    `l_j<=u_j` together with the exact quintic Hurwitz determinant
    inequalities for all four vertices.
  - For a vertex `a=(a1,a2,a3,a4,a5)`, the determinant checklist is
    ```text
    a_m>0 for m=1,...,5,
    Delta2=a1 a2-a3>0,
    Delta3=a1 a2 a3-a1^2 a4-a3^2+a1 a5>0,
    Delta4=a1 a2 a3 a4-a1 a2^2 a5+a2 a3 a5
           -a1^2 a4^2-a3^2 a4+2 a1 a4 a5-a5^2>0.
    ```
  - Substituting
    `b=(1,5rho,10rho^2,10rho^3,5rho^4,rho^5)` into the audited
    `F_SPR5(t)` formula gives, for vertex `i`,
    ```text
    F_i(t;rho)
      = t^5
        +(5 a_{1i} rho-a_{2i}-10 rho^2)t^4
        +(5 rho^4-10 a_{1i}rho^3+10 a_{2i}rho^2
          -5 a_{3i}rho+a_{4i})t^3
        +(a_{1i}rho^5-5 a_{2i}rho^4+10 a_{3i}rho^3
          -10 a_{4i}rho^2+5 a_{5i}rho)t^2
        +(-a_{3i}rho^5+5 a_{4i}rho^4-10 a_{5i}rho^3)t
        +a_{5i}rho^5,
    ```
    where
    ```text
    (a_{11},...,a_{51})=(l1,u2,u3,l4,l5),
    (a_{12},...,a_{52})=(u1,l2,l3,u4,u5),
    (a_{13},...,a_{53})=(u1,u2,l3,l4,u5),
    (a_{14},...,a_{54})=(l1,l2,u3,u4,l5).
    ```
    Equivalently,
    ```text
    F_i(t;rho)=E_i(t)(rho^5-10t rho^3+5t^2 rho)
              +O_i(t)(5t rho^4-10t^2 rho^2+t^3),
    E_i(t)=a_{1i}t^2-a_{3i}t+a_{5i},
    O_i(t)=t^2-a_{2i}t+a_{4i}.
    ```
- Boundary cases:
  - `t=0` is included by `F_i(0;rho)=a_{5i}rho^5>0` on the Hurwitz domain.
  - `t=infinity` is included by the leading coefficient `1`.
  - `rho=0` is excluded; it would not give the required strict constant term.
  - WSPR, lower-order, sampled, and monic-only evidence are non-terminal for
    the accepted target.

The full global one-pole branch is the quantified semialgebraic implication

```text
for all endpoints in H, exists rho>0 such that
  F_i(t;rho)>0 for every t>=0 and i=1,2,3,4.
```

A finite cell-cover version would need cells `C_j` covering `H`, exact anchors
or algebraic rules `rho_j>0`, and replayable certificates of the displayed
four polynomial inequalities on every `C_j x [0,infty)`.

## Exhaustiveness
- Argument:
  - The prior packets give an exact local one-pole cell and exact refutations
    of several deterministic endpoint-derived rules.
  - No packet read here supplies projection polynomials, sign-invariant cells,
    algebraic sample points, Sturm-over-CAD data, Markov-Lukacs/SOS identities,
    Positivstellensatz certificates, or another exact certificate covering
    the whole robust-Hurwitz endpoint domain.
  - No packet supplies an exact robust-Hurwitz endpoint box and a proof that
    every `rho>0` fails. No one-pole counterexample was found.
- Symmetry or quotient reductions:
  - Only the audited frequency quotient `omega -> t=omega^2` is used.
  - The four accepted Kharitonov vertices are used as branch inputs. A terminal
    interval-family conclusion still needs the fixed-numerator vertex-to-
    interval SPR bridge recorded in the target contract and source packets.
- Missing cases:
  - Full endpoint domain `H` is not covered.
  - There is no finite semialgebraic cell family with exact anchor data.
  - There is no exact all-`rho` failure certificate for any robust-Hurwitz
    endpoint box.
  - There is no new exact global CAD/QE/SOS/Sturm-over-CAD evidence beyond the
    earlier local-cell packet.

## Evidence
- Scripts/tables:
  - This audit is a packet-level replay and reduction audit. It did not rerun
    already refuted deterministic one-pole rules.
  - Exact arithmetic and Sturm computations in the prior one-pole packets used
    `uv run python -B -u -` with standard-library `fractions.Fraction`.
  - Activity is recorded in `logs/one_pole_algebraic_cell_theorem_1.md`.

### Local Positive Cell
The existing exact local cell is

```text
c=(5,10,10,5,1),
a_j^-(r)=(1-r)c_j, a_j^+(r)=(1+r)c_j,
0<=r<=2/19,
rho=1.
```

For this one-parameter family, `routes/positive_basis_spr5_cell_audit_1.md`
records exact Hurwitz determinant Sturm checks for all four vertices and gives
the four substituted coefficient lists:

```text
k1: 1, 5-35r, 10+95r, 10+90r, 5-25r, 1-r
k2: 1, 5+35r, 10-95r, 10-90r, 5+25r, 1+r
k3: 1, 5+15r, 10+95r, 10-90r, 5-25r, 1+r
k4: 1, 5-15r, 10-95r, 10+90r, 5+25r, 1-r
```

All coefficients are nonnegative on `0<=r<=2/19`, with positive leading and
constant coefficients, so `F_i(t;1)>0` for all `t>=0` on this local cell. This
is a valid local exact certificate. It is not a full-domain theorem and does
not cover arbitrary robust-Hurwitz endpoints.

### Refuted Endpoint Rules
The following endpoint-derived rules were already exactly refuted on robust
stress boxes and were not retried:

```text
rho1=m1/5,
rho2=m2/(2m1),
rho3=m3/m2,
rho4=2m4/m3,
rho5=5m5/m4,
median(rho1,...,rho5),
midrange(rho1,...,rho5).
```

Each refutation gives a rational robust stress box, a vertex, a rational
frequency `t0`, and an exact negative value of `F_i(t0;rho)`. These refute
only the listed rules. They do not refute one-pole existence, because the same
stress boxes have other exact one-pole witnesses.

### Local And Stress-Box Witnesses
The accumulated exact positive one-pole witnesses remain local data:

```text
endpoint cell r=1/10: rho=1
positive seed:        rho=91/200
stress1:              rho=3/2
stress2:              rho=87/100
stress3:              rho=69/50
Candidate 4 replay:   rho=2393/5000
```

These witnesses distinguish the one-pole route from a refuted construction,
but they are finite-instance certificates, not a universal rule and not a
finite cover of `H`.

### Global Certificate Gap
A positive rank-2 packet would need one of the following exact objects:

1. A CAD/QE certificate for the implication
   `endpoints in H -> exists rho>0 forall t>=0 forall i F_i(t;rho)>0`.
2. A finite cell cover of `H` with exact anchors or algebraic rules for
   `rho`, plus replayable all-frequency certificates on every cell.
3. Exact Markov-Lukacs/SOS or Positivstellensatz certificates with strict
   margins for all four `F_i` over each declared cell.
4. A hand-checkable symbolic proof of a stated global one-pole rule that has
   not already been refuted.

No such object appears in the audited packets. Tool absence, denominator-200
anchor bands, sampled margins, finite stress-box witnesses, and the centered
cell are not universal proof.

### Vertex-To-Interval Bridge Conditions
For any future positive one-pole certificate, terminal interval-family use
still requires:

```text
one fixed rho>0 for all four vertices,
b_rho(s)=(s+rho)^5 in exact P^5,
F_i(t;rho)>0 for all t>=0 and i=1,2,3,4,
all four Kharitonov vertices Hurwitz,
the fixed-numerator Kharitonov vertex-to-interval SPR bridge.
```

This audit does not reprove the source bridge. It records that the bridge is a
condition for terminal use after a common vertex numerator is certified.

## Conclusion Mapping
- Computation result:
  - `ONE_POLE_GLOBAL_NO_CERT`.
  - The global one-pole theorem was reduced to the explicit semialgebraic
    implication above, but no exact full-domain proof or finite cell cover was
    produced.
  - Existing exact evidence consists of one local centered cell, exact
    finite-instance one-pole witnesses, and exact refutations of several
    deterministic endpoint rules.
  - No robust-Hurwitz endpoint box was found with an exact proof that every
    `rho>0` fails.
- Mathematical claim supported:
  - The one-pole route remains locally positive and nonterminal.
  - The audited evidence does not prove that every robust-Hurwitz monic
    quintic interval family admits a one-pole numerator.
  - The audited evidence does not refute one-pole existence, and even a
    one-pole counterexample would be non-terminal for the original target
    unless it ruled out all admissible `P^5` numerators.
- Remaining proof obligations:
  - Produce a global exact CAD/QE, Sturm-over-CAD, SOS, Positivstellensatz, or
    hand-checkable algebraic certificate for the displayed one-pole
    implication, or a finite exact cell cover of `H`.
  - Alternatively, produce an exact robust-Hurwitz endpoint box and an exact
    certificate that every `rho>0` fails, explicitly marked as non-terminal
    for the full `P^5` target unless upgraded to a no-common-`P^5`
    obstruction.
  - Preserve the fixed-numerator vertex-to-interval bridge before any
    terminal positive conclusion.

## Recommendation
NEEDS_MORE_EVIDENCE.

Do not route this packet to Generator or Verifier as a proof of the accepted
target. The rank-2 one-pole branch should be stopped unless a materially new
exact global cell/certificate method is available. According to the Synthesis
5 queue, the next owner after this inconclusive rank-2 audit is
Computation Auditor for the rank-3 projective/tangency obstruction route at
`routes/projective_spr_region_tangency_obstruction_1.md`.

COMPUTATION_AUDITOR_DONE output=routes/one_pole_algebraic_cell_theorem_1.md
