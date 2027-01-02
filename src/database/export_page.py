"""Write the data files of the two web pages from the database.

Usage:
    python src/database/export_page.py --db data/database/predation.db --labels data/database/labels.csv --out data/database/pages

Writes search/papers.json and search/rows.json for the page that searches the database, and
names/items.json for the page where a person confirms the standard names. Run it after build_database.py.
"""
from __future__ import annotations

import argparse
import csv
import json
import sqlite3
import sys
from pathlib import Path


def dump(path: Path, items: list[dict]) -> None:
    """One JSON array with a record per line, without empty fields."""
    path.parent.mkdir(parents=True, exist_ok=True)
    body = ",\n".join(json.dumps({k: v for k, v in x.items() if v not in (None, "")}, ensure_ascii=False) for x in items)
    path.write_text(f"[\n{body}\n]\n", encoding="utf-8")


def main() -> int:
    """Read the database and write the three files."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", required=True)
    ap.add_argument("--labels", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    db = sqlite3.connect(a.db)
    db.row_factory = sqlite3.Row
    get = lambda q, *v: [dict(r) for r in db.execute(q, v)]
    papers = get("SELECT record_id, batch, citation, year, title, journal, doi, predator_type, predator, prey, realm, method, setting, data_source, location, years, study_cluster FROM papers ORDER BY record_id")
    rows = get("""SELECT record_id, row_id, family, "group", stage_from, stage_to, n_success, n_tries, value_reported, value_type, unit, location, quote, notes, human_check,
        "use", use_reason, hunter_kind, predator_species, prey_group, loss_reason, labels_confirmed, level,
        (SELECT group_concat(flag, '; ') FROM result_flags f WHERE f.record_id = r.record_id AND f.row_id = r.row_id) AS flags FROM results r ORDER BY record_id, rowid""")
    out = Path(a.out)
    dump(out / "search" / "papers.json", papers)
    dump(out / "search" / "rows.json", rows)
    by = {p["record_id"]: p for p in papers}
    items = []
    for l in csv.DictReader(open(a.labels, encoding="utf-8")):
        if l["confirmed"] == "yes":
            continue
        p = by[l["record_id"]]
        item = {"id": l["record_id"] + ("" if l["rows"] == "*" else "_" + l["rows"].replace(";", "-")), "only": "" if l["rows"] == "*" else l["rows"],
                **{k: p[k] for k in ("record_id", "citation", "title", "doi", "predator", "prey", "method", "predator_type")},
                **{k: l[k] for k in ("predator_species", "predator_scientific", "hunter_kind", "prey_group", "loss_reason")}}
        if l["rows"] != "*":
            item["groups"] = "; ".join(r["group"] for r in rows if r["record_id"] == l["record_id"] and r["row_id"] in l["rows"].split(";"))
        lost = next((r for r in rows if r["record_id"] == l["record_id"] and r["stage_to"] == "loss"), None)
        if l["loss_reason"] and lost:
            item["lost"] = f"{lost.get('value_type') or ''}. “{(lost.get('quote') or '')[:260]}”"
        items.append(item)
    dump(out / "names" / "items.json", items)
    print(f"{len(papers)} papers, {len(rows)} rows, {len(items)} names to confirm")
    return 0


if __name__ == "__main__":
    sys.exit(main())
