# Paper sections

An abstract and ten sections for a project or tool preprint. Adapt names and emphasis to
the project, and merge or drop sections that have nothing to say. The paper argues for the
one contribution in `.specimen/CORE.md`, and every section supports it.

**Abstract** (150-250 words). In order: the problem and the gap, what this work does and
how, what was found or a plain statement that no evaluation exists yet, and what that does
and does not show. Write it last. Every claim in it must appear in the body at the same
strength.

1. **Introduction.** The problem, stated as a specific failure that a simpler approach
   produces. Then one paragraph on the mechanism and the central contribution. Do not
   present the model, architecture, or example as separate contributions.
2. **Related Work.** Organize by mechanism, not date. For each source, state what it
   establishes and what it does not. Close with a narrow, checkable statement of what
   appears new, if anything.
3. **Model.** The project's own vocabulary, used exactly as the project uses it. Put any
   core algorithm here or in Architecture as pseudocode, whichever reads better.
4. **Architecture.** The real module structure, taken from the source and docs. One diagram
   is usually enough. Prefer `tikzpicture` to an image so that it stays editable.
5. **Implementation.** The interface people use: commands, API, or configuration. A table
   with a "when to use" column usually works better than prose.
6. **Worked Example.** One scenario from start to finish. Reuse an example from the
   project's docs, with attribution, if there is one.
7. **Evaluation Status.** Write this last of the body sections. For each main claim, give
   the question, prediction, test, and result (`references/reasoning-check.md`). Separate
   what is measured from what is asserted, and end with the boundary statement
   (`references/evidence-status-discipline.md`).
8. **Limitations.** The evaluation gap, plus other limits: sample bias, unvalidated design
   choices, and safety or isolation claims that are documented but not proved.
9. **Discussion and Future Work.** The specific protocol, ablation, or measurement that
   would close the gap in section 7. Label proposed features as proposals.
10. **Conclusion.** Two or three sentences: the mechanism and the evaluation status, at the
    strength used in section 7.

For an empirical study, replace sections 3-7 with Hypotheses, Methods, and Results. Report
results in the order of the hypotheses, and put interpretation in the Discussion.

## Title and authors

- **Title.** Name the mechanism, not only the project: "Finding Duplicate Photos with
  Perceptual Hashes", not "PhotoTool: A New Tool".
- **Authors.** Never guess names or affiliations. Use a placeholder such as
  `Author Name$^1$ \and Collaborator Name$^2$` with a `% TODO(author):` comment, and list it
  in the handoff README.
