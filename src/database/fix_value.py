"""Correct one value in the final record of a paper, and log the change.

Usage:
    python src/database/fix_value.py --records "data/extraction/*/final" --log data/database/corrections.csv \\
        --record HT_0123 --row r4 --field n_success --new 12 --reason "Misread; Table 2 prints 12"

The log keeps the date, the old value, the new value and the reason. Run build_database.py afterwards.
build_database.py stops if a logged correction is no longer in the record.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import glob
import json
import os
import sys

NUMBERS = {"n_tries", "n_success", "value_reported", "n_units"}


def main() -> int:
    """Find the record, change the value and add a line to the log."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("log", "record", "row", "field", "new", "reason"):
        ap.add_argument(f"--{name}", required=True)
    ap.add_argument("--records", nargs="+", required=True)
    a = ap.parse_args()
    files = [f for p in a.records for folder in glob.glob(p) for f in glob.glob(os.path.join(folder, f"{a.record}.final.json"))]
    if len(files) != 1:
        sys.exit(f"Expected one final record for {a.record}, found {len(files)}")
    d = json.load(open(files[0], encoding="utf-8"))
    row = next((r for r in d["rows"] if r["row_id"] == a.row), None)
    if row is None or a.field not in row:
        sys.exit(f"{a.record} has no row {a.row} with a field {a.field}")
    new = a.new
    if a.field in NUMBERS:
        new = None if a.new == "" else float(a.new)
        new = int(new) if new is not None and new == int(new) else new
    old, row[a.field] = row[a.field], new
    tmp = files[0] + ".new"
    json.dump(d, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, files[0])
    first = not os.path.exists(a.log)
    with open(a.log, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if first:
            w.writerow(["date", "record_id", "row_id", "field", "old_value", "new_value", "reason"])
        w.writerow([datetime.date.today().isoformat(), a.record, a.row, a.field, "" if old is None else old, "" if new is None else new, a.reason])
    print(f"{a.record} {a.row} {a.field}: {old} changed to {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
