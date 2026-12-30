# Concept catalogue

Fields to draw on when finding a project's core or checking a claim. The scientific method
and logic are always used (`references/reasoning-check.md`). This file covers the rest.

## How to use it

1. Name the type of each main claim, using the table below.
2. Apply the concepts listed for that type, usually two to four in total. Stop when another
   concept would not change the brief.
3. Record only findings: a gap, a conflict, or a narrower supported claim.
4. Name a concept in the output only if the reader needs the name. Write "teams chose
   whether to use the tool, so the groups may already have differed", not "we applied
   causal inference".

| The claim is about | Example | Apply |
|---|---|---|
| What something is | "X is a verification framework" | 1, 2, 3 |
| What it is for | "X solves flaky tests" | 3, 4, 5 |
| Correct behaviour | "X handles all valid input" | 6, 7, 8 |
| Speed, cost, scale | "X is fast and scales" | 9, 10, 11 |
| Better than something | "X beats Y" | 10, 12, 13 |
| Cause and effect | "X reduces defects" | 12, 13, 14, 15 |
| How often or how sure | "X is 95% accurate" | 10, 11, 13 |
| Applies generally | "X works for any team" | 14, 16 |
| Design choice | "X uses a queue because..." | 5, 17, 18 |
| Safety or reliability | "X prevents data loss" | 7, 8, 19, 20 |
| Newness | "X is the first to..." | 2, 21 |
| Explains a phenomenon | "This happens because..." | 4, 15, 22 |
| Involves people or their data | "Users preferred X" | 10, 14, 23 |
| Can be repeated | "Anyone can run this" | 24 |

## What it is

**1. Definition (concept analysis).** What kind of thing is it, and what separates it from
others of that kind? Check that the definition is not circular and does not admit things
the author would reject. *Finding:* a term with two meanings, or none.

**2. Classification.** Are the categories based on one criterion, without overlap, and do
they cover every case? *Finding:* an item that fits two categories or none.

**3. Levels of description.** Separate what it computes and why, the procedure, and the
implementation ([Marr](https://doi.org/10.7551/mitpress/9780262514620.001.0001)). Many
confusing descriptions switch levels mid-sentence. *Finding:* a purpose answered with an
implementation detail.

**4. First principles.** Which facts and constraints must hold for this to work, and which
are habit? *Finding:* an assumption presented as a requirement.

**5. Requirements.** Who needs what, under which conditions, and how would they know it was
met? *Finding:* a feature with no need behind it, or a need with no feature.

## Whether it works

**6. Verification and validation.** Verification asks whether it was built to its
specification. Validation asks whether it meets the actual need. *Finding:* passing tests
offered as proof of usefulness.

**7. Invariants and contracts.** What must be true before, during, and after each
operation? What enforces it? *Finding:* a rule stated in documentation and enforced nowhere.

**8. Boundary cases.** What happens with empty, maximum, malformed, repeated, concurrent,
or interrupted input? *Finding:* a general claim tested only on typical input.

**9. Complexity and limits.** How do time, memory, and cost grow with input size, and what
fails first? *Finding:* "scales" with one input size tested.

## Whether the evidence is good

**10. Measurement.** Does the measure capture the thing named? "Quality" measured as lint
warnings is a claim about lint warnings. See
[Cronbach and Meehl](https://doi.org/10.1037/h0040957) on construct validity. Check units,
instrument error, and whether people can improve the number without improving the thing.
*Finding:* the measured quantity and the claimed one differ.

**11. Uncertainty.** Give the sample size, spread or interval, and effect size. A p-value
is not the probability that the hypothesis is true and does not show the size of an effect
([ASA statement](https://doi.org/10.1080/00031305.2016.1154108)). *Finding:* one run, or an
average with no spread.

**12. Comparison.** Compared with what? Was the baseline current, tuned with equal effort,
and run under the same conditions? *Finding:* no baseline, or a weak one.

**13. Base rates and selection.** How common was the outcome already? Which cases were left
out, and who chose? Undisclosed flexibility in collection and analysis raises false
positives ([Simmons et al.](https://doi.org/10.1177/0956797611417632)). *Finding:* only
successes reported, or accuracy without class balance.

**14. Validity.** Four separate questions: is the statistical conclusion sound, did the
treatment cause the difference, does the measure represent the concept, and does the result
hold elsewhere? *Finding:* a good answer to one offered as an answer to another.

**15. Causation.** What else could produce the association: a common cause, reverse
direction, selection, or chance? What would have happened without it?
[Hill](https://doi.org/10.1177/003591576505800503) lists considerations for judging
causation and does not treat them as a checklist of proof. *Finding:* a before-and-after
difference called an effect.

**16. Generalization.** What population was sampled, and what population is claimed?
*Finding:* the claim names a wider group than the sample.

## Whether the design is justified

**17. Trade-offs.** What was given up, and what alternatives were rejected and why?
*Finding:* a benefit with no cost stated.

**18. Parsimony.** Would a simpler design or explanation do as well on the same evidence?
*Finding:* a part whose removal would change nothing measured.

**19. Failure analysis.** How can each part fail, how would anyone notice, and what happens
next? *Finding:* a silent failure, or a protection that depends on what it protects.

**20. Threats and trust.** Who could misuse it, which inputs are trusted, and what does the
protection not cover? *Finding:* "secure" without a stated attacker.

## Where it sits

**21. Prior art.** What is the closest existing work, and what is the exact difference?
Newness is a claim about a search, so state what was searched. *Finding:* "first" without a
search.

**22. System effects.** Which feedback, delays, or outside conditions affect the outcome?
Does improving this part move the problem elsewhere? *Finding:* a local gain reported as an
overall one.

**23. Ethics and stakeholders.** Who is affected, did participants consent, how is personal
data handled, and who funded the work? *Finding:* people studied with no approval or consent
statement. Report it, and do not assume misconduct.

**24. Reproducibility.** Could someone else get this result from what is published: code,
data, versions, seeds, environment, commands? *Finding:* a result with a missing input.

## Whether the argument and writing hold

These apply to all output, so they are not in the selection table.

**25. Argument structure.** For a disputed claim, separate the claim, its grounds, the
warrant linking them, the qualifier, and the conditions that would defeat it
([Toulmin](https://doi.org/10.1017/CBO9780511840005)). Use this where strict logic is too
rigid, as with most empirical and design arguments.

**26. Confirmation bias.** Search for evidence against the claim as deliberately as for it
([Nickerson](https://doi.org/10.1037/1089-2680.2.2.175)). This applies to the agent as well:
a user who describes a project enthusiastically has not supplied evidence.

**27. Reader expectations.** Open a sentence with what the reader already knows and end it
with the new information. Keep subject and verb close together. See Gopen and Swan, "The
Science of Scientific Writing", *American Scientist* 78(6), 1990.
