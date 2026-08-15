# Evidence-status discipline

This is the part of the pipeline that actually matters. Everything else in this skill
(LaTeX scaffolding, literature search, section templates) is plumbing; this is the
philosophy the plumbing serves.

## The reflexive principle

If a paper argues that engineering claims should be evidence-gated, that standard
applies to the paper's own claims about the project it describes. A preprint that
asserts "X% faster" or "improves reliability" without a traceable measurement is doing
exactly the thing rigorous engineering practice warns against — and doing it about
itself is worse, because the paper is the artifact most likely to be cited by someone
who never reads the underlying code.

So: **every claim in the Evaluation Status section must trace to something you can
point at** — a file, a test run, a dated log entry, a named absence. "No data exists
yet" is a valid, complete, citable finding. A fabricated number is not recoverable by
hedging language ("approximately", "in our testing") if no testing happened.

## Step 0: try to produce one piece of first-party evidence yourself

Before relying only on the project's own documentation, try to actually exercise it —
run its README's own usage example, run its test suite, build it — bounded to a
reasonable time budget, especially if the project is a live/uncommitted work in
progress. Two outcomes and both are valuable:

- **It works.** You now have a real, captured transcript for the Usage/Worked-Example
  section instead of a hand-traced walkthrough — strictly better evidence, use it.
- **It fails.** That failure is itself a dated, verifiable, first-party finding —
  report it plainly in Evaluation Status (what command, what error, which file/line,
  which open-work ticket it maps to if any) rather than quietly falling back to an
  "intended behavior" description and hoping the reader doesn't notice the gap. A
  build failure you produced and can point at is worth more than a claim of success
  you can't. If you fall back to a hand-traced walkthrough because the real attempt
  failed, label it explicitly as a walkthrough, not a transcript, everywhere it
  appears (the paper text, the figure/quote caption, and the handoff README) — a
  reader skimming any one of those three should not come away thinking it was real
  output.

## Step 1: find out what evidence actually exists

Before drafting anything, look for, in order of how much they're worth trusting:

1. **A pre-registered evaluation protocol** (a document written and dated *before*
   any outcome data was collected, specifying task population, comparator, outcome
   measures, stopping rule). If one exists, reproduce its substance in the paper
   rather than paraphrase it loosely — precision is the entire point of a
   pre-registration, and loose paraphrase quietly discards that.
2. **A results log or case-study record** with dates, task descriptions, and numbers
   that were actually recorded (not estimated after the fact).
3. **A test suite** exercised through the project's real public interface. This is
   *executed-behavior* evidence: it licenses "the exercised cases behaved this way,"
   nothing about general correctness or about whether the project achieves its stated
   goal.
4. **An adversarial review history** (security/correctness review notes, a changelog
   of bugs found and fixed by someone other than the original author). This is real
   evidence about implementation quality and about the project's willingness to
   disclose its own defects — cite it as exactly that, not as performance evidence.
5. **Nothing at all.** Very common, especially for a fresh project or a solo
   prototype. This is not a blocker — it is itself the finding. Say plainly that the
   project is pre-evaluation and that any claims about its value are qualitative
   or design-level, not measured.

If the target project has nothing resembling (1) or (2) and the user still wants a
"performance comparison," that request cannot be honestly satisfied yet. Say so, and
offer the alternative that generally *is* honestly satisfiable: a design/methods paper
(architecture, worked usage example, related work, and an honest evaluation-status
section that doubles as a pre-registration for a future empirical follow-up). This is
a legitimate and common preprint shape, not a downgrade — see
`references/section-template.md`.

## Step 2: classify each evidence class correctly

Do not let one kind of evidence stand in for another. A useful default taxonomy (adapt
per project, but keep the discipline of *not* letting a higher-effort-looking class
substitute for a different kind of claim):

| Evidence class | Licenses the claim | Does not license |
|---|---|---|
| Executed behavior (tests) | "the exercised cases satisfied their oracles" | general correctness |
| Static structure (linters, schema checks) | "the inspected artifact satisfied those rules" | runtime behavior |
| Empirical measurement (latency, throughput, accuracy) | "the measured workload produced this distribution, in this environment" | a different workload, environment, or scale |
| Model/LLM judgment | "the named model and rubric produced this advisory assessment" | ground truth |
| Human decision | "an accountable person accepted this evidence and residual risk" | that the decision was correct |

A single green checkmark from one row should never be written up as if it answered a
question that belongs to a different row.

## Step 3: write the claim boundary explicitly

End the Evaluation Status section with an explicit sentence naming what *is* and
*is not* established — do not let the reader infer the boundary from tone. Example
shape (adapt wording to the actual project):

> The mechanisms above are individually grounded in \[cited prior work / an internal
> test suite / nothing yet\]. They do not establish that \[the project\] as a whole
> \[improves the outcome the user actually cares about\]. That is an open, and in this
> case \[pre-registered / not-yet-designed\], empirical question.

## Step 4: prefer a public commitment over silent softening

If no evaluation protocol exists yet and the user wants to eventually make an
effectiveness claim, draft a short one alongside the paper (task population,
comparator, outcome measures, stopping rule, a commitment to report a null/adverse
result). Registered Reports and the ACM SIGSOFT Empirical Standards are useful
precedent to cite for why a protocol should be dated and public *before* data
collection, not written to match results already seen. This turns "we don't have
evidence yet" into a concrete, checkable plan rather than a permanent hedge.
