"""Turn answers from the blind extraction form into reference files for validation_metrics.py.

Usage:
    python src/extraction/form_to_reference.py answers.json --out data/interim/validation_reference

answers.json is the form's saved answers, exported from its `answers` collection. Accepted shapes:
a JSON list of answer objects, a list of {"id": ..., "data": {...}} documents, or one such object
per line (JSON lines). Each answer becomes <record_id>.reference.json with the fields that
validation_metrics.py pairs on (family, stage_from, stage_to, n_tries, value_reported).
Numbers typed as text ("1,076", "26 ", "30%") are converted; anything that is not a number is
kept in the row's notes and reported, so nothing typed is lost silently.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

NUM_FIELDS = ("n_tries", "n_success", "value_reported")
TEXT_FIELDS = ("group", "value_type", "unit", "gear_mode", "stage_from", "stage_to", "location", "quote", "notes")
OUTCOMES = {"main", "rates", "context", "exclude"}


def to_num(x):
    """Turn a typed answer into a number. Returns (number, None), or (None, the text) if it isn't one."""
    if x is None or isinstance(x, (int, float)) and not isinstance(x, bool):
        return x, None
    s = str(x).strip().replace("\u2212", "-").rstrip("%").strip()
    if not s:
        return None, None
    # "1,076" is a thousand. Any other comma is read as a decimal comma ("13,4").
    s2 = s.replace(",", "") if re.fullmatch(r"-?\d{1,3}(,\d{3})+(\.\d+)?", s) else s.replace(",", ".")
    try:
        v = float(s2)
        return (int(v) if v.is_integer() else v), None
    except ValueError:
        return None, str(x)


def load(path: Path) -> list[dict]:
    """Read the form's answers in any of the accepted shapes, as a list of answers."""
    text = path.read_text()
    try:
        data = json.loads(text)
        items = data if isinstance(data, list) else [data]
    except json.JSONDecodeError:
        items = [json.loads(line) for line in text.splitlines() if line.strip()]
    out = []
    for it in items:
        # Exported documents hold the answers under "data", with the record_id as their id.
        d = it.get("data", it) if isinstance(it, dict) else {}
        if "code" not in d and isinstance(it, dict) and it.get("id"):
            d = {**d, "code": it["id"]}
        out.append(d)
    return out


def convert(ans: dict) -> tuple[dict, list[str]]:
    """One paper's answers as a reference record, with a list of things for a person to look at."""
    rid, warn = ans.get("code"), []
    rows = []
    for i, r in enumerate(ans.get("rows") or [], 1):
        if not any(str(r.get(k) or "").strip() for k in ("family", *NUM_FIELDS)):
            continue  # an empty row the reviewer added and never filled
        row = {"row_id": f"h{i}", "family": r.get("family") or None}
        for f in TEXT_FIELDS:
            row[f] = (r.get(f) or "").strip() or None
        bad = []
        for f in NUM_FIELDS:
            row[f], b = to_num(r.get(f))
            if b is not None:
                bad.append(f"{f}={b!r}")
        if bad:
            row["notes"] = "; ".join(filter(None, [row["notes"], "not a number: " + ", ".join(bad)]))
            warn.append(f"{rid} row {i}: not a number: {', '.join(bad)}")
        page, _ = to_num(r.get("page"))
        row["page"] = page if page is not None else (r.get("page") or None)
        row["derived"] = bool(r.get("computed"))
        if not row["family"]:
            warn.append(f"{rid} row {i}: no kind (P/W/S/R) picked")
        if row["family"] in ("P", "W") and row["n_tries"] is None:
            warn.append(f"{rid} row {i}: {row['family']} row without tries")
        rows.append(row)
    outcome = ans.get("outcome") or None
    if outcome not in OUTCOMES:
        warn.append(f"{rid}: no outcome picked")
    if not ans.get("finished"):
        warn.append(f"{rid}: not marked finished")
    ref = {"record_id": rid, "extractor": {"who": "human reviewer, blind to Claude output", "date": (ans.get("at") or "")[:10],
           "minutes": to_num(ans.get("minutes"))[0]}, "outcome": outcome,
           "exclusion_reason": ans.get("reason") or None, "notes": ans.get("notes") or "", "rows": rows}
    return ref, warn


def main() -> int:
    """Write a reference file for each paper and print what needs a look."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("answers")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    warnings = []
    for ans in load(Path(a.answers)):
        if not ans.get("code"):
            continue
        ref, w = convert(ans)
        warnings += w
        (out / f"{ref['record_id']}.reference.json").write_text(json.dumps(ref, indent=1, ensure_ascii=False))
        print(f"{ref['record_id']}: {len(ref['rows'])} rows, outcome {ref['outcome']}")
    for w in warnings:
        print("CHECK", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
