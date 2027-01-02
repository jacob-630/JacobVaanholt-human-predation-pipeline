"""Put the answers from the name-checking page into labels.csv.

Usage:
    python src/database/apply_names.py --answers answers.jsonl --labels data/database/labels.csv

The answers file has one JSON object per line: {"id": "HT_0123", "data": {...}}, as saved by the page.
Each answer marks its line in labels.csv as confirmed and keeps what was changed in the note column.
Also prints how many of all confirmed names were changed. From 100 confirmed names with 2% or fewer
changed, checking may be reduced, but only if the reviewer agrees. Run build_database.py afterwards.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys

FIELDS = ["predator_species", "hunter_kind", "prey_group", "loss_reason"]


def main() -> int:
    """Match answers to lines by paper and rows, then rewrite labels.csv."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--answers", required=True)
    ap.add_argument("--labels", required=True)
    a = ap.parse_args()
    answers = {d["id"]: d["data"] for d in map(json.loads, filter(str.strip, open(a.answers, encoding="utf-8"))) if "id" in d}
    with open(a.labels, encoding="utf-8") as f:
        lines = list(csv.DictReader(f))
    for line in lines:
        key = line["record_id"] + ("" if line["rows"] == "*" else "_" + line["rows"].replace(";", "-"))
        ans = answers.pop(key, None)
        if ans is None or line["confirmed"] == "yes":
            continue
        changed = [f"{k}: {line[k]} changed to {ans[k]}" for k in FIELDS if ans.get(k) and ans[k] != line[k]]
        if any(c.startswith("predator_species") for c in changed):
            changed.append("scientific name to check")
        for k in FIELDS:
            line[k] = ans.get(k) or line[k]
        if line["predator_species"] not in ("", "human"):
            line["hunter_kind"] = line["predator_species"]
        line.update(confirmed="yes", confirmed_at=ans["at"], note="; ".join(changed))
    if answers:
        sys.exit(f"No line in labels.csv for: {', '.join(answers)}. Nothing was saved.")
    with open(a.labels, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, lines[0].keys())
        w.writeheader()
        w.writerows(lines)
    done = [x for x in lines if x["confirmed"] == "yes"]
    print(f"{len(done)} of {len(lines)} confirmed, {sum(bool(x['note']) for x in done)} of them changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
