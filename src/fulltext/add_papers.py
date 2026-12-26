#!/usr/bin/env python3
"""
Add papers found after the full-text list was made, as new batches, without touching the old ones.

    python src/fulltext/add_papers.py --list data/interim/fulltext/fulltext_list.csv \
        --additions path/to/reference_list_additions.csv

Takes the included papers in the additions file that are not in the list yet, by id, title or DOI.
Rows already in the list keep their batch, so the tags in Zotero stay right. Steps:

    1. missing DOIs are looked up by title (see find_missing_dois.py). If a match needs a person to
       look at it, the script stops: change "check" to "yes" or "no" in doi_additions.csv, run again
    2. volume, pages, authors and free copies come from OpenAlex. Only DOIs are sent
    3. the new papers get the next batch numbers, papers with a free copy first

Writes next to the list: the longer fulltext_list.csv, free_copies.csv, and
zotero_import_batch_<first>-<last>.ris with ONLY the new papers. Importing zotero_import.ris again
would duplicate the library.
"""
import argparse
import csv
import time
import urllib.error
import urllib.parse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path

from build_fulltext_list import (FIELDS, NO_DOI_BATCH, added_papers, fill_dois, read_csv, ris_entry,
                                 spread)
from find_free_copies import FIELDS as FREE_FIELDS, best_copy
from find_missing_dois import get, look_up, norm


def fetch(url):
    """The record, or None if the service does not have it. Tries again when it is busy."""
    for wait in (2, 5, 15, None):
        try:
            return get(url)
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return None
            if wait is None:
                raise
        except OSError:
            if wait is None:
                raise
        time.sleep(wait)


def surname_first(name):
    """'Ann B. Smith' -> 'Smith, Ann B.', the order Zotero expects."""
    parts = name.split()
    return name if "," in name or len(parts) < 2 else f"{parts[-1]}, {' '.join(parts[:-1])}"


def page_count(first, last):
    """Pages from the page range. '101' to '9' is 101-109. 0 when it can't be told."""
    if not (first.isdigit() and last.isdigit()):
        return 0
    if len(last) < len(first):
        last = first[:len(first) - len(last)] + last
    count = int(last) - int(first) + 1
    return count if 1 < count < 500 else 0  # 1 is usually an article number, not a page


def look_up_details(paper):
    """Fill in a paper's volume, pages, authors and open access. Return its free copy, if any."""
    paper["authors"] = "; ".join(surname_first(a.strip()) for a in paper["authors"].split(";"))
    work = fetch("https://api.openalex.org/works/doi:" + urllib.parse.quote(paper["doi"], safe="/"))
    if not work:
        paper["title_match"] = 0
        return None
    names = [a["author"].get("display_name") or "" for a in work["authorships"]]
    paper["authors"] = "; ".join(surname_first(n) for n in names if n) or paper["authors"]
    biblio = {k: v or "" for k, v in work["biblio"].items()}
    first, last = biblio["first_page"], biblio["last_page"]
    paper["volume"], paper["issue"] = biblio["volume"], biblio["issue"]
    paper["pages"] = f"{first}-{last}" if last and last != first else first
    paper["n_pages"] = page_count(first, last) or ""
    paper["title_match"] = SequenceMatcher(None, norm(paper["title"]), norm(work["title"]),
                                           False).ratio()
    if not work["open_access"]["is_oa"]:
        return None
    paper["open_access"] = work["open_access"]["oa_status"]
    copy = best_copy(work)
    return copy and {"record_id": paper["record_id"],
                     "url": copy["pdf_url"] or copy["landing_page_url"],
                     "version": copy["version"] or "",
                     "host": (copy["source"] or {}).get("display_name", "")}


def assign_new_batches(papers, start, size):
    """Number batches from start: papers with a free copy first, then the rest. No DOI = by hand."""
    with_doi = [p for p in papers if p["doi"]]
    for group in (spread([p for p in with_doi if p["open_access"]]),
                  spread([p for p in with_doi if not p["open_access"]])):
        # Division rounded up: 76 papers with size 75 need two batches, of similar size.
        n_batches = -(-len(group) // size)
        for i, p in enumerate(group):
            p["batch"] = f"{start + i * n_batches // len(group):02d}"
        start += n_batches
    for p in papers:
        p.setdefault("batch", NO_DOI_BATCH)


def write_csv(path, fields, rows):
    """Write rows to a CSV that Excel opens correctly (UTF-8 with a byte order mark)."""
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main():
    """Find the new papers, complete their details, give them batches and write the files."""
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", default="data/interim/fulltext/fulltext_list.csv")
    ap.add_argument("--additions", required=True, help="reference_list_additions.csv")
    ap.add_argument("--batch-size", type=int, default=75)
    args = ap.parse_args()
    out = Path(args.list).parent

    listed = read_csv(args.list)
    new = added_papers(args.additions, listed)
    if not new:
        raise SystemExit("No new papers to add.")
    dois = look_up([p for p in new if not p["doi"]], out / "doi_additions.csv")
    open_calls = [r for r in dois.values() if r["accepted"] in ("check", "search failed")]
    if open_calls:
        for r in open_calls:
            print(f"  {r['accepted']}: {r['record_id']} {r['title'][:60]} | "
                  f"{r.get('found_title', '')[:60]} {r.get('doi', '')}")
        raise SystemExit("Nothing added yet. Settle these in doi_additions.csv and run again.")
    fill_dois(new, out / "doi_additions.csv")

    # A DOI that was only just found can show that a paper was listed all along.
    owner = {norm(p["doi"]): p["record_id"] for p in listed if p["doi"]}
    kept = []
    for p in new:
        same = owner.setdefault(norm(p["doi"]), p["record_id"]) if p["doi"] else p["record_id"]
        if same == p["record_id"]:
            kept.append(p)
        else:
            print(f"  not listed, same DOI as {same}: {p['record_id']} {p['title'][:70]}")
    new = kept

    with ThreadPoolExecutor(3) as pool:
        copies = list(pool.map(look_up_details, [p for p in new if p["doi"]]))
    for p in new:
        # Below 0.8 the DOI may belong to another paper. It is only reported, for a person to judge.
        if p["doi"] and p["title_match"] < 0.8:
            print(f"  look at this DOI, its title differs: {p['record_id']} {p['doi']} "
                  f"{p['title'][:70]}")
        if not p["doi"]:
            p["authors"] = "; ".join(surname_first(a.strip()) for a in p["authors"].split(";"))

    start = max(int(p["batch"]) for p in listed if p["batch"].isdigit()) + 1
    assign_new_batches(new, start, args.batch_size)
    numbers = sorted({p["batch"] for p in new if p["batch"].isdigit()})
    name = f"zotero_import_batch_{numbers[0]}-{numbers[-1]}.ris" if numbers \
        else "zotero_import_no_doi.ris"
    free_path = out / "free_copies.csv"
    free = {r["record_id"]: r for r in read_csv(free_path)} if free_path.exists() else {}
    free.update({c["record_id"]: c for c in copies if c})

    write_csv(free_path, FREE_FIELDS, free.values())
    (out / name).write_text("\n".join(map(ris_entry, new)), encoding="utf-8")
    write_csv(args.list, FIELDS, listed + new)
    print(f"{len(new)} papers added:", dict(Counter(p["module"] for p in new)))
    print("free copy:", sum(bool(p["open_access"]) for p in new),
          "| no DOI:", sum(not p["doi"] for p in new))
    print("new batches:", dict(sorted(Counter(p["batch"] for p in new).items())))
    print(f"Zotero import file: {name}")


if __name__ == "__main__":
    main()
