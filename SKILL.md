---
name: specimen
description: Turn any project into an honest, evidence-gated preprint — literature scan, LaTeX scaffold, worked usage demo, and a claims section that never says more than the project's own evidence supports. Use when the user wants a paper, preprint, writeup, or arXiv/Overleaf-ready document written about a project, tool, or piece of research they built.
---

# specimen

A **specimen** is a representative sample submitted as evidence. This skill turns a
project into one: a preprint that documents what the project actually is, how it
works, and — the part most tools skip — exactly how much of its own value proposition
is currently *backed by evidence* versus *asserted*. It is a general-purpose,
project-agnostic pipeline and a philosophy, not a tool specific to any one project.

## The one rule that matters more than the others

**Never let the paper claim more than the project's own evidence supports.** Before
writing a single sentence about performance, benefits, or comparisons, find out what
the project can actually back up — passing tests, a roadmap, a benchmark someone ran,
a pre-registered protocol, nothing at all — and let that finding shape the paper's
Evaluation Status section instead of papering over it. A gap here is not a defect in
the writeup; report it as a finding. See `references/evidence-status-discipline.md`
for the full method, including what to do when the target project has *no* existing
evaluation discipline at all (this is the common case, not the exception).

This is the whole point of the skill's name: a specimen is evidence *of* something,
not an advertisement *for* something.

## Pipeline

1. **Orient.** Read the target project's README, docs, tests, and any
   roadmap/changelog/issue tracker to understand: what it does, what evidence already
   exists (test suite, benchmarks, case studies, a pre-registered protocol), and what
   is asserted but unmeasured. Do not skip straight to writing — the Evaluation Status
   section depends entirely on what you find here.
2. **Literature scan.** Search arXiv and the web for closely related and comparable
   work so the Related Work / Comparison section is grounded and doesn't miss an
   obvious prior instance of the same idea. See `references/literature-scan.md`.
3. **Scaffold.** Create a hidden `.specimen/` folder **inside** the target project's
   root — alongside `.git/`, and alongside any tool-specific state directory the
   project already has (e.g. `.recurspec/`) — not a separate sibling folder next to
   the project. Add `.specimen/` to the project's *local, untracked* git exclude
   (`.git/info/exclude`), never its tracked `.gitignore`, so paper-writing work never
   shows up as noise in the target project's own diffs or gets silently swept into
   its commits — but stays physically co-located, travels with the project if the
   whole directory is copied/archived, and is trivially discoverable by name. See
   `references/latex-scaffold.md` for the LaTeX preamble, folder layout, and the
   free/local Tectonic toolchain this skill uses instead of a paid LaTeX install.
4. **Draft.** Follow the section arc in `references/section-template.md`. The
   Evaluation Status section is load-bearing — write it last, after everything else,
   re-reading the project's actual evidence one more time before finalizing it.
5. **Compile and verify.** Build the PDF and confirm there are no undefined
   references/citations and no missing glyphs before considering the draft done.
6. **Handoff.** Write a short README in the output folder explaining how to open the
   result in Overleaf (paste the source, or point Overleaf's Git/GitHub sync at the
   repo) or submit to arXiv directly. This skill cannot accept an Overleaf
   collaborator invite or hold a persistent identity across sessions — say so plainly
   rather than pretending otherwise.

## Naming and scope

This skill has no connection to any single target project by name or design — it is
named for what it produces (a specimen: an evidentiary sample), not for whatever it
is currently pointed at. Its first applied run was against the `recurspec` project,
producing `recurspec/.specimen/`; that output is one instance of this pipeline, not
the pipeline itself. When invoked against a new project `foo`, the output always
lands at `foo/.specimen/`, matching that same pattern regardless of what the target
project is.

## What this skill is not

- Not a benchmark generator. It never invents numbers. If a target project has no
  measured performance data, the paper says so and reports whatever qualitative or
  structural evidence *does* exist instead.
- Not an authorship or submission service. It drafts source; a human decides
  co-authorship, venue, and whether/when to submit.
- Not limited to software tools — the same discipline applies to a research
  prototype, a dataset, or a methodology writeup, as long as there is a project
  directory to orient against.
