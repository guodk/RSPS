# Computation Audit

## Inputs Read
- `/home/gdk/guodk/InformalCodex/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/routes/synthesis_transition_certificate_format_1.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/README.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/diagnostic_summary_20260615.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_active_replay_l8_d10.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_l8.md`
- `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_affine_conflict_probe_serial15999976.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_piecewise_chart_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_new_exact_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/brainstorm_transition_obstruction_first_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/certificate_atlas_assembly_bridge_plan_1.md`
- Inspected relevant transition diagnostic scripts:
  `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_affine_active_replay.py`
  and
  `/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/run_alpha_sd14_transition_affine_conflict_probe.py`.

No subagents were spawned. No proof, status, problem, sketch, or non-assigned
sidecar file was edited.

## Finite Universe
- Parameters:
  - Declared transition frequency band: `[4041/8192,4043/8192]`.
  - Diagnostic row source: `selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl`.
  - Loaded diagnostic row set in the transition reports: `limit=8`, serials
    `15999969` through `15999976`; the serial-only follow-up uses
    `15999976`.
  - Vertices named in the transition active-cut ledgers: `k1,k2,k3,k4`.
  - Diagnostic selector coordinates: normalized `p=(1,p1,p2,p3,p4,p5)` for
    fixed-selector searches and endpoint variables `p1L..p5L,p1R..p5R` for
    affine-selector searches.
  - Required rank-1 certificate object: one exact global `P^5` numerator spine
    `p_*`, independent of frequency chart and denominator vertex, with local
    positivity proof data only.
- Constraints:
  - The accepted target uses exact `P^5`, no numerator monicity, strict
    Definition 11.1 positivity, and the fixed-numerator Kharitonov
    `SPR5` bridge from `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`.
  - The rank-1 sidecar must give an exact rational chart cover of
    `[4041/8192,4043/8192]`.
  - For every declared row, vertex, and chart, it must give a pulled-back
    `F_SPR5` polynomial and an exact Markov-Lukacs/PSD or Sturm-Habicht
    positivity certificate, with coefficient equality, denominator signs,
    strict margins, endpoints, and infinity recorded.
- Boundary cases:
  - The existing diagnostics mention the full band, its halves
    `[4041/8192,2021/4096]` and `[2021/4096,4043/8192]`, and four
    `1/16384` sub-slices, but these are residual-search subdivisions, not a
    certified chart cover.
  - The required `t=0` and `t=infinity` strictness ledger is absent.
  - Shared endpoint conventions for the transition-band charts are not
    certified in a replayable sidecar.

## Exhaustiveness
- Argument:
  - The available reports do not supply a successful fixed-spine positivity
    certificate. They are explicitly classified as exploratory diagnostics or
    conditional bridge/schema packets.
  - The transition affine conflict probe covers `14336` affine Bernstein cuts
    for the loaded `8` rows and records `28` terminal active cuts, but it is
    only a failed small Farkas-style search in affine endpoint variables.
  - The serial `15999976` conflict probe covers one row and records `20`
    terminal active cuts, again with no certificate.
  - The active replay report tests affine active-LP cycle candidates by exact
    recursive Bernstein subdivision to depth `10`; both replayed candidates
    remain `0/8` positive and `8/8` residual.
  - The brainstorm and synthesis packets describe acceptable future
    Markov-Lukacs/Sturm-Habicht sidecar formats; they do not instantiate the
    numerator spine, charts, or positivity certificates.
- Symmetry or quotient reductions:
  - None are supplied for the rank-1 sidecar. No symmetry argument reduces the
    row, vertex, or chart universe.
- Missing cases:
  - Exact global numerator spine `p_*`: missing.
  - Exact rational certificate chart cover: missing.
  - Per row/vertex/chart pulled-back `F_SPR5` identities: missing.
  - Markov-Lukacs/PSD or Sturm-Habicht positivity certificates: missing.
  - Strict margin ledger, including transition endpoints, `t=0`, and
    `t=infinity`: missing.
  - Declared coverage beyond the first `8` representative rows: missing.

## Evidence
- Scripts/tables:
  - `diagnostic_summary_20260615.md` states that the packet is
    `exploratory-diagnostic-not-proof-evidence` and that none of the listed
    results is audited computation evidence, a proof certificate, or a closure
    claim.
  - `core_band_transition_affine_conflict_probe_l8.md` reports
    `rows_loaded: 8`, `full_affine_cuts: 14336`, `terminal_active_cuts: 28`,
    `attempted_combos: 229167`, `float_candidates: 0`, and
    `status: no_certificate_found`.
  - `core_band_transition_affine_conflict_probe_serial15999976.md` reports
    `rows_loaded: 1`, `terminal_active_cuts: 20`,
    `attempted_combos: 110000`, `float_candidates: 0`, and
    `status: no_certificate_found`.
  - `core_band_transition_affine_active_replay_l8_d10.md` reports two
    replayed affine active-LP candidates, both with `Replay positive = 0` and
    `Replay residual = 8`; the common failure face is
    `k1 (1,1,0,1,1,0,6)` near the left edge of the transition band.
  - The inspected transition scripts generate affine active-LP conflict/replay
    diagnostics. They do not generate Markov-Lukacs identities,
    Sturm-Habicht root-exclusion tables, PSD Gram certificates, or a fixed
    global `p_*` sidecar.
  - The requested output path did not exist before this audit.
- Representative checks:
  - Adjacent slices around the band are reported as locally closing in some
    diagnostics, but `[4041/8192,4043/8192]` remains residual under the
    configured fixed-selector and affine-selector tests.
  - Direct affine interpolation between adjacent closed-slice selectors did
    not close any of the `8` representative rows.
  - Splitting the transition band into two halves did not produce an affine
    active-LP certificate under the reported budgets.
  - Splitting the center band into four `1/16384` slices did not remove the
    residual for the configured fixed-selector LP/replay.
- Reproducibility notes:
  - The existing data are reproducible as diagnostics through the listed
    bundle scripts, but they are not a replayable fixed-spine positivity
    sidecar.
  - No exact coefficient-identity file or hash manifest exists for a
    Markov-Lukacs/Sturm-Habicht certificate on the transition band.
  - No available artifact supplies a candidate `p_*` that is then certified
    positive on all required rows, vertices, and charts.

## Conclusion Mapping
- Computation result:
  - The available artifacts do not supply the rank-1 fixed-spine exact
    transition certificate.
  - The artifacts also cannot immediately be reclassified as such a local
    sidecar, because the first required data item, one exact global numerator
    spine `p_*`, is absent, and every listed positive-certificate format is
    only proposed schematically.
- Mathematical claim supported:
  - Supported only as local strategy evidence: the isolated transition band is
    a persistent blocker for the tested fixed-selector and affine-selector
    diagnostics on the first `8` representative rows.
  - Not supported: existence of a fixed `P^5` numerator on the transition
    band.
  - Not supported: no-common-`P^5` obstruction.
  - Not supported: any global atlas or theorem-level conclusion.
- Remaining proof obligations:
  - Choose and record one exact global `P^5` numerator spine `p_*`.
  - Declare the row universe and whether the sidecar covers only the first
    `8` representative rows, the `128` residual samples, or another exact
    finite set.
  - Declare an exact rational chart cover of `[4041/8192,4043/8192]` with
    endpoint conventions and coverage checksum.
  - For each row, accepted Kharitonov vertex, and chart, record the exact
    pulled-back `F_SPR5` polynomial after all positive denominator clearings.
  - Supply Markov-Lukacs/PSD or Sturm-Habicht positivity data with strict
    rational margins and endpoint/`t=infinity` ledger.
  - Keep the result explicitly local until embedded in a verified atlas
    satisfying the obligations in `sketch/certificate_atlas_assembly_bridge_plan_1.md`.

## Recommendation
NEEDS_MORE_EVIDENCE

Smallest concrete missing artifact: a replayable fixed-spine transition sidecar
manifest for the declared row universe. It should be generated as a new
computation target, for example:

```text
/home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_fixed_spine_exact_certificate_l8.sidecar.json
```

with an accompanying readable summary. The sidecar must at minimum contain:

```text
p_star: exact six-tuple for one global P^5 numerator
charts: rational cover of [4041/8192,4043/8192]
row_universe: exact serial list and source sidecar hash
vertices: k1,k2,k3,k4 with accepted sign convention
certificates[row,vertex,chart]:
  pulled_back_F_SPR5 coefficients
  denominator sign ledger
  Markov-Lukacs/PSD or Sturm-Habicht data
  strict margin
  endpoint and infinity ledger
```

If no owner can supply `p_star` without returning to the already failed
fixed/affine selector LP family, the next dispatch should follow the synthesis
queue: either a Sketcher-owned common-spine chart bridge target
`/home/gdk/guodk/RSPR/workspace/sketch/transition_common_spine_chart_bridge_plan_1.md`
if chart semantics are the blocker, or the rank-3 Computation Auditor
active-face barrier diagnostic if the blocker is candidate selection.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/RSPR/workspace/routes/transition_fixed_spine_exact_certificate_1.md
