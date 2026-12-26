#!/usr/bin/env python3
"""
Look up DOIs for the papers in fulltext_list.csv that have none, by title in Crossref, then OpenAlex.

    python src/fulltext/find_missing_dois.py --list data/interim/fulltext/fulltext_list.csv

Only titles are sent. Writes doi_additions.csv next to the list. A DOI is accepted when the title
nearly matches, the year is within one, and the first author's surname matches. A near-identical
title that fails the year or author test is written with accepted = "check": look at it and change
it to "yes" or "no". Then run build_fulltext_list.py --rebuild to fill in the accepted DOIs.

Crossref turns requests away when it is busy. Those papers get accepted = "search failed". Running
the script again retries only them and leaves every other row, and your edits, as they are.
"""
import argparse
import csv
import json
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

FIELDS = ["record_id", "accepted", "doi", "source", "title_match", "title", "found_title", "year",
          "found_year", "authors", "found_author", "found_journal"]


def norm(text):
    """Letters and digits only, without HTML tags or accents, for comparing titles and names."""
    text = re.sub(r"<[^>]+>", "", text or "")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", text.lower())


def get(url):
    """Fetch a web address and return its JSON."""
    request = urllib.request.Request(url, headers={"User-Agent": "doi-lookup/1.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def crossref(title):
    """Yield Crossref's five best hits for a title, with and without the subtitle."""
    query = urllib.parse.urlencode({"query.bibliographic": title, "rows": 5})
    for w in get(f"https://api.crossref.org/works?{query}")["message"]["items"]:
        year = (w.get("issued", {}).get("date-parts") or [[None]])[0][0]
        name = " ".join(w.get("title", []) + w.get("subtitle", []))
        for candidate in {" ".join(w.get("title", [])), name}:
            yield {"doi": w["DOI"], "found_title": candidate, "found_year": year,
                   "found_author": (w.get("author") or [{}])[0].get("family", ""),
                   "found_journal": " ".join(w.get("container-title", [])[:1])}


def openalex(title):
    """Yield those of OpenAlex's five best hits for a title that have a DOI."""
    query = urllib.parse.urlencode({"search": re.sub(r"[^\w\s-]", " ", title), "per-page": 5})
    for w in get(f"https://api.openalex.org/works?{query}")["results"]:
        if not w.get("doi"):
            continue
        author = (w["authorships"] or [{}])[0].get("author", {}).get("display_name") or ""
        source = (w.get("primary_location") or {}).get("source") or {}
        yield {"doi": w["doi"].replace("https://doi.org/", ""), "found_title": w["title"] or "",
               "found_year": w["publication_year"], "found_author": author,
               "found_journal": source.get("display_name", "")}


def best_match(paper, candidates):
    """The candidate closest to the paper, marked "yes" or "check", or None if none is close."""
    best = None
    first_author = re.split(r";| et al", paper["authors"])[0].strip()
    surname = norm(first_author.split(",")[0] if "," in first_author else first_author.split()[-1])
    for c in candidates:
        ratio = SequenceMatcher(None, norm(paper["title"]), norm(c["found_title"])).ratio()
        # Titles must be at least 90% alike. Lower, and different papers on one topic start to match.
        if ratio < 0.9:
            continue
        # One year apart is allowed: online and print years often differ.
        same_year = c["found_year"] and abs(int(c["found_year"]) - int(paper["year"])) <= 1
        same_author = surname and surname in norm(c["found_author"])
        c["title_match"] = round(ratio, 2)
        c["accepted"] = "yes" if same_year and same_author else "check"
        # A match on year and author beats a slightly closer title without one.
        if best is None or (c["accepted"] == "yes", ratio) > \
                (best["accepted"] == "yes", best["title_match"]):
            best = c
    return best


def save(path, rows):
    """Write the results so far."""
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def look_up(papers, out):
    """Search for each paper's DOI, save as it goes, and return {record_id: row}."""
    done = {}
    if out.exists():
        with open(out, encoding="utf-8-sig", newline="") as f:
            done = {r["record_id"]: r for r in csv.DictReader(f) if r["accepted"] != "search failed"}

    rows = {p["record_id"]: {"accepted": "search failed", **{k: p[k] for k in
            ("record_id", "title", "year", "authors")}} for p in papers}
    rows = {**done, **{rid: r for rid, r in rows.items() if rid not in done}}
    for paper in papers:
        if paper["record_id"] in done:
            continue
        found, failed = None, False
        for source, search in (("Crossref", crossref), ("OpenAlex", openalex)):
            if found and found["accepted"] == "yes":
                break
            try:
                match = best_match(paper, search(paper["title"]))
            except OSError as err:
                print(f"  {paper['record_id']}: {source} failed ({err}), run again later")
                failed = True
                continue
            if match and (not found or match["accepted"] == "yes"):
                found = {**match, "source": source}
            time.sleep(1)
        # A search that failed is not the same as "none found", so it is tried again next time.
        if failed and not (found and found["accepted"] == "yes"):
            found = {"accepted": "search failed"}
        rows[paper["record_id"]].update(found or {"accepted": "none found"})
        save(out, rows.values())
    return {p["record_id"]: rows[p["record_id"]] for p in papers}


def main():
    """Search for every listed paper whose DOI did not come from Web of Science or a person."""
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", default="data/interim/fulltext/fulltext_list.csv")
    args = ap.parse_args()
    with open(args.list, encoding="utf-8-sig", newline="") as f:
        papers = [p for p in csv.DictReader(f) if p["doi_source"] in ("", "Crossref", "OpenAlex")]

    rows = look_up(papers, Path(args.list).with_name("doi_additions.csv"))
    print(f"{len(papers)} papers without a DOI:", dict(Counter(r["accepted"] for r in rows.values())))


if __name__ == "__main__":
    main()
