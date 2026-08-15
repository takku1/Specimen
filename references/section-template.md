# Section arc

A ten-section arc that works well for a project/tool preprint. Adapt names and
emphasis to the actual project — this is a shape, not a form to fill in mechanically.

1. **Introduction** — the problem the project addresses, stated concretely (a
   specific failure mode a naive/flat approach produces), and a one-paragraph preview
   of the mechanism and of this paper's three contributions: the model/vocabulary, the
   architecture + worked example, and an honest evaluation status.
2. **Related Work** — organized by mechanism, not chronology. For each cited source,
   state what it establishes and what it does not (see
   `references/evidence-status-discipline.md` — the same discipline applies to how you
   characterize *other people's* results, not only the target project's own). Close
   with an explicit, checkable claim about what combination of ideas (if any) appears
   novel, scoped narrowly.
3. **The Model** — formalize the project's own vocabulary/domain language if one
   exists (reuse it verbatim rather than inventing new terms for the paper). Include
   any core algorithm as pseudocode here or defer it to Architecture, whichever reads
   better for the specific project.
4. **Architecture** — the shipped system's real module decomposition, pulled from the
   project's own docs/source rather than re-derived from scratch. One diagram is
   usually enough; prefer a `tikzpicture` wrapped in `\resizebox` (see
   `references/latex-scaffold.md`) over a raster export so it stays editable.
5. **Implementation** — the concrete interface a user/agent actually touches (CLI
   surface, API, config schema). A table of commands/endpoints with a one-line "when"
   column is usually more useful here than prose.
6. **Usage / Worked Example** — walk one real or realistic scenario through the system
   end to end. Reuse an existing worked example from the project's own docs if one
   exists (with attribution to that source file) rather than inventing a new one —
   it's more trustworthy and saves effort.
7. **Evaluation Status** — the load-bearing section. Write this last. Follow
   `references/evidence-status-discipline.md` exactly: separate what is measured from
   what is asserted, classify each piece of evidence by what it actually licenses, and
   end with an explicit claim-boundary sentence.
8. **Limitations / Threats to Validity** — restate the evaluation gap as a limitation
   (not just a status), plus any other known scope boundaries (sample bias, design
   choices not yet validated, safety/isolation claims that are documented boundaries
   rather than proofs).
9. **Discussion / Future Work** — what would close the evaluation gap identified in
   §7, concretely (a specific protocol, ablation design, or next measurement) rather
   than a vague "more research needed." If the user has design ideas for extending the
   project (a new mechanism, a self-evaluation layer, etc.), this is the right home
   for them — write them as clearly-labeled proposals, not as already-built features.
10. **Conclusion** — two or three sentences. Restate the mechanism, restate the honest
    evaluation status, do not oversell in the closing paragraph what §7 already scoped
    carefully.

## Title and author block

- Title: name the mechanism, not just the project ("An Evidence-Gated Recursive
  Contract Workflow for X", not just "X: A New Tool").
- Author block: never fabricate names/affiliations. Use a clearly marked placeholder
  with a `% TODO(author):` comment (see `references/latex-scaffold.md`) and flag it in
  the handoff README.
