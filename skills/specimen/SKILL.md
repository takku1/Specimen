---
name: specimen
description: Work out what a project or piece of research actually is and is trying to do, then write it up plainly. Produces a one-page core brief, a map of which parts of a large project the result depends on, a cleaned version of an existing document, or a full LaTeX preprint. Checks the reasoning (hypothesis, test, inference) and never claims more than the evidence supports. Use when the user wants the core of a project explained, a large codebase or body of research distilled, to know what is load-bearing and what is not, fluff, hype or metaphors removed from technical or research writing, an argument or method checked for logic, or a paper, preprint, or arXiv/Overleaf-ready document.
---

# specimen

Find the core of a project, check that its reasoning holds, and write it in plain
professional prose.

## Rules

1. **Claim only what the evidence supports.** Missing evidence is a finding to report,
   not a gap to write around. See `references/evidence-status-discipline.md`.
2. **Find the core before writing.** If the project cannot be stated in one literal
   sentence, more prose will not fix it.
3. **An edit must not change a claim.** Removing filler is an edit. Removing "may",
   "not", or "in this environment" changes the claim. Language models rewriting text
   raise certainty more often than they lower it, so check with the script in step 6
   instead of trusting the edit.
4. **Never invent** a number, citation, hypothesis, motive, or author.

## Choose the output

| The user wants | Mode | Steps | Output |
|---|---|---|---|
| To know what this is and what it is for | **core** | 1-3 | `.specimen/CORE.md` |
| To know which parts of a large project matter, what to tune, or what is untested | **distill** | 1-3, then `references/distill.md` | `.specimen/DISTILL.md` |
| An existing document made clear and professional | **clean** | 1-3, 6 | The edited document |
| A paper, preprint, or arXiv/Overleaf source | **paper** | 1-8 | `.specimen/paper/` |

If the request is unclear, use **core**. It is the shortest, and the others build on it.

Before writing anything to `.specimen/`, create it in the target project's root and, if the
project uses git, add `.specimen/` to `.git/info/exclude`, not to the tracked `.gitignore`.

In **clean** mode, scale steps 1-3 to the document: for a page or two, work out the core
and reasoning without writing `CORE.md`. If only the text is available and not the
project behind it, take its claims as stated, flag unsupported ones, and do not strengthen
or delete them.

## Steps

1. **Orient.** Read the project's README, docs, source entry points, tests, and any
   roadmap, changelog, or issue tracker. Note what it does, what evidence exists, and
   what is asserted without evidence. Read the code as well as the description of it;
   where they disagree, record both.
2. **State the core.** Fill in the brief in `references/core-statement.md` and apply its
   tests. Everything written later must serve this statement.
3. **Check the reasoning.** Follow `references/reasoning-check.md`: separate question,
   hypothesis, prediction, test, and result, then check that each conclusion follows from
   its premises. Then pick the two to four concepts in `references/concepts.md` that fit the
   type of claim (measurement, causation, trade-offs, failure, and others). Do not run the
   whole catalogue. Record failures in the brief. In core mode, stop here and give the user
   the brief. In distill mode, continue with `references/distill.md`.
4. **Scan the literature.** Find related and competing work, and verify every citation.
   See `references/literature-scan.md`. If a close precedent appears, revise the "What is
   new" line of the brief.
5. **Scaffold and draft.** Use
   `references/latex-scaffold.md` for layout and toolchain and
   `references/section-template.md` for sections. Write Evaluation Status last, after
   rereading the evidence.
6. **Clean the prose.** Follow `references/plain-prose.md`. Save a copy first, edit, then
   run both checks (use `python` where `python3` is unavailable):

   ```bash
   python3 <skill-dir>/scripts/prose_check.py lint <draft>
   python3 <skill-dir>/scripts/prose_check.py compare <saved-copy> <draft>
   ```

   Resolve every `compare` finding: restore the claim, or confirm the change corrects
   something and tell the user.
7. **Compile.** Build the PDF. Confirm there are no undefined references or citations and
   no missing glyphs.
8. **Hand off.** Write a short README in `.specimen/` covering how to build, how to open
   the source in Overleaf, and how to submit to arXiv. List open TODOs, including authors.
   State that this skill cannot accept an Overleaf invite or submit on anyone's behalf.

## What to tell the user

Lead with the core sentence. Then give the most important unsupported claim or reasoning
problem, if there is one, and the path to the output. Do not describe the process.

## Limits

- It does not generate benchmark results. With no measurements, the output says so and
  reports the evidence that does exist.
- It does not decide authorship, venue, or submission.
- It is not a way to disguise AI-written text. The aim is clarity, and disclosure rules
  at the target venue still apply.
