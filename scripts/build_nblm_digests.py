#!/usr/bin/env python3
"""Build NotebookLM source digests (one markdown file per table) from data/*.csv.

Reads data/<table>.csv (extracted PDF rows + continuation seeds), docs/FORMAT.md
and data/SOURCES.md; writes research/nblm-sources/<NN>-<table>.md plus an
overview digest. Deterministic: same inputs -> same bytes (no timestamps).
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "nblm-sources"

TABLES = [
    ("organisations_agents", "ORG", "Organisations & Agents", 2),
    ("sites_venues", "SITE", "Sites & Venues", 1),
    ("events_festivals", "EVT", "Events & Festivals", 1),
    ("archives_resources", "RES", "Archives & Resources", 1),
    ("data_sources", "SRC", "Data Sources", 1),
    ("taxonomy_facets", "FAC", "Taxonomy Facets", 2),
]
# column index used as the row heading (after the ID column)
TITLE_COL = {"taxonomy_facets": 2}


def read(name):
    with open(ROOT / "data" / f"{name}.csv", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def seed_ids(name):
    p = ROOT / "data" / "seeds" / f"{name}.csv"
    if not p.exists():
        return set()
    with open(p, encoding="utf-8-sig", newline="") as f:
        return {r[0] for r in list(csv.reader(f))[1:] if r}


def sources_sections():
    text = (ROOT / "data" / "SOURCES.md").read_text(encoding="utf-8")
    parts = re.split(r"(?m)^(# .+)$", text)
    secs = []
    for i in range(1, len(parts), 2):
        secs.append((parts[i][2:].strip(), parts[i + 1]))
    return secs


def provenance(prefix, secs):
    hits = [h for h, body in secs if re.search(rf"\b{prefix}-\d{{3}}\b", body)]
    return hits


def counts(values):
    c = {}
    for v in values:
        for part in [p.strip() for p in v.split(";")] if v else []:
            if part:
                c[part] = c.get(part, 0) + 1
    return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))


def digest(name, prefix, label, secs):
    hdr, rows = read(name)
    seeds = seed_ids(name)
    tcol = TITLE_COL.get(name, 1)
    n_pdf = sum(1 for r in rows if r[0] not in seeds)
    lines = [
        f"# Cardiff-CH Cultural Ontology — {label} ({prefix}-) digest",
        "",
        f"Source table: `data/{name}.csv` in github.com/alexcasper/Cardiff-CH (branch main).",
        f"**Row count: {len(rows)}** ({n_pdf} extracted from the PDF tracker, "
        f"{len(rows) - n_pdf} added in verified continuation batches). "
        f"IDs run {rows[0][0]} to {rows[-1][0]}.",
        f"Columns ({len(hdr)}): {', '.join(hdr)}.",
        "",
    ]
    # facet summaries for vocabulary-like columns
    vocab = [c for c in hdr if c in (
        "Core_Class", "District", "District_Base", "Discipline", "Primary_Discipline",
        "Scale_Governance", "Language_Provision", "Access", "Resource_Type", "Org_Type",
        "Pipeline_Layer", "Priority", "Status", "Facet", "Custodian_Agent")]
    if vocab:
        lines += ["## Summary counts", ""]
        for c in vocab:
            i = hdr.index(c)
            top = counts([r[i] for r in rows])[:12]
            lines.append(f"- **{c}** (top values): " + "; ".join(f"{k} ({v})" for k, v in top))
        lines.append("")
    lines += [f"## Entries ({len(rows)})", ""]
    for r in rows:
        lines.append(f"### {r[0]} — {r[tcol]}")
        for c, v in zip(hdr[1:], r[1:]):
            if v and hdr.index(c) != tcol:
                lines.append(f"- {c.replace('_', ' ')}: {v}")
        lines.append("")
    prov = provenance(prefix, secs)
    lines += [
        "## Provenance",
        "",
        "Rows marked as continuation entries were added in batches; each batch's per-entry "
        "source URLs and access dates are recorded in `data/SOURCES.md`. "
        f"{len(prov)} SOURCES.md sections cite {prefix}- IDs:",
        "",
    ]
    lines += [f"- {h}" for h in prov]
    lines += ["", "Schema contract: `docs/FORMAT.md`. PDF of record: `Cardiff Cultural Ontology & "
              "Dataset Tracker (4).pdf` on the repository's `Pdf` branch.", ""]
    return "\n".join(lines), len(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    secs = sources_sections()
    summary = []
    for n, (name, prefix, label, _) in enumerate(TABLES, start=1):
        text, nrows = digest(name, prefix, label, secs)
        fn = OUT / f"{n:02d}-{name}.md"
        fn.write_text(text, encoding="utf-8")
        summary.append((fn.name, label, prefix, nrows, len(text.split())))
    fmt = (ROOT / "docs" / "FORMAT.md").read_text(encoding="utf-8")
    ov = ["# Cardiff-CH Cultural Ontology — overview, schema and table index", "",
          "Dataset of Cardiff (Wales) cultural heritage: organisations, sites and venues, events "
          "and festivals, archives and resources, data sources, and the controlled taxonomy. "
          "Repository: github.com/alexcasper/Cardiff-CH.", "", "## Tables (row counts)", ""]
    ov += [f"- {label} ({prefix}-): {nrows} rows — digest `{fn}`" for fn, label, prefix, nrows, _ in summary]
    ov += ["", f"Provenance log: `data/SOURCES.md` ({len(secs)} batch sections).", "",
           "## Schema contract (docs/FORMAT.md, verbatim)", "", fmt]
    (OUT / "00-overview-schema.md").write_text("\n".join(ov), encoding="utf-8")
    for fn, label, prefix, nrows, words in summary:
        print(f"{fn}\t{nrows} rows\t{words} words")
    print(f"00-overview-schema.md\t{len(secs)} SOURCES sections")


if __name__ == "__main__":
    main()
