#!/usr/bin/env python3
"""
Merge Web of Science tab-delimited exports from the four search modules,
deduplicate across modules, keep a record of which modules found each paper,
and write one ASReview-ready CSV per screening project.

Folder layout (one sub-folder per module, one or more export files in each):
    data/HT/*.txt   human terrestrial
    data/HA/*.txt   human aquatic
    data/NT/*.txt   natural terrestrial
    data/NA/*.txt   natural aquatic

Export from Web of Science as: Export > Tab delimited file > Full Record,
in batches of up to 1000 records.

Usage:
    pip install pandas
    python merge_wos_exports.py --data data --out screening
"""
import argparse
import csv
import glob
import os
import re

import pandas as pd

MODULES = ["HT", "HA", "NT", "NA"]  # priority order for assigning a screening project
# Web of Science field codes: UT record id, DI DOI, TI title, AB abstract, AU authors, PY year,
# SO journal, DE author keywords, ID Keywords Plus, WC subject category, DT type, LA language
KEEP = ["UT", "DI", "TI", "AB", "AU", "PY", "SO", "DE", "ID", "WC", "DT", "LA"]


def read_wos(path):
    """Read one WoS tab-delimited export, trying the encodings WoS uses."""
    last_err = None
    for enc in ("utf-8-sig", "utf-16", "latin-1"):
        try:
            df = pd.read_csv(path, sep="\t", dtype=str, encoding=enc,
                             quoting=csv.QUOTE_NONE, keep_default_na=False)
            if "UT" in df.columns and "TI" in df.columns:
                return df
        except Exception as err:  # try the next encoding
            last_err = err
    raise RuntimeError(f"Could not read {path}: {last_err}")


def norm_title(t):
    """Title reduced to lower-case letters and digits, so punctuation and spacing can't hide a match."""
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def norm_doi(d):
    """DOI in lower case and without the https://doi.org/ prefix."""
    return (d or "").strip().lower().replace("https://doi.org/", "")


def main():
    """Read every export, link duplicates, and write one CSV of all records and one per module."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", default="screening")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    frames = []
    for m in MODULES:
        files = sorted(glob.glob(os.path.join(args.data, m, "*.txt")))
        if not files:
            print(f"[{m}] no files found, skipping")
            continue
        parts = []
        for f in files:
            df = read_wos(f)
            for col in KEEP:
                if col not in df.columns:
                    df[col] = ""
            parts.append(df[KEEP].copy())
        mod = pd.concat(parts, ignore_index=True)
        mod["module"] = m
        print(f"[{m}] {len(files)} file(s), {len(mod)} rows read")
        frames.append(mod)
    if not frames:
        raise SystemExit("No input files found.")

    all_rows = pd.concat(frames, ignore_index=True)
    all_rows["doi_n"] = all_rows["DI"].map(norm_doi)
    # The year is part of the title key: the same title in another year may be another paper.
    all_rows["title_n"] = all_rows["TI"].map(norm_title) + all_rows["PY"].fillna("")

    # Same paper = same UT, else same DOI, else same normalised title + year.
    key = all_rows["UT"].where(all_rows["UT"] != "", None)
    key = key.fillna(all_rows["doi_n"].where(all_rows["doi_n"] != "", None))
    key = key.fillna(all_rows["title_n"])
    all_rows["key"] = key
    # Link records that share a DOI or title even if their UT differs.
    for col in ("doi_n", "title_n"):
        sub = all_rows[all_rows[col] != ""]
        first = sub.groupby(col)["key"].transform("first")
        all_rows.loc[sub.index, "key"] = first

    # Per-module raw vs unique counts (within-module duplicates collapse here)
    print("\nWithin-module unique records:")
    for m in MODULES:
        s = all_rows[all_rows["module"] == m]
        if len(s):
            print(f"  {m}: {s['key'].nunique()} unique of {len(s)} rows")

    mods = (all_rows.groupby("key")["module"]
            .agg(lambda x: "|".join(sorted(set(x), key=MODULES.index))))
    # The first copy is kept, so a paper found by several modules keeps the text of the first in MODULES.
    merged = all_rows.drop_duplicates("key").set_index("key")
    merged["modules"] = mods
    merged["n_modules"] = merged["modules"].str.count(r"\|") + 1
    # Each paper is screened once, in the first module (in MODULES order) that found it.
    merged["screen_project"] = merged["modules"].map(
        lambda s: next(m for m in MODULES if m in s.split("|")))
    merged["no_abstract"] = (merged["AB"].str.strip() == "").astype(int)
    merged = merged.reset_index(drop=True)

    out = pd.DataFrame({
        "title": merged["TI"], "abstract": merged["AB"],
        "authors": merged["AU"], "year": merged["PY"], "doi": merged["DI"],
        "keywords": merged["DE"], "source": merged["SO"],
        "wos_category": merged["WC"], "doc_type": merged["DT"],
        "ut": merged["UT"], "modules": merged["modules"],
        "n_modules": merged["n_modules"], "no_abstract": merged["no_abstract"],
        "screen_project": merged["screen_project"],
    })
    print(f"\nTotal unique records across modules: {len(out)}")
    print(f"Records found by more than one module: {(out['n_modules'] > 1).sum()}")
    print(f"Records with no abstract: {out['no_abstract'].sum()}")
    print("\nOverlap (modules found by):")
    print(out["modules"].value_counts().to_string())

    out.to_csv(os.path.join(args.out, "all_unique_records.csv"), index=False)
    for m in MODULES:
        sub = out[out["screen_project"] == m]
        if len(sub):
            path = os.path.join(args.out, f"asreview_{m}.csv")
            sub.to_csv(path, index=False)
            print(f"Wrote {path} ({len(sub)} records)")


if __name__ == "__main__":
    main()
