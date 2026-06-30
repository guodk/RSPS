# Computation Audit

## Inputs Read

- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/transition_piecewise_chart_bridge_plan_1.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_face_matrix_dual_probe_fixed_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_face_matrix_dual_probe_fixed_broad_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_face_matrix_dual_probe.py`

Read-only structural checks performed:

- Parsed `core_band_transition_active_face_barrier_l8.sidecar.jsonl` with exact JSON loading only, without writing any new computation output.
- Ran `uv run python .../run_alpha_sd14_transition_face_matrix_dual_probe.py --help` to confirm the replay interface without rewriting probe reports.

No `proof.tex` edit was made. No mathematical verification beyond computation-audit scope is claimed.

## Finite Universe

- Parameters:
  - Target-local band: `[4041/8192,4043/8192]`.
  - Replay subband recorded in the sidecar: `[4041/8192,2068993/4194304]`.
  - Diagnostic row universe: `limit=8`, serials `15999969` through `15999976`.
  - Accepted local vertex labels present in the sidecar: `k1,k2,k3,k4`.
  - Frozen face records: `36`, split as `28` affine active-LP terminal cuts and `8` left-edge replay cuts.
  - Fixed projection variable order: `d0,p1,p2,p3,p4,p5`.
  - Affine endpoint variable order: `c0,p1L,p2L,p3L,p4L,p5L,p1R,p2R,p3R,p4R,p5R`.
  - Dual-probe fixed template variables: `p1,p2,p3,p4,p5,t`.
- Constraints:
  - For each fixed face row, the probe constructs a linear inequality of the form `c0 + c1*p1 + ... + c5*p5 - t >= 0`.
  - Bounds in the reported fixed runs: `p_i >= 1/1000000`, `p1,...,p4 <= 20000`, `p5 <= 10`, and `t >= 0`.
  - The reported runs did not include an upper bound on `t`.
  - The targeted fixed run required at least one replay row and at least one terminal row in each searched support.
  - The broader fixed run removed the replay-row requirement but still required terminal participation.
- Boundary cases:
  - The sidecar records both the full transition slab and a left-edge replay slab.
  - It does not record a certified chart cover, endpoint ownership convention, denominator sign ledger, `t=0` or `t=infinity` positivity ledger, or strict local positivity certificates.
  - It is local to the `limit=8` representative rows and is not a certificate for the `128` residual samples, a shard, an endpoint cell family, or the original fifth-order interval-family target.

## Exhaustiveness

- Argument:
  - The sidecar is replayable as an exact finite matrix input. It contains one metadata row, `36` exact rational `face_cut` rows, and two minimax summary rows. A read-only parse found no malformed JSON rows; every face row has `6` fixed-projection coefficients and `11` affine coefficients, matching the declared variable orders.
  - The pure-Python dual probe is replayable as a bounded search over this matrix. It uses Python `Fraction`, parses the sidecar, builds the fixed or affine linear system, and exact-checks candidate duals by cofactor null vectors.
  - A found certificate from this probe would be an exact local Farkas certificate for the declared frozen matrix and bounds, because the final candidate check is rational.
- Symmetry or quotient reductions:
  - None audited here. The sidecar records selected active faces from prior diagnostics; this audit does not certify that those faces are a symmetry quotient or exhaustive representative set for all Bernstein coefficients, subslabs, rows, or interval-family cases.
- Missing cases:
  - All non-active Bernstein inequalities not stored in the frozen face matrix.
  - All rows outside serials `15999969` through `15999976`.
  - The full `128` residual sample universe and any shard-level or global atlas universe.
  - Any exact proof that the frozen active-face matrix is equivalent to the original strict SPR positivity obligations.
  - Any fixed numerator spine `p_*`.
  - Any exact chart cover, pullback identity, Markov-Lukacs/Sturm/SOS certificate, or strict margin ledger.
  - Exhaustive exact LP/projection solution of the sidecar matrix. The current dual probe is a bounded support search with deterministic and random sampling, and it uses floating arithmetic as a prefilter before exact rejection.

## Evidence

- Scripts/tables:
  - Sidecar structural parse:
    - line count: `39`
    - row counts: `metadata=1`, `face_cut=36`, `minimax=2`
    - serial counts: `15999969:1`, `15999970:1`, `15999971:1`, `15999972:3`, `15999973:1`, `15999974:1`, `15999975:5`, `15999976:23`
    - vertex counts among face cuts: `k1:10`, `k2:6`, `k3:2`, `k4:18`
    - source counts: `affine_active_lp_terminal:28`, `affine_active_replay_left_edge:8`
    - minimax summaries: `fixed_projection no_feasible_vertex_found attempted=299988 checked_exact=30`; `affine_endpoint no_feasible_vertex_found attempted=200000 checked_exact=30`
  - Targeted fixed dual report:
    - `attempted_combos=195983`
    - `float_candidates=62`
    - `exact_rejections=62`
    - `deterministic_done=40000`
    - `random_done=293280`
    - `status=no_certificate_found`
  - Broader fixed dual report:
    - `attempted_combos=297422`
    - `float_candidates=134`
    - `exact_rejections=134`
    - `deterministic_done=40000`
    - `random_done=262016`
    - `status=no_certificate_found`
- Representative checks:
  - The sidecar and the dual-probe reports agree on the local universe: `36` face cuts, transition slab `[4041/8192,4043/8192]`, replay slab `[4041/8192,2068993/4194304]`, and the same serial distribution.
  - The fixed-projection rows have the expected coefficient length for `d0,p1,p2,p3,p4,p5`.
  - The affine rows have the expected coefficient length for `c0,p1L,p2L,p3L,p4L,p5L,p1R,p2R,p3R,p4R,p5R`.
  - The probe CLI exposes all inputs needed to rerun the reported matrix search: sidecar path, output path, fixed/affine template, coefficient bounds, `t` bounds, replay/terminal requirements, search budget, random seed, and float tolerances.
- Reproducibility notes:
  - The sidecar is a compact exact-rational matrix sidecar. It is suitable for independent replay by a solver that accepts rational linear inequalities.
  - The sidecar is not a full provenance certificate for the active faces. It records exact coefficients, source labels, row serials, slabs, vertices, indices, values at previous cycles, and source row hash, but not a complete derivation of the coefficients from the original SPR formula.
  - The dual probe is deterministic for the configured random seed, but its negative result is not an exhaustive exact LP result. It searches supports of size `dim+1`, applies required-category filters, caps deterministic enumeration, samples random combinations, and uses float cofactor tests as a prefilter.
  - Existing reports are therefore replayable diagnostics, not terminal proof artifacts.

## Conclusion Mapping

- Computation result:
  - The new sidecar successfully changes the artifact shape from prose LP failure into a compact exact active-face matrix.
  - The pure-Python dual probe successfully consumes that matrix and exact-checks candidate finite-support Farkas duals.
  - The two reported fixed-spine searches found no exact dual certificate under their configured support search families.
- Mathematical claim supported:
  - Local, non-terminal claim only: for the `limit=8` transition diagnostic universe, the currently exposed obstruction is concentrated in a small exact face matrix involving terminal `k2/k3/k4/k1` cuts and replay `k1` left-edge cuts.
  - Local, non-terminal claim only: the existing pure-Python support search did not find a small exact fixed-spine dual obstruction in the two reported configurations.
  - Local, non-terminal claim only: the sidecar is now a reasonable input to a stronger exact rational LP/projection backend.
- Claims not supported:
  - No fixed numerator `p_*` has been found.
  - No exact feasible positive-margin point for the fixed projection has been certified.
  - No exact infeasibility dual for the fixed projection has been certified.
  - No no-common-`P^5` obstruction is established.
  - No piecewise fixed-spine chart certificate is established.
  - No all-row, shard-level, atlas-level, or original-problem conclusion is established.
- Remaining proof obligations:
  - If a candidate `p_*` is found, certify exact strict positivity for the declared row/vertex/chart universe with accepted exact positivity certificates, not merely active-face slacks.
  - If an infeasibility dual is found, map it exactly to the frozen matrix and keep it scoped to that matrix unless a separate bridge proves matrix equivalence to the original constraints.
  - Resolve chart coordinate, fixed-spine identity, endpoint ownership, pullback identity, denominator positivity, and strict-margin ledgers before any piecewise certificate can support proof text.

## Smallest Next Computation Artifact

Recommendation: choose **(A) stronger exact LP/projection backend on the existing sidecar**.

Rationale:

- (A) is the smallest next artifact because the exact matrix already exists and is compact. It can return either a rational fixed-spine candidate `p_*` or an exact local Farkas/projection obstruction for the frozen matrix.
- (B), a piecewise fixed-spine chart sidecar, is premature without `p_*`. The bridge plan requires one exact common normalized spine throughout all charts. A chart sidecar without `p_*` would mostly be a manifest skeleton and would risk drifting into frequency-dependent numerators, which are not target-compatible without an exact common-spine bridge.
- (C), obstruction-first/projective escape audit, is not the next smallest computation because the current projective obstruction evidence has not yet exhausted the exact finite matrix already in hand. A stronger exact LP/projection run on this sidecar is the direct obstruction-or-candidate fork. If it returns an exact local dual, that can feed an obstruction-first route; if it returns a feasible point, that can feed a fixed-spine chart route.

Minimal standalone server bundle interface for (A):

### Inputs

- `manifest.json`:
  - `classification: local-non-terminal-exact-matrix-lp`
  - `problem_file`
  - `sidecar_path`
  - `sidecar_sha256`
  - `sidecar_line_count`
  - `mode: fixed_projection`
  - `variables: ["p1","p2","p3","p4","p5","t"]`
  - `face_row_source: all face_cut rows from sidecar`
  - `bounds: p_i >= 1/1000000, p1..p4 <= 20000, p5 <= 10, t >= 0`
  - `optional_bounds: t <= max_t only if explicitly enabled`
  - `objective: maximize t, or decide feasibility for t >= epsilon with exact rational epsilon search/projection`
  - `scope: limit=8 transition band [4041/8192,4043/8192] only`
- `core_band_transition_active_face_barrier_l8.sidecar.jsonl`, unchanged.
- `run_exact_matrix_lp.py` or equivalent runner, with no Bernstein recomputation required.
- `verify_exact_matrix_certificate.py`, preferably pure Python using only exact rational arithmetic, able to verify any emitted feasible or infeasible certificate without invoking the LP solver.

### Exact LP/projection solver expectations

- Parse every rational coefficient exactly.
- Build each face inequality as `c0 + c1*p1 + ... + c5*p5 - t >= 0`.
- Add all declared rational box bounds and `t >= 0`.
- Use an exact rational method for the final certificate: exact simplex, exact vertex enumeration, rational Fourier-Motzkin/projection, exact cdd/QSopt_ex-style backend, or another solver whose output is independently rational-checked.
- Floating arithmetic may be used only for search guidance. It must not determine `feasible`, `infeasible`, `optimal`, or `no_certificate_found` without exact verification.
- Required terminal statuses:
  - `feasible_candidate`: exact rational `p_*` and `t_margin > 0` with every sidecar row slack exactly checked.
  - `infeasible_dual`: nonnegative rational dual multipliers with exact cancellation of all variables and strictly negative constant.
  - `optimum_zero`: exact certificate that the maximum margin is `0`, with primal/dual evidence if available; this is still local and non-terminal.
  - `undecided`: resource or backend limit without a certificate.

### Output certificate schema

- `exact_matrix_lp_report.md`:
  - input paths and hashes
  - solver command and version
  - matrix dimensions
  - variable order and bounds
  - status
  - non-terminal scope statement
- `exact_matrix_lp_certificate.json`:
  - `metadata`
  - `row_table`: row id, sidecar line number, source, serial, vertex, index, slab, coefficient vector hash
  - one of:
    - `feasible_candidate`: `p_star`, `t_margin`, exact slack for each row or a row-slack hash plus min-slack witness, active rows, and exact bound slacks
    - `infeasible_dual`: support row ids, rational multipliers, exact variable-sum zero vector, exact negative constant, and bound rows used
    - `optimum_zero`: primal point, dual/objective certificate if available, and exact zero-margin row ledger
    - `undecided`: method attempted, exact work completed, resource limits, and next smaller retry
- `verify_exact_matrix_certificate.py` output:
  - `VERIFIED_FEASIBLE_MATRIX_CERTIFICATE`, `VERIFIED_INFEASIBLE_MATRIX_CERTIFICATE`, `VERIFIED_OPTIMUM_ZERO_MATRIX_CERTIFICATE`, or `CERTIFICATE_VERIFICATION_FAILED`.

### Low-disk behavior

- Do not duplicate the source row sidecar or large prior diagnostic bundles; store input hashes and relative paths.
- Stream-read the JSONL sidecar and write only the normalized matrix table, final certificate, and capped logs.
- Keep solver scratch under a declared `scratch_dir`; make large vertex/ray dumps opt-in and disabled by default.
- Before solver launch, record available free bytes. If below the configured threshold, stop with `status=aborted_low_disk` and write only a small undecided manifest.
- During long runs, checkpoint only compact exact certificates or frontier summaries, not full random-combination logs.
- If the backend cannot finish, emit `undecided` with exact partial counts rather than a negative mathematical conclusion.

## Recommendation

NEEDS_MORE_EVIDENCE

The sidecar and probe are replayable local diagnostics. They establish a compact exact frozen matrix and two bounded no-certificate-found probe results. They do not establish a fixed numerator, a fixed-matrix infeasibility certificate, a piecewise chart certificate, or any terminal mathematical conclusion. The next computation should be (A), a stronger exact LP/projection backend on the existing sidecar, with the standalone certificate interface above.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/transition_face_matrix_dual_probe_audit_1.md
