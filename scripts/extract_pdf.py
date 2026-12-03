#!/usr/bin/env python3
"""Extract the Cardiff Cultural Ontology & Dataset from the PDF on the `Pdf` branch.

The source PDF never enters main's working tree: it is read straight out of the
git object store (`git show <ref>:<path>`) and parsed in memory with pdfplumber.
Output: one CSV per table into data/, byte-for-byte reproducible for the same PDF.

Usage:
    .venv/bin/python scripts/extract_pdf.py
Requires: pdfplumber (see .venv), git checkout of this repo with the `Pdf`
branch ref available (origin/Pdf works too).

Table-extraction notes: cell text in the source PDF physically overflows into
neighbouring columns at the same baseline (drawn on top of the next column's
text), so naive cell-crop extraction interleaves characters. We instead walk
page chars in content-stream order — each drawn text run is contiguous in that
order — segment into runs, and assign each run to (row, column) by its start x
against the header row's cell x-ranges.
"""
from __future__ import annotations

import csv
import io
import re
import subprocess
import sys
from pathlib import Path

import pdfplumber

PDF_REF = "origin/Pdf"
PDF_PATH_IN_REF = "Cardiff Cultural Ontology & Dataset Tracker (4).pdf"

# One CSV per table, in page order.
TABLES = [
    "taxonomy_facets",
    "sites_venues",
    "events_festivals",
    "archives_resources",
    "data_sources",
    "organisations_agents",
]

# CSV column separators for run segmentation (tuned to the PDF's ~3pt Arial):
MAX_KERN_BACKWARD = 0.4      # chars overlap slightly within a word
MAX_GAP_FORWARD = 0.55       # larger gap with no space glyph -> new run (a
                             # space glyph in the stream keeps a run together;
                             # over-splitting is benign, under-splitting merges
                             # columns, so this is deliberately tight)
MAX_GLYPH_OVERLAP = 0.5      # next glyph starting more than this far inside
                             # the previous glyph -> separate text run (cell
                             # generators overlap columns; real kerning stays
                             # under ~0.3pt at this font size)
LINE_TOL = 1.0               # top delta within the same line


def fetch_pdf_bytes() -> bytes:
    """Read the PDF out of git's object store; it must not touch main's tree."""
    return subprocess.run(
        ["git", "show", f"{PDF_REF}:{PDF_PATH_IN_REF}"],
        check=True,
        capture_output=True,
    ).stdout


def segment_runs(chars):
    """Group page chars (content-stream order) into visually contiguous runs.

    A new run starts when the baseline changes, x moves backwards (overlap of a
    following draw on top of overflow text), or x jumps forward past the space
    threshold without a space glyph.
    """
    runs = []
    cur = []
    prev = None
    for ch in chars:
        if prev is not None:
            same_line = abs(ch["top"] - prev["top"]) <= LINE_TOL
            backward = ch["x0"] < prev["x0"] - MAX_KERN_BACKWARD
            gap = ch["x0"] - prev["x1"]
            overlap = prev["x1"] - ch["x0"]
            if not same_line or backward or gap > MAX_GAP_FORWARD or (
                prev["text"] != " " and overlap > MAX_GLYPH_OVERLAP
            ):
                runs.append(cur)
                cur = []
        cur.append(ch)
        prev = ch
    if cur:
        runs.append(cur)
    return runs


def run_to_text(run) -> str:
    return "".join(c["text"] for c in run).strip()


def assign_runs(page, table, header_row_idx):
    """Return (headers, data_rows) for one page's table.

    Rows above the header (title/subtitle/KPI strip) are ignored.
    """
    rows = table.rows
    header = rows[header_row_idx]
    columns = [(i, c) for i, c in enumerate(header.cells) if c is not None]
    col_bounds = [(i, c[0], c[2]) for i, c in columns]

    def col_for_x(x0):
        best, best_miss = None, None
        for i, left, right in col_bounds:
            if left <= x0 <= right:
                return i
            miss = left - x0 if x0 < left else x0 - right
            if best_miss is None or miss < best_miss:
                best, best_miss = i, miss
        return best

    headers = {i: "" for i, _, _ in col_bounds}
    # grid[row_idx][col_idx] = list of (top, x0, text) line fragments
    grid = {r: {i: [] for i, _, _ in col_bounds} for r in range(header_row_idx + 1, len(rows))}

    for r_idx, row in enumerate(rows):
        y0, y1 = row.bbox[1], row.bbox[3]
        # 0.5pt overlap tolerance between adjacent row bands
        band = [c for c in page.chars if y0 - 0.5 <= c["top"] < y1 + 0.5]
        for run in segment_runs(band):
            text = run_to_text(run)
            if not text:
                continue
            col = col_for_x(run[0]["x0"])
            if col is None:
                continue
            frag = (round(run[0]["top"], 2), round(run[0]["x0"], 2), text)
            if r_idx == header_row_idx:
                headers[col] = (headers[col] + " " + text).strip()
            elif r_idx > header_row_idx:
                grid[r_idx][col].append(frag)

    def join_lines(lines):
        """Unwrap soft-wrapped cell text. Hyphenated or URL wraps join directly;
        prose wraps join with a space."""
        out = ""
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if not out:
                out = line
                continue
            if out == line or out.endswith(" " + line) or out.endswith("-" + line):
                continue  # duplicate render of the same fragment (e.g. SITE-026)
            if out.endswith("-") or out.endswith("/"):
                out += line
            elif "://" in out and out.endswith(".") and line[:1].islower():
                out += line
            else:
                out += " " + line
        return out.strip()

    def cell_text2(frags):
        lines = [t for _, _, t in frags]
        return join_lines(lines)

    data_rows = []
    id_col = col_bounds[0][0]
    for r in range(header_row_idx + 1, len(rows)):
        vals = {i: cell_text2(grid[r][i]) for i, _, _ in col_bounds}
        if not any(vals.values()):
            continue
        if data_rows and not vals[id_col]:
            # Continuation of the previous record (row band split by a wrapped
            # cell, e.g. SITE-026's URL): append fragments, don't start a row.
            prev_row = data_rows[-1]
            merged = {}
            for i, _, _ in col_bounds:
                merged[i] = join_lines([prev_row[i], vals[i]]) if vals[i] else prev_row[i]
            data_rows[-1] = merged
        else:
            data_rows.append({i: vals[i] for i, _, _ in col_bounds})

    header_vals = [headers[i] for i, _, _ in col_bounds]
    rows = [[r[i] for i, _, _ in col_bounds] for r in data_rows]
    return header_vals, rows


def repair_absorbed_columns(headers, rows, taxonomy):
    """Repair cells where column k's value absorbed column k+1's text (the PDF
    draws the next cell flush against an overflowing one; both runs merge).

    Detection: column k+1 is empty while column k's value ends with a known
    value of column k+1 (longest-suffix match). Values known = taxonomy labels
    plus that column's values in the other rows. Two passes to stabilise.
    Splits are audited against the source dump before commit.
    """
    idx = {h: i for i, h in enumerate(headers)}

    def pool_for(col_i, skip):
        vals = set(taxonomy)
        for r_i, r in enumerate(rows):
            if r_i != skip and len(r) > col_i:
                for v in r[col_i].split("; "):
                    if v:
                        vals.add(v)
        return vals

    for _ in range(2):
        for r_i, r in enumerate(rows):
            for k in range(len(headers) - 1):
                if k + 1 >= len(r) or not r[k] or (k + 1 < len(r) and r[k + 1]):
                    continue
                pool = pool_for(k + 1, r_i)
                # absorb tails can be '; '-joined sequences of known values
                candidates = set(pool)
                pv = [v for v in pool if v]
                for a in pv:
                    for b in pv:
                        candidates.add(f"{a}; {b}")
                for a in pv:
                    for b in pv:
                        for c in pv:
                            candidates.add(f"{a}; {b}; {c}")
                best = None
                for v in candidates:
                    if v and r[k].endswith(v) and len(r[k]) > len(v):
                        if best is None or len(v) > len(best):
                            best = v
                if best:
                    prefix = r[k][: -len(best)].rstrip()
                    if prefix:
                        r[k] = prefix
                        r[k + 1] = best

    # Fallback: a single camel-joint ([a-z][A-Z]) marks two cells' text run
    # together when the absorbed value is not in any known pool. Only split on
    # exactly one transition; audited against the source dump.
    import re as _re
    for r in rows:
        for k in range(len(headers) - 1):
            if k + 1 >= len(r) or not r[k] or r[k + 1]:
                continue
            joints = list(_re.finditer(r"[a-z][A-Z]", r[k]))
            if len(joints) != 1:
                continue
            j = joints[0]
            prefix, tail = r[k][: j.start() + 1], r[k][j.start() + 1:]
            if prefix and tail and tail[:1].isupper() and not prefix.endswith(";"):
                r[k] = prefix
                r[k + 1] = tail
    return rows


def find_header_row(page, table):
    """Index of the table row whose first cell starts with a *_ID header."""
    for r_idx, row in enumerate(table.rows):
        y0, y1 = row.bbox[1], row.bbox[3]
        band = [c for c in page.chars if y0 - 0.5 <= c["top"] < y1 + 0.5]
        runs = segment_runs(band)
        if runs:
            first = run_to_text(runs[0])
            if re.fullmatch(r"[A-Za-z_]+_ID", first):
                return r_idx
    raise ValueError("header row not found")


def drop_empty_trailing_columns(headers, rows):
    n = len(headers)
    keep = [i for i in range(n) if headers[i] or any(r[i] for r in rows)]
    return [headers[i] for i in keep], [[r[i] for i in keep] for r in rows]


def merge_seeds(out_dir: Path):
    """Merge continuation-batch rows from data/seeds/<table>.csv into the
    extracted CSVs. Seed headers must match the extracted headers exactly, and
    seed IDs must continue the extracted sequence. Keeps re-runs
    byte-reproducible: extraction + fixed seeds -> identical output."""
    for path in sorted(out_dir.glob("*.csv")):
        seed_path = out_dir / "seeds" / path.name
        if not seed_path.exists():
            continue
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        with open(seed_path, newline="", encoding="utf-8") as f:
            seed_rows = list(csv.reader(f))
        if rows[0] != seed_rows[0]:
            raise ValueError(f"{seed_path}: header mismatch with {path}")
        existing_ids = {r[0] for r in rows[1:]}
        for r in seed_rows[1:]:
            if r[0] in existing_ids:
                raise ValueError(f"{seed_path}: duplicate ID {r[0]}")
            rows.append(r)
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(rows)
        print(f"{path.name}: +{len(seed_rows) - 1} seed rows")


def main():
    repo = Path(__file__).resolve().parent.parent
    out_dir = repo / "data"
    out_dir.mkdir(exist_ok=True)

    pdf_bytes = fetch_pdf_bytes()
    report = []
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        assert len(pdf.pages) == len(TABLES), (
            f"page count {len(pdf.pages)} != expected {len(TABLES)} tables"
        )
        for name, page in zip(TABLES, pdf.pages):
            tables = page.find_tables()
            if len(tables) != 1:
                raise ValueError(f"{name}: expected 1 table, found {len(tables)}")
            table = tables[0]
            h_idx = find_header_row(page, table)
            headers, rows = assign_runs(page, table, h_idx)
            headers, rows = drop_empty_trailing_columns(headers, rows)
            path = out_dir / f"{name}.csv"
            with open(path, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(headers)
                w.writerows(rows)
            report.append((name, len(headers), len(rows), path.name, headers, rows))

    taxonomy = {r[2] for _, _, _, _, _, rows in report if rows for r in rows}
    for name, ncols, nrows, fname, headers, rows in report:
        if name == "taxonomy_facets":
            continue
        rows = repair_absorbed_columns(headers, rows, taxonomy)
        path = out_dir / fname
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(headers)
            w.writerows(rows)

    for name, ncols, nrows, fname, _, _ in report:
        print(f"{fname}: {ncols} columns x {nrows} data rows")

    merge_seeds(out_dir)


if __name__ == "__main__":
    sys.exit(main())
