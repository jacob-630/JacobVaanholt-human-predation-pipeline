#!/usr/bin/env python3
"""
List every paper that passed title and abstract screening and needs a full text, and write a
Zotero import file for them.

    python src/fulltext/build_fulltext_list.py --out data/interim/fulltext \
        --additions path/to/reference_list_additions.csv

Reads (never writes) the four ASReview projects, the screening CSVs in data/interim/wos_merged and
the raw Web of Science exports in data/raw/WoS. Writes to --out:

    fulltext_list.csv    one row per paper: record_id, citation, DOI, open-access status, batch
    zotero_import.ris    the same papers for Zotero (File > Import)

record_id is the module and the ASReview record id, e.g. HT_0123, as the extraction manual expects.
Papers found outside the searches have no ASReview id. They get <module>_X<row in the additions
file>, e.g. NT_X05, so only ever add rows at the bottom of that file.

In Zotero the record_id is the Call Number, so the file-renaming template {{ callNumber }} names
each PDF <record_id>.pdf. Batches are tags ("batch 01"). Batch 00 is a small mixed test batch.
If --out holds doi_additions.csv (from find_missing_dois.py), its accepted DOIs are filled in.

Run it with --rebuild after find_missing_dois.py, but only until the first import into Zotero: it
assigns the batches again. Papers added later go in with add_papers.py.
"""
import argparse
import csv
import re
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

# Some Web of Science fields are longer than the csv module allows by default.
csv.field_size_limit(10**9)
MODULES = ["HT", "HA", "NT", "NA"]
NO_DOI_BATCH = "no DOI"
FIELDS = ["record_id", "module", "title", "authors", "year", "journal", "volume", "issue", "pages",
          "n_pages", "doi", "doi_source", "link", "language", "doc_type", "open_access", "batch",
          "flags", "screening_note", "wos_id"]


def read_csv(path, **kw):
    """All rows of a CSV as dictionaries. Extra arguments go to csv.DictReader."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, **kw))


def norm(text):
    """Lower case without spaces, punctuation or underscores, for comparing titles and DOIs."""
    return re.sub(r"\W|_", "", (text or "").lower())


def find_projects(asreview_dir):
    """Map module -> project folder, from the asreview_<MODULE>.csv each project was made with."""
    found = {}
    for db in sorted(Path(asreview_dir).glob("*/results.db")):
        text = (db.parent / "project.json").read_text()
        hits = {m for m in MODULES if re.search(rf"asreview_{m}\b", text)}
        if len(hits) == 1:
            module = hits.pop()
            if module in found:
                raise SystemExit(f"Two ASReview projects use asreview_{module}.csv: "
                                 f"{found[module].name} and {db.parent.name}")
            found[module] = db.parent
    missing = set(MODULES) - set(found)
    if missing:
        raise SystemExit(f"No ASReview project found for {sorted(missing)} in {asreview_dir}")
    return found


def included_records(db_path):
    """Records labelled relevant in one ASReview project. The database is opened read-only."""
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        return con.execute("select r.record_id, r.dataset_row, r.title, s.note from results s "
                           "join record r using (record_id) where s.label = 1 "
                           "order by r.record_id").fetchall()
    finally:
        con.close()


def page_range(wos):
    """First and last page, or the first page, or the article number when there are no pages."""
    if wos["BP"] and wos["EP"]:
        return f"{wos['BP']}-{wos['EP']}"
    return wos["BP"] or wos["AR"]


def screened_papers(args):
    """The papers kept in ASReview, with their full Web of Science details and any flags."""
    wos = {}
    for path in sorted(Path(args.wos).glob("*/*.txt")):
        for row in read_csv(path, delimiter="\t", quoting=csv.QUOTE_NONE):
            wos[row["UT"]] = row
    papers = []
    for module, project in find_projects(args.asreview).items():
        rows = read_csv(Path(args.merged) / f"asreview_{module}.csv")
        for rid, row_number, title, note in included_records(project / "results.db"):
            row = rows[row_number]
            # Guard against pairing a label with the wrong paper if a CSV was changed after import.
            if norm(row["title"]) != norm(title):
                raise SystemExit(f"{module} record {rid}: the title in ASReview does not match row "
                                 f"{row_number} of asreview_{module}.csv")
            w = wos[row["ut"]]
            flags = []
            # Screening notes say when a paper was found by one module but fits another.
            other = re.search(r"belongs in (HT|HA|NT|NA)\b", note or "", re.I)
            if other:
                flags.append(f"belongs in {other.group(1).upper()}")
            if w["LA"] != "English":
                flags.append(f"in {w['LA']}")
            if row["year"] and int(row["year"]) < 1980:
                flags.append("pre-1980")
            papers.append({
                "record_id": f"{module}_{rid:04d}", "module": module, "title": row["title"],
                "authors": row["authors"], "year": row["year"], "journal": row["source"],
                "volume": w["VL"], "issue": w["IS"], "pages": page_range(w), "n_pages": w["PG"],
                "doi": row["doi"].strip(), "doi_source": "Web of Science" if row["doi"] else "",
                "link": "", "language": w["LA"], "doc_type": row["doc_type"],
                "open_access": w["OA"], "flags": "; ".join(flags),
                "screening_note": " ".join((note or "").split()), "wos_id": row["ut"]})
    return papers


def added_papers(path, listed):
    """The included papers in the additions file that are not among the listed ones."""
    ids = {p["record_id"] for p in listed}
    known = {norm(p[field]): p["record_id"] for p in listed for field in ("title", "doi")
             if p[field]}
    papers = []
    for i, row in enumerate(read_csv(path), start=1):
        if f"{row['module']}_X{i:02d}" in ids:
            continue
        if not row["screening_label"].startswith("include"):
            print(f"  not listed, label is '{row['screening_label']}': {row['title'][:70]}")
            continue
        same = known.get(norm(row["title"])) or known.get(norm(row["doi"]))
        if same:
            print(f"  not listed, already there as {same}: {row['title'][:70]}")
            continue
        papers.append({
            "record_id": f"{row['module']}_X{i:02d}", "module": row["module"],
            "title": row["title"], "authors": row["authors"], "year": row["year"],
            "journal": row["source"], "volume": "", "issue": "", "pages": "", "n_pages": "",
            "doi": row["doi"].strip(), "doi_source": "additions file" if row["doi"] else "",
            "link": row["link"], "language": "", "doc_type": row["doc_type"], "open_access": "",
            "flags": "found outside the searches" + "; pre-1980" * (int(row["year"]) < 1980),
            "screening_note": row["notes"], "wos_id": ""})
    return papers


def fill_dois(papers, path):
    """Copy accepted DOIs from doi_additions.csv to papers that have none."""
    if not path.exists():
        return
    new = {r["record_id"]: r for r in read_csv(path) if r["accepted"] == "yes"}
    for p in papers:
        if not p["doi"] and p["record_id"] in new:
            p["doi"] = new[p["record_id"]]["doi"]
            p["doi_source"] = new[p["record_id"]]["source"]


def spread(papers):
    """Order papers so that neighbours come from different publishers (by DOI prefix)."""
    groups = defaultdict(list)
    for p in papers:
        groups[p["doi"].split("/")[0]].append(p)
    # Each publisher's papers are spaced evenly from 0 to 1, then all are sorted by that position.
    keyed = [((i + 0.5) / len(g), prefix, p) for prefix, g in groups.items()
             for i, p in enumerate(g)]
    return [p for _, _, p in sorted(keyed, key=lambda k: k[:2])]


def assign_batches(papers, size, test_size):
    """Batch 00 = test, then open access, then subscription papers. No DOI = by hand."""
    with_doi = [p for p in papers if p["doi"]]
    free = spread([p for p in with_doi if p["open_access"]])
    paid = spread([p for p in with_doi if not p["open_access"]])
    half = test_size // 2
    # The test batch takes half its papers from each group.
    test, free, paid = free[:half] + paid[:test_size - half], free[half:], paid[test_size - half:]
    for p in test:
        p["batch"] = "00"
    number = 0
    for group in (free, paid):
        n_batches = -(-len(group) // size)
        for i, p in enumerate(group):
            p["batch"] = f"{number + 1 + i * n_batches // len(group):02d}"
        number += n_batches
    for p in papers:
        p.setdefault("batch", NO_DOI_BATCH)


def ris_entry(p):
    """One paper in RIS, the format Zotero imports. The record_id goes in the Call Number (CN)."""
    lines = [("TY", "JOUR"), ("TI", p["title"])]
    lines += [("AU", a.strip()) for a in p["authors"].split(";") if a.strip()]
    lines += [("PY", p["year"]), ("T2", p["journal"]), ("VL", p["volume"]), ("IS", p["issue"])]
    first, _, last = p["pages"].partition("-")
    lines += [("SP", first), ("EP", last), ("DO", p["doi"]), ("CN", p["record_id"]),
              ("UR", f"https://doi.org/{p['doi']}" if p["doi"] else p["link"]),
              ("LA", p["language"])]
    batch = p["batch"] if p["batch"] == NO_DOI_BATCH else f"batch {p['batch']}"
    lines += [("KW", batch), ("KW", p["module"])]
    lines += [("KW", "open access")] if p["open_access"] else []
    return "\n".join(f"{tag}  - {' '.join(value.split())}" for tag, value in lines if value) \
        + "\nER  - \n"


def main():
    """Collect the papers, flag possible duplicates, assign batches and write the list."""
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--asreview", default=Path.home() / ".asreview")
    ap.add_argument("--merged", default="data/interim/wos_merged")
    ap.add_argument("--wos", default="data/raw/WoS")
    ap.add_argument("--additions", help="reference_list_additions.csv")
    ap.add_argument("--out", default="data/interim/fulltext")
    ap.add_argument("--batch-size", type=int, default=75)
    ap.add_argument("--test-size", type=int, default=10)
    ap.add_argument("--rebuild", action="store_true", help="overwrite an existing list")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if (out / "fulltext_list.csv").exists() and not args.rebuild:
        raise SystemExit(f"{out / 'fulltext_list.csv'} exists, and a new one would move papers to "
                         "other batches than their tags in Zotero. Use add_papers.py for papers added "
                         "since, or --rebuild to start over.")

    papers = screened_papers(args)
    fill_dois(papers, out / "doi_additions.csv")
    if args.additions:
        papers += added_papers(args.additions, papers)
        fill_dois(papers, out / "doi_additions.csv")

    # Possible duplicates are flagged for a person, never removed.
    for field in ("doi", "title"):
        seen = defaultdict(list)
        for p in papers:
            if p[field]:
                seen[norm(p[field])].append(p)
        for same in seen.values():
            if len(same) > 1:
                ids = [p["record_id"] for p in same]
                print(f"  same {field}: {', '.join(ids)}")
                for p in same:
                    others = ", ".join(i for i in ids if i != p["record_id"])
                    p["flags"] = "; ".join(filter(None, [p["flags"], f"same {field} as {others}"]))

    assign_batches(papers, args.batch_size, args.test_size)
    with open(out / "fulltext_list.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(papers)
    (out / "zotero_import.ris").write_text("\n".join(map(ris_entry, papers)), encoding="utf-8")

    print(f"{len(papers)} papers:", dict(Counter(p["module"] for p in papers)))
    print("open access:", sum(bool(p["open_access"]) for p in papers),
          "| no DOI:", sum(not p["doi"] for p in papers))
    print("batches:", dict(sorted(Counter(p["batch"] for p in papers).items())))


if __name__ == "__main__":
    main()
