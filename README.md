# specimen

A Claude Code / Claude skill: turn any project into an honest, evidence-gated
preprint. Literature scan, LaTeX scaffold, worked usage demo, and — the part most
tools skip — a claims section that never says more than the project's own evidence
supports.

The real documentation is [`SKILL.md`](./SKILL.md), which is what the agent actually
loads and follows. Start there. `references/` holds the four things `SKILL.md` defers
to: the evidence-status discipline that's the actual point of the tool, how to run a
verified literature scan, the LaTeX/Tectonic scaffold and its known gotchas, and the
section-arc template. `scripts/arxiv_lookup.py` is a small, dependency-free helper for
verifying arXiv citations without the path-translation gotcha documented in
`references/literature-scan.md`.

## Install

Copy (or symlink) this folder into your Claude Code skills directory:

```bash
cp -r specimen ~/.claude/skills/specimen
```

## Use

Point it at any project:

```
/specimen write a preprint about <path-to-project>
```

Output lands at `<project>/.specimen/` — hidden, alongside `.git/`, inside the target
project itself, excluded from that project's own git via `.git/info/exclude` rather
than a tracked `.gitignore`.

## License

MIT.
