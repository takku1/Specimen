# specimen

A Claude Code / Claude skill that works out what a project or piece of research is and
what it is trying to do, checks the reasoning, and writes it up in plain professional
prose. It is designed not to claim more than the project's evidence supports.

It has four modes:

| Mode | Example request | Output |
|---|---|---|
| core | `/specimen what is <path> actually trying to do?` | One-page brief: core sentence, mechanism, evidence, gaps |
| distill | `/specimen what in <path> is load-bearing, and what should we tune?` | Map of parts: depended on, untested, substitutable, unconnected |
| clean | `/specimen clean up <file>, cut the fluff and metaphors` | The document edited for clarity, and checked for changed claims |
| paper | `/specimen write a preprint about <path>` | LaTeX source and PDF, with a verified literature scan |

Briefs, maps, and papers are written to `<project>/.specimen/`, which is excluded from the
project's git through `.git/info/exclude`.

## Install

```bash
git clone https://github.com/takku1/Specimen.git
mkdir -p ~/.claude/skills
cp -r Specimen/skills/specimen ~/.claude/skills/
```

## Layout

```
skills/specimen/           the skill; this folder is all that gets installed
  SKILL.md                 modes, rules, and steps
  references/              detail, loaded when a step needs it
    core-statement.md      find and test the one-sentence core
    reasoning-check.md     scientific method and logic
    concepts.md            27 further concepts, chosen by type of claim
    evidence-status-discipline.md   what each kind of evidence supports
    distill.md             find what a large project depends on
    plain-prose.md         remove filler without changing claims
    literature-scan.md     find and verify citations
    section-template.md    paper sections
    latex-scaffold.md      paper layout and build
  scripts/
    prose_check.py         list filler; compare two versions for changed claims
    arxiv_lookup.py        verify arXiv citations
tests/                     unit tests, example edits, and agent scenarios
docs/                      status and design research
```

The scripts need Python 3 and no other packages. Run the tests with:

```bash
python -m unittest discover -s tests
```

`tests/agent-scenarios.json` lists expected behaviour for testing the skill with an agent.
Those scenarios have not been run yet.

## License

MIT.
