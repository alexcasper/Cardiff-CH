# Cardiff-CH

Cardiff Cultural Ontology & Dataset — structured CSV extract of the dataset
tracked in `Cardiff Cultural Ontology & Dataset Tracker (4).pdf`.

- **Source PDF**: kept on the **`Pdf` branch** only; it is never committed to
  `main`. The extraction script reads it straight out of git's object store.
- **Data**: `data/*.csv` — one CSV per table (see `docs/FORMAT.md` for the
  schema contract).
- **Continuation batches**: new entries go in `data/seeds/<table>.csv` and are
  merged into `data/*.csv` by the script.

## Re-running the extraction

```bash
python3 -m venv .venv            # once
.venv/bin/pip install pdfplumber # once
.venv/bin/python scripts/extract_pdf.py
```

Requires the `Pdf` branch ref locally or as `origin/Pdf`. The script fetches
the PDF via `git show`, parses it with pdfplumber, writes `data/*.csv`, then
merges any `data/seeds/*.csv`. Rerunning is byte-for-byte reproducible for the
same PDF + seeds. Every run prints a per-table row/column count; if the PDF
changes shape (page or table count), the script fails loudly instead of
silently emitting a partial dataset.
