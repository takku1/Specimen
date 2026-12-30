# Literature scan

Goal: cite real, verified work, and find any close precedent for the project's core idea so
that the paper acknowledges it.

## What to search for

- The core mechanism by name, and two to four competing or adjacent approaches.
- For each related system, what it does and does not share with this project. Related Work
  should state differences, not list titles.
- Any claim of newness must be narrow and checkable: "To our knowledge, no work combines X,
  Y, and Z under one policy." Record which searches support it.

## Verify every citation

Do not cite from memory. Models misremember titles and IDs. Look up each paper, and check
the title, authors, and year against the response.

```bash
python3 <skill-dir>/scripts/arxiv_lookup.py --title "Reflexion" --abs "language agents"
python3 <skill-dir>/scripts/arxiv_lookup.py --ids 2308.00352,2303.17651
```

- Broad phrase searches on arXiv return mostly unrelated papers. Find candidate titles by
  web search, then look each one up by title.
- For a short or common title, add `--abs` with a distinctive phrase from the abstract.
- Fetch several known IDs in one call. arXiv limits request rates. The script retries, and
  an error message means the lookup did not run, not that the paper is missing.

## Papers that are not on arXiv

"No results" does not show that a paper does not exist. Many systems and programming
language papers have no arXiv version. In one run, 4 of 7 target citations had none: Halide
(PLDI 2013), Herbie (PLDI 2015), TVM (OSDI 2018), and FPBench (NSV 2016).

Search the web for the exact title with "DOI", "ACM", "USENIX", or "Springer". Take the
venue, DOI, and authors from the publisher's page. Some USENIX proceedings have no DOI, so
use the URL and page range. Cite with `@inproceedings` or `@techreport`, not an arXiv entry.

## Citation counts (optional)

Semantic Scholar gives citation counts without an API key, at 1 request per second:

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2308.00352?fields=title,citationCount,influentialCitationCount"
```

Use this to tell established work from recent work that few have examined. Mention the
difference where it affects the comparison.
