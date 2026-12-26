#!/usr/bin/env python3
"""
Copy downloaded PDFs into one folder as <record_id>.pdf, check each one, and list what is missing.

    python src/fulltext/collect_pdfs.py --source ~/Zotero/storage --source data/raw/fulltext_inbox \
        --dest data/raw/fulltext --batch 01

PDFs can have any file name: identify.py works out which paper each one is from its title or DOI. A
PDF that can't be matched to exactly one paper is listed under "not recognised" and left alone.
Rename it to <record_id>.pdf to settle it. Originals are only read. A PDF already in --dest is kept
unless --replace is given. Run it as often as you like.

Checks, because a downloaded file is not always the paper:
    not a PDF        a login or error page saved with a .pdf name (never copied)
    wrong paper?     few of the title's words appear in the first three pages
    incomplete?      fewer than half the pages Web of Science lists (e.g. a first-page preview)
    no text layer    a scan, so the title can't be checked and it needs OCR before extraction
    same file as     two records got the identical PDF

Writes next to the list: fulltext_status.csv (all papers), fulltext_missing.csv and
fulltext_missing.html (still to get, as links grouped by publisher; --batch limits these two to one
or more batches). Free copies found by find_free_copies.py are used as links when there are any. The
manual_status and manual_note columns of fulltext_status.csv are yours: they are kept between runs.
manual_status "ok" clears a check, "unavailable" stops a paper being listed as missing.
"""
import argparse
import csv
import hashlib
import html
import shutil
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote_plus

import pymupdf

from identify import RECORD_NAME, identify, title_overlap

STATUS = ["record_id", "status", "problem", "pdf_pages", "expected_pages", "batch", "title", "year",
          "journal", "doi", "flags", "manual_status", "manual_note"]
MISSING = ["record_id", "batch", "title", "authors", "year", "journal", "volume", "issue", "pages",
           "doi", "open_access", "link", "free_copy", "google_scholar", "flags", "manual_note"]
# DOI prefix -> publisher, only used to group the links page
PUBLISHERS = {"10.1002": "Wiley", "10.1111": "Wiley", "10.1046": "Wiley", "10.2193": "Wiley",
              "10.1016": "Elsevier (ScienceDirect)", "10.1006": "Elsevier (ScienceDirect)",
              "10.1007": "Springer", "10.1038": "Springer", "10.2307": "JSTOR",
              "10.2981": "BioOne", "10.1644": "Oxford", "10.1093": "Oxford",
              "10.1080": "Taylor & Francis", "10.1577": "American Fisheries Society",
              "10.1139": "Canadian Science Publishing", "10.1071": "CSIRO",
              "10.1017": "Cambridge", "10.1098": "Royal Society", "10.1371": "PLOS",
              "10.3354": "Inter-Research"}

NO_DOI = "No DOI"
NO_DOI_NO_COPY = "No DOI and no free copy found, these can wait for the library"


def read_csv(path):
    """All rows of a CSV as dictionaries."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, rows):
    """Write rows to a CSV that Excel opens correctly (UTF-8 with a byte order mark)."""
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def is_pdf(path):
    """True if the file really is a PDF, whatever its name says."""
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
    # Under about 200 characters a page there is no real text, so the PDF is a scan.
    if text_length < 200 * pages:
        problems.append("no text layer")
    else:
        overlap = title_overlap(paper["title"], first)
        # Not 100%, because text from a PDF can lose or split some of the words.
        if overlap is not None and overlap < 0.6:
            problems.append("wrong paper?")
    expected = int(paper["n_pages"] or 0)
    if pages < expected / 2:
        problems.append("incomplete?")
    return pages, problems


def write_links(path, missing):
    """A page of links to click through, grouped by publisher."""
    groups = defaultdict(list)
    for p in missing:
        prefix = p["doi"].split("/")[0]
        no_doi = NO_DOI if p["free_copy"] else NO_DOI_NO_COPY
        groups[PUBLISHERS.get(prefix, "Other publishers") if prefix else no_doi].append(p)
    parts = ["<!DOCTYPE html><meta charset='utf-8'><title>PDFs still to get</title>",
             "<style>body{font:16px/1.5 system-ui;max-width:52rem;margin:2rem auto;padding:0 1rem}"
             "li{margin:.6rem 0}small{color:#666}a:visited{color:#999}</style>",
             f"<h1>PDFs still to get: {len(missing)}</h1>",
             "<p>Save each PDF into <b>data/raw/fulltext_inbox</b> with whatever name it has. "
             "Links you have opened turn grey.</p>"]
    for name, papers in sorted(groups.items(), key=lambda g: ((NO_DOI, NO_DOI_NO_COPY).index(g[0]) + 1
                                                                 if g[0].startswith(NO_DOI) else 0,
                                                                 -len(g[1]))):
        parts.append(f"<h2>{html.escape(name)} ({len(papers)})</h2><ul>")
        for p in papers:
            links = [("free copy", p["free_copy"]), ("publisher", p["link"]),
                     ("Google Scholar", p["google_scholar"])]
            links = " · ".join(f"<a target='_blank' href='{html.escape(url, quote=True)}'>{label}</a>"
                               for label, url in links if url)
            notes = [p["manual_note"]] if p["manual_note"] else []
            if p["free_version"] in ("submittedVersion", "acceptedVersion"):
                notes.append("The free copy may be the authors' manuscript: try the publisher first.")
            note = f"<br><small>{html.escape(' '.join(notes))}</small>" if notes else ""
            parts.append(f"<li>{html.escape(p['title'])} <small>{p['year']}, {p['record_id']}"
                         f"</small><br>{links}{note}</li>")
        parts.append("</ul>")
    path.write_text("\n".join(parts), encoding="utf-8")


def main():
    """Match and copy the PDFs, check every filed one, then write the status and missing lists."""
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", action="append", required=True, help="can be given more than once")
    ap.add_argument("--dest", required=True)
    ap.add_argument("--list", default="data/interim/fulltext/fulltext_list.csv")
    ap.add_argument("--batch", action="append", help="only list these batches as missing")
    ap.add_argument("--replace", action="store_true", help="overwrite PDFs already in --dest")
    args = ap.parse_args()

    papers = read_csv(args.list)
    known = {p["record_id"] for p in papers}
    dest = Path(args.dest).expanduser()
    if not dest.parent.is_dir():
        raise SystemExit(f"{dest.parent} does not exist. Is the USB stick plugged in?")
    dest.mkdir(exist_ok=True)

    candidates, bad, unknown = defaultdict(list), {}, []
    for source in args.source:
        source = Path(source).expanduser()
        if not source.is_dir():
            raise SystemExit(f"Source folder not found: {source}")
        for path in sorted(source.rglob("*.[pP][dD][fF]")):
            # macOS writes these hidden files on USB sticks. They are not PDFs.
            if path.name.startswith("._"):
                continue
            named = RECORD_NAME.fullmatch(path.stem)
            if not is_pdf(path):
                if named and named.group(1).upper() in known:
                    bad[named.group(1).upper()] = path
                else:
                    unknown.append((path, "not a PDF, probably a saved web page"))
                continue
            rid, how = identify(path, papers)
            if rid:
                candidates[rid].append(path)
                if how != "file name":
                    print(f"  {rid} recognised by {how}: {path.name}")
            else:
                unknown.append((path, how))

    copied = 0
    for rid, paths in candidates.items():
        # Several PDFs for one paper: take the shortest name, since copies get longer ones ("x (1).pdf").
        paths.sort(key=lambda p: (len(p.stem), str(p)))
        if len({hashlib.sha256(p.read_bytes()).digest() for p in paths}) > 1:
            print(f"  {rid}: {len(paths)} different PDFs, using {paths[0]}")
        target = dest / f"{rid}.pdf"
        if args.replace or not target.exists():
            # Copy under a temporary name first, so an interrupted copy never looks finished.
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
    # Every filed paper is a key here. Its value lists other papers with the identical file.
    twins = {rid: [i for i in ids if i != rid] for ids in by_hash.values() for rid in ids}

    free = {r["record_id"]: r for r in read_csv(out / "free_copies.csv")} \
        if (out / "free_copies.csv").exists() else {}
    for p in papers:
        rid = p["record_id"]
        p["free_copy"] = free.get(rid, {}).get("url", "")
        p["free_version"] = free.get(rid, {}).get("version", "")
        p["manual_status"] = old.get(rid, {}).get("manual_status", "").strip().lower()
        p["manual_note"] = old.get(rid, {}).get("manual_note", "")
        p["expected_pages"] = p["n_pages"]
        p["pdf_pages"] = ""
        problems = []
        if rid in twins:
            p["pdf_pages"], problems = check(dest / f"{rid}.pdf", p)
            if twins[rid]:
                problems.append(f"same file as {', '.join(twins[rid])}")
            # A person's "ok" overrides the automatic checks.
            p["status"] = "check" if problems and p["manual_status"] != "ok" else "ok"
        else:
            if rid in bad:
                problems.append("not a PDF")
            p["status"] = "unavailable" if p["manual_status"] == "unavailable" else "missing"
        p["problem"] = "; ".join(problems)
        p["link"] = f"https://doi.org/{p['doi']}" if p["doi"] else p["link"]
        p["google_scholar"] = "https://scholar.google.com/scholar?q=" + quote_plus(f'"{p["title"]}"')

    write_csv(out / "fulltext_status.csv", STATUS, papers)
    missing = [p for p in papers if p["status"] == "missing"
               and (not args.batch or p["batch"] in args.batch)]
    write_csv(out / "fulltext_missing.csv", MISSING, missing)
    write_links(out / "fulltext_missing.html", missing)
    print(f"{copied} new PDFs copied to {dest}")
    print("status:", dict(Counter(p["status"] for p in papers)))
    for p in papers:
        if p["status"] == "check":
            print(f"  check {p['record_id']}: {p['problem']}")
    if unknown:
        print("not recognised:")
        for path, why in unknown:
            print(f"  {path.name}: {why}")
    print(f"still to get{' in batch ' + ', '.join(args.batch) if args.batch else ''}: {len(missing)}")


if __name__ == "__main__":
    main()
