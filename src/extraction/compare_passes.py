"""Compare two independent extraction passes of the same paper (docs/extraction_manual.md, section 8).

Usage:
    python src/extraction/compare_passes.py data/interim/extraction/HT_0123.passA.json data/interim/extraction/HT_0123.passB.json

Rows are matched on their numbers (family, n_tries, n_success, value_reported), not their wording,
because the two passes will name groups differently. Anything that doesn't match goes to the human
review queue printed at the end.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PAPER_FIELDS = ["outcome", "module", "predator_type", "study_cluster"]
MATERIAL_FIELDS = ("stage_from", "stage_to", "aggregation", "arm_normal_practice", "gear_mode")
# Flags that change how a row is analysed. Other flag wording differences are ignored.
KEY_FLAGS = ("derived", "approx", "treatment", "cited", "pers. commun", "figure", "successful hunters only",
             "n<10", "bag limit", "party")
YEAR = re.compile(r"\b(1[89]\d\d|20\d\d)\b")


def blank(x):
    """Treat an empty string or list as missing, so "" and None count as the same answer."""
    return None if x in ("", [], None) else x


def num(x):
    """Number as a decimal, or None if missing."""
    return None if x is None else float(x)


def close(x, y, rel=0.01, abs_=0.051) -> bool:
    """True if x and y are equal apart from rounding, or both missing."""
    if x is None or y is None:
        return x is None and y is None
    return abs(x - y) <= max(abs_, rel * max(abs(x), abs(y)))


def exact_key(r: dict) -> tuple:
    """The numbers that identify a row. Two rows with the same key are the same result."""
    def rnd(x):
        """Round to two decimals, keeping missing values."""
        return None if x is None else round(float(x), 2)
    return (r.get("family"), rnd(r.get("n_tries")), rnd(r.get("n_success")), rnd(r.get("value_reported")))


def eff_value(r: dict):
    """Printed value, else derived value, else success % from the counts."""
    for f in ("value_reported", "value_derived"):
        if r.get(f) is not None:
            return float(r[f])
    if r.get("n_tries") and r.get("n_success") is not None:
        return round(100 * r["n_success"] / r["n_tries"], 2)
    return None


def loose_match(ra: dict, rb: dict) -> bool:
    """Same family and value; counts may differ by rounding (derived n = N x %), e.g. 706 vs 707."""
    if ra.get("family") != rb.get("family"):
        return False
    va, vb = eff_value(ra), eff_value(rb)
    if not close(va, vb):
        # Same counts but one pass printed the failure share (30%) and the other the success share (70%)
        both_n = all(r.get("n_tries") is not None and r.get("n_success") is not None for r in (ra, rb))
        if not (both_n and va is not None and vb is not None and close(100 - va, vb)):
            if not (both_n and close(num(ra["n_tries"]), num(rb["n_tries"]), abs_=1.01)
                    and close(num(ra["n_success"]), num(rb["n_success"]), abs_=1.01)):
                return False
    for f in ("n_tries", "n_success"):
        x, y = num(ra.get(f)), num(rb.get(f))
        if x is not None and y is not None and not close(x, y, rel=0.01, abs_=1.01):
            return False
    return True


def key_flags(r: dict) -> set[str]:
    """The flags of a row that matter for the analysis, in a standard wording."""
    out = set()
    for f in r.get("flags", []) or []:
        fl = f.lower()
        for k in KEY_FLAGS:
            if k in fl:
                out.add(k)
    if r.get("derived"):
        out.add("derived")
    return out


def compare(a: dict, b: dict, stats: dict | None = None) -> list[str]:
    """Pair the rows of two passes and list every difference. Adds to the totals in stats, if given."""
    out = []
    st = stats if stats is not None else {}
    for k in ("exact", "loose", "only_a", "only_b", "material", "pw_a", "pw_b", "pw_matched"):
        st.setdefault(k, 0)
    for f in PAPER_FIELDS:
        if blank(a.get(f)) != blank(b.get(f)):
            out.append(f"paper field {f}: A={a.get(f)!r} B={b.get(f)!r}")
            st["material"] += f in ("outcome", "module")
    rows_a, rows_b = list(a.get("rows", [])), list(b.get("rows", []))
    st["pw_a"] += sum(r.get("family") in ("P", "W") for r in rows_a)
    st["pw_b"] += sum(r.get("family") in ("P", "W") for r in rows_b)
    pairs = []
    # Exact matches are paired first, so a loose match can't take a row that has an exact partner.
    for how, test in (("exact", lambda x, y: exact_key(x) == exact_key(y)), ("loose", loose_match)):
        for ra in list(rows_a):
            # Prefer a partner whose group mentions the same years, so per-year rows pair correctly.
            cands = [rb for rb in rows_b if test(ra, rb)]
            if not cands:
                continue
            ya = set(YEAR.findall(str(ra.get("group", ""))))
            cands.sort(key=lambda rb: -len(ya & set(YEAR.findall(str(rb.get("group", ""))))))
            rb = cands[0]
            rows_a.remove(ra)
            rows_b.remove(rb)
            pairs.append((how, ra, rb))
            st[how] += 1
            if ra.get("family") in ("P", "W"):
                st["pw_matched"] += 1
    for how, ra, rb in pairs:
        tag = f"{ra.get('row_id')}~{rb.get('row_id')}"
        if how == "loose":
            na, nb = num(ra.get("n_success")), num(rb.get("n_success"))
            if na is not None and nb is not None and abs(na - nb) > 1.01:
                out.append(f"{tag} n_success counts different things (successes vs failures?): A={exact_key(ra)} B={exact_key(rb)}")
                st["material"] += 1
            else:
                out.append(f"{tag} counts differ slightly (rounding?): A={exact_key(ra)} B={exact_key(rb)}")
        for f in MATERIAL_FIELDS:
            if ra.get("family") == "S" and f.startswith("stage"):
                continue  # S rows are always hunter success to kill; stage fields carry no information
            if blank(ra.get(f)) != blank(rb.get(f)):
                out.append(f"{tag} {f}: A={ra.get(f)!r} B={rb.get(f)!r}")
                st["material"] += 1
        ya, yb = set(YEAR.findall(str(ra.get("group", "")))), set(YEAR.findall(str(rb.get("group", ""))))
        if ya and yb and ya != yb:
            out.append(f"{tag} same numbers but different years: A={ra.get('group')!r} B={rb.get('group')!r}")
            st["material"] += 1
        # Wording may differ between passes. Only flags that change the analysis are compared.
        fa, fb = key_flags(ra), key_flags(rb)
        if fa != fb:
            out.append(f"{tag} analysis flags differ: A only {sorted(fa - fb)}, B only {sorted(fb - fa)}")
            st["material"] += 1
    # Rows left without a partner: one pass may have missed them.
    for ra in rows_a:
        out.append(f"only in A: {ra.get('row_id')} {exact_key(ra)} {ra.get('group')!r}")
        st["only_a"] += 1
    for rb in rows_b:
        out.append(f"only in B: {rb.get('row_id')} {exact_key(rb)} {rb.get('group')!r}")
        st["only_b"] += 1
    return out


def compare_dirs(da: Path, db: Path) -> int:
    """Compare every record in two folders (matched on record_id) and print totals."""
    def load(d):
        """All records in a folder, by record_id."""
        out = {}
        for j in sorted(d.glob("*.json")):
            rec = json.loads(j.read_text())
            out[rec.get("record_id", j.stem.split(".")[0])] = rec
        return out
    A, B = load(da), load(db)
    stats: dict = {}
    for rid in sorted(set(A) | set(B)):
        if rid not in A or rid not in B:
            print(f"{rid}: missing in {'A' if rid not in A else 'B'}")
            continue
        diffs = compare(A[rid], B[rid], stats)
        print(f"{rid}: {'passes agree' if not diffs else str(len(diffs)) + ' disagreement(s)'}")
        for d in diffs:
            print("  " + d)
    tot_a = stats["exact"] + stats["loose"] + stats["only_a"]
    tot_b = stats["exact"] + stats["loose"] + stats["only_b"]
    print("\nTOTALS")
    print(f"  rows A {tot_a}, rows B {tot_b}; matched exact {stats['exact']}, matched within rounding {stats['loose']}")
    print(f"  only in A {stats['only_a']}, only in B {stats['only_b']}; material field disagreements {stats['material']}")
    print(f"  P/W rows A {stats['pw_a']}, B {stats['pw_b']}, matched {stats['pw_matched']}")
    return 0


def main() -> int:
    """Compare two files, or two folders with --dirs."""
    if len(sys.argv) == 4 and sys.argv[1] == "--dirs":
        return compare_dirs(Path(sys.argv[2]), Path(sys.argv[3]))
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
