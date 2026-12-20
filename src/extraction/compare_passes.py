"""Compare two independent extraction passes of the same paper (docs/extraction_manual.md, section 7).

Usage:
    python src/extraction/compare_passes.py data/interim/extraction/HT_0123.passA.json data/interim/extraction/HT_0123.passB.json

Rows are matched on their numbers (family, n_tries, n_success, value_reported), not their wording,
because the two passes will name groups differently. Anything that doesn't match goes to the human
review queue printed at the end.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PAPER_FIELDS = ["outcome", "module", "predator_type", "realm", "study_cluster"]


def key(r: dict) -> tuple:
    def num(x):
        return None if x is None else round(float(x), 2)

    return (r.get("family"), num(r.get("n_tries")), num(r.get("n_success")), num(r.get("value_reported")))


def compare(a: dict, b: dict) -> list[str]:
    out = []
    for f in PAPER_FIELDS:
        if a.get(f) != b.get(f):
            out.append(f"paper field {f}: A={a.get(f)!r} B={b.get(f)!r}")
    rows_b = list(b.get("rows", []))
    for ra in a.get("rows", []):
        match = next((rb for rb in rows_b if key(rb) == key(ra)), None)
        if match is None:
            out.append(f"only in A: {ra.get('row_id')} {key(ra)} {ra.get('group')!r}")
            continue
        rows_b.remove(match)
        for f in ("stage_from", "stage_to", "unit", "aggregation", "arm_normal_practice"):
            if ra.get(f) != match.get(f):
                out.append(f"{ra.get('row_id')}~{match.get('row_id')} {f}: A={ra.get(f)!r} B={match.get(f)!r}")
        if set(ra.get("flags", [])) != set(match.get("flags", [])):
            out.append(f"{ra.get('row_id')}~{match.get('row_id')} flags differ: A={ra.get('flags')} B={match.get('flags')}")
    for rb in rows_b:
        out.append(f"only in B: {rb.get('row_id')} {key(rb)} {rb.get('group')!r}")
    return out


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    a, b = (json.loads(Path(p).read_text()) for p in sys.argv[1:3])
    diffs = compare(a, b)
    rid = a.get("record_id", Path(sys.argv[1]).stem)
    if not diffs:
        print(f"{rid}: passes agree ({len(a.get('rows', []))} rows)")
        return 0
    print(f"{rid}: {len(diffs)} disagreement(s) -> human review")
    for d in diffs:
        print("  " + d)
    return 1


if __name__ == "__main__":
    sys.exit(main())
