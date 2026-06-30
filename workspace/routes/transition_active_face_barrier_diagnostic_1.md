# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_transition_certificate_format_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/routes/transition_fixed_spine_exact_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_active_lp_l8_c6_200k.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_active_replay_l8_d10.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_serial15999976.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/k1_face_tradeoff_diagnostic_depth20.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_affine_active_lp.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_affine_active_replay.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_affine_conflict_probe.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_affine_selector_probe.py`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_k1_face_tradeoff_diagnostic.py`

No subagents were spawned. No proof, status, problem, sketch, or non-assigned file was edited.

## Finite Universe
- Parameters:
  - Local transition band: `[4041/8192,4043/8192]`.
  - Source row sidecar: `selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl`.
  - Loaded diagnostic universe in the transition reports: `limit=8`, serials `15999969` through `15999976`.
  - Vertices considered by the affine diagnostics: `k1,k2,k3,k4`.
  - Affine selector variables: `p1L,p2L,p3L,p4L,p5L,p1R,p2R,p3R,p4R,p5R`, with `b0=1` at both endpoints.
  - Exact Bernstein degree used by the transition affine routines: `(1,1,1,1,1,1,6)`.
- Constraints:
  - The terminal affine active-LP reports use exact rational Bernstein coefficient cuts of the form `c0 + c1*p1L + ... + c10*p5R > 0`.
  - Existing coefficient bounds in these diagnostics are `lower=1/1000000`, `max_main_coeff=20000`, and `max_p5=10`; any barrier using these bounds is only a barrier for that declared local template.
  - A fixed-spine projection would impose `p_iL=p_iR=p_i`, giving projected coefficients `d0=c0`, `d_i=c_iL+c_iR`.
- Boundary cases:
  - The whole-band terminal active set has `28` active cuts after the reported cycle-2 state.
  - The active set is dominated by `k4` terminal cuts: `18/28` in the `limit=8` report and `10/20` in the `serial15999976` report.
  - The recursive replay failures for both affine active-LP cycle candidates occur on the leftmost depth-10 subslab `[4041/8192,2068993/4194304]` at `k1 (1,1,0,1,1,0,6)` for all `8` loaded rows.

## Exhaustiveness
- Argument:
  - The current artifacts identify the active-face shapes and reproduce the failed affine active-LP/replay behavior, but they do not store a replayable exact coefficient family for those faces.
  - `run_alpha_sd14_transition_affine_active_lp.py` computes exact `AffineCut.coeffs` internally for every row, vertex, and Bernstein index, but `core_band_transition_affine_active_lp_l8_c6_200k.md` reports only cycle summaries, worst cuts, and shape counts.
  - `run_alpha_sd14_transition_affine_conflict_probe.py` also has access to exact cut coefficients, but its ledger writes only sign patterns such as `+--++---++-`, not the exact rational vectors.
  - `run_alpha_sd14_transition_affine_active_replay.py` records exact replay values and the common `k1` failure face, but not the exact affine coefficient vector of that face on the failure subslab.
  - The older `k1_face_tradeoff_diagnostic_depth20.md` records exact sign stability for the previous fixed-selector `k1 (0,0,1,0,0,1,5)` face, but it is not the current transition-band replay face `k1 (1,1,0,1,1,0,6)`.
- Symmetry or quotient reductions:
  - None are supplied. The reported row universe is the explicit first `8` representative rows only.
  - No quotient argument reduces `k4` terminal cuts to one representative shape, because the active ledgers include multiple serials and endpoint index variants.
- Missing cases:
  - Exact rational `coeffs` for the `28` terminal active cuts: missing from artifacts.
  - Exact rational `coeffs` for the replay left-edge `k1 (1,1,0,1,1,0,6)` cuts on `[4041/8192,2068993/4194304]`: missing from artifacts.
  - Fixed-spine projected coefficient matrix `p_iL=p_iR`: missing.
  - Exact minimax optimum, candidate `p_*`, or exact dual/local barrier for the frozen active-face matrix: missing.
  - Any claim beyond the first `8` representative rows: missing.

## Evidence
- Scripts/tables:
  - `core_band_transition_affine_active_lp_l8_c6_200k.md` reports `full_affine_cuts: 14336`, `terminal_active_cuts: 28`, two residual cycles, and then `active_lp_failed`.
  - Its terminal active shapes include recurring `k4` indices with frequency Bernstein coordinates `0`, `1`, and `4`, plus secondary `k2`, `k3`, and `k1` cuts.
  - `core_band_transition_affine_conflict_probe_l8.md` reproduces the `28` active cuts and reports no exact eleven-inequality Farkas certificate in `229167` attempted combinations.
  - `core_band_transition_affine_conflict_probe_serial15999976.md` shows the same pattern is already visible on one dominant row: `20` terminal active cuts, `10` of them `k4`, and no small Farkas certificate in `110000` attempted combinations.
  - `core_band_transition_affine_active_replay_l8_d10.md` reports two replayed affine cycle candidates, each with `0/8` positive and `8/8` residual, all failing at `k1 (1,1,0,1,1,0,6)` on the same left-edge depth-10 subslab.
  - The active-LP script's `AffineCut` dataclass stores `coeffs: tuple[F,...]`; this is the exact data needed for a local face-matrix sidecar.
- Representative checks:
  - The current `k4` terminal family is concentrated in serial `15999976` but not exclusive to it; the `limit=8` conflict ledger has `serial15999976: 22`, `serial15999975: 4`, and `serial15999972: 2` active cuts.
  - The `k4` sign pattern `+--++---++-` is stable across the main terminal `k4` cuts reported in the conflict ledgers.
  - The replay `k1` face is stable across all `8` rows and both replayed affine candidates, but the artifacts only provide values after substituting the cycle candidates.
- Reproducibility notes:
  - The existing scripts can regenerate the necessary exact coefficients from the row sidecar and transition slab without a new mathematical search.
  - The missing item is a durable coefficient-matrix sidecar, not another fixed/affine selector LP, not blind SD15/SD16 subdivision, and not another small-support Farkas rerun.

## Conclusion Mapping
- Computation result:
  - The current artifacts do not already contain enough exact active-face families to formulate a replayable local minimax/barrier computation.
  - They do contain enough code and active-face identifiers to generate the required exact families with a small exporter.
- Mathematical claim supported:
  - Supported locally: the tested fixed/affine selector template is repeatedly pulled between `k4` whole-band terminal faces and the left-edge replay `k1` face.
  - Not supported: existence of a fixed numerator spine on `[4041/8192,4043/8192]`.
  - Not supported: no-common-`P^5` obstruction or theorem-level obstruction.
  - Not supported: infeasibility of the affine selector template; the existing failed active LP and failed small Farkas probe are diagnostic only.
- Remaining proof obligations:
  - Export exact rational coefficient vectors for the frozen active-face family.
  - Run a replayable exact minimax/barrier calculation on that frozen matrix.
  - If the fixed projection has positive optimum, record the candidate six-tuple `p_*=(1,p1,p2,p3,p4,p5)` only as a candidate for later Markov-Lukacs/Sturm certification.
  - If the fixed projection or affine template has nonpositive optimum, record the exact dual certificate or exact active-minimax ledger only as a local barrier to that declared template.
  - Keep all conclusions local to the declared row universe and active-face template until a separate certificate covers the full continuous constraints.

## Recommendation
NEEDS_MORE_EVIDENCE

Smallest new computation target: add a coefficient-matrix exporter/minimax diagnostic, not a new selector search. Suggested script target:

```text
/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_active_face_barrier_diagnostic.py
```

Suggested outputs:

```text
/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl
/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.md
```

Minimum sidecar records:

```text
metadata:
  rows_source, source_hash, serials, transition_slab, degree, variable_order
terminal_active_cuts:
  source=affine_active_lp_terminal
  serial, window, slab, vertex, index, cycle_added
  coeffs_affine=(c0,c1L,c2L,c3L,c4L,c5L,c1R,c2R,c3R,c4R,c5R)
  coeffs_fixed_projection=(d0,d1,d2,d3,d4,d5)
replay_left_edge_k1_cuts:
  source=affine_active_replay_depth10
  serial, slab=[4041/8192,2068993/4194304], vertex=k1, index=(1,1,0,1,1,0,6)
  coeffs_affine
  coeffs_fixed_projection
  value_at_cycle1, value_at_cycle2
minimax:
  fixed_projection_exact_result: candidate_p_star_or_dual_barrier
  affine_template_exact_result: candidate_endpoint_pair_or_dual_barrier
```

The exporter should reuse `affine_basis_exprs`, `frequency_poly_general`, and exact Bernstein substitution from the existing transition scripts. For the replay `k1` face it must use the global affine selector basis over `[4041/8192,4043/8192]` but substitute the replay failure subslab `[4041/8192,2068993/4194304]` before selecting index `(1,1,0,1,1,0,6)`.

If this minimax produces a positive fixed-projection point, the result is only a candidate `p_*` for later exact positivity certification. If it produces a nonpositive exact optimum or dual certificate, the result is only a local barrier to the declared frozen active-face template.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/transition_active_face_barrier_diagnostic_1.md
