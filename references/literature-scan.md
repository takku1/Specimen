# Literature scan

Goal: ground the Related Work / Comparison section in real, verified citations before
drafting it, and catch the case where the target project's core idea already has a
close published precedent it should acknowledge rather than accidentally look
unaware of.

## Use the arXiv skill/API, not a generic web search, for paper metadata

Generic full-text relevance search against arXiv's giant corpus is noisy for
multi-word phrases (a query like `"spec-driven development LLM agent"` will surface
mostly-unrelated results ranked by crude term overlap). Two more reliable patterns:

1. **If you already know or can guess candidate paper titles** (from training
   knowledge or a first broad search), look each up precisely with a title-field
   query and verify the exact arXiv ID before citing it:

   ```bash
   curl -s "https://export.arxiv.org/api/query?search_query=ti:%22Exact+Title+Words%22&max_results=3"
   ```

   Disambiguate common/short titles (e.g. "Reflexion" alone matches unrelated physics
   papers) by adding an `abs:` term for a distinctive phrase from the real abstract:

   ```
   search_query=ti:%22Reflexion%22+AND+abs:%22language+agents%22
   ```

2. **Batch-fetch full metadata** (authors, year, primary category) for a confirmed
   list of IDs in one call, rather than one request per paper:

   ```bash
   curl -s "https://export.arxiv.org/api/query?id_list=2308.00352,2303.17651,2307.07924"
   ```

Never cite a paper from memory alone without verifying the arXiv ID and title against
a live API response — model recall of exact IDs/titles is unreliable enough to be
worth the extra round-trip.

## Many real, important papers are not on arXiv at all

Systems/PL venues (PLDI, OSDI, ASPLOS, POPL, ...) frequently have no arXiv preprint —
`arxiv_lookup.py`/the API will legitimately return "No results" for a paper that
exists and is exactly the one you want (hit this for Halide/PLDI'13, Herbie/PLDI'15,
TVM/OSDI'18, and FPBench/NSV'16 in one run — 4 of 7 target citations had no arXiv
entry). Zero arXiv hits is not evidence the paper doesn't exist or that your title
guess is wrong; fall back to a general web search for `"<exact title>" DOI` or
`"<exact title>" ACM/USENIX/Springer`, which reliably surfaces the venue, DOI (or a
proceedings URL/page range when no DOI exists, e.g. some USENIX proceedings), and
full author list from the publisher's own page or a citation aggregator. Use a plain
`@inproceedings`/`@techreport` BibTeX entry with that DOI instead of forcing an
`@article{...archivePrefix={arXiv}...}` entry that doesn't apply.

## Windows path gotcha (hit this once already)

If running in a Windows environment where Bash is Git Bash/MSYS but a plain
`python3` on PATH is the **native Windows** interpreter (not an MSYS build): a POSIX
path like `/c/Users/.../file.xml` written by `curl -o` is real and readable by
`curl`/`bash`, but **native Windows Python cannot open that path form** — it needs
`C:/Users/...` (forward slashes are fine) or `C:\Users\...`. Symptom: `curl` reports
success and the file demonstrably exists on disk, but the following `python3 -c` call
raises `FileNotFoundError` on the exact same path. Fix: build the shared temp-file
path once as a Windows-style string (`C:/Users/...`) and use that same string for both
the `curl -o` and the `python3` calls, rather than a Bash-style `/c/...` path.

## What to search for

- The project's own core mechanism, by name, plus 2-4 adjacent/competing approaches
  you can name from general knowledge of the space (multi-agent frameworks, spec/contract-driven
  tools, verification-gate designs, repair-memory systems — adapt to the actual
  domain).
- For each related system found, note precisely what it does and does not share with
  the target project's approach — the Related Work section should distinguish, not
  just list. "To our knowledge, no work combines X, Y, and Z under one policy" is a
  strong, checkable claim; a listing of vaguely-related titles is not.

## Semantic Scholar for citation context (optional)

Once you have arXiv IDs, Semantic Scholar's free API gives citation counts and
influential-citation counts without an API key (1 req/sec):

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2308.00352?fields=title,citationCount,influentialCitationCount"
```

Useful for judging whether a cited system is a well-established reference point or a
very recent, less-vetted one — mention that distinction in the text if it's material
to the comparison, rather than presenting all citations as equally weighted.
