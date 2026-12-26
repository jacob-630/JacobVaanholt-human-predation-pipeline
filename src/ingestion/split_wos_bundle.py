#!/usr/bin/env python3
"""
Split a bundled Web of Science export into per-module batch files.

The bundle is several WoS tab-delimited exports joined into one file, each
preceded by a marker line such as:
    #####FILE: HA/HA_0001-1000.txt
It is used when exports are pulled in the browser and saved as one download
instead of one save dialog per batch. Each section is written to
<out>/<relative path> exactly as WoS returned it, so merge_wos_exports.py can
read the result like any other export.

Usage:
    python split_wos_bundle.py WoS_HA_NT_NA_export.txt --out data/raw/WoS
"""
import argparse
import os

MARK = "#####FILE: "


def main():
    """Cut the bundle at its marker lines and write each section to its own file."""
    ap = argparse.ArgumentParser()
    ap.add_argument("bundle")
    ap.add_argument("--out", default="data/raw/WoS")
    args = ap.parse_args()

    sections, name, buf = [], None, []
    with open(args.bundle, encoding="utf-8-sig", newline="") as fh:
        for line in fh:
            if line.startswith(MARK):
                if name:
                    sections.append((name, buf))
                name, buf = line[len(MARK):].strip(), []
            elif name:
                buf.append(line)
    if name:
        sections.append((name, buf))
    if not sections:
        raise SystemExit("No '#####FILE:' markers found.")

    for name, lines in sections:
        # Never write outside the output folder, whatever the marker line says.
        if ".." in name or os.path.isabs(name):
            raise SystemExit(f"Refusing unsafe path: {name}")
        path = os.path.join(args.out, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.writelines(lines)
        # The first line holds the column names, so it is not counted.
        n = sum(1 for l in lines[1:] if l.strip())
        print(f"{path}: {n} records")


if __name__ == "__main__":
    main()
