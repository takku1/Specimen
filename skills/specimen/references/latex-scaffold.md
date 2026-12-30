# LaTeX layout and build

## Folder layout

```
<target-project>/.specimen/
  CORE.md
  README.md             # build and handoff notes
  paper/
    main.tex
    sections/01-intro.tex, 02-related-work.tex, ...
    refs.bib
    figures/            # only for images; draw diagrams in tikz
```

`.specimen/` may have its own git repository, which the project's git does not see once
`.specimen/` is excluded (see `SKILL.md`). Do not push it to a remote unless asked. If the
user wants the paper tracked with the project, that is their decision.

## Build with Tectonic

[Tectonic](https://tectonic-typesetting.github.io/) is a single MIT-licensed binary that
downloads only the packages a document uses. Use an installed TeX distribution if the user
already has one. Otherwise ask before installing Tectonic, then get the release for the
platform from GitHub:

```bash
curl -s https://api.github.com/repos/tectonic-typesetting/tectonic/releases/latest \
  | grep browser_download_url
```

On Windows, take the `x86_64-pc-windows-msvc.zip` asset, extract `tectonic.exe` to a stable
folder such as `~/tools/tectonic/`, and add that folder to the user `PATH`.

```bash
tectonic main.tex
```

Tectonic runs BibTeX itself, so `natbib` with `plainnat` needs no separate step.

## Preamble

Plain `article` works on arXiv and Overleaf without a third-party style file:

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
\usepackage{microtype}       % reduces overfull lines
\emergencystretch=2.5em      % handles most of the rest
```

Use `\input{sections/NN-name}` for each section, then `\bibliographystyle{plainnat}` and
`\bibliography{refs}`.

## Known problems

- **Box-drawing characters** (`├──`, `└──`, `│`) in `verbatim` are dropped from the PDF
  with a `Missing character` warning. Use ASCII: `|--`, `` `-- ``, `|`.
- **A `tikzpicture` wider than the text** can run into the margin. Wrap it in
  `\resizebox{\textwidth}{!}{...}`.
- **Long `\texttt{...}` paths** cause overfull lines. `microtype` and `\emergencystretch`
  fix nearly all of them. Do not adjust line breaks by hand.

## Check the build

Search the log for `undefined`, `error`, `Missing character`, and `could not represent`. A
clean draft has none. `Underfull` and small `Overfull` warnings in body text are normal.

## Hand off

Put the options that apply in `.specimen/README.md`:

- **Overleaf, by upload.** Create a project and upload `main.tex`, `sections/`, `refs.bib`,
  and `figures/`.
- **Overleaf, by Git.** On plans with Git or GitHub sync, push the paper repository and
  connect Overleaf to it.
- **arXiv.** Submit the same source and figures directly.
