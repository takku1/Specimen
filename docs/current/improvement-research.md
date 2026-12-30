# Does specimen need improving? Research and decisions

Date: 2026-12-29. Answer: yes. The skill handled evidence well, but it had no step that
stated what a project is, no check of the reasoning, and no editing step.

## Gaps found

| Gap in the earlier version | Change |
|---|---|
| Orient collected evidence but never required a statement of the core | `references/core-statement.md` |
| No way to rank the parts of a large project | `references/distill.md` |
| Evidence was classified, but arguments were not checked | `references/reasoning-check.md`, `references/concepts.md` |
| No editing step; the skill's own files used "plumbing" and "load-bearing" loosely | `references/plain-prose.md`, `prose_check.py lint` |
| Nothing detected an edit that strengthened a claim | `prose_check.py compare` |
| The template asked for three contributions and had no abstract | `references/section-template.md` |
| `arxiv_lookup.py` crashed on rate limiting and printed `cs.SE` for unknown categories | Fixed |

## Evidence behind the design

| Source | Finding | Use here |
|---|---|---|
| [Certainty distortion](https://arxiv.org/abs/2606.07951), 2026 (abstract read) | In rewriting, most models were 1.5-2x more likely to raise certainty than lower it. Prompts reduced distortion and did not remove it. | `compare`; edit once from the original |
| [Peters and Chin-Yee](https://doi.org/10.1098/rsos.241776), 2025 (relevant sections read) | LLM summaries against human-written ones: OR 4.85 for broad generalizations. A prompt asking for accuracy: OR 1.90 against a simple prompt. | Specific protections in place of "be accurate" |
| [Abdulhai et al.](https://arxiv.org/abs/2603.18161), 2026 (abstract read) | Models asked for grammar edits only still changed meaning. | Same |
| [Mensh and Kording](https://doi.org/10.1371/journal.pcbi.1005619), 2017 (rules read) | One central contribution; the abstract tells the complete story. | Core statement, template |
| [Heilmeier Catechism](https://www.darpa.mil/about/heilmeier-catechism) (read) | State objectives without jargon; current practice; what is new. | Brief fields |
| [Platt](https://doi.org/10.1126/science.146.3642.347), 1964 (secondary summaries) | Test several hypotheses with experiments that exclude some. | Rival explanations |
| [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (caveats read) | Common patterns, with warnings about using them as proof. | Lint categories; no AI-detection claim |
| [blader/humanizer](https://github.com/blader/humanizer) (read in full) | A mature general editing skill with no reasoning or evidence step. | Reason to extend specimen and not only install it |

The other works cited in `references/concepts.md` were checked for title, author, and year,
not read for this review. The Gopen and Swan reference comes from search results.

## What has not been shown

- No comparison of agent output with and without the skill has been run.
- `compare` was tested on constructed cases and used on four rewrites of this skill's own
  files. There it found three real losses among many false alarms, because whole sections
  were condensed. Its miss rate is unknown.
- The certainty and generalization studies used other tasks and mostly other models. They
  justify the check and do not measure this skill.
- The concept catalogue is a selection made for this skill, not an established taxonomy.
