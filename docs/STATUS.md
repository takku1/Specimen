# Status

**Last Updated:** 2026-12-29

**Current Phase:** Feature-complete, before agent evaluation. The scripts are tested. The
skill's instructions have not yet been run against real projects in their new form.

**Active Focus:** Run `tests/agent-scenarios.json` with and without the skill, then one distill
run on a large project, and correct what fails.

## Architecture Summary

The installable skill is `skills/specimen/`. Its `SKILL.md` selects one of four modes (core,
distill, clean, paper) that share the first three steps. Detail is in `references/`, loaded
when a step needs it. Two scripts check edits for changed claims and verify arXiv citations.
Output goes to `.specimen/` in the target project.

## Key Decisions

- 2026-12-29: Scope widened from preprints to finding a project's core. A paper is one output.
- 2026-12-29: Edits are checked by script, because prompting for accuracy alone is unreliable.
  Evidence: `docs/current/improvement-research.md`.
- 2026-12-29: Concepts are chosen by type of claim. The full catalogue is never run.
- 2026-12-29: One central contribution per paper, replacing the earlier three.
- 2026-12-29: The skill moved to `skills/specimen/`, so tests and docs are not installed.

## Deprecated/Legacy

- The paper-only pipeline and the "three contributions" introduction.
- `SKILL.md` at the repo root. Copies installed from the root should be replaced.
