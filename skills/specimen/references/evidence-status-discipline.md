# Evidence status

How to find out what a project's evidence supports, and how to report it without going
further. This applies to briefs, maps, and cleaned documents as well as to papers.

Every claim about how well the project works must trace to something you can point at: a
file, a test run, a dated log entry, or a named absence. "No data exists yet" is a complete
finding. Hedging ("approximately", "in our testing") does not repair a number that was never
measured.

## 1. Try to produce one piece of evidence yourself

Within a reasonable time budget, run the README's usage example, run the test suite, or
build the project. Take extra care if it has uncommitted work in progress.

- **It works.** Use the captured transcript in the Usage section.
- **It fails.** Report the command, the error, the file and line, and any matching open
  issue in Evaluation Status. Do not replace it with a description of intended behaviour.

If you fall back to a hand-traced walkthrough, label it as a walkthrough and not a
transcript everywhere it appears: the text, the caption, and the handoff README.

## 2. Find the evidence that already exists

Look for these, listed from most to least trusted for claims about effectiveness:

1. **A pre-registered evaluation protocol**, dated before any outcome data was collected,
   giving the task population, comparator, outcome measures, and stopping rule. Reproduce
   its substance exactly. A loose paraphrase loses what pre-registration is for.
2. **A results log or case record** with dates, tasks, and numbers recorded at the
   time, not estimated afterwards.
3. **A test suite** run through the project's public interface. It shows how the exercised
   cases behaved. It does not show general correctness or that the project meets its goal.
4. **An adversarial review history**: defects found and fixed by someone other than the
   author. This is evidence about implementation quality, not about performance.
5. **Nothing.** This is common in new and solo projects. Say that the project has not been
   evaluated and that claims about its value are qualitative or design-level.

If neither 1 nor 2 exists, a request for a performance comparison cannot be met yet. Say so,
and offer a design or methods paper: architecture, worked example, related work, and an
evaluation status that can serve as the plan for a later study.

## 3. Match each claim to the right kind of evidence

| Evidence | Supports | Does not support |
|---|---|---|
| Executed behaviour (tests) | "The exercised cases met their expected results" | General correctness |
| Static checks (linters, schemas) | "The inspected files satisfied those rules" | Runtime behaviour |
| Measurement (latency, accuracy) | "This workload gave this distribution in this environment" | Another workload, environment, or scale |
| Model judgment | "The named model and rubric gave this advisory assessment" | Ground truth |
| Human decision | "An accountable person accepted this evidence and the remaining risk" | That the decision was correct |

Evidence from one row does not answer a question from another.

## 4. State the boundary

End Evaluation Status by naming what is and is not established. For example:

> The mechanisms above are each supported by [cited work / an internal test suite / nothing
> yet]. They do not establish that [the project] as a whole [improves the outcome the user
> cares about]. That question is open and [pre-registered / not yet designed].

## 5. Offer a protocol

If the user wants to claim effectiveness later, draft a short protocol: task population,
comparator, outcome measures, stopping rule, and a commitment to report a null or adverse
result. Date it and publish it before collecting data, so that
it cannot be written to fit results already seen. Registered Reports and the ACM
SIGSOFT Empirical Standards are precedents to cite.
