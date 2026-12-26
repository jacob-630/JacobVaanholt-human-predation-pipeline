"""Validation of Claude extraction against an independent human reference (docs/extraction_manual.md, section 10).

Usage:
    python src/extraction/validation_metrics.py --claude-dir data/interim/extraction --reference-dir data/interim/validation_reference

Compares <record_id>.final.json (Claude passes after human verification) or, with --stage passA,
the raw pass A files, against <record_id>.reference.json made by a human reviewer before seeing any
Claude output (and corrected after adjudication).

Rows are paired on family, stage span and n_tries (or value when there is no n_tries).
Reported for P and W rows (the main-analysis numbers) and for all rows:
  recall    = reference rows that Claude found / all reference rows
  precision = Claude rows that pair with a reference row / all Claude rows
  exact     = paired rows whose n_tries, n_success and value all match exactly
Also reports papers where the include/exclude decision differs.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def pair_key(r: dict) -> tuple:
    """What makes two rows the same result: family, stages, and tries (or value without tries)."""
    anchor = r.get("n_tries") if r.get("n_tries") is not None else r.get("value_reported")
    anchor = None if anchor is None else round(float(anchor), 2)
    # blanks normalised: the form stores None where Claude passes write ""
    return (r.get("family") or None, r.get("stage_from") or None, r.get("stage_to") or None, anchor)


def nums(r: dict) -> tuple:
    """The three numbers of a row, rounded, for the exact comparison."""
    def f(x):
        """Round to two decimals, keeping missing values."""
        return None if x is None else round(float(x), 2)

    return (f(r.get("n_tries")), f(r.get("n_success")), f(r.get("value_reported")))


def score(pairs, families=None):
    """Pair reference rows with Claude's rows and count hits, misses, extras and wrong numbers."""
    ref_n = claude_n = matched = exact = 0
    misses, extras, wrong, gear = [], [], [], [0, 0]
    for rid, ref, cl in pairs:
        rr = [r for r in ref.get("rows", []) if families is None or r.get("family") in families]
        cc = [r for r in cl.get("rows", []) if families is None or r.get("family") in families]
        ref_n += len(rr)
        claude_n += len(cc)
        pool = list(cc)
        for r in rr:
            m = next((c for c in pool if pair_key(c) == pair_key(r)), None)
            if m is None:
                misses.append(f"{rid} {r.get('row_id')} {pair_key(r)} {r.get('group')!r}")
                continue
            # Each Claude row can be used once, so one row can't count as two hits.
            pool.remove(m)
            matched += 1
            if r.get("gear_mode") and m.get("gear_mode"):
                gear[1] += 1
                gear[0] += r["gear_mode"] == m["gear_mode"]
            if nums(m) == nums(r):
                exact += 1
            else:
                wrong.append(f"{rid} {r.get('row_id')}: reference {nums(r)} vs Claude {nums(m)}")
        # Whatever is left has no partner in the reference.
        extras += [f"{rid} {c.get('row_id')} {pair_key(c)} {c.get('group')!r}" for c in pool]
    pct = lambda a, b: f"{100 * a / b:.1f}%" if b else "n/a"
    return dict(ref_rows=ref_n, claude_rows=claude_n, recall=pct(matched, ref_n), precision=pct(matched, claude_n),
                exact=pct(exact, matched), misses=misses, extras=extras, wrong=wrong,
                gear=f"{gear[0]} of {gear[1]}")


def main() -> int:
    """Score every paper that has a reference file and print the results."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--claude-dir", required=True)
    ap.add_argument("--reference-dir", required=True)
    ap.add_argument("--stage", default="final", choices=["final", "passA", "passB"])
    a = ap.parse_args()
    pairs, decisions = [], []
    for ref_path in sorted(Path(a.reference_dir).glob("*.reference.json")):
        rid = ref_path.name.split(".")[0]
        cl_path = Path(a.claude_dir) / f"{rid}.{a.stage}.json"
        if not cl_path.exists():
            print(f"missing Claude file for {rid}: {cl_path}")
            continue
        ref, cl = json.loads(ref_path.read_text()), json.loads(cl_path.read_text())
        pairs.append((rid, ref, cl))
        if (ref.get("outcome") == "exclude") != (cl.get("outcome") == "exclude"):
            decisions.append(f"{rid}: reference {ref.get('outcome')} vs Claude {cl.get('outcome')}")
    print(f"{len(pairs)} papers compared ({a.stage} vs reference)\n")
    for label, fams in (("P and W rows (main analysis)", {"P", "W"}), ("All rows", None)):
        s = score(pairs, fams)
        print(f"## {label}: reference {s['ref_rows']}, Claude {s['claude_rows']}; "
              f"recall {s['recall']}, precision {s['precision']}, exact numbers {s['exact']}, same gear mode {s['gear']}")
        for title, items in (("missed by Claude", s["misses"]), ("not in reference", s["extras"]), ("numbers differ", s["wrong"])):
            if items:
                print(f"  {title}:")
                for x in items:
                    print("    " + x)
    if decisions:
        print("\nInclude/exclude decisions differ:")
        for d in decisions:
            print("  " + d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
