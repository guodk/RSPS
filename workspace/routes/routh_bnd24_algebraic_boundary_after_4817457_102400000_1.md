# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `sketch/routh_boundary_sector_spr5_bridge_plan_1.md`
- `routes/routh_boundary_sector_subdivision_spr5_cover_1.md`
- `routes/regulator_after_bnd24_adaptive_shell_47_1000_1.md`
- `routes/routh_bnd24_new_selector_after_3010897_64000000_1.md`
- `routes/routh_bnd24_boundary_shell_after_301091_6400000_1.md`
- `routes/routh_bnd24_boundary_shell_after_6021821_128000000_1.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, route file, or log file was edited.

## Finite Universe
Local all-large `BND_(2,4)` chart:
```text
r=1/4,
h_j >= L := 4817457/102400000,  j=1,...,5.
```

The previously certified selector was replayed:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125.
```

The attempted rational superset endpoint was:
```text
U := 12043643/256000000.
```

## Exhaustiveness
No new finite rational shell beyond `L` was certified in this audit.

The rational box
```text
L <= h_j <= U
```
was probed only as a restart diagnostic. It is not a Hurwitz-valid shell because the high-corner `k2` Hurwitz determinant crosses before `U`.

## Evidence

### Exact Hurwitz Boundary Facts
The high-corner `k2` diagonal boundary polynomial is
```text
Delta4(h)=11975/256 - (15715/16)h - (2053/8)h^2 - 18h^3 - h^4.
```

Equivalently, the boundary root `alpha` is the unique positive root in `(L,U)` of
```text
P(h)=256h^4+4608h^3+65696h^2+251440h-11975.
```

Exact endpoint values:
```text
Delta4(L)
=159978825108230087861371199/
 109951162777600000000000000000000 > 0

Delta4(U)
=-2193571242478752803743679601/
 4294967296000000000000000000000000 < 0.
```

Since `Delta4'(h)<0` for `h>=0`, the high-corner Hurwitz boundary is exactly:
```text
L < alpha < U.
```

The endpoint `h=alpha` is a Hurwitz boundary point, not an interior Hurwitz point. Endpoints above `alpha` are local Hurwitz failures only, not target obstructions.

### Selector Replay Beyond `L`
On the rational diagnostic box `L<=h_j<=U`, selected-leaf placement remained consistent with `BND_(2,4)` by exact tensor-Bernstein range checks: earlier priority slots were positive and `S_24(k2)` stayed negative. However this does not certify a shell because Hurwitz fails before `U`.

The inherited compactified Bernstein all-frequency replay for the current selector did not certify the full rational diagnostic box. In the `k2` slabs near the boundary, exact Bernstein coefficients became negative on the rational superset, for example:
```text
[8073/16384,4037/8192]:
-34966379272012191792881/
 236118324143482260684800000000 < 0

[4037/8192,2019/4096]:
-277608527360908896917/
 4722366482869645213696000000 < 0.
```
These are certificate-format failures on a superset that crosses the Hurwitz boundary. They are not no-common-`P^5` evidence and not a target obstruction.

### Algebraic Endpoint Diagnostic
A partial algebraic replay used the endpoint `alpha`. The `k2, Delta4` tensor-Bernstein expansion over
```text
h_j = L + (alpha-L)x_j,  0<=x_j<=1
```
has the high-corner coefficient
```text
-(P(alpha))/256 = 0
```
at multi-index `(2,2,2,2,2)`. This is compatible with a closure up to the excluded Hurwitz boundary, but a complete adopted sign ledger for every remaining algebraic Bernstein coefficient was not completed.

For `F_SPR5`, most inherited slabs replayed positively at the algebraic endpoint, but the coarse inherited `k2` slabs around `u=4037/8192` still produced negative algebraic Bernstein coefficient candidates before refinement was stopped. Example exact restart datum:
```text
slab [8073/16384,4037/8192],
corner h=(alpha,...,alpha), coefficient index 4:

(77983262647201361538425
 - 1657614377738165844506672*alpha)
 / 14757395258967641292800.
```

A dyadic refinement was started but intentionally stopped by user request before producing a complete positive partition. Therefore no algebraic all-frequency certificate is adopted.

## Conclusion Mapping
Computation result:
```text
BOUNDARY_BLOCKER / ROUTE_REPAIR_NEEDED.
```

Supported facts:
- Existing certified local all-large `BND_(2,4)` coverage remains exactly through
  ```text
  23/1000 <= h_j <= 4817457/102400000.
  ```
- The high-corner `k2` Hurwitz boundary is the algebraic root `alpha` above.
- The rational midpoint/superset endpoint `12043643/256000000` is beyond the local Hurwitz boundary.
- The current selector was replayed diagnostically beyond `L`, but no valid residual shell or algebraic closure certificate was completed.

Not supported:
- No finite rational shell beyond `4817457/102400000`.
- No algebraic closure up to `alpha`.
- No selector failure for all possible refinements.
- No no-common-`P^5` evidence.
- No target obstruction.

## Recommendation
ROUTE_REPAIR_NEEDED.

Next owner: Computation Auditor continuation.

Restart data:
1. Use `alpha` as the unique positive root of
   `256h^4+4608h^3+65696h^2+251440h-11975=0`
   in `(4817457/102400000,12043643/256000000)`.
2. Work on the semialgebraic open residual
   `4817457/102400000 < h_j < alpha`.
3. Reuse selector
   `s^5+255s^4+1000s^3+1000s^2+(649/2)s+963/125`.
4. Complete an exact algebraic sign ledger for `k2, Delta4` over
   `h_j=L+(alpha-L)x_j`; the high-corner zero coefficient must be treated as an excluded Hurwitz-boundary face.
5. Replace or refine the inherited `k2` frequency slabs near
   `[8073/16384,2019/4096]`; current coarse Bernstein data is insufficient.
6. If exact refinement proves an actual fixed-selector zero or negative value inside the Hurwitz-open residual, classify only as fixed-selector failure and then try a new exact `P^5` selector. Do not call it a target obstruction without exact no-common-`P^5` evidence.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md
