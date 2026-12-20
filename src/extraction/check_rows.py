"""Automatic checks for one extraction file (see docs/extraction_manual.md, section 6).

Usage:
    python src/extraction/check_rows.py path/to/paper.pdf path/to/record.passA.json
    python src/extraction/check_rows.py --pdf-dir data/raw/fulltext --json-dir data/interim/extraction

Prints one line per problem. Exit code 1 if any row fails a check.
No data is written anywhere; the checks only read the PDF and the JSON.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

import pymupdf  # PyMuPDF
import pymupdf4llm

FAMILIES = {"P", "R", "S", "W"}
STAGES = {"encounter", "approach", "attack", "kill", "loss"}
AGGREGATIONS = {"pooled counts", "mean of unit rates", "ratio of means", "single value"}
SOURCES = {"text", "table", "figure"}
OUTCOMES = {"main", "rates", "context", "exclude"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = re.sub(r"[\u2010-\u2015\u2212]", "-", s)
    s = re.sub(r"-\s*\n\s*", "", s)  # join words split across lines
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
    n = len(q)
    if not n:
        return 0.0
    best, step = 0.0, max(1, n // 4)
    for i in range(0, max(1, len(t) - n + 1), step):
        r = SequenceMatcher(None, q, t[i : i + n + 10]).ratio()
        best = max(best, r)
        if best > 0.97:
            break
    return best


def numbers_in(s: str) -> list[str]:
    return [x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*", s or "")]


def check(pdf: Path, rec_path: Path) -> list[str]:
    rec = json.loads(rec_path.read_text())
    raw, md = text_layers(pdf)
    problems: list[str] = []
    rid = rec.get("record_id", rec_path.stem)

    def p(row_id, msg):
        problems.append(f"{rid}\t{row_id}\t{msg}")

    # Scanned PDFs (e.g. JSTOR) carry an invisible OCR layer that pymupdf4llm skips. When the
    # markdown layer is much shorter than the raw text, only the raw layer can be checked, and
    # every number needs a look at the page image.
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

    for r in rec.get("rows", []):
        k = r.get("row_id", "?")
        fam = r.get("family")
        if fam not in FAMILIES:
            p(k, f"family {fam!r} not in P/R/S/W")
        for st in ("stage_from", "stage_to"):
            if r.get(st) and r[st] not in STAGES:
                p(k, f"{st} {r[st]!r} not a stage")
        if r.get("aggregation") not in AGGREGATIONS:
            p(k, f"aggregation {r.get('aggregation')!r} not allowed")
        if r.get("source") not in SOURCES:
            p(k, f"source {r.get('source')!r} not text/table/figure")
        if not r.get("unit"):
            p(k, "missing denominator unit")

        n_try, n_ok, val = r.get("n_tries"), r.get("n_success"), r.get("value_reported")
        if fam == "P" and n_try is None:
            p(k, "P row without n_tries")
        if n_try is not None and n_ok is not None:
            if n_ok > n_try:
                p(k, f"n_success {n_ok} > n_tries {n_try}")
            if val is not None and r.get("value_type", "").startswith("%") and r.get("aggregation") == "pooled counts":
                calc = 100 * n_ok / n_try if n_try else float("nan")
                if abs(calc - val) > 0.6:
                    p(k, f"ARITHMETIC {n_ok}/{n_try} = {calc:.1f}% but reported {val}%")
        if r.get("derived") and not r.get("derived_formula"):
            p(k, "derived value without derived_formula")

        # Provenance: quote must exist; every number in it must be in BOTH text layers
        q = norm(r.get("quote", ""))
        if len(q) < 15 and r.get("source") != "figure":
            p(k, "quote too short to verify (<15 characters): give a full sentence or table row")
        if q and q not in raw and q not in md:
            f = max(fuzzy_in(q, raw), fuzzy_in(q, md))
            if f < 0.85:
                p(k, f"QUOTE not found (best match {f:.2f})")
            else:
                p(k, f"quote matched only fuzzily ({f:.2f}): OCR error likely, check page image")
        for num in numbers_in(r.get("quote", "")):
            in_raw, in_md = num in raw, num in md
            if not (in_raw and in_md):
                where = "markdown only" if in_md else "raw text only" if in_raw else "neither layer"
                p(k, f"NUMBER {num} found in {where}: check page image")
        if r.get("source") == "figure" and "figure-read" not in r.get("flags", []):
            p(k, "figure value without figure-read flag")
    return problems


def main() -> int:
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
