# Worked example (clean mode)

CacheFlow is fictional. The tests run `prose_check.py` on these files.

- `before.md`: the draft.
- `after.md`: a correct edit. The filler is gone, and the sample, hedge, and untested
  feature remain. `compare before.md after.md` reports nothing.
- `overclaimed.md`: a shorter edit that reads well and is wrong. It drops the five runs, the
  hedge, and the untested feature, and adds "ensures" and "all". `compare` reports these.

Reasoning finding to give the user: the draft does not say whether the 12 s builds started
with a filled cache. If they did, the result describes repeat builds, not first builds.
