# Reasoning check

Clear prose can carry a bad argument. This step checks the argument itself, in two
passes: the scientific method (was the claim tested?) and logic (does the conclusion
follow?). Record problems in the brief. Do not repair the author's argument silently.

## Pass 1: scientific method

Fill in one row per main claim. Write "none" where the project has nothing. An empty cell
is a finding.

| Element | What to write | Common problem |
|---|---|---|
| Question | What is unknown, as a question | A topic or product goal in place of a question |
| Hypothesis | A statement that could be false | "X is useful" with no measure of useful |
| Rival explanations | Other reasons the same result could appear | None considered |
| Prediction | What should be observed if it is true, and what if it is false | Any outcome would count as support |
| Test | Procedure, comparator, sample, measure | No comparator, or measure chosen after the results |
| Result | What was observed, in past tense, with conditions | Conclusion reported in place of the observation |
| Conclusion | What the result supports or rules out | Wider than the test |

- **Look for the result that would count against it.** If no possible observation would,
  the claim is not testable as written. Say so, and suggest a testable version labelled as
  a suggestion.
- **Prefer tests that separate rivals.** Platt's
  [Strong Inference](https://doi.org/10.1126/science.146.3642.347) (1964) recommends
  several hypotheses and an experiment whose outcomes exclude some of them.
- **Do not invent a hypothesis after the fact.** Many tools and design projects never had
  one. Describe those as a design with requirements: requirement, design choice, check,
  outcome. If you propose a hypothesis for future work, label it as proposed.
- **Keep exploratory and confirmatory results apart.** A pattern found in the data is a
  hypothesis for the next test, not a confirmed one.

## Pass 2: logic

Rewrite each main argument as numbered premises and a conclusion:

```
P1. All 40 test cases pass.                       [observed]
P2. The test cases cover every documented input.  [unstated; not checked]
C.  The parser handles every documented input.    [follows only if P2 holds]
```

Then check each one:

1. **Is each term used in one sense?** "Verified" must not mean "tests pass" in P1 and
   "proved correct" in C.
2. **Is there an unstated premise?** Write it down. It is often the weakest part.
3. **Does C follow?** Try to describe a case where every premise is true and C is false.
   If you can, the argument is not deductively valid. It may still be reasonable evidence,
   so word C as support, not proof.
4. **Are the premises supported?** A valid argument from an unsupported premise
   establishes nothing.
5. **Do any two claims contradict?** Compare the abstract, body, and limitations.

### Frequent errors

| Error | Form | Example | Correct reading |
|---|---|---|---|
| Affirming the consequent | If H then O. O. So H. | "If the cache works, latency drops. It dropped, so the cache works." | O is consistent with H; rivals remain |
| Denying the antecedent | If P then Q. Not P. So not Q. | "Typed code is safe. This is untyped, so it is unsafe." | Nothing follows about Q |
| Converse | P implies Q, read as Q implies P | "Every failure had a timeout, so timeouts cause failure" | Check timeouts without failure |
| Quantifier shift | Some, read as all | "It works on three repositories, so it works on repositories" | Name the three |
| Necessary for sufficient | Q needs P, read as P gives Q | "Passing tests is required for release, so it is ready" | Other conditions remain |
| Absence as evidence | Not shown P, read as shown not P | "No bugs were found, so there are none" | State how hard anyone looked |
| Cause from association | A with B, read as A causes B | "Teams using it ship faster, so it speeds teams up" | Needs a comparator |
| Circular support | C appears among its premises | "The gate is reliable because it only passes reliable work" | Needs independent evidence |

### Connectives and quantifiers

Use these words only in their exact sense, in the project's writing and in yours:

- **if / only if / if and only if**: sufficient / necessary / both.
- **all, every, always, never**: one counterexample makes these false. Use them only for
  something checked exhaustively or true by construction.
- **some, most, N of M**: prefer N of M when the count is known.
- **therefore, thus, so**: only where the conclusion follows from what was just said.
- **because**: only for a supported cause.
- **proves**: only for a mathematical or formal proof. Tests and experiments support,
  fail to support, or rule out.

Use symbols (for example, "for all x in S, P(x)") in the output only when the project is
formal or the symbols remove a real ambiguity. Otherwise do the analysis here and write
the result in words.

## Further concepts

For claims about measurement, cause, performance, design, safety, or newness, choose from
`references/concepts.md` by claim type.

## Recording findings

One line each: the claim, the problem, and the strongest version the evidence allows.

> "Gates prevent regressions" (README, line 12). No comparison without gates exists.
> Supported version: "The gate rejected the 6 seeded failures in `tests/gates/`."

In clean mode, report the problem and leave the claim's meaning alone unless the user
agrees to change it.
