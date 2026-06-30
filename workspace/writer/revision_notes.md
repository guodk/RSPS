# Revision Notes

## Output Contract

- Output type: PROGRESS_NOTE.
- Language: Chinese.
- Target file: `/home/gdk/guodk/RSPR/workspace/writer/progress_note.tex`.
- Writer workspace: `/home/gdk/guodk/RSPR/workspace/writer/`.
- Proof-search allowance: none; Writer did not prove, verify, recover routes, or spawn subagents.
- Citation policy: no invented literature citations; no formal external citation added.

## Grounding Sources Used

- Problem statement: `problem_5th_interval_family.md`.
- Current status: `STATUS.md`.
- Main branch synthesis: `synthesis_after_r2_closure17_q1_shard_140_closure_1.md`.
- SD13 shard audits: `sd13-001`, `sd13-002`, `sd13-003`, `sd13-004`.
- R2 local closure audits: closure-17 q1-shard integration, frequency-tail chain closure, and 4096 endpoint integration.
- Next computation bundle context: shard `sd13-005` README.

## Review

- The note begins with the exact fifth-order interval-polynomial question.
- It explicitly states that the document is not a final proof and not a final obstruction.
- Audited finite evidence is separated from candidate route content and open proof obligations.
- The SD13 shard counts preserve the supplied audited values, including mixed arity for `sd13-004`.
- The note states that accepted emptiness in the SD13 server packets is only through exact `k2_Delta4`; filter skips are not empty certificates.
- The note avoids global `BND_(2,4)`, off-chart, theorem-proof, counterexample, obstruction, or branch-exhaustion claims.

## Mechanical Compile Check

- `pdflatex` was attempted with the repository `tex/` path for `klmm.sty`, but the local TeX installation lacks `CJKutf8.sty`, `ctex.sty`, and `xeCJK.sty`.
- `lualatex` was also attempted, but this local TeX installation lacks `luaotfload-main`, so `fontspec` cannot load fonts here.
- The TeX source is configured for a complete Chinese-capable LaTeX environment: `pdflatex` with `CJKutf8`, or LuaLaTeX with `fontspec` and `Droid Sans Fallback`, while still loading `klmm`.

## Orchestrator Compile Attempt

- The Orchestrator copied `klmm.sty` and `klmm.bst` into the writer directory.
- A direct `pdflatex -interaction=nonstopmode -halt-on-error progress_note.tex` attempt then reached the expected Chinese dependency blocker: `CJKutf8.sty` is not installed in the current TeX environment.
- No PDF was produced in this environment. The source article remains `progress_note.tex`.

## English Progress Note

- Output type: PROGRESS_NOTE.
- Language: English.
- Target file: `/home/gdk/guodk/RSPR/workspace/writer/progress_note_en.tex`.
- Main presentation source: existing Chinese note `writer/progress_note.tex`.
- Grounding sources used: `problem_5th_interval_family.md`, `STATUS.md`, the post-R2 synthesis packet, SD13 shard audit packets `sd13-001` through `sd13-004`, and the R2 closure-17/frequency-tail/4096 endpoint audit summaries.
- The English note preserves non-terminal status: no final proof, no final obstruction, no global `BND_(2,4)` closure, no off-chart closure, no theorem closure, and no branch exhaustion.
- It separates audited finite evidence from candidate route content and remaining proof obligations, and it preserves the supplied SD13 and R2 finite counts.

## English Mechanical Compile Check

- Ran `pdflatex -interaction=nonstopmode -halt-on-error progress_note_en.tex` twice from the writer directory.
- Output PDF: `/home/gdk/guodk/RSPR/workspace/writer/progress_note_en.pdf`.
- The final log reports no LaTeX errors, undefined references, rerun requests, overfull boxes, or underfull boxes. The only warning is the pre-existing `klmm` package-name warning (`klmm` provides `KLMM/klmm`).

## Beginner English Progress Note

- Output type: PROGRESS_NOTE.
- Language: English, pdflatex-friendly ASCII source.
- Target file: `/home/gdk/guodk/RSPR/workspace/writer/progress_note_beginner_en.tex`.
- Audience: beginning graduate students in mathematics/control who know basic polynomials and linear systems but not this workspace.
- Grounding sources used: existing English and Chinese progress notes, `problem_5th_interval_family.md`, `STATUS.md`, the post-R2 synthesis packet, SD13 shard audit packets `sd13-001` through `sd13-004`, and the R2 closure-17/frequency-tail/4096 endpoint audit summaries.
- Review before compile: the note starts from definitions, preserves the fifth-order interval-polynomial problem statement, labels the state as non-terminal, separates audited finite evidence from candidate route content and remaining obligations, preserves the supplied R2 and SD13 counts, and avoids final proof, obstruction, global `BND_(2,4)`, off-chart, no-common-`P^5`, or branch-exhaustion claims.
- Mechanical compile check: ran `pdflatex -interaction=nonstopmode -halt-on-error progress_note_beginner_en.tex` twice from the writer directory.
- Output PDF: `/home/gdk/guodk/RSPR/workspace/writer/progress_note_beginner_en.pdf`.
- Final log status: no LaTeX errors, undefined references, rerun requests, overfull boxes, or underfull boxes. The only warning is the pre-existing `klmm` package-name warning (`klmm` provides `KLMM/klmm`).
