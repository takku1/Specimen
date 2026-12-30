#!/usr/bin/env python3
"""Find filler in a draft, and check that an edit did not change its claims.

  python prose_check.py lint FILE_OR_DIR [...] [--allow robust,landscape]
  python prose_check.py compare BEFORE AFTER

lint     Lists candidate filler with line numbers. A hit is a prompt to look, not
         an error: technical uses ("robust regression") are fine. Exits 0.
compare  Checks numbers, citations, hedges, negations, scope limits and claim
         strength between two versions. Exits 1 if anything needs review.

Reads .md, .tex and .txt (directories are searched recursively). Code, math,
comments and direct quotations are skipped by lint. Standard library only.

compare works on surface text. It cannot see a number moved to the wrong claim,
a changed cause, or a reworded limit. A clean result does not replace rereading.
"""
import argparse
import re
import sys
from pathlib import Path

SUFFIXES = {".md", ".tex", ".txt"}

# (category, what to do about it, pattern). Spaces match any whitespace run.
LINT = [
    ("significance", "state the effect or cut",
     r"pivotal|crucial(?:ly)?|vital role|key role|testament to|paradigm shift|"
     r"game.chang\w+|groundbreaking|revolutioni[sz]\w+|transformative|"
     r"underscor(?:e|es|ed|ing)|paves? the way|ever.evolving|rapidly evolving|"
     r"now more than ever"),
    ("self-praise", "give the measurement or property, or cut",
     r"cutting.edge|state.of.the.art|seamless(?:ly)?|powerful|robust(?:ly|ness)?|"
     r"comprehensive(?:ly)?|elegant(?:ly)?|world.class|best.in.class|"
     r"next.generation|effortless(?:ly)?|novel|innovative|holistic(?:ally)?"),
    ("metaphor", "say literally what happens",
     r"tapestry|landscape|journey|north star|backbone|beating heart|"
     r"heart of (?:the|this|our)|in (?:its|our|their) DNA|bedrock|cornerstone|"
     r"building blocks?|bridg(?:e|es|ing) the gap|unlock(?:s|ed|ing)?|"
     r"unleash\w*|supercharg\w*|deep dive|through the lens|double.edged sword|"
     r"tip of the iceberg|holy grail|silver bullet|secret sauce|plumbing|"
     r"first.class citizen|load.bearing"),
    ("staging", "delete and start with the point",
     r"it is (?:worth|important) (?:noting|to note)(?: that)?|it should be noted|"
     r"it's worth noting|at its core|at the end of the day|what (?:really|truly) matters|"
     r"the key insight is|here's the thing|in today's|in the realm of|"
     r"when it comes to|needless to say|let's dive"),
    ("contrast", "keep only if both halves inform the reader",
     r"not (?:just|only|merely|simply) [^.;:\n]{1,80}?\bbut\b|"
     r"(?:is|are|was|were)(?:n't| not) (?:just|merely|simply|about) [^.;\n]{1,80}[.;,\u2014] ?"
     r"(?:it|they|this)(?:'s|'re| is| are)"),
    ("vague source", "name and cite the source, or cut",
     r"experts (?:say|agree|believe)|studies (?:show|have shown)|"
     r"research (?:shows|suggests)|it is (?:widely|generally|well) "
     r"(?:known|accepted|recognized|believed)|many (?:believe|argue)"),
    ("tacked-on -ing", "cut, or make it a claim with support",
     r", (?:thereby |thus )?(?:highlighting|underscoring|emphasi[sz]ing|showcasing|"
     r"reflecting|demonstrating|illustrating|fostering|solidifying|cementing)"),
    ("indirect verb", "use is, has, or the plain verb",
     r"serves? as|stands? as|acts? as a testament|boasts?|leverag(?:e|es|ed|ing)|"
     r"utili[sz](?:e|es|ed|ing)|facilitat(?:e|es|ed|ing)|delv(?:e|es|ed|ing)|"
     r"showcas(?:e|es|ed|ing)"),
    ("stacked hedge", "keep one hedge at the same strength",
     r"(?:could|may|might|can) (?:potentially|possibly|perhaps|arguably)|"
     r"(?:suggests?|appears?|seems?) (?:that )?(?:\w+ ){0,3}(?:may|might|could) "
     r"(?:potentially|possibly)"),
    ("absolute claim", "check it holds in every case, or narrow it",
     r"always|guarantee[sd]?|prov(?:es|ed|en)|ensur(?:es|ed)|in all cases|"
     r"optimal(?:ly)?|impossible|completely|undoubtedly"),
    ("intensifier", "cut, or give the number",
     r"very|extremely|incredibly|truly|remarkably|dramatically|vastly|"
     r"fundamentally|profoundly"),
]

GUARDS = {
    "hedge": r"may|might|could|can|suggests?|suggested|appears?|appeared|seems?|"
             r"likely|unlikely|possibly|potentially|perhaps|probably|approximately|"
             r"about|roughly|estimated?|preliminary|tentative(?:ly)?|we (?:believe|expect)|"
             r"consistent with|indicates?|plausibl[ey]",
    "negation": r"(?:not|\w+n't)(?! (?:just|only|merely|simply))|no|never|none|neither|nor|without|cannot|fail(?:s|ed)? to|"
                r"lacks?|absent|untested|unmeasured|unknown|unverified",
    "scope limit": r"only|except|unless|limited to|at least|at most|up to|"
                   r"in (?:this|our|one|the tested|the measured) \w+|under (?:these|this|the)|"
                   r"in some|some|most|associated with|correlat\w+",
}
STRONG = (r"prov(?:e|es|ed|en)|demonstrat(?:e|es|ed)|establish(?:es|ed)?|guarantee[sd]?|"
          r"ensur(?:e|es|ed)|confirm(?:s|ed)?|always|all|every|clearly|significant(?:ly)?|"
          r"caus(?:e|es|ed)|eliminat(?:e|es|ed)|the first|outperform(?:s|ed)?")


def rx(pattern):
    pattern = pattern.replace(" ", r"\s+").replace(r"[^.;:\n]", r"[^.;:]") \
                     .replace(r"[^.;\n]", r"[^.;]")
    return re.compile(r"(?<![\w-])(?:" + pattern + r")(?![\w-])", re.I) \
        if not pattern.startswith(",") else re.compile(pattern + r"(?!\w)", re.I)


LINT_RX = [(c, fix, rx(p)) for c, fix, p in LINT]
GUARD_RX = {k: rx(p) for k, p in GUARDS.items()}
STRONG_RX = rx(STRONG)


def blank(text, pattern, flags=0):
    """Replace matches with spaces, keeping newlines so line numbers hold."""
    return re.sub(pattern, lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=flags)


def strip_comments(text, tex):
    if tex:
        return blank(text, r"(?<!\\)%[^\n]*")
    return blank(text, r"<!--.*?-->", re.S)


def prose_only(text, tex, keep_quotes=False):
    text = strip_comments(text.replace("\u2019", "'"), tex)
    if tex:
        envs = (r"verbatim|lstlisting|minted|equation\*?|align\*?|algorithmic|"
                r"tikzpicture|thebibliography")
        text = blank(text, r"\\begin\{(" + envs + r")\}.*?\\end\{\1\}", re.S)
        text = blank(text, r"(?<!\\)\$[^$]*(?<!\\)\$")
        text = blank(text, r"\\(?:cite\w*|ref|eqref|autoref|label|url|texttt|input|"
                           r"include|bibliography\w*|usepackage|documentclass)\*?"
                           r"(?:\[[^\]]*\])*\{[^}]*\}")
        text = blank(text, r"\\[A-Za-z]+\*?")
    else:
        text = blank(text, r"\A---\n.*?\n---\n", re.S)
        text = blank(text, r"^(`{3,}|~{3,}).*?^\1[^\n]*$", re.S | re.M)
        text = blank(text, r"`[^`\n]+`")
        text = blank(text, r"(?<=\])\([^)\s]*\)")
        text = blank(text, r"https?://\S+")
    if not keep_quotes:
        text = blank(text, r"\"(?:[^\"\n]|\n(?!\s*\n)){1,300}\"|\u201c[^\u201d]{1,600}\u201d|"
                           r"``(?:(?!'').){1,600}''", re.S)
    return text


def files_in(path):
    p = Path(path)
    if p.is_dir():
        found = sorted(f for f in p.rglob("*")
                       if f.suffix.lower() in SUFFIXES and f.is_file()
                       and ".git" not in f.parts)
    elif p.is_file():
        found = [p]
    else:
        found = []
    if not found:
        sys.exit(f"error: no .md, .tex or .txt file at {path}")
    return found


def read(path):
    return path.read_text(encoding="utf-8-sig")


def lint_text(text, tex=False, allow=()):
    """Return (line, category, matched text, advice), in line order."""
    prose = prose_only(text, tex)
    allowed = {a.strip().lower() for a in allow if a.strip()}
    hits = []
    for category, advice, regex in LINT_RX:
        for m in regex.finditer(prose):
            found = " ".join(m.group().split())
            if found.lower() not in allowed:
                hits.append((prose.count("\n", 0, m.start()) + 1, category, found, advice))
    return sorted(hits)


def load(path):
    """Read a file or directory as (all text without comments, prose sentences)."""
    raw, sentences = [], []
    for f in files_in(path):
        text, tex = read(f), f.suffix.lower() == ".tex"
        raw.append(strip_comments(text, tex))
        sentences += split_sentences(prose_only(text, tex, keep_quotes=True))
    return "\n".join(raw), sentences


def split_sentences(prose):
    out = []
    for block in re.split(r"\n\s*\n|\n(?=\s*(?:[-*+]|\d+[.)]|#+|\|)\s)", prose):
        block = " ".join(block.split())
        out += [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\[(\"*])", block)
                if re.search(r"[A-Za-z]{2}", s)]
    return out


def numbers(raw):
    raw = re.sub(r"^\s*\d+[.)]\s", " ", raw, flags=re.M)      # list markers
    raw = raw.replace(r"\%", "%")
    found = re.findall(r"(?<![\w.])\d+(?:,\d{3})*(?:\.\d+)?(?:\s?%)?", raw)
    return {re.sub(r"[,\s]", "", n) for n in found}


def citations(raw):
    keys = set()
    for group in re.findall(r"\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]*)\}", raw):
        keys |= {k.strip() for k in group.split(",") if k.strip()}
    entry_types = (r"(?:article|book|incollection|inproceedings|misc|online|phdthesis|"
                   r"software|techreport|unpublished)\b")
    keys |= set(re.findall(r"(?<![\w.])@(?!" + entry_types + r")([A-Za-z][\w:-]+)", raw))
    keys |= {u.rstrip(".,;") for u in re.findall(r"https?://[^\s)>\]}\"]+", raw)}
    return keys


def words(sentence):
    return {w for w in re.findall(r"[a-z0-9]+", sentence.lower()) if len(w) > 3}


def best_match(sentence, candidates):
    """Most similar candidate by shared words, or None if nothing is close."""
    a, best, score = words(sentence), None, 0.0
    for text, b in candidates:
        if a and b:
            s = len(a & b) / min(len(a), len(b)) * (0.5 + 0.5 * len(a & b) / len(a | b))
            if s > score:
                best, score = text, s
    return best if score >= 0.3 else None


def compare(before, after):
    """before and after are (raw, sentences). Return a list of finding strings."""
    (raw_a, sent_a), (raw_b, sent_b) = before, after
    out = []
    for name, get in (("number", numbers), ("citation", citations)):
        a, b = get(raw_a), get(raw_b)
        out += [f"{name} removed: {x}" for x in sorted(a - b)]
        out += [f"{name} added: {x}" for x in sorted(b - a)]
    same = set(sent_a) & set(sent_b)
    pool_a = [(s, words(s)) for s in sent_a]
    pool_b = [(s, words(s)) for s in sent_b]
    for s in sent_a:
        kinds = [k for k, r in GUARD_RX.items() if r.search(s)]
        if s in same or not kinds:
            continue
        match = best_match(s, pool_b)
        if match is None:
            out.append(f"qualified sentence has no counterpart ({', '.join(kinds)})\n"
                       f"    before: {s}")
            continue
        lost = [k for k in kinds if not GUARD_RX[k].search(match)]
        if lost:
            out.append(f"{', '.join(lost)} lost\n    before: {s}\n    after:  {match}")
    for s in sent_b:
        strong = {m.group().lower() for m in STRONG_RX.finditer(s)}
        if s in same or not strong:
            continue
        match = best_match(s, pool_a)
        old = {m.group().lower() for m in STRONG_RX.finditer(match or "")}
        if strong - old:
            out.append(f"stronger wording: {', '.join(sorted(strong - old))}\n"
                       f"    before: {match or '(no counterpart)'}\n    after:  {s}")
    return out


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    lint_p = sub.add_parser("lint", help="list candidate filler")
    lint_p.add_argument("paths", nargs="+")
    lint_p.add_argument("--allow", default="", help="comma-separated terms to ignore")
    cmp_p = sub.add_parser("compare", help="check that an edit kept the claims")
    cmp_p.add_argument("before")
    cmp_p.add_argument("after")
    args = p.parse_args(argv)

    if args.command == "lint":
        total = 0
        for path in args.paths:
            for f in files_in(path):
                for line, category, found, advice in lint_text(
                        read(f), f.suffix.lower() == ".tex", args.allow.split(",")):
                    print(f"{f}:{line}: {category}: \"{found}\" ({advice})")
                    total += 1
        print(f"{total} candidate(s). Judge each in context.")
        return 0

    findings = compare(load(args.before), load(args.after))
    for finding in findings:
        print(f"REVIEW {finding}")
    print(f"{len(findings)} finding(s). Restore each one or confirm it was intended."
          if findings else "No surface changes to claims found. Reread the core claims anyway.")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
