# Computation Audit

## Inputs Read
- `/data/guodk/project/InformalProver/prompts/computation_auditor.md`
- `problem_5th_interval_family.md`
- `sketch/target_contract.md`
- `STATUS.md`
- `routes/synthesis_4.md`
- `routes/brainstorm_after_recovery_obstruction_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_hb_interlacer_1.md`
- `routes/hb_slot_template_wspr_audit_1.md`
- `routes/direct_hb_two_quadratic_spr5_audit_1.md`
- `routes/lsip_farkas_spr5_certificate_search_1.md`
- `routes/source_theorem_lsip_farkas_spr5_1.md`
- Companion activity log: `logs/root_slot_sign_circuit_spr5_obstruction_1.md`

No subagents were spawned. No `proof.tex`, proof candidate, canonical
decomposition, or `STATUS.md` file was edited.

## Finite Universe
- Parameters:
  - Four accepted Kharitonov vertices
    `a_i(s)=s^5+a_{i1}s^4+a_{i2}s^3+a_{i3}s^2+a_{i4}s+a_{i5}`.
  - Denominator HB pieces
    ```text
    E_i(t)=a_{i1}t^2-a_{i3}t+a_{i5},
    O_i(t)=t^2-a_{i2}t+a_{i4}.
    ```
  - Full exact-order-five numerator split
    ```text
    B_e(t)=b1 t^2-b3 t+b5,
    B_o(t)=b0 t^2-b2 t+b4,
    ```
    with `b0>0` for any strict SPR numerator and the normalized chart
    `b0=1` available by positive scaling.
  - Exact SPR row
    ```text
    F_i(t)=B_e(t)E_i(t)+tB_o(t)O_i(t).
    ```
- Constraints:
  - The declared architecture uses only necessary signs forced at exact
    positive roots of `E_i` and `O_i`.
  - For a Hurwitz monic quintic, Hermite-Biehler gives positive simple roots
    ```text
    0<e_{i1}<o_{i1}<e_{i2}<o_{i2}
    ```
    where `E_i(e_{i1})=E_i(e_{i2})=0` and
    `O_i(o_{i1})=O_i(o_{i2})=0`.
  - For a robust interval family, the denominator slots are globally ordered:
    ```text
    max_i e_{i1} < min_i o_{i1} <= max_i o_{i1}
      < min_i e_{i2} <= max_i e_{i2} < min_i o_{i2}.
    ```
    This is the robust HB slot consequence recorded in
    `routes/source_theorem_hb_interlacer_1.md`.
- Boundary cases:
  - `t=0` gives `F_i(0)=a_{i5}b5>0`, hence `B_e(0)=b5>0`.
  - `t=infinity` gives `b0>0`, hence `B_o(t)>0` for all sufficiently large
    `t` in the normalized chart.
  - Roots are strict; shared root/equality cases are not available in a
    robust Hurwitz certificate with positive slot separation.

## Exhaustiveness
- Argument:
  - At an `E_i` root, exact positivity gives
    ```text
    F_i(e_{ij})=e_{ij}B_o(e_{ij})O_i(e_{ij})>0.
    ```
    Since `e_{i1}<o_{i1}<o_{i2}` and `o_{i1}<e_{i2}<o_{i2}`,
    ```text
    B_o(e_{i1})>0,   B_o(e_{i2})<0.
    ```
  - At an `O_i` root, exact positivity gives
    ```text
    F_i(o_{ij})=B_e(o_{ij})E_i(o_{ij})>0.
    ```
    Since `e_{i1}<o_{i1}<e_{i2}` and `e_{i2}<o_{i2}`,
    ```text
    B_e(o_{i1})<0,   B_e(o_{i2})>0.
    ```
  - Therefore every possible root-evaluation sign circuit from this
    architecture reduces to the two ordered sign words
    ```text
    B_o:  + on all E1 roots, - on all E2 roots, + at infinity,
    B_e:  + at 0, - on all O1 roots, + on all O2 roots.
    ```
    Each word has exactly the sign complexity of an upward-opening quadratic.
- Symmetry or quotient reductions:
  - Only the audited `omega -> t=omega^2>=0` reduction is used.
  - No WSPR template, sampled grid, LP status, SDP status, or numerical root
    approximation is used.
- Missing cases: NONE for the declared root-slot sign-circuit architecture.
  This does not exhaust all possible obstruction mechanisms using full
  polynomial inequalities, derivatives, tangencies, LSIP duals, SOS duals, or
  CAD/QE certificates.

## Evidence
- Scripts/tables:
  - Exact arithmetic replay used `uv run python -B -u -` with
    `fractions.Fraction`.
  - Durable replay details are in
    `logs/root_slot_sign_circuit_spr5_obstruction_1.md`.

### Exact Root-Evaluation Sign Table

For each vertex:

| frequency | denominator sign | forced numerator sign |
|---|---|---|
| `t=e_{i1}` | `O_i(e_{i1})>0` | `B_o(e_{i1})>0` |
| `t=e_{i2}` | `O_i(e_{i2})<0` | `B_o(e_{i2})<0` |
| `t=o_{i1}` | `E_i(o_{i1})<0` | `B_e(o_{i1})<0` |
| `t=o_{i2}` | `E_i(o_{i2})>0` | `B_e(o_{i2})>0` |

The global slot order prevents interleavings such as
`E1, E2, E1, E2` or `O1, O2, O1, O2`. Thus repeated roots from four
vertices add more sample points but do not add more sign alternations.

### Universal Sign-Only Quadratic Realization

Let
```text
E1max=max_i e_{i1},  E2min=min_i e_{i2},  E2max=max_i e_{i2},
O1min=min_i o_{i1},  O1max=max_i o_{i1},  O2min=min_i o_{i2}.
```
The robust slot order gives strict gaps. Choose
```text
r_o=(E1max+E2min)/2,     R_o=(E2max+O2min)/2,
r_e=O1min/2,             R_e=(O1max+O2min)/2.
```
Then the exact quadratics
```text
B_o(t)=(t-r_o)(t-R_o),
B_e(t)=(t-r_e)(t-R_e)
```
satisfy all root-evaluation signs:
```text
B_o(e_{i1})>0,  B_o(e_{i2})<0,
B_e(0)>0,       B_e(o_{i1})<0,  B_e(o_{i2})>0.
```
They combine into one exact-order-five numerator in the normalized chart:
```text
b(s)=s^5+s^4+(r_o+R_o)s^3+(r_e+R_e)s^2+r_oR_o s+r_eR_e.
```
This numerator is only a sign-table witness. It is not asserted to make
`F_i(t)>0` for all `t>=0`.

### Rational Replay On The HB Diagnostic Pair

For the denominator pair from the refuted WSPR-template diagnostic:
```text
A: E roots 1/10,21/10;  O roots 101/100,31/10,
B: E roots 1,29/10;     O roots 6/5,16/5.
```
The gap construction gives
```text
B_o(t)=(t-31/20)(t-3),
B_e(t)=(t-101/200)(t-43/20).
```
Exact replay signs:
```text
B_o(1/10)=841/200>0,  B_o(1)=11/10>0,
B_o(21/10)=-99/200<0, B_o(29/10)=-27/200<0,

B_e(0)=4343/4000>0,
B_e(101/100)=-5757/10000<0, B_e(6/5)=-2641/4000<0,
B_e(31/10)=9861/4000>0,     B_e(16/5)=11319/4000>0.
```

This confirms, on the exact rational diagnostic pair, that the necessary
root-slot signs themselves are feasible even where the old WSPR slot template
failed.

## Conclusion Mapping
- Computation result:
  - `ROOT_SLOT_CIRCUIT_REFUTED`.
  - The declared full `P^5` root-slot sign-circuit obstruction architecture
    cannot produce an impossible quadratic sign pattern from exact
    root-evaluation signs alone.
- Mathematical claim supported:
  - For every robustly Hurwitz quintic interval box satisfying the accepted HB
    slot reading, the root-evaluation signs forced by
    `F_i(t)=B_eE_i+tB_oO_i` are jointly realizable by quadratic `B_e` and
    normalized quadratic `B_o`.
  - Therefore this route does not yield a target-preserving obstruction
    candidate ready for proof-review or Verifier.
- Remaining proof obligations:
  - This does not prove the original universal robust SPR target.
  - This does not produce a common `P^5` numerator, because the constructed
    quadratics certify only the root sign table, not all-frequency positivity
    of all `F_i`.
  - A future obstruction route must use stronger data than root-evaluation
    signs alone, such as exact finite-frequency Farkas multipliers,
    Markov-Lukacs/SOS infeasibility identities, CAD/QE boundary localization,
    or derivative/tangency conditions with an exact certificate.
  - The refuted WSPR template remains non-terminal and must not be reused as
    an obstruction.

## Recommendation
ROUTE_REPAIR_NEEDED.

Pop this rank-4 branch as a non-terminal architecture refutation. Do not send
it to proof-review or Verifier as a counterexample to the accepted target.

COMPUTATION_AUDITOR_DONE output=routes/root_slot_sign_circuit_spr5_obstruction_1.md
