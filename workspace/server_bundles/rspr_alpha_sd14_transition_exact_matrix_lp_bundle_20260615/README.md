# SD14 Transition Exact Matrix LP Bundle

This is a small standalone computation bundle, not proof evidence.

It uses only the compact active-face sidecar

```text
inputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl
```

to run a stronger fixed-projection matrix LP search for the isolated SD14
shard001 transition band `[4041/8192,4043/8192]`.  The local scope is only the
`limit=8` representative rows and the frozen `36` active face records already
exported by the previous diagnostic.

The fixed-projection variables are:

```text
p1,p2,p3,p4,p5,t
```

Each face row is checked as:

```text
c0 + c1*p1 + c2*p2 + c3*p3 + c4*p4 + c5*p5 - t >= 0
```

with bounds:

```text
p_i >= 1/1000000
p1,p2,p3,p4 <= 20000
p5 <= 10
t >= 0
```

## Run

First run the smoke:

```bash
bash run_smoke.sh
```

For a quick candidate search on a large server:

```bash
bash run_fast_candidate.sh
```

`run_fast_candidate.sh` uses floating arithmetic only as a search guide.  Any
candidate it returns is verified exactly by `tools/verify_exact_matrix_certificate.py`.
If it returns `NO_FEASIBLE_CERTIFICATE_TO_VERIFY`, it has not proved
infeasibility.

For the stronger exact run on the 128-core server:

```bash
bash run_default.sh
```

`run_default.sh` uses `--prefilter none`, so every enumerated vertex candidate
is solved and checked with exact rational arithmetic.  It stops early if it
finds a positive `t` candidate.  If it finishes all combinations, the report is
an exhaustive result for this frozen finite matrix, still local and
non-terminal.

You can control core count:

```bash
WORKERS=128 bash run_default.sh
```

## Outputs

Default outputs:

```text
research_outputs/exact_matrix_lp_fixed_projection_report.md
research_outputs/exact_matrix_lp_fixed_projection_certificate.json
```

Fast-candidate outputs:

```text
research_outputs/fast_candidate_exact_matrix_lp_fixed_projection_report.md
research_outputs/fast_candidate_exact_matrix_lp_fixed_projection_certificate.json
```

Smoke outputs:

```text
research_outputs/smoke_exact_matrix_lp_fixed_projection_report.md
research_outputs/smoke_exact_matrix_lp_fixed_projection_certificate.json
```

If a positive candidate is found, the verifier prints:

```text
VERIFIED_FEASIBLE_MATRIX_CERTIFICATE
```

That candidate is only a frozen-matrix `p_*`.  The next proof-level obligation
would be a separate exact positivity sidecar over the full row/vertex/chart
polynomials, such as Markov-Lukacs or Sturm certificates.  This bundle alone
does not prove the original interval-family theorem.

## Disk Use

The bundle is intentionally small.  It does not copy the large SD14/SD15 row
streams and does not write large logs by default.  The runner records available
disk before starting and aborts if free space is below the configured threshold
(`--min-free-gb`, default `1`).
