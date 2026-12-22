#!/usr/bin/env python3
"""
Copy downloaded PDFs into one folder as <record_id>.pdf, check each one, and list what is missing.

    python src/fulltext/collect_pdfs.py --source ~/Zotero/storage --source ~/fulltext_inbox \
        --dest /Volumes/<USB stick>/fulltext

Run it as often as you like. It looks through every --source folder for files named after a
record_id (Zotero names them that way with the {{ callNumber }} template; name PDFs you get by hand
or by interlibrary loan the same way, e.g. HT_0123.pdf). Originals are only read. A PDF already in
--dest is kept unless --replace is given.

Checks, because a downloaded file is not always the paper:
    not a PDF        a login or error page saved with a .pdf name (never copied)
    wrong paper?     few of the title's words appear in the first three pages
    incomplete?      fewer than half the pages Web of Science lists (e.g. a first-page preview)
    no text layer    a scan, so the title can't be checked and it needs OCR before extraction
    same file as     two records got the identical PDF

Writes next to the list: fulltext_status.csv (all papers) and fulltext_missing.csv (still to get,
with links). The manual_status and manual_note columns of fulltext_status.csv are yours: they are
kept between runs. manual_status "ok" clears a check, "unavailable" stops a paper being listed as
missing.
"""
import argparse
import csv
import hashlib
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote_plus

import pymupdf

NAME = re.compile(r"((?:HT|HA|NT|NA)_(?:\d{4}|X\d{2}))(?:[ _-]?\(?\d{1,2}\)?)?", re.I)
STATUS = ["record_id", "status", "problem", "pdf_pages", "expected_pages", "batch", "title", "year",
          "journal", "doi", "flags", "manual_status", "manual_note"]
MISSING = ["record_id", "batch", "title", "authors", "year", "journal", "volume", "issue", "pages",
           "doi", "open_access", "link", "google_scholar", "flags", "manual_note"]


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def words(text):
    return set(re.findall(r"[^\W\d_]{4,}", text.lower()))


def is_pdf(path):
    with open(path, "rb") as f:
        return b"%PDF-" in f.read(1024)


def check(path, paper):
    """Return (page count, list of problems)."""
    try:
        with pymupdf.open(path) as doc:
            pages = len(doc)
            first = "".join(doc[i].get_text() for i in range(min(3, pages)))
            text_length = len(first) if pages <= 3 else sum(len(p.get_text()) for p in doc)
    except Exception as err:
        return 0, [f"can't be opened: {err}"]
    if pages == 0:
        return 0, ["can't be opened: no pages"]
    problems = []
    if text_length < 200 * pages:
        problems.append("no text layer")
    else:
        # Join words broken over two lines before comparing.
        title, found = words(paper["title"]), words(re.sub(r"-\s*\n\s*", "", first))
        if title and len(title & found) < 0.6 * len(title):
            problems.append("wrong paper?")
    expected = int(paper["n_pages"] or 0)
    if pages < expected / 2:
        problems.append("incomplete?")
    return pages, problems


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", action="append", required=True, help="can be given more than once")
    ap.add_argument("--dest", required=True)
    ap.add_argument("--list", default="data/interim/fulltext/fulltext_list.csv")
    ap.add_argument("--replace", action="store_true", help="overwrite PDFs already in --dest")
    args = ap.parse_args()

    papers = read_csv(args.list)
    known = {p["record_id"] for p in papers}
    dest = Path(args.dest).expanduser()
    if not dest.parent.is_dir():
        raise SystemExit(f"{dest.parent} does not exist. Is the USB stick plugged in?")
    dest.mkdir(exist_ok=True)

    candidates, bad = defaultdict(list), {}
    for source in args.source:
        source = Path(source).expanduser()
        if not source.is_dir():
            raise SystemExit(f"Source folder not found: {source}")
        for path in sorted(source.rglob("*.[pP][dD][fF]")):
            match = NAME.fullmatch(path.stem)
            if not match or path.name.startswith("._"):
                continue
            rid = match.group(1).upper()
            if rid not in known:
                print(f"  not in the list, skipped: {path}")
            elif not is_pdf(path):
                bad[rid] = path
            else:
                candidates[rid].append(path)

    copied = 0
    for rid, paths in candidates.items():
        paths.sort(key=lambda p: (len(p.stem), str(p)))
        if len({hashlib.sha256(p.read_bytes()).digest() for p in paths}) > 1:
            print(f"  {rid}: {len(paths)} different PDFs, using {paths[0]}")
        target = dest / f"{rid}.pdf"
        if args.replace or not target.exists():
            partial = target.with_suffix(".part")
            shutil.copyfile(paths[0], partial)
            partial.replace(target)
            copied += 1

    out = Path(args.list).parent
    old = {r["record_id"]: r for r in read_csv(out / "fulltext_status.csv")} \
        if (out / "fulltext_status.csv").exists() else {}
    by_hash = defaultdict(list)
    for p in papers:
        path = dest / f"{p['record_id']}.pdf"
        if path.exists():
            by_hash[hashlib.sha256(path.read_bytes()).digest()].append(p["record_id"])
    twins = {rid: [i for i in ids if i != rid] for ids in by_hash.values() for rid in ids}

    for p in papers:
        rid = p["record_id"]
        p["manual_status"] = old.get(rid, {}).get("manual_status", "").strip().lower()
        p["manual_note"] = old.get(rid, {}).get("manual_note", "")
        p["expected_pages"] = p["n_pages"]
        p["pdf_pages"] = ""
        problems = []
        if rid in twins:
            p["pdf_pages"], problems = check(dest / f"{rid}.pdf", p)
            if twins[rid]:
                problems.append(f"same file as {', '.join(twins[rid])}")
            p["status"] = "check" if problems and p["manual_status"] != "ok" else "ok"
        else:
            if rid in bad:
                problems.append("not a PDF")
            p["status"] = "unavailable" if p["manual_status"] == "unavailable" else "missing"
        p["problem"] = "; ".join(problems)
        p["link"] = f"https://doi.org/{p['doi']}" if p["doi"] else p["link"]
        p["google_scholar"] = "https://scholar.google.com/scholar?q=" + quote_plus(f'"{p["title"]}"')

    write_csv(out / "fulltext_status.csv", STATUS, papers)
    write_csv(out / "fulltext_missing.csv", MISSING, [p for p in papers if p["status"] == "missing"])
    print(f"{copied} new PDFs copied to {dest}")
    print("status:", dict(Counter(p["status"] for p in papers)))
    for p in papers:
        if p["status"] == "check":
            print(f"  check {p['record_id']}: {p['problem']}")


if __name__ == "__main__":
    main()
