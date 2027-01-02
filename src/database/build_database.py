"""Build the database of extracted values from the final record of each paper.

Usage:
    python src/database/build_database.py --records "data/extraction/*/final" \\
        --decisions data/fulltext/final_decisions.csv --papers data/fulltext/fulltext_list.csv \\
        --out data/database

The final records (<record_id>.final.json) are the master copy. The database is thrown away and
rebuilt from them on every run, so it is never edited by hand. To change a value, use fix_value.py.

Reads from the --out folder, if they are there:
    labels.csv       standard names and groups for each paper (see LABELS below)
    links.csv        which rows hold which, where the records don't make it clear
    corrections.csv  the log written by fix_value.py
Writes to it:
    predation.db     the database (SQLite)
    analysis.csv     one line per row in the main averages, for R or Python
    all_results.csv  every row, also those outside the main averages
    papers.csv       one line per paper
    to_settle.csv    groups of rows where the script can't tell how to avoid counting hunts twice

A paper is loaded only if its full-text decision is settled as included. The run stops, and the old
database stays as it is, if any check fails.
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import re
import sqlite3
import sys
from pathlib import Path

STAGES = ["encounter", "approach", "attack", "contact", "kill", "loss"]
LABELS = ["predator_species", "predator_scientific", "hunter_kind", "prey_group", "loss_reason"]
LOSS_REASONS = {"escaped", "not retrieved", "stolen"}
PAPER_FIELDS = ["title", "citation", "doi", "module", "predator_type", "predator", "prey", "realm", "method",
                "setting", "data_source", "location", "years", "study_cluster", "outcome", "exclusion_reason", "summary", "extractor"]
ROW_FIELDS = ["family", "group", "arm", "arm_normal_practice", "stage_from", "stage_to", "n_success", "n_tries",
              "value_reported", "value_type", "unit", "time_basis", "gear_mode", "aggregation", "n_units", "derived",
              "source", "location", "quote", "notes", "pass", "human_check", "checked_at", "use", "use_reason"]

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE papers (
    record_id TEXT PRIMARY KEY, batch TEXT NOT NULL, authors TEXT, year INTEGER, journal TEXT,
    title TEXT, citation TEXT, doi TEXT, module TEXT CHECK (module IN ('HT','HA','NT','NA')),
    predator_type TEXT CHECK (predator_type IN ('human','natural')), predator TEXT, prey TEXT, realm TEXT, method TEXT,
    setting TEXT, data_source TEXT, location TEXT, years TEXT, study_cluster TEXT, outcome TEXT, exclusion_reason TEXT,
    summary TEXT, extractor TEXT);
CREATE TABLE paper_notes (record_id TEXT REFERENCES papers, note TEXT);
CREATE TABLE results (
    record_id TEXT NOT NULL REFERENCES papers, row_id TEXT NOT NULL,
    family TEXT NOT NULL CHECK (family IN ('P','R','S','W')), "group" TEXT, arm TEXT, arm_normal_practice INTEGER,
    stage_from TEXT, stage_to TEXT, n_success REAL, n_tries REAL, proportion REAL, value_reported REAL, value_type TEXT, unit TEXT,
    time_basis TEXT, gear_mode TEXT, aggregation TEXT, n_units REAL, derived INTEGER, source TEXT, location TEXT, quote TEXT,
    notes TEXT, "pass" TEXT, human_check TEXT NOT NULL, checked_at TEXT,
    "use" TEXT NOT NULL CHECK ("use" IN ('main','outside main','secondary')), use_reason TEXT,
    predator_species TEXT, predator_scientific TEXT, hunter_kind TEXT, prey_group TEXT, loss_reason TEXT, labels_confirmed INTEGER,
    level TEXT, count_totals INTEGER, count_parts INTEGER,
    PRIMARY KEY (record_id, row_id),
    CHECK (n_success IS NULL OR n_tries IS NULL OR family NOT IN ('P','W') OR "use" <> 'main' OR (n_success >= 0 AND n_success <= n_tries)));
CREATE TABLE result_quotes (record_id TEXT, row_id TEXT, quote TEXT, FOREIGN KEY (record_id, row_id) REFERENCES results);
CREATE TABLE result_flags (record_id TEXT, row_id TEXT, flag TEXT, FOREIGN KEY (record_id, row_id) REFERENCES results);
CREATE TABLE result_formulas (record_id TEXT, row_id TEXT, field TEXT, formula TEXT, FOREIGN KEY (record_id, row_id) REFERENCES results);
CREATE TABLE result_overlaps (record_id TEXT, row_id TEXT, other_row_id TEXT, FOREIGN KEY (record_id, row_id) REFERENCES results,
    FOREIGN KEY (record_id, other_row_id) REFERENCES results);
CREATE TABLE row_links (record_id TEXT REFERENCES papers, row_id TEXT, relation TEXT CHECK (relation IN ('holds','apart')), other_rows TEXT, reason TEXT);
CREATE TABLE left_out (record_id TEXT REFERENCES papers, kind TEXT, row_id TEXT, quote TEXT, n_success REAL, n_tries REAL, reason TEXT);
CREATE TABLE study_quality (record_id TEXT REFERENCES papers, question INTEGER, answer TEXT, evidence TEXT, confirmed INTEGER);
CREATE TABLE corrections (date TEXT, record_id TEXT REFERENCES papers, row_id TEXT, field TEXT, old_value TEXT, new_value TEXT, reason TEXT);
CREATE TABLE columns (table_name TEXT, column_name TEXT, meaning TEXT);
CREATE VIEW analysis AS SELECT r.record_id, r.row_id, p.authors, p.year, p.citation, COALESCE(NULLIF(p.study_cluster,''), r.record_id) AS study,
    p.predator_type, r.predator_species, r.predator_scientific, r.hunter_kind, r.prey_group, p.realm, r.family, r.stage_from, r.stage_to, r.loss_reason,
    r.n_success, r.n_tries, r.proportion, r.unit, r."group", r.arm_normal_practice, r.gear_mode, r.aggregation, r.n_units, r.derived, p.setting, p.data_source,
    r.level, r.count_totals, r.count_parts, r.human_check, r.labels_confirmed,
    (SELECT group_concat(flag, '; ') FROM result_flags f WHERE f.record_id = r.record_id AND f.row_id = r.row_id) AS flags, r.use_reason
    FROM results r JOIN papers p USING (record_id) WHERE r."use" = 'main';
"""

COLUMNS = [
    ("papers", "record_id", "Module and number of the paper, the same everywhere in the project"),
    ("papers", "batch", "Extraction batch the paper came from"),
    ("papers", "study_cluster", "Name of the shared data set, when several papers report the same hunts"),
    ("papers", "outcome", "main = has success or wounding counts; rates, context or exclude otherwise"),
    ("results", "family", "P = share of tries that succeeded; R = rate per time; S = hunter season success; W = share of living animals with wounds"),
    ("results", "stage_from / stage_to", "Start and end stage: encounter, approach, attack, contact, kill, loss"),
    ("results", "n_success / n_tries", "Successes out of tries. For loss rows a success is a lost animal"),
    ("results", "proportion", "n_success divided by n_tries, worked out by the script"),
    ("results", "value_reported", "The number as printed in the paper, never converted"),
    ("results", "derived", "1 if a number was calculated; the formula is in result_formulas"),
    ("results", "human_check", "How a person checked the row. 'not checked' means no person has looked at it"),
    ("results", "use", "main = in the main averages; outside main = kept, with the reason in use_reason; secondary = rates and season success"),
    ("results", "hunter_kind", "The species for natural predators; the broad method for humans (gun, bow, hook and line, spear or harpoon, trap, mixed, not stated)"),
    ("results", "loss_reason", "escaped = got away alive, wounded or off the hook; not retrieved = struck but never secured; stolen = taken by another animal"),
    ("results", "labels_confirmed", "1 once a person has confirmed the standard names of the row"),
    ("results", "level", "single = no other row covers the same hunts; total = holds other rows; part = is inside another row; total and part = both"),
    ("results", "count_totals", "1 = use this row when counting each hunt once, with totals preferred"),
    ("results", "count_parts", "1 = use this row when counting each hunt once, with the smaller parts preferred if they add up to their total"),
    ("row_links", "relation", "holds = the first row is the total of the others; apart = they overlap but neither holds the other"),
    ("left_out", "kind", "rejected = number seen and not extracted; set aside = extracted, then left out"),
    ("study_quality", "answer", "Empty until the reliability questions are agreed"),
]


def expand(items) -> list[str]:
    """Turn row lists such as ['r1-r3', 'r7'] into ['r1', 'r2', 'r3', 'r7']."""
    out = []
    for item in items or []:
        m = re.fullmatch(r"([a-z]*)(\d+)\s*[-–]\s*([a-z]*)(\d+)", str(item).strip())
        if m and m[1] == (m[3] or m[1]):
            out += [f"{m[1]}{k}" for k in range(int(m[2]), int(m[4]) + 1)]
        else:
            out.append(str(item).strip())
    return out


def run_that_adds_up(total: dict, parts: list[dict]) -> list[dict]:
    """The longest unbroken run of parts whose tries and successes add up exactly to the total. Papers that
    split the same hunts in two ways (by hook and by time) print the two splits one after the other."""
    for size in range(len(parts), 1, -1):
        for i in range(len(parts) - size + 1):
            run = parts[i:i + size]
            if sum(r["n_tries"] for r in run) == total["n_tries"] and sum(r["n_success"] for r in run) == total["n_success"]:
                return run
    return []


def own_overlaps(r: dict) -> list[str]:
    """Row ids a row says it overlaps with. Rows added from pass B have a b in front of their id (br7), but
    their overlaps were written with pass B's own numbers (r7), so the b is put back here."""
    ids = expand(r["overlaps"])
    return [x if x.startswith("b") else "b" + x for x in ids] if r["row_id"].startswith("br") else ids


def mark_levels(rows: list[dict], known: list[dict]) -> list[str]:
    """Label main rows of one paper as single, total or part, and choose rows that count each hunt once.
    Only rows with the same stages are compared. Of two linked rows, the one with more tries holds the other,
    unless links.csv says otherwise. Returns the groups of rows that a person has to settle."""
    problems = []
    spans: dict = {}
    for r in rows:
        r.update(level="", count_totals=None, count_parts=None)
        if r["use"] == "main":
            spans.setdefault((r["family"], r["stage_from"], r["stage_to"]), []).append(r)
    for span, group in spans.items():
        ids = {r["row_id"]: r for r in group}
        where = f"{span[1] or 'share'} to {span[2]}"
        links = {i: set() for i in ids}
        for r in group:
            for o in own_overlaps(r):
                if o in ids and o != r["row_id"]:
                    links[r["row_id"]].add(o)
                    links[o].add(r["row_id"])
        fixed = {}
        for k in known:
            for x in expand(k["row_id"].split(";")):
                for y in expand(k["other_rows"].split(";")):
                    if x in ids and y in ids:
                        links[x].add(y)
                        links[y].add(x)
                        fixed[x, y], fixed[y, x] = (k["relation"] == "holds"), False

        def above(x: str, y: str) -> bool:
            """True if row x holds row y."""
            if (x, y) in fixed:
                return fixed[x, y]
            m, n = ids[x], ids[y]
            if m["n_tries"] == n["n_tries"] and m["n_success"] == n["n_success"]:
                return len(links[x]) > len(links[y])
            return m["n_tries"] > n["n_tries"]
        holds = {i: [r for r in group if r["row_id"] in links[i] and above(i, r["row_id"])] for i in ids}
        inside = {i: [o for o in links[i] if above(o, i)] for i in ids}
        for i, r in ids.items():
            r["level"] = ("total and part" if inside[i] else "total") if holds[i] else ("part" if inside[i] else "single")
            r["count_totals"], r["count_parts"] = int(not inside[i]), 0

        def smallest(i: str) -> list[str]:
            """The rows that replace row i when parts are preferred."""
            run = run_that_adds_up(ids[i], holds[i])
            return [x for r in run for x in smallest(r["row_id"])] if run else [i]
        picked = [i for i, r in ids.items() if r["count_totals"]]
        for i in picked:
            for x in smallest(i):
                ids[x]["count_parts"] = 1
        for k, i in enumerate(picked):
            clash = [o for o in picked[k + 1:] if o in links[i] and (i, o) not in fixed]
            if clash:
                problems.append(f"{where}: {i} and {', '.join(clash)} overlap and neither holds the other, so both are counted")
            if not links[i] and ids[i]["n_tries"] >= 20:
                run = run_that_adds_up(ids[i], [o for o in group if o["n_tries"] < ids[i]["n_tries"]])
                if len(run) > 2:
                    problems.append(f"{where}: {i} equals the sum of {run[0]['row_id']} to {run[-1]['row_id']} but they are not linked")
    return problems


def read_csv(path: Path) -> list[dict]:
    """All lines of a CSV as dictionaries, or nothing if the file isn't there."""
    return list(csv.DictReader(open(path, encoding="utf-8-sig"))) if path.exists() else []


def text(x):
    """Empty values as None, True and False as 1 and 0, everything else unchanged."""
    return int(x) if isinstance(x, bool) else None if x == "" else x


def load_records(patterns: list[str]) -> list[dict]:
    """Every final record found in the folders, with the name of the batch it came from."""
    out = {}
    for pattern in patterns:
        for folder in sorted(glob.glob(pattern)):
            for f in sorted(glob.glob(os.path.join(folder, "*.final.json"))):
                d = json.load(open(f, encoding="utf-8"))
                if d["record_id"] in out:
                    sys.exit(f"{d['record_id']} has two final records: {out[d['record_id']]['_file']} and {f}")
                d["_file"], d["_batch"] = f, Path(folder).parent.name.replace("extraction-", "")
                out[d["record_id"]] = d
    return [out[i] for i in sorted(out)]


def main() -> int:
    """Check the records, build a new database beside the old one, test it, then swap it in."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--records", nargs="+", required=True, help="folders with final records, wildcards allowed")
    ap.add_argument("--decisions", required=True, help="CSV of settled full-text decisions")
    ap.add_argument("--papers", required=True, help="full-text list, for authors, year and journal")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    records = load_records(a.records)
    decided = {r["record_id"]: r["decision"] for r in read_csv(Path(a.decisions))}
    biblio = {r["record_id"]: r for r in read_csv(Path(a.papers))}
    labels, fixes, known = read_csv(out / "labels.csv"), read_csv(out / "corrections.csv"), read_csv(out / "links.csv")
    errors, settle = [], []
    by_id = {d["record_id"]: d for d in records}
    for d in records:
        i = d["record_id"]
        if not decided.get(i, "").startswith("Include"):
            errors.append(f"{i}: no settled full-text decision to include it, so it can't be loaded")
        if i not in biblio:
            errors.append(f"{i}: not on the full-text list")
        ids = [r["row_id"] for r in d["rows"]]
        if len(ids) != len(set(ids)):
            errors.append(f"{i}: a row id is used twice")
        for r in d["rows"]:
            w = f"{i} {r['row_id']}"
            if r["use"] == "main" and (r["stage_to"] not in STAGES or (r["family"] == "P" and r["stage_from"] not in STAGES)):
                errors.append(f"{w}: unknown stage {r['stage_from']} to {r['stage_to']}")
            if r["use"] == "main" and (r["n_success"] is None or not r["n_tries"]):
                errors.append(f"{w}: in the main averages without counts")
            if r["use"] == "main" and r["human_check"] == "not checked":
                errors.append(f"{w}: in the main averages but not checked by a person")
            r.update({k: None for k in LABELS}, labels_confirmed=0)
        for l in (x for x in labels if x["record_id"] == i):
            hit = d["rows"] if l["rows"] == "*" else [r for r in d["rows"] if r["row_id"] in expand(l["rows"].split(";"))]
            if not hit and l["rows"] != "*":
                errors.append(f"labels.csv: {i} has no rows {l['rows']}")
            if l["loss_reason"] and l["loss_reason"] not in LOSS_REASONS:
                errors.append(f"labels.csv: {i} has an unknown loss reason, {l['loss_reason']}")
            for r in hit:
                for k in LABELS:
                    if l[k] and (k != "loss_reason" or r["stage_to"] == "loss"):
                        r[k] = l[k]
                r["labels_confirmed"] = int(l["confirmed"] == "yes")
        if not errors:
            settle += [{"record_id": i, "problem": p} for p in mark_levels(d["rows"], [k for k in known if k["record_id"] == i])]
    for l in labels:
        if l["record_id"] not in by_id:
            errors.append(f"labels.csv: {l['record_id']} has no final record")
    last = {(f["record_id"], f["row_id"], f["field"]): f for f in fixes}
    for (i, rid, field), f in last.items():
        now = next((r.get(field) for r in by_id.get(i, {"rows": []})["rows"] if r["row_id"] == rid), "missing")
        if str("" if now is None else now) != f["new_value"]:
            errors.append(f"corrections.csv: {i} {rid} {field} should be {f['new_value']} but the record says {now}")
    if errors:
        print("\n".join(errors), f"\n{len(errors)} problems. The database was not changed.", file=sys.stderr)
        return 1

    tmp = Path(os.environ.get("TMPDIR", "/tmp")) / "predation_new.db"
    tmp.unlink(missing_ok=True)
    db = sqlite3.connect(tmp)
    db.executescript(SCHEMA)

    def put(table: str, **v):
        """Add one line to a table."""
        db.execute(f"INSERT INTO {table} ({','.join(chr(34) + k + chr(34) for k in v)}) VALUES ({','.join('?' * len(v))})", [text(x) for x in v.values()])
    for d in records:
        i, b = d["record_id"], biblio[d["record_id"]]
        put("papers", record_id=i, batch=d["_batch"], authors=b["authors"], year=b["year"], journal=b["journal"], **{k: d.get(k) for k in PAPER_FIELDS})
        for note in [d["notes"]] if isinstance(d["notes"], str) else d["notes"] or []:
            put("paper_notes", record_id=i, note=note)
        for r in d["rows"]:
            p = r["n_success"] / r["n_tries"] if r["family"] in "PW" and r["n_success"] is not None and r["n_tries"] else None
            put("results", record_id=i, row_id=r["row_id"], proportion=p, **{k: r.get(k) for k in ROW_FIELDS},
                **{k: r[k] for k in LABELS + ["labels_confirmed", "level", "count_totals", "count_parts"]})
        have = {r["row_id"] for r in d["rows"]}
        for r in d["rows"]:
            key = dict(record_id=i, row_id=r["row_id"])
            for q in r["quotes_extra"] or []:
                put("result_quotes", **key, quote=q)
            for f in r["flags"] or []:
                put("result_flags", **key, flag=f)
            for k, f in (r["derive"] or {}).items():
                put("result_formulas", **key, field=k, formula=str(f))
            for o in sorted(set(own_overlaps(r)) & have - {r["row_id"]}):
                put("result_overlaps", **key, other_row_id=o)
        for k in (k for k in known if k["record_id"] == i):
            put("row_links", **k)
        for x in d.get("rejected") or []:
            put("left_out", record_id=i, kind="rejected", quote=x["quote"], reason=x["reason"])
        for x in d.get("set_aside") or []:
            put("left_out", record_id=i, kind="set aside", row_id=x["row_id"], quote=x["quote"], n_success=x["n_success"], n_tries=x["n_tries"], reason=x["reason"])
    for f in fixes:
        put("corrections", **f)
    for t, c, m in COLUMNS:
        put("columns", table_name=t, column_name=c, meaning=m)
    db.commit()

    # Read everything back and compare it with the records, field by field
    db.row_factory = sqlite3.Row
    compared = 0
    for d in records:
        got = {r["row_id"]: r for r in db.execute("SELECT * FROM results WHERE record_id = ?", (d["record_id"],))}
        assert set(got) == {r["row_id"] for r in d["rows"]}, d["record_id"]
        for r in d["rows"]:
            for k in ROW_FIELDS:
                compared += 1
                assert got[r["row_id"]][k] == text(r.get(k)), (d["record_id"], r["row_id"], k, r.get(k), got[r["row_id"]][k])
    assert not db.execute("PRAGMA foreign_key_check").fetchall()

    for name, sql in (("analysis", "SELECT * FROM analysis"), ("papers", "SELECT * FROM papers"),
                      ("all_results", "SELECT p.citation, p.predator_type, p.predator, p.prey, r.* FROM results r JOIN papers p USING (record_id)")):
        cur = db.execute(sql)
        with open(out / f"{name}.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow([c[0] for c in cur.description])
            w.writerows(cur)
    with open(out / "to_settle.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["record_id", "problem"])
        w.writeheader()
        w.writerows(settle)
    one = lambda q: db.execute(q).fetchone()[0]
    print(f"{one('SELECT count(*) FROM papers')} papers, {one('SELECT count(*) FROM results')} rows, {one('SELECT count(*) FROM analysis')} in the main averages "
          f"from {one('SELECT count(DISTINCT record_id) FROM analysis')} papers. {compared} values compared with the records, all the same. {len(settle)} groups to settle.")
    db.close()
    (out / "predation.db").write_bytes(tmp.read_bytes())
    tmp.unlink()
    return 0


if __name__ == "__main__":
    sys.exit(main())
