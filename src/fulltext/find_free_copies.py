#!/usr/bin/env python3
"""
Find a legal free copy for each paper in fulltext_missing.csv, using OpenAlex.

    python src/fulltext/find_free_copies.py --missing data/interim/fulltext/fulltext_missing.csv

Only DOIs are sent. Nothing is downloaded: it writes free_copies.csv next to the list (record_id,
url, version, host), and collect_pdfs.py turns those into links. A direct PDF is preferred over a
web page, then the published version over an accepted manuscript, then that over a submitted one.
Numbers can differ between versions, so note the version when a manuscript is used.
"""
import argparse
import csv
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

FIELDS = ["record_id", "url", "version", "host"]
VERSIONS = ["publishedVersion", "acceptedVersion", "submittedVersion"]


def best_copy(work):
    copies = [c for c in work["locations"] if c["is_oa"] and (c["pdf_url"] or c["landing_page_url"])]
    copies.sort(key=lambda c: (not c["pdf_url"], VERSIONS.index(c["version"])
                               if c["version"] in VERSIONS else len(VERSIONS)))
    return copies[0] if copies else None


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--missing", default="data/interim/fulltext/fulltext_missing.csv")
    args = ap.parse_args()
    with open(args.missing, encoding="utf-8-sig", newline="") as f:
        papers = [p for p in csv.DictReader(f) if p["doi"]]
    out = Path(args.missing).with_name("free_copies.csv")
    rows = {}
    if out.exists():
        with open(out, encoding="utf-8-sig", newline="") as f:
            rows = {r["record_id"]: r for r in csv.DictReader(f)}

    for p in papers:
        url = "https://api.openalex.org/works/doi:" + urllib.parse.quote(p["doi"], safe="/")
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "doi-lookup/1.0"})
            with urllib.request.urlopen(request, timeout=30) as response:
                copy = best_copy(json.load(response))
        except OSError as err:
            print(f"  {p['record_id']}: lookup failed ({err})")
            continue
        if copy:
            rows[p["record_id"]] = {
                "record_id": p["record_id"], "url": copy["pdf_url"] or copy["landing_page_url"],
                "version": copy["version"] or "",
                "host": (copy["source"] or {}).get("display_name", "")}
        else:
            rows.pop(p["record_id"], None)
        time.sleep(0.2)
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows.values())
    found = sum(p["record_id"] in rows for p in papers)
    print(f"free copy listed for {found} of {len(papers)} missing papers with a DOI")


if __name__ == "__main__":
    main()
