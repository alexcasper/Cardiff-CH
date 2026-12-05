# Cardiff-CH Cultural Ontology — overview, schema and table index

Dataset of Cardiff (Wales) cultural heritage: organisations, sites and venues, events and festivals, archives and resources, data sources, and the controlled taxonomy. Repository: github.com/alexcasper/Cardiff-CH.

## Tables (row counts)

- Organisations & Agents (ORG-): 297 rows — digest `01-organisations_agents.md`
- Sites & Venues (SITE-): 289 rows — digest `02-sites_venues.md`
- Events & Festivals (EVT-): 209 rows — digest `03-events_festivals.md`
- Archives & Resources (RES-): 384 rows — digest `04-archives_resources.md`
- Data Sources (SRC-): 49 rows — digest `05-data_sources.md`
- Taxonomy Facets (FAC-): 27 rows — digest `06-taxonomy_facets.md`

Provenance log: `data/SOURCES.md` (225 batch sections).

## Schema contract (docs/FORMAT.md, verbatim)

# Dataset Format — schema of record

The dataset lives in the PDF `Cardiff Cultural Ontology & Dataset Tracker (4).pdf`
on the **`Pdf` branch** (never in `main`'s tree). `scripts/extract_pdf.py` turns it
into one CSV per table under `data/`. **The PDF's own table layout is the schema of
record**: column names, order, and value conventions below are exactly what the
PDF uses. Continuation batches must match this contract without changing it.

## Tables

| File | Rows | ID prefix | Columns |
|---|---|---|---|
| `data/taxonomy_facets.csv` | 27 | `FAC-` | Term_ID, Facet, Label_EN, Label_CY, Standards_Mapping, Scope_Notes |
| `data/sites_venues.csv` | 38 | `SITE-` | Site_ID, Name_EN, Name_CY, Core_Class, District, Discipline, Scale_Governance, Language_Provision, Access, Parent_Site_ID, Website, Source_Provenance, Last_Verified |
| `data/events_festivals.csv` | 20 | `EVT-` | Event_ID, Event_Name_EN, Event_Name_CY, Primary_Site_ID, Venue_Notes, Discipline, Scale_Governance, Language_Provision, Timing_Recurrence, Access, Website |
| `data/archives_resources.csv` | 11 | `RES-` | Resource_ID, Resource_Name_EN, Resource_Name_CY, Custodian_Agent, Resource_Type, Discipline, Language_Provision, Access, URL, Notes |
| `data/data_sources.csv` | 13 | `SRC-` | Source_ID, Dataset_Name, Pipeline_Layer, Format_Endpoint, Bilingual_Support, Licence, Priority, Status, URL, Notes |
| `data/organisations_agents.csv` | 15 | `ORG-` | Org_ID, Name_EN, Name_CY, Org_Type, Scale_Governance, Primary_Discipline, District_Base, Language_Provision, Key_Roles_Relationships, Website, Source_Provenance |

Row counts are the real data rows in the PDF (see "KPI strips" below).

## Value conventions

- **IDs**: zero-padded sequential `PREFIX-NNN`, starting at 001 per table.
  New entries continue the sequence (no re-use, no renumbering).
- **Vocabulary columns** (`District`, `Discipline`, `Scale_Governance`,
  `Language_Provision`, `Access`, `Core_Class`, `Priority`, `Status`, `Facet`)
  draw their values from the taxonomy table (`taxonomy_facets.csv`); keep
  spellings identical.
- **Multi-value cells** use `; ` as the separator (e.g.
  `Visual Arts; Heritage & Archaeology`, `Bilingual; BSL-Interpreted`).
- **Bilingual naming**: every EN name column is paired with a CY (Welsh) column.
  Where no distinct Welsh name exists the EN/brand name is repeated (e.g. `g39`).
- **Provenance**: sites and orgs carry `Source_Provenance` + `Last_Verified`
  (`YYYY-MM-DD`). Tables without a provenance column cite sources in
  `data/SOURCES.md` (per batch, per entry).
- **Cross-references**: `Primary_Site_ID` / `Parent_Site_ID` / `Custodian_Agent`
  reference `SITE-` IDs or agent names as strings.
- **Dates**: ISO `YYYY-MM-DD`; recurring timings are prose in
  `Timing_Recurrence` (e.g. `Annual (October; 7–11 Oct 2026)`).
- **Empty cells** are empty strings (`Parent_Site_ID` is empty for all
  PDF-era rows).
- URLs include the trailing slash as printed in the PDF.

## KPI strips

Each PDF page has a summary strip (e.g. `TOTAL SITES & VENUES = 32`). These are
decorative and **not extracted**; they can disagree with the data (the sites
KPI says 32 but the table holds SITE-001…SITE-038). CSV row counts are the
authoritative numbers.

## Extraction notes

- Cell text in the PDF physically overflows into neighbouring columns, so the
  script segments text runs in content-stream order and assigns each run by its
  start x-position against the header row's column boundaries.
- Wrapped rows (e.g. SITE-026's long URL) are merged back into their parent
  record; soft hyphen/URL wraps join without a space, prose wraps with a space;
  duplicated render fragments are dropped.
- Continuation batches are stored under `data/seeds/<table>.csv` (same headers)
  and merged by the script after extraction, so a re-run reproduces `data/`
  byte-for-byte from the same PDF + seeds.
