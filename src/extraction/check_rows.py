"""Automatic checks for one extraction file (see docs/extraction_manual.md, section 7).

Usage:
    python src/extraction/check_rows.py path/to/paper.pdf path/to/record.passA.json
    python src/extraction/check_rows.py --pdf-dir data/raw/fulltext --json-dir data/interim/extraction

Prints one line per problem. Exit code 1 if any row fails a check.
No data is written anywhere; the checks only read the PDF and the JSON.
"""
from __future__ import annotations

import argparse
import math
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

import pymupdf  # PyMuPDF
import pymupdf4llm

FAMILIES = {"P", "R", "S", "W"}
STAGES = {"encounter", "approach", "attack", "contact", "kill", "loss"}
AGGREGATIONS = {"pooled counts", "mean of unit rates", "ratio of means", "not stated"}
GEAR_MODES = {"worked", "attended", "set", "mixed", "not stated", "n/a"}  # brief rule 20
SOURCES = {"text", "table", "figure"}
OUTCOMES = {"main", "rates", "context", "exclude"}


def norm(s: str) -> str:
    """Text made comparable: one kind of dash, words rejoined across lines, no markup, lower case."""
    s = unicodedata.normalize("NFKC", s or "")
    s = re.sub(r"[\u2010-\u2015\u2212]", "-", s)
    s = re.sub(r"-\s*\n\s*", "", s)  # join words split across lines
    s = re.sub(r"([a-z])- ([a-z])", r"\1\2", s)  # same, when the line break was already flattened
    s = re.sub(r"</?(br|sup|sub|b|i|em|strong|span)\b[^>]*>", " ", s)  # html tags from pymupdf4llm
    s = re.sub(r"[*_`|]", " ", s)  # markdown and table markup
    return re.sub(r"\s+", " ", s).strip().lower()


def text_layers(pdf: Path) -> tuple[str, str]:
    """Two independent text layers: raw PyMuPDF text and pymupdf4llm markdown."""
    doc = pymupdf.open(pdf)
    raw = "\n".join(page.get_text() for page in doc)
    md = pymupdf4llm.to_markdown(str(pdf), show_progress=False)
    return norm(raw), norm(md)


def fuzzy_in(q: str, t: str) -> float:
    """How well the best-matching stretch of t resembles q, from 0 (not at all) to 1 (identical)."""
    n = len(q)
    if not n:
        return 0.0
    # Slide along the text in steps of a quarter of the quote, which is fast and close enough.
    best, step = 0.0, max(1, n // 4)
    for i in range(0, max(1, len(t) - n + 1), step):
        r = SequenceMatcher(None, q, t[i : i + n + 10]).ratio()
        best = max(best, r)
        if best > 0.97:
            break
    return best


def numbers_in(s: str) -> list[str]:
    """Every number printed in a string, as text."""
    return [x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*", s or "")]


def num_forms(x) -> set[str]:
    """Spellings a number can take in a paper: 1076, 1,076, 1 076, 13.4 / 13.40."""
    if isinstance(x, bool) or x is None:
        return set()
    f = float(x)
    forms = set()
    if f.is_integer():
        i = int(f)
        forms |= {str(i), f"{i:,}", f"{i:,}".replace(",", " "), f"{i:,}".replace(",", "\u2009")}
    else:
        for d in (1, 2, 3):
            t = f"{f:.{d}f}"
            if float(t) == round(f, d):
                forms.add(t)
                forms.add(t.lstrip("0") if t.startswith("0.") else t)
                forms.add(t.replace(".", ","))  # decimal comma (Spanish, French, German papers)
    return forms


OCR_DIGIT = [(re.compile(r"(?<=\d)[lI|](?=[\d.,])|(?<![A-Za-z])[lI|](?=\d)"), "1"),
             (re.compile(r"(?<=\d)[oO](?=\d)|(?<=\d\.)[oO]"), "0")]


def ocr_digits(text: str) -> str:
    """Undo common OCR letter-for-digit swaps (l0.4 -> 10.4, 2O -> 20) before number matching."""
    for rx, rep in OCR_DIGIT:
        text = rx.sub(rep, text)
    return text


WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
         "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]


def number_in_text(x, text: str) -> bool:
    """True if x is printed in the text in any usual form, as a word up to twenty."""
    text = ocr_digits(text)
    if isinstance(x, (int, float)) and float(x).is_integer() and 0 <= x <= 20:
        if re.search(rf"\b{WORDS[int(x)]}\b", text, re.I):
            return True
    for form in num_forms(x):
        if re.search(rf"(?<![\d.]){re.escape(form)}(?![\d])", text):
            return True
    return False


def half_up(x: float) -> int:
    """Counts rebuilt from means or percentages are rounded half up (706.5 -> 707), never to even."""
    return int(math.floor(x + 0.5))


SAFE_EXPR = re.compile(r"^[\d.\s+\-*/()%]+$")


def eval_expr(expr: str) -> float | None:
    """Evaluate a derivation such as '0.11 * 1413' or '(100 - 30) / 100 * 115'. Digits and + - * / ( ) only."""
    e = expr.replace(",", "").replace("x", "*").replace("\u00d7", "*")
    e = re.sub(r"(\d+(?:\.\d+)?)\s*%", r"(\1/100)", e)
    e = re.sub(r"\)\s*%", ")/100", e)
    if not SAFE_EXPR.match(e):
        return None
    try:
        return float(eval(e, {"__builtins__": {}}, {}))
    except Exception:
        return None


CITED = re.compile(r"et al\.|[A-Z][a-z]+,? \(?(1[89]|20)\d\d[a-z]?\)|pers\. ?comm|unpubl|in press")
MODELLED = re.compile(r"\bpredict|\bmodel(l)?ed\b|\bsimulat|\bestimated effect|\bcoefficient\b|\bodds ratio\b|\bzero-inflat", re.I)


def expand_ids(items) -> list[str]:
    """["r1-r3", "r7"] -> ["r1", "r2", "r3", "r7"]"""
    out = []
    for it in items or []:
        m = re.fullmatch(r"r(\d+)\s*[-\u2013]\s*r?(\d+)", str(it).strip())
        if m:
            out += [f"r{i}" for i in range(int(m.group(1)), int(m.group(2)) + 1)]
        else:
            out.append(str(it).strip())
    return out


def sum_checks(rec: dict) -> tuple[set[str], list[tuple[str, str]]]:
    """Totals whose parts add up. Returns (row ids confirmed by arithmetic, [(row_id, problem)]).

    Two independently printed sets of numbers that add up are very unlikely to be misread in the
    same way, so such rows need less human checking (manual section 8)."""
    rows = {r.get("row_id"): r for r in rec.get("rows", [])}
    ok, bad = set(), []
    for rid, r in rows.items():
        if r.get("n_tries") is None:
            continue
        items = list(r.get("overlaps") or [])
        # A total can be split several ways (by individual, by prey, by time of day): try each listed
        # range on its own, then all of them together.
        for cand in [[it] for it in items] + [items]:
            parts = [rows[i] for i in expand_ids(cand) if i in rows and i != rid]
            if len(parts) < 2:
                continue
            if any(pt.get("n_tries") is None or pt.get("family") != r.get("family") for pt in parts):
                continue
            if sum(pt["n_tries"] for pt in parts) != r["n_tries"]:
                continue  # not a part-total relation
            if r.get("n_success") is None or any(pt.get("n_success") is None for pt in parts):
                continue
            n_derived = sum(bool(x.get("derived")) for x in parts + [r])
            diff = abs(sum(pt["n_success"] for pt in parts) - r["n_success"])
            if diff == 0 and n_derived == 0:
                ok |= {rid, *[pt["row_id"] for pt in parts]}
            elif diff <= n_derived:
                pass  # rounding of counts rebuilt from percentages
            else:
                bad.append((rid, f"SUM: parts' n_tries add up to this row but n_success "
                                 f"{sum(pt['n_success'] for pt in parts)} != {r['n_success']}"))
    return ok, bad


def check(pdf: Path, rec_path: Path) -> list[str]:
    """Run every check on one extraction file. Returns one line per problem, or an empty list."""
    rec = json.loads(rec_path.read_text())
    raw, md = text_layers(pdf)
    problems: list[str] = []
    rid = rec.get("record_id", rec_path.stem)

    def p(row_id, msg):
        """Record a problem with one row ("-" for the paper as a whole)."""
        problems.append(f"{rid}\t{row_id}\t{msg}")

    # Scanned PDFs (e.g. JSTOR) carry an invisible OCR layer that pymupdf4llm skips. When the
    # markdown layer is much shorter than the raw text, only the raw layer can be checked, and
    # every number needs a look at the page image.
    n_pages = len(pymupdf.open(pdf))
    if len(raw) < 300 * n_pages:
        p("-", "IMAGE-ONLY PDF: no usable text layer, so quotes and numbers cannot be checked. "
               "Add an OCR layer first (e.g. `ocrmypdf in.pdf out.pdf`) and re-run, or check every row on the page images")
        return problems
    scanned = len(md) < 0.5 * len(raw)
    if scanned:
        p("-", "SCANNED PDF: markdown layer empty, numbers checked against OCR text only; verify all rows on page images")
        md = raw

    # Paper-level checks
    title = norm(rec.get("title", ""))
    if title and fuzzy_in(title[:120], raw) < 0.85:
        p("-", "TITLE not found in PDF: wrong file? Row checks skipped until the PDF is fixed")
        return problems
    first_page = norm(pymupdf.open(pdf)[0].get_text())
    if title and fuzzy_in(title[:80], first_page) < 0.85:
        p("-", "title not on page 1: PDF may start with another article; extract only the target article's pages")
    ex = rec.get("extractor") or {}
    if not (ex.get("model") and ex.get("date") and ex.get("pass")):
        p("-", "extractor block incomplete: need model, date and pass (manual section 4)")
    if rec.get("outcome") not in OUTCOMES:
        p("-", f"outcome must be one of {sorted(OUTCOMES)}")
    if rec.get("outcome") == "exclude" and not rec.get("exclusion_reason"):
        p("-", "exclude without exclusion_reason")
    if rec.get("outcome") != "exclude" and not rec.get("rows"):
        p("-", "no rows but outcome is not exclude")

    raw_ocr = ocr_digits(raw)
    seen: dict[tuple, str] = {}
    for r in rec.get("rows", []):
        k = r.get("row_id", "?")
        sig = (r.get("family"), r.get("stage_from"), r.get("stage_to"), r.get("n_tries"), r.get("n_success"), r.get("value_reported"), r.get("group"), r.get("location"), r.get("unit"))
        if sig in seen:
            p(k, f"DUPLICATE of row {seen[sig]} (same family, stages, numbers and subgroup)")
        seen[sig] = k
        fam = r.get("family")
        if fam not in FAMILIES:
            p(k, f"family {fam!r} not in P/R/S/W")
        for st in ("stage_from", "stage_to"):
            if r.get(st) and r[st] not in STAGES:
                p(k, f"{st} {r[st]!r} not a stage")
        # The remaining fields must use the exact wording of the extraction brief.
        if r.get("aggregation") not in AGGREGATIONS:
            p(k, f"aggregation {r.get('aggregation')!r} not allowed")
        if r.get("source") not in SOURCES:
            p(k, f"source {r.get('source')!r} not text/table/figure")
        if not r.get("unit"):
            p(k, "missing denominator unit")
        gm = r.get("gear_mode")
        if gm not in GEAR_MODES:
            p(k, f"gear_mode {gm!r} must be one of {sorted(GEAR_MODES)} (brief rule 20)")
        elif rec.get("predator_type") == "natural" and gm != "n/a":
            p(k, "natural predator row needs gear_mode 'n/a'")
        elif rec.get("predator_type") == "human" and gm == "n/a":
            p(k, "human predator row needs a gear_mode other than 'n/a'")

        n_try, n_ok, val = r.get("n_tries"), r.get("n_success"), r.get("value_reported")
        bad_type = [f for f, v in (("n_tries", n_try), ("n_success", n_ok), ("value_reported", val), ("n_units", r.get("n_units")))
                    if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float)))]
        if bad_type:
            p(k, f"{', '.join(bad_type)} must be numbers, not text (write 1,076 as 1076)")
            continue
        # A mean over units (hunters, packs) has n_units instead of n_tries.
        mean_row = r.get("aggregation") == "mean of unit rates" and r.get("n_units")
        if fam in ("P", "W") and n_try is None and not mean_row:
            p(k, f"{fam} row without n_tries (W rows need the number of animals examined)")
        if n_try is not None and n_ok is not None:
            if n_ok > n_try:
                p(k, f"n_success {n_ok} > n_tries {n_try}")
            vt = (r.get("value_type") or "").lower()
            if val is not None and n_try and ("%" in vt or "percent" in vt or "share" in vt):
                calc = 100 * n_ok / n_try
                # Percentages from pooled counts should match to rounding. Means of unit rates can differ more.
                tol = 0.6 if r.get("aggregation") == "pooled counts" else 3.0
                if abs(calc - val) <= tol:
                    pass
                elif abs((100 - calc) - val) <= tol:
                    p(k, f"value {val}% is the FAILURE share ({n_ok}/{n_try} succeed = {calc:.1f}%): fine if value_type says so")
                else:
                    p(k, f"ARITHMETIC {n_ok}/{n_try} = {calc:.1f}% but value_reported is {val}%")
        if r.get("derived") and not (r.get("derive") or r.get("derived_formula")):
            p(k, "derived value without a derive formula")
        flags = r.get("flags", [])
        if "derived from means" in flags and not r.get("n_units"):
            p(k, "derived-from-means row without n_units (independent hunters/predators behind the means)")

        # Machine-checkable derivations: "derive": {"n_tries": "0.5 * 1413", "n_success": "0.11 * 1413"}
        derive = r.get("derive") or {}
        for fld, expr in derive.items():
            got = eval_expr(str(expr))
            if got is None:
                p(k, f"derive.{fld} '{expr}' is not a plain arithmetic expression")
                continue
            if fld in ("n_tries", "n_success", "n_units"):
                got = half_up(got)
            want = r.get(fld)
            if want is None or abs(float(want) - got) > (0 if fld.startswith("n_") else 0.051):
                p(k, f"DERIVE {fld}: '{expr}' gives {got}, row says {want}")
            for lit in re.findall(r"\d[\d,]*\.?\d*", str(expr)):
                lit = lit.rstrip(".").replace(",", "")
                # 100 only converts a percentage, so the paper need not print it.
                if lit in ("100",):
                    continue
                # 0.11 in a formula may be printed as 11% in the paper.
                alts = [float(lit)] + ([round(float(lit) * 100, 6)] if float(lit) < 1 else [])
                if not any(number_in_text(a, raw) or number_in_text(a, md) for a in alts):
                    p(k, f"derive.{fld}: input {lit} not found anywhere in the PDF")

        # Field numbers must be traceable: in the quote, or (if derived) built from numbers that are.
        # A row may need more than one quote (e.g. a table row plus the methods sentence giving N).
        # "quote" holds the main one; "quotes_extra" holds the others. All are checked.
        all_quotes = [r.get("quote", "") or ""] + list(r.get("quotes_extra", []) or [])
        quote_raw = " | ".join(all_quotes)
        for fld in ("n_tries", "n_success", "value_reported", "n_units"):
            v = r.get(fld)
            if v is None or isinstance(v, bool):
                continue
            if number_in_text(v, norm(quote_raw)):
                continue
            if fld in derive:
                continue
            if r.get("derived") or (fld == "n_success" and val is not None) or (fld == "n_tries" and r.get("derived_formula")):
                continue
            where = "elsewhere in the PDF" if number_in_text(v, raw) or number_in_text(v, md) else "NOWHERE in the PDF"
            p(k, f"FIELD {fld}={v} not in the quote (found {where}): add it to the quote or mark derived with a formula")
        if CITED.search(quote_raw) and "cited" not in " ".join(flags):
            p(k, "quote looks like a CITED value (et al./year/pers. comm.): only this study's own data are extracted")
        if MODELLED.search(quote_raw) and "observed" not in " ".join(flags):
            p(k, "quote mentions a model/prediction: only observed counts are extracted (add flag 'observed' if it is)")

        # Provenance: each quote must exist; every number in it must be in BOTH text layers.
        # Rows rebuilt from a misaligned table can't be quoted in reading order: check numbers only.
        rebuilt = any("alignment reconstructed" in f for f in flags)
        for qi, qtext in enumerate(all_quotes):
            q = norm(qtext)
            tag = k if qi == 0 else f"{k} (extra quote {qi})"
            min_len = 8 if r.get("source") == "table" else 15
            if qi == 0 and len(q) < min_len and r.get("source") != "figure":
                p(tag, "quote too short to verify (<15 characters): give a full sentence or table row")
            if q and not rebuilt and q not in raw and q not in md:
                f = max(fuzzy_in(q, raw), fuzzy_in(q, md))
                if f < 0.85:
                    p(tag, f"QUOTE not found (best match {f:.2f})")
                else:
                    p(tag, f"quote matched only fuzzily ({f:.2f}): OCR error likely, check page image")
            for num in numbers_in(qtext):
                in_raw, in_md = num in raw, num in md
                if not in_raw and num in raw_ocr:
                    in_raw = True
                    p(tag, f"number {num} appears in the OCR text with a letter for a digit (e.g. l0.4): check page image")
                if not (in_raw and in_md) and scanned and in_raw:
                    in_md = True
                if not (in_raw and in_md):
                    where = "markdown only" if in_md else "raw text only" if in_raw else "neither layer"
                    p(tag, f"NUMBER {num} found in {where}: check page image")
        if r.get("source") == "figure" and "figure-read" not in r.get("flags", []):
            p(k, "figure value without figure-read flag")
    for row_id, msg in sum_checks(rec)[1]:
        p(row_id, msg)
    return problems


def main() -> int:
    """Check one pair of files, or every JSON in a folder against its PDF."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", nargs="?")
    ap.add_argument("json", nargs="?")
    ap.add_argument("--pdf-dir")
    ap.add_argument("--json-dir")
    a = ap.parse_args()
    pairs = []
    if a.pdf and a.json:
        pairs = [(Path(a.pdf), Path(a.json))]
    elif a.pdf_dir and a.json_dir:
        for j in sorted(Path(a.json_dir).glob("*.json")):
            rid = json.loads(j.read_text()).get("record_id", j.stem.split(".")[0])
            pdf = Path(a.pdf_dir) / f"{rid}.pdf"
            if pdf.exists():
                pairs.append((pdf, j))
            else:
                print(f"{rid}\t-\tPDF missing: {pdf}")
    else:
        ap.error("give PDF and JSON, or --pdf-dir and --json-dir")
    bad = 0
    for pdf, j in pairs:
        probs = check(pdf, j)
        bad += bool(probs)
        print(f"## {j.name}: {'OK' if not probs else str(len(probs)) + ' problem(s)'}")
        for line in probs:
            print("  " + line)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
