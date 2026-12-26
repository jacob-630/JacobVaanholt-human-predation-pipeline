"""Build the human verification queue (docs/extraction_manual.md, section 8).

Usage:
    python src/extraction/review_queue.py --json-dir data/interim/extraction --out data/interim/extraction/review_queue.csv
    [--pdf-dir data/raw/fulltext]  # also runs the automatic checks, to queue flagged rows
    [--seed 2026]                   # seed for the random 10% sample of tier 2 rows

Works on the pass A files (<record_id>.passA.json). When a matching passB file exists, rows the
two passes disagree on are queued too. The CSV has empty `verdict` and `corrected_value`
columns for the reviewer to fill in (verdict: correct / wrong / missing-in-paper).
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_rows import sum_checks  # noqa: E402
from compare_passes import exact_key, loose_match  # noqa: E402


def matched(row: dict, others: list[dict]) -> bool:
    """True if any row in others reports the same result as this row."""
    return any(exact_key(o) == exact_key(row) or loose_match(row, o) for o in others)

# Share of sum-confirmed P/W rows that is still checked in reduced mode
SUM_SHARE = 0.25
# Share of unflagged rate and season rows (tier 2) that is checked at random
SAMPLE_SHARE = 0.10


def main() -> int:
    """Decide which rows a person must check, and write them to a CSV."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pdf-dir")
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--reduced", action="store_true",
                    help="reduced checking (manual section 8): only after accuracy has been shown. "
                         "P/W rows confirmed by sums are spot-checked instead of all checked")
    a = ap.parse_args()

    flagged: dict[tuple[str, str], list[str]] = {}
    scanned: set[str] = set()
    if a.pdf_dir:
        from check_rows import check

        for j in sorted(Path(a.json_dir).glob("*.passA.json")):
            rid = json.loads(j.read_text()).get("record_id", j.name.split(".")[0])
            pdf = Path(a.pdf_dir) / f"{rid}.pdf"
            if not pdf.exists():
                continue
            for line in check(pdf, j):
                _, row_id, msg = line.split("\t", 2)
                if msg.startswith("SCANNED"):
                    scanned.add(rid)
                flagged.setdefault((rid, row_id), []).append(msg)

    # A fixed seed draws the same sample every time, so the draw can be repeated.
    rng = random.Random(a.seed)
    queue, tier2_pool, sum_pool = [], [], {}
    for j in sorted(Path(a.json_dir).glob("*.passA.json")):
        rec = json.loads(j.read_text())
        rid = rec.get("record_id", j.name.split(".")[0])
        b_path = j.with_name(j.name.replace(".passA.", ".passB."))
        sum_ok = sum_checks(rec)[0]
        b_rows = None
        if b_path.exists():
            b_rows = json.loads(b_path.read_text()).get("rows", [])

        def add(row, tier, reason):
            """Put one row in the queue with its tier and the reason it is there."""
            queue.append(dict(record_id=rid, row_id=row.get("row_id", "-"), tier=tier, reason=reason,
                              family=row.get("family", ""), group=row.get("group", ""),
                              stage=f"{row.get('stage_from') or ''}->{row.get('stage_to') or ''}",
                              n_tries=row.get("n_tries"), n_success=row.get("n_success"),
                              value=row.get("value_reported"), location=row.get("location", ""),
                              quote=row.get("quote", ""), derive=json.dumps(row.get("derive") or {}),
                              verdict="", corrected_value=""))

        # Tier 1 = main-analysis numbers, 2 = other rows, 3 = decisions about a whole paper or entry.
        if rec.get("outcome") == "exclude":
            add({"row_id": "-", "quote": rec.get("exclusion_reason", "")}, 3, "excluded paper: confirm reason")
        for rej in rec.get("rejected", []):
            if any(w in rej.get("reason", "") for w in ("alignment unclear", "author request")):
                add({"row_id": "rejected", "quote": rej.get("quote", ""), "location": rej.get("reason", "")}, 3,
                    "rejected entry needs a decision")
        for row in rec.get("rows", []):
            reasons = []
            if row.get("family") in ("P", "W"):
                if a.reduced and row.get("row_id") in sum_ok and (rid, row.get("row_id")) not in flagged and not row.get("derived"):
                    sum_pool.setdefault(rid, []).append(row)
                else:
                    add(row, 1, "main-analysis number")
                continue
            if (rid, row.get("row_id")) in flagged:
                reasons.append("check: " + "; ".join(flagged[(rid, row.get("row_id"))]))
            if rid in scanned:
                reasons.append("scanned PDF")
            if b_rows is not None and not matched(row, b_rows):
                reasons.append("not matched in pass B")
            if reasons:
                add(row, 2, " | ".join(reasons))
            else:
                tier2_pool.append((row, rid))
        if b_rows is not None:
            for rb in b_rows:
                if not matched(rb, rec.get("rows", [])):
                    add(rb, 1 if rb.get("family") in ("P", "W") else 2, "found only in pass B (possible omission in A)")

    # P/W rows confirmed by arithmetic (parts add up to a separately printed total): the reviewer checks
    # SUM_SHARE of them, at least one per paper, instead of all (manual section 8).
    for rid, rows in sum_pool.items():
        k = max(1, round(SUM_SHARE * len(rows)))
        for row in rng.sample(rows, k):
            queue.append(dict(record_id=rid, row_id=row.get("row_id"), tier=1, reason=f"sum-confirmed: spot check ({k} of {len(rows)})",
                              family=row.get("family"), group=row.get("group"),
                              stage=f"{row.get('stage_from') or ''}->{row.get('stage_to') or ''}",
                              n_tries=row.get("n_tries"), n_success=row.get("n_success"), value=row.get("value_reported"),
                              location=row.get("location", ""), quote=row.get("quote", ""),
                              derive=json.dumps(row.get("derive") or {}), verdict="", corrected_value=""))

    n_sample = round(SAMPLE_SHARE * len(tier2_pool)) if tier2_pool else 0
    if tier2_pool and n_sample == 0:
        n_sample = 1
    for row, rid in rng.sample(tier2_pool, n_sample):
        queue.append(dict(record_id=rid, row_id=row.get("row_id"), tier=2, reason="random 10% sample",
                          family=row.get("family"), group=row.get("group"),
                          stage=f"{row.get('stage_from') or ''}->{row.get('stage_to') or ''}",
                          n_tries=row.get("n_tries"), n_success=row.get("n_success"), value=row.get("value_reported"),
                          location=row.get("location", ""), quote=row.get("quote", ""),
                          derive=json.dumps(row.get("derive") or {}), verdict="", corrected_value=""))

    # Sorted so rows from the same table come together: one look at the page checks several rows.
    queue.sort(key=lambda r: (r["record_id"], r["tier"], str(r.get("location", "")), str(r["row_id"])))
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(queue[0].keys()) if queue else ["record_id"])
        w.writeheader()
        w.writerows(queue)
    tiers = {t: sum(1 for q in queue if q["tier"] == t) for t in (1, 2, 3)}
    print(f"{len(queue)} items queued (tier 1: {tiers[1]}, tier 2: {tiers[2]}, tier 3: {tiers[3]}); "
          f"{len(tier2_pool)} unflagged tier 2 rows, {n_sample} sampled -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
