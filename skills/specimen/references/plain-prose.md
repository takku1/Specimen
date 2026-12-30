# Plain prose

Goal: professional technical writing in which each sentence gives the reader a fact, a
reason, or a limit. This is an edit for clarity. It does not aim to defeat AI detectors.

## Protect first

These override every rule below.

- Numbers, units, citations, names, dates, code, and direct quotations stay exact.
- Hedges keep their strength. "May reduce" does not become "reduces".
- Negations, exceptions, and conditions stay attached to the claim they limit.
- Results stay in the past tense with their sample: "reduced latency in our three runs",
  not "reduces latency".
- Association does not become cause. A description does not become a recommendation.
- Defined technical terms stay the same throughout. Do not vary them for style.

Why this is a list and not "be accurate": in
[Peters and Chin-Yee (2025)](https://doi.org/10.1098/rsos.241776), a prompt telling models
not to introduce inaccuracies was followed by about twice the odds of overgeneralized
conclusions. In [work on certainty distortion](https://arxiv.org/abs/2606.07951) (2026),
most models were 1.5 to 2 times more likely to raise certainty than to lower it when
rewriting, and repeated paraphrasing compounded the effect. So edit once from the saved
copy, not repeatedly from your own output, and run `compare`.

## Edit in this order

**1. Structure.** Each section and paragraph should support the core statement. Cut or
move those that do not. Put the point of a paragraph in its first sentence. Cover each
subject in one place.

**2. Sentences.** Ask what would be lost if the sentence were deleted. If nothing, delete
it. If a fact is buried in it, keep the fact.

| Pattern | Before | After |
|---|---|---|
| Announcing | "It is worth noting that the cache is per-process." | "The cache is per-process." |
| Inflated importance | "This pivotal change underscores our commitment to speed." | Delete, or give the measurement. |
| Self-praise | "A powerful, comprehensive parser" | "A parser for CSV, TSV, and JSON Lines" |
| Not X but Y | "It is not just a linter, it is a workflow." | "It lints, then opens a pull request with fixes." |
| Attached -ing comment | "Errors fell 8%, highlighting the design's strength." | "Errors fell 8%." |
| Closing moral | "And that is what makes the difference." | Delete. |
| Vague source | "Studies show reviews miss defects." | Cite the study, or cut. |
| Indirect verb | "The file serves as the entry point." | "The file is the entry point." |
| Stacked hedges | "could potentially suggest" | "may suggest" |
| Padding to three | "fast, simple, and elegant" | Keep the items you can support. |

**3. Metaphors.** Replace a figure of speech with what literally happens.

| Before | After |
|---|---|
| "The scheduler is the heart of the system." | "Every job passes through the scheduler." |
| "The gate acts as a guardian of quality." | "The gate rejects a change if any test fails." |
| "This bridges the gap between design and code." | "It generates code stubs from the design file." |

If you cannot say what literally happens, the sentence had no content, or you have not
understood the mechanism. Go back to the source and find out which.

Keep established technical terms that began as metaphors: tree, pipeline, cache, kernel,
gradient descent, attention. Keep an analogy only if the reader needs it to understand an
unfamiliar mechanism. Use it once, and say where it stops holding. When the project has
coined a figurative name for a component, give the literal description at first use, then
use the name.

**4. Words.** Prefer the common word: use, not utilize; help, not facilitate. Define an
abbreviation at first use, and drop it if it is used fewer than three times. Cut
intensifiers. Remove dashes, bold, and lists that only decorate.

## Check

`prose_check.py lint` lists candidates. Do not aim for zero: "robust regression" and
"novel coronavirus" are correct. Pass real terms with `--allow`. The list is a prompt for
judgment, and no word on it shows who wrote the text.

`prose_check.py compare` finds changed numbers and citations, lost hedges, negations, and
limits, and stronger wording. It matches surface text, so it raises false alarms and cannot
see a number attached to the wrong claim or a changed cause. After it is resolved, reread
the title, abstract, main results, and conclusion against the original.

Last, compare the result with the core statement. A reader who sees only the first
paragraph should be able to say what the project is and what has been shown.

## Sources

- Wikipedia, [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing):
  patterns, and the caution that they are weak evidence of authorship.
- [blader/humanizer](https://github.com/blader/humanizer) (MIT): a general-purpose editing
  skill with a similar protect-then-edit order. It suits blog posts and messages better
  than this file does.
- [Kobak et al. (2025)](https://arxiv.org/abs/2406.07016): words that became more frequent
  in biomedical abstracts after LLMs, including "crucial" and "underscores".
