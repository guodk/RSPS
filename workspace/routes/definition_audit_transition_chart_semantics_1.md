# Definition Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/definition_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/transition_piecewise_chart_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/bernstein_cell_certificate_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614/research_outputs/run_alpha_sd14_shard001_sd15_diagnostic.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614/tools/rspr_bernstein.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_shard001_active_endpoint_synthesis.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_affine_active_lp.py`

## Item
- Symbol/name/phrase:
  - transition-band frequency coordinate `[4041/8192,4043/8192]`;
  - Definition 11.1 frequency variable;
  - normalized `P^5` spine `p_*=(1,p1,p2,p3,p4,p5)`;
  - row, endpoint cell, local chart, and chart endpoint ownership;
  - Kharitonov vertex labels `k1,k2,k3,k4`;
  - illegal frequency-dependent numerator drift.
- Where it appears:
  - `sketch/transition_piecewise_chart_bridge_plan_1.md`;
  - `core_band_transition_active_face_barrier_l8.md` and `.sidecar.jsonl`;
  - `diagnostic_summary_20260615.md`;
  - `run_alpha_sd14_shard001_sd15_diagnostic.py`;
  - `rspr_bernstein.py`;
  - `sketch/target_contract.md`;
  - `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`;
  - `routes/computation_spr5_encoding_1.md`.

## Accepted Reading
- Definition:
  1. **Frequency coordinate.** Definition 11.1 uses the real frequency `omega` in
     `Re(b(j omega)/a(j omega))>0` for every real `omega`. The workspace
     `SPR5` encoding first reduces this to `t=omega^2>=0` and the scripts then
     use the compactified coordinate

     ```text
     u=t/(1+t),  t=u/(1-u),  u in [0,1].
     ```

     The transition band `[4041/8192,4043/8192]` is a band in this compactified
     script coordinate `u`, not in `omega` and not directly in `t`. The script
     polynomial called `hatF` is

     ```text
     hatF(u)=(1-u)^5 F_SPR5(u/(1-u)).
     ```

     On any subinterval with `u<1`, the multiplier `(1-u)^5` is strictly
     positive, so strict positivity of `hatF` is equivalent to strict positivity
     of `F_SPR5(t)` on the corresponding `t`-interval. For endpoints `u=0` and
     `u=1`, a sidecar must separately record the `t=0` and `t=infinity`
     ledgers. The current transition band is internal, but any future chart
     cover touching `0` or `1` must include those ledgers.

  2. **Normalized `P^5` spine.** A normalized spine

     ```text
     p_*=(1,p1,p2,p3,p4,p5)
     ```

     represents one exact real quintic numerator

     ```text
     b_*(s)=s^5+p1 s^4+p2 s^3+p3 s^2+p4 s+p5.
     ```

     The target does not require numerator monicity. The normalization `b0=1`
     is a positive-scaling chart for exact `P^5` numerators. It is proof-usable
     only after the sidecar records that the unnormalized leading coefficient
     is positive or works directly in the `b0=1` chart. A zero leading
     coefficient is not exact `P^5`; a negative scaling would reverse the
     strict positivity inequality.

  3. **Common-spine scope.** For the current transition bridge, one exact
     batch-level spine `p_*` must be common across every declared row, every
     accepted vertex, and every chart in the local `limit=8` universe. A later
     global atlas may use one spine per endpoint cell only if the atlas records
     cell ownership and overlap/selection rules, but a single row or endpoint
     cell cannot use different numerator spines on different frequency charts.

  4. **Row/cell/local scope.** The active-face barrier sidecar is local and
     diagnostic. Its metadata declares source rows from
     `selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl`, serials
     `15999969,...,15999976`, transition slab `[4041/8192,4043/8192]`, and
     variable orders for affine endpoint variables and fixed-spine projection.
     A "row" here is a sampled/subdivided SD15 endpoint-domain box from the
     diagnostic stream, not a complete interval family, not the full 128
     residual sample set, not all of `sd14_shard001`, and not a global atlas
     cell. A "local chart" is a frequency-domain coordinate chart on a
     subinterval of the compactified `u` band. An "endpoint cell" is an
     endpoint-domain cell with coverage semantics in the interval-family
     atlas.

  5. **Chart endpoint ownership.** A proof-usable chart cover of
     `[4041/8192,4043/8192]` must cover the closed compactified-frequency band
     exactly. Either of these conventions is acceptable:
     - closed charts with overlapping endpoints, where both adjacent charts
       certify strict positivity at shared endpoints;
     - half-open chart ownership, only if every excluded endpoint is explicitly
       owned by another chart or by a separate strict endpoint certificate.

     One-point gaps at `4041/8192`, `2021/4096`, or `4043/8192` are not
     allowed. Existing residual subdivisions and replay slabs are diagnostics,
     not a certified endpoint-ownership ledger.

  6. **Kharitonov labels.** In coefficient order
     `(a1,a2,a3,a4,a5)` for
     `s^5+a1 s^4+a2 s^3+a3 s^2+a4 s+a5`, the accepted workspace labels are

     ```text
     k1=(l1,u2,u3,l4,l5),
     k2=(u1,l2,l3,u4,u5),
     k3=(u1,u2,l3,l4,u5),
     k4=(l1,l2,u3,u4,l5).
     ```

     This matches the usable source-theorem packet and the script
     `RSPRContext.vertices`, where `lower=[l1,l2,l3,l4,l5]` and
     `upper=[u1,u2,u3,u4,u5]`. No proof packet may silently relabel these
     vertices.

  7. **Illegal numerator drift.** A frequency-local or piecewise chart
     certificate is target-compatible only when chart variation occurs in the
     positivity certificate, local coordinates, basis, denominator clearing,
     multiplier, or proof identity. It is illegal numerator drift if the
     numerator coefficients depend on the frequency coordinate `u`, on
     `t`, on `omega`, on chart id, on vertex id, or on row id within a declared
     common-spine certificate, unless exact identities prove that every local
     representation equals the same constant standard-basis spine `p_*`.

     In particular, the affine endpoint variables
     `p1L..p5L,p1R..p5R` are not themselves a fixed numerator certificate
     across the transition band. They become compatible only after projection
     to one fixed tuple `p1L=p1R=p1,...,p5L=p5R=p5`, or after a recorded exact
     identity `T_j(q_j)=p_*` for every chart.
- Source:
  - `routes/computation_spr5_encoding_1.md` for `omega -> t=omega^2`,
    `F_SPR5(t)`, strict positivity, and positive `b0` normalization.
  - `sketch/bernstein_cell_certificate_bridge_plan_1.md` for
    `u=t/(1+t)` and `hatF(u)=(1-u)^5F_SPR5(u/(1-u))`.
  - `rspr_bernstein.py` for the implemented compactified polynomial:
    `c5*u^5+c4*u^4*(1-u)+...+c0*(1-u)^5`.
  - `run_alpha_sd14_shard001_sd15_diagnostic.py` and
    `core_band_transition_active_face_barrier_l8.sidecar.jsonl` for the local
    row universe, serials, transition slab, and variable orders.
  - `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md` for the usable
    fixed-`b` Kharitonov bridge and the accepted `k1,...,k4` label pattern.
  - `sketch/transition_piecewise_chart_bridge_plan_1.md` for the common-spine
    compatibility rule and the sidecar fields required before Generator use.
- Confidence: high.
- Boundary conventions:
  - Frequency endpoints are endpoints in compactified `u`.
  - `u=0` corresponds to `t=0` and `omega=0`; `u=1` corresponds to
    `t=infinity`; internal transition endpoints have finite positive `t`.
  - The transition band is closed unless a sidecar explicitly records a
    half-open ownership convention plus endpoint certificates.
  - Normalized `b0=1` is a positive-scaling chart, not an added target
    hypothesis.
  - The current active-face sidecar has local `limit=8` scope only.

## Ambiguity
- Material ambiguity remains: NO for the accepted readings above.
- Competing readings:
  - `4041/8192` etc. as Definition 11.1 `omega`: rejected for the scripts.
  - `4041/8192` etc. as half-line `t=omega^2`: rejected for the scripts.
  - `4041/8192` etc. as compactified `u=t/(1+t)`: accepted.
  - `p_*=(1,p1,...,p5)` as an extra monicity hypothesis on the target:
    rejected.
  - `p_*=(1,p1,...,p5)` as a positive-scaling chart for exact `P^5`:
    accepted.
  - a row as the full interval family or full shard: rejected for the current
    active-face sidecar.
  - a row as one declared diagnostic endpoint-domain box from the listed
    serial universe: accepted for the current sidecar.
  - closed overlap and half-open chart ownership: both acceptable only with an
    explicit endpoint ledger.
  - affine or frequency-local numerator coefficients as the numerator itself:
    rejected unless an exact common-spine identity is supplied.
- Effect on target:
  - Using `omega`, `t`, and `u` interchangeably would certify the wrong
    frequency set or lose the endpoint/infinity obligations.
  - Treating `b0=1` as target monicity would prove a stronger, non-equivalent
    statement unless the positive-scaling bridge is recorded.
  - Treating a `limit=8` diagnostic row certificate as a cell, shard, or atlas
    certificate would overstate the scope.
  - Dropping chart endpoints would leave possible gaps in strict positivity.
  - Relabeling `k1,...,k4` would break the fixed-numerator Kharitonov bridge.
  - Allowing frequency-dependent numerator coefficients would no longer prove
    the original fixed-`b` target.

## Recommendation
ACCEPT_READING.

Restartable next-owner recommendation: Computation Auditor should be next if
this branch continues. The next sidecar should explicitly declare:

- `frequency_coordinate_definition: u=t/(1+t), t=omega^2`;
- the exact transition band and chart cover in `u`;
- endpoint ownership for every chart endpoint;
- `row_universe_scope` with serials and whether the scope is `limit8`,
  `residual128`, shard-level, or endpoint-cell-level;
- accepted vertices `k1,k2,k3,k4` with the sign pattern above;
- one exact normalized spine `p_*=(1,p1,p2,p3,p4,p5)` and a normalization
  ledger;
- exact identities showing any local coordinates or affine/projection
  variables represent that same `p_*`;
- exact pullback identities from `F_SPR5(t)` or `hatF(u)`;
- strict positivity certificates and margins for every declared
  row/cell, vertex, and chart.

If Computation Auditor cannot supply one exact common spine or cannot state
endpoint ownership and row/cell scope with these semantics, it should return a
restartable blocker naming the missing datum. Source Theorem Scout is only the
next owner if the sidecar introduces a new load-bearing positivity theorem.
Generator remains blocked until these definition and computation fields are
present.

DEFINITION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/definition_audit_transition_chart_semantics_1.md
