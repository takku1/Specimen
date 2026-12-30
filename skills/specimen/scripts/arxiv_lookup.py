#!/usr/bin/env python3
"""Look up arXiv papers by title or ID and print their metadata and a citation key.

Standard library only. Uses defusedxml if it is installed.

Usage:
  python arxiv_lookup.py --title "Reflexion" --abs "language agents"
  python arxiv_lookup.py --ids 2308.00352,2303.17651
"""
import argparse
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    import defusedxml.ElementTree as ET  # guards against XXE/billion-laughs
except ImportError:
    import xml.etree.ElementTree as ET  # fallback: fine here only because the
    # endpoint is a hardcoded, HTTPS, well-known API (export.arxiv.org), never a
    # user-supplied URL. Prefer `pip install defusedxml` if running this often.

NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
API = "https://export.arxiv.org/api/query"


def get(url, waits=(5, 15)):
    """Fetch a URL, retrying when arXiv is rate limiting (429) or busy (503)."""
    for wait in (*waits, None):
        try:
            with urllib.request.urlopen(url, timeout=20) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or wait is None:
                sys.exit(f"error: arXiv returned HTTP {e.code}. The lookup did not run; "
                         "this does not mean the paper is missing.")
            time.sleep(wait)
        except OSError as e:
            sys.exit(f"error: could not reach arXiv ({e}). The lookup did not run.")


def fetch(query, max_results=3):
    return get(f"{API}?search_query={query}&max_results={max_results}")


def fetch_ids(ids):
    return get(f"{API}?id_list={ids}")


def print_entries(xml_bytes):
    root = ET.fromstring(xml_bytes)
    entries = root.findall("a:entry", NS)
    if not entries:
        print("No results.")
        return
    for e in entries:
        title = e.find("a:title", NS).text.strip().replace("\n", " ")
        arxiv_id = e.find("a:id", NS).text.strip().split("/abs/")[-1]
        published = e.find("a:published", NS).text[:4]
        authors = [a.find("a:name", NS).text for a in e.findall("a:author", NS)]
        cat = e.find("arxiv:primary_category", NS)
        primary = cat.get("term") if cat is not None else "category unknown"
        bare_id = arxiv_id.split("v")[0]
        print(f"[{arxiv_id}] {title} ({published}) - {primary}")
        print(f"  Authors: {', '.join(authors)}")
        print(f"  PDF: https://arxiv.org/pdf/{bare_id}")
        last_name = authors[0].split()[-1] if authors else "anon"
        print(f"  BibTeX key suggestion: {last_name}{published}{bare_id.replace('.', '')}")
        print()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--title", help="exact/near-exact title phrase")
    p.add_argument("--abs", help="disambiguating phrase expected in the abstract")
    p.add_argument("--ids", help="comma-separated arXiv IDs for a batch metadata fetch")
    p.add_argument("--max", type=int, default=3)
    args = p.parse_args()

    if args.ids:
        print_entries(fetch_ids(args.ids))
        return

    if not args.title:
        p.error("provide --title or --ids")

    q = f'ti:"{args.title}"'
    if args.abs:
        q += f' AND abs:"{args.abs}"'
    query = urllib.parse.quote(q, safe="")
    print_entries(fetch(query, args.max))


if __name__ == "__main__":
    sys.exit(main())
