# Distill a large project

Goal: for a project with more code, notes, or research than anyone holds in mind, find
which parts the outcome depends on, which do not affect it, and which nobody has tested.
The result tells the user where tuning effort will have an effect.

A part is **load-bearing** here in one exact sense: if it were removed or false, the core
result would fail or change. Size, age, effort spent, and how often a part is mentioned are
not evidence of this.

## Method

**1. Fix the outcome.** Take the core sentence from `CORE.md` and state the result the
parts are judged against, with how it is observed. "Load-bearing" has no meaning without
it. If the project has several outcomes, make one map for each of the main ones.

**2. Inventory before reading.** List everything first: directories, modules, documents,
experiments, datasets, with sizes and last-change dates. Then read in this order: entry
points, what they call, tests, results, decision records, and the rest. Record what you
read in full, skimmed, and did not open. A map of a large project without a coverage
statement claims more than was done.

**3. List the parts.** Use units that could be removed or proved wrong separately:
components, claims, assumptions, datasets, decisions. Aim for 10 to 30, and group smaller
ones. Merge duplicates that appear under different names, and list the names.

**4. Draw the dependencies.** Start from the outcome and ask what each item directly needs.
Record whether it needs **all** of them or **any one** of them:

```
outcome  needs all of:  A, B
A        needs any of:  C, D      (either is enough)
B        needs all of:  E         [assumed; never tested]
```

A part on every route to the outcome is necessary. One of several alternatives is not
necessary alone. A part with no route to the outcome does not support it. Look for cycles:
two claims that support only each other have no support.

**5. Test the dependencies.** The drawing is a set of hypotheses. Use the strongest check
that is cheap and safe, and record which was used:

| Check | Strength |
|---|---|
| Remove or disable the part, rerun, and compare the outcome | Strong, for the cases run |
| Replace it with a trivial version (constant, random, previous default) | Strong, for the cases run |
| Trace calls, imports, data flow, or citations | Shows use, not effect |
| The documentation says it matters | A claim to be tested |

Run removals only in a scratch copy or separate worktree, never in the user's working tree.
Repeat runs if results vary, and compare the change with that variation. Removing one part
at a time misses parts that back each other up, so test suspected substitutes together. No
change in the outcome may also mean the test cannot detect one.

**6. Classify.** Give each part one label and its evidence.

| Label | Meaning | Usual next step |
|---|---|---|
| Load-bearing, tested | Removal changed the outcome | Protect it, and tune here first |
| Load-bearing, untested | On every route, with no direct check | Test it before building on it |
| Contributing | Improves the outcome, which survives without it | Tune if the gain justifies the cost |
| Substitutable | Another part does the same job | Choose one, or document why both exist |
| No route found | Nothing connects it to this outcome | Ask what it is for before suggesting removal |
| Unknown | Not enough evidence or not read | Say what would settle it |

"Load-bearing, untested" is usually the most useful group: the project depends on these and
nobody has checked them.

## Output

Write `.specimen/DISTILL.md`:

```markdown
# <Project>: what it depends on

**Outcome.** <the result, and how it is observed>
**Answer.** <Two or three sentences: what the outcome depends on, the weakest of those
parts, and what appears not to matter.>
**Coverage.** <read in full / skimmed / not opened, with counts>

## Parts
| Part | Label | Evidence | Where |

## Dependencies
<the needs-all / needs-any list>

## Next steps
<At most five, ordered by how much the outcome depends on the part and how little is known.
For each: what to test or tune, how, and which result would change the plan.>
```

## Limits

- Recommend, do not remove. Deleting or archiving is the user's decision.
- "No route found" is a statement about the search. Safety checks, error handling, legal
  text, and rare-case code often have no route to the main outcome and still matter.
- A sunk cost is not a reason to keep a part, and a tidy map is not a reason to cut one.
- For later runs, compare with the previous `DISTILL.md` and report what changed label.
