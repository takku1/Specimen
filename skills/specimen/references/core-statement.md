# Core statement

Goal: state what the project is, what it is trying to do, and how far it has got, in
words a competent outsider understands. The questions are adapted from DARPA's
[Heilmeier Catechism](https://www.darpa.mil/about/heilmeier-catechism), which starts:
"What are you trying to do? Articulate your objectives using absolutely no jargon." The
limit of one contribution follows Rule 1 of Mensh and Kording,
[Ten simple rules for structuring papers](https://doi.org/10.1371/journal.pcbi.1005619).

## The brief

Write this to `.specimen/CORE.md`. Keep it to one page. Every line except the first
needs a source (file, command output, or citation) and a status:

- **observed**: you ran it or read it in the code or data
- **stated**: the project says so, and you did not confirm it
- **inferred**: your reading; say what it rests on

```markdown
# <Project>: core

**Core.** <Name> is a <kind of thing> that <does what> for <whom> by <mechanism>.

**Problem.** <What goes wrong or is unknown without it.> [source; status]
**Current practice.** <What people do today, and its limit.> [source; status]
**How it works.** <Input, steps, output. Three sentences at most.> [source; status]
**What is new.** <The one difference from the closest alternative, or "none found".> [source; status]
**Evidence.** <What was tested or measured, and the result.> [source; status]
**Not established.** <Claims made or implied without evidence.>
**Out of scope.** <What it does not attempt.> [source; status]

## Reasoning
<Table and findings from references/reasoning-check.md>

## Conflicts
<Where the description and the code, tests, or data disagree. Omit if none.>
```

For research, the core sentence can take this form: "This work asks whether <question>.
It tests <hypothesis> by <method> and finds <result, or 'has no result yet'>."

## Finding the core

1. **Start from behaviour.** Find the entry point, main input, and main output. What the
   code does outranks what the README says it does.
2. **Find the aim separately.** Look at the first commits, design notes, issues, and what
   the tests check. The aim and the current behaviour are often different. Report both:
   "It aims to X. It currently does Y."
3. **Remove parts until it stops being the project.** If it is still the same project
   without a feature, that feature is supporting detail. What remains is the core.
4. **Pick one contribution.** If there seem to be three, find the one the others support.
   If they are independent, tell the user the project may be more than one paper.

If the sources support two different cores, give both and ask the user which is intended.
Do not blend them into a vaguer sentence that covers both.

## Tests for the core sentence

Rewrite the sentence until it passes all five.

| Test | Question | Fails |
|---|---|---|
| Outsider | Could someone in a neighbouring field say it back correctly? | "An evidence-native substrate for agent cognition" |
| Literal | Is every noun and verb literally true? | "The brain of your pipeline" |
| Swap | Does it become false with a competitor's name in it? | "A powerful tool that improves productivity" |
| Mechanism | Does it say how, not only what for? | "Helps teams ship reliable code" |
| Evidence | Is each verb supported at its stated strength? | "Prevents regressions" when nothing was measured |

Example that passes: "`dedupe` is a command-line tool that finds duplicate photos in a
local folder by comparing perceptual hashes; it lists matches and does not delete files."
