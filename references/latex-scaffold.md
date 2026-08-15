# LaTeX scaffold and toolchain

## Toolchain: Tectonic, not a full TeX Live/MiKTeX install

Use [Tectonic](https://tectonic-typesetting.github.io/) — a single self-contained,
MIT-licensed binary that fetches only the packages a document actually uses, instead
of a multi-GB TeX Live/MiKTeX install. It is not reliably available via `winget`
(package search returns nothing as of this writing); install it by downloading the
platform release directly from GitHub:

```bash
curl -s https://api.github.com/repos/tectonic-typesetting/tectonic/releases/latest \
  | grep browser_download_url   # find the right platform asset, e.g. *-pc-windows-msvc.zip
```

On Windows: download the `x86_64-pc-windows-msvc.zip` asset, extract `tectonic.exe`
into a stable local tools directory (e.g. `~/tools/tectonic/`), and add that directory
to the user `PATH` (`[Environment]::SetEnvironmentVariable('Path', ..., 'User')` in
PowerShell) so future sessions can just call `tectonic`.

Build with:

```bash
tectonic main.tex
```

Tectonic runs BibTeX automatically when it sees `\bibliography{...}`, so a plain
`natbib` + `plainnat` bibliography style works without a separate `biber`/`bibtex`
invocation.

## Folder layout

```
<target-project>/
  .git/                      # the target project's own repo — untouched
  .specimen/                  # this skill's output, hidden like .git/ or .recurspec/
    paper/
      main.tex
      sections/
        01-intro.tex
        02-related-work.tex
        ...
      refs.bib
      figures/        # only if you have raster/vector assets beyond inline tikz
    README.md          # build instructions + Overleaf/arXiv handoff notes
    .git/               # init locally inside .specimen/ itself; do not push to a
                        # remote without being asked. This nested repo is safe:
                        # the outer project's git never sees it once excluded below.
```

`.specimen/` lives **inside** the target project's root, not as a sibling folder next
to it — see `SKILL.md`'s scaffold step. Immediately after creating it, exclude it from
the target project's own git so it never shows up as untracked noise or gets swept
into that project's commits:

```bash
echo ".specimen/" >> .git/info/exclude
```

Use `.git/info/exclude`, **not** the project's tracked `.gitignore` — this keeps the
exclusion local to this machine/session and never touches a file the project's actual
maintainers didn't ask changed. If the user later decides they *want* `.specimen/`
tracked and shared (e.g. to publish the paper source alongside the code), that is
their call to make explicitly, not this skill's default.

## Self-contained preamble (no third-party `arxiv.sty`)

Avoid pulling in an unofficial arXiv-style package as a dependency/trust surface.
A plain `article` preamble reads cleanly on arXiv and in Overleaf:

```latex
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs}
\usepackage{enumitem}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,fit,backgrounds}
\usepackage{algorithm}
\usepackage{algpseudocode}
\usepackage[colorlinks=true,linkcolor=blue!50!black,citecolor=blue!50!black,urlcolor=blue!50!black]{hyperref}
\usepackage{natbib}
\usepackage{microtype}       % fixes most overfull-hbox warnings cheaply
\emergencystretch=2.5em      % fixes the rest without visible ugliness
```

`\input{sections/NN-name}` each section file from `main.tex`; end with
`\bibliographystyle{plainnat}` + `\bibliography{refs}`.

## Known gotchas (hit these once already, don't rediscover them)

- **Unicode box-drawing characters (`├── └── │`) inside `verbatim`/monospace blocks
  will fail to render** in the default Latin Modern fonts Tectonic pulls in
  (`Missing character` warnings, glyphs silently dropped from the PDF). Replace tree
  diagrams with plain ASCII (`|--`, `` `-- ``, `|`) before compiling — this renders
  correctly everywhere, including under Overleaf's default (non-Unicode-aware)
  compiler.
- **A `tikzpicture` wider than `\textwidth` produces a large "Overfull \hbox" warning**
  and can visually spill past the page margin. Wrap it in
  `\resizebox{\textwidth}{!}{...}` rather than manually tuning node distances —
  robust to later edits and to being pasted into a different template with a
  different text width.
- **Long inline `\texttt{...}` filenames/paths cause smaller overfull-hbox warnings**
  in justified body text. `microtype` + `\emergencystretch` (above) fixes essentially
  all of these without visible rewrapping artifacts; don't hand-edit line breaks to
  chase individual warnings.
- Author names/affiliations: never guess or fabricate them. Leave a clearly marked
  placeholder (`Author Name$^1$ \and Collaborator Name$^2$`) with a `% TODO(author):`
  comment, and say so explicitly in the handoff README.

## Verifying the build

After compiling, grep the Tectonic log for `undefined`, `error`, and
`could not represent` — a clean draft has none of these. `Underfull`/minor `Overfull`
warnings on ordinary body paragraphs are normal even in published papers and are not
worth chasing individually once `microtype` is in place.

## Handoff to Overleaf / arXiv

This skill cannot accept an Overleaf collaborator invite or hold a persistent
email/identity across sessions — say this plainly in the output README rather than
implying it will happen. Two realistic paths for the human:

1. **Paste/upload**: create a new Overleaf project, upload `main.tex` + `sections/` +
   `refs.bib` + `figures/` (zip, or paste file-by-file).
2. **Git sync**: if the Overleaf plan supports Git/GitHub sync (Overleaf's paid tiers
   do), push this folder's git repo to GitHub and point Overleaf at it — then further
   edits in this repo can be pulled into Overleaf without re-uploading.

For direct arXiv submission, arXiv accepts the same `.tex`/`.bib`/figure source
directly; no Overleaf step is required.
