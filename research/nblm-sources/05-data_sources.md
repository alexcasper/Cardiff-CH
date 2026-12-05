# Cardiff-CH Cultural Ontology — Data Sources (SRC-) digest

Source table: `data/data_sources.csv` in github.com/alexcasper/Cardiff-CH (branch main).
**Row count: 49** (13 extracted from the PDF tracker, 36 added in verified continuation batches). IDs run SRC-001 to SRC-049.
Columns (10): Source_ID, Dataset_Name, Pipeline_Layer, Format_Endpoint, Bilingual_Support, Licence, Priority, Status, URL, Notes.

## Summary counts

- **Pipeline_Layer** (top values): 1. Statutory Heritage (GIS) (13); 2. Linked Open Data (11); 4. Resources & Archives (10); 4. Resources & Orgs (7); 3. Dynamic Events (3); 4. Resources & Statistics (3); 2. Linked Open Data & Grassroots (2)
- **Priority** (top values): Medium (27); High (11); Low (11)
- **Status** (top values): To Ingest (43); Planned (6)

## Entries (49)

### SRC-001 — DataMapWales — Cadw Listed Buildings & Historic Assets
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: GeoJSON / CSV / GeoPackage / WFS
- Bilingual Support: Yes (Name_cy, BroadClass_cy)
- Licence: Open Government Licence (OGL)
- Priority: High
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/inspire-wg:Cadw_ListedBuildings
- Notes: Filter by UnitaryAuthority = Cardiff; includes Easting/Northing/geom

### SRC-002 — Cardiff Council Conservation Areas & Local Heritage List
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: PDF / Web / GIS
- Bilingual Support: Partial
- Licence: Public / Council
- Priority: High
- Status: To Ingest
- URL: https://www.cardiffldp.co.uk/local-list/
- Notes: 27 Conservation Areas + ~300 Locally Listed Buildings

### SRC-003 — Coflein / National Monuments Record of Wales (RCAHMW)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: DataMapWales GIS Layer / Web
- Bilingual Support: Partial
- Licence: OGL (Verify Commercial/Reuse Terms)
- Priority: Medium
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/geonode:rcahmw_nmrw_terrestrialsites_rcahmw_bng
- Notes: Archaeological and historic environment records

### SRC-004 — Wikidata (Cardiff Cultural Entities)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: SPARQL Endpoint (JSON/CSV)
- Bilingual Support: Yes (@cy / @en)
- Licence: CC0
- Priority: High
- Status: To Ingest
- URL: https://query.wikidata.org/
- Notes: Query wdt:P131 wd:Q10690; reconciliation hub for Cadw/OSM/Coflein IDs

### SRC-005 — SNARC — Semantic Name Authority Repository Cymru
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: Wikibase / SPARQL
- Bilingual Support: Yes (Standardised @cy/@en)CC0 / Open
- Priority: High
- Status: To Ingest
- URL: https://snarc-llgc.wikibase.cloud/wiki/Main_Page
- Notes: National Library of Wales; 167,000+ Welsh heritage & place-name items

### SRC-006 — OpenStreetMap (Cardiff Cultural POIs)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: Overpass API (GeoJSON)
- Bilingual Support: Partial (name:cy tags)
- Licence: ODbL
- Priority: High
- Status: To Ingest
- URL: https://overpass-turbo.eu/
- Notes: Captures grassroots music venues, galleries, murals, community hubs

### SRC-007 — Venue Schema.org JSON-LD Harvesters
- Pipeline Layer: 3. Dynamic Events
- Format Endpoint: Python (extruct / BeautifulSoup)
- Bilingual Support: Varies by Venue
- Licence: Public Web Metadata
- Priority: Medium
- Status: Planned
- Notes: Target top 20–30 Cardiff venue "What's On" pages on weekly schedule

### SRC-008 — Ticketing & Aggregator APIs (The List / Eventbrite / Skiddle)
- Pipeline Layer: 3. Dynamic Events
- Format Endpoint: REST APIs (JSON)
- Bilingual Support: Mostly English
- Licence: API Terms
- Priority: Low
- Status: Planned
- Notes: Filter by Cardiff coordinates for gigs and independent workshops

### SRC-009 — Arts Council of Wales / 360Giving Grant Data
- Pipeline Layer: 4. Resources & Orgs
- Format Endpoint: CSV / JSON
- Bilingual Support: Partial
- Licence: Open Data
- Priority: Medium
- Status: To Ingest
- URL: https://grantnav.threesixtygiving.org/
- Notes: Surface active Cardiff collectives, touring companies, and festivals

### SRC-010 — Archives Wales (Archifau Cymru)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: Web Directory / EAD Catalogues
- Bilingual Support: Yes
- Licence: Public / Institutional
- Priority: Medium
- Status: To Ingest
- URL: https://archives.wales/
- Notes: Aggregated directory of Welsh archive repositories including Cardiff University and RWCMD.

### SRC-011 — People's Collection Wales
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: Web / Open API & Media Collections
- Bilingual Support: Yes
- Licence: Mixed / Open Heritage
- Priority: Medium
- Status: To Ingest
- URL: https://www.peoplescollection.wales/
- Notes: Rich community heritage items tagged for Cardiff (tag 2203).

### SRC-012 — Creative Cardiff Directory
- Pipeline Layer: 2. Linked Open Data & Grassroots
- Format Endpoint: Web Directory
- Bilingual Support: Partial
- Licence: Public / Institutional
- Priority: Medium
- Status: To Ingest
- URL: https://creativecardiff.org.uk/
- Notes: Cardiff University-led network mapping independent creatives, cultural landmarks, and grassroots spaces.

### SRC-013 — Historic Wales Portal (Cadw / Heneb / RCAHMW)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: ArcGIS Hub / GeoJSON / Shapefile
- Bilingual Support: Yes (Bilingual)
- Licence: Open Government Licence (OGL)
- Priority: High
- Status: To Ingest
- URL: https://www.historicwales.gov.uk/
- Notes: Unified map portal with heritage layers, boundaries, and georeferenced 1st Ed. OS & Glamorganshire enclosure maps

### SRC-014 — NLW Digital Collections — discover.library.wales (IIIF)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: IIIF Presentation & Image API (JSON-LD) / OAI-PMH
- Bilingual Support: Yes (Bilingual interface; Welsh and English metadata)
- Licence: OGL (Varies by Item; NLW Open Data)
- Priority: High
- Status: To Ingest
- URL: https://discover.library.wales/
- Notes: Millions of digitised Welsh items (photos maps manuscripts); Cardiff cultural history collections; IIIF manifests at dams.llgc.org.uk/iiif/; query discover.library.wales for Cardiff-tagged items

### SRC-015 — Welsh Newspapers Online (Papurau Newydd Cymru)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: IIIF (JSON-LD) / Full-text OCR (JSON)
- Bilingual Support: Yes (Bilingual; Welsh and English newspaper titles)
- Licence: OGL / NLW
- Priority: Medium
- Status: To Ingest
- URL: https://newspapers.library.wales/
- Notes: 15 million Welsh newspaper articles 1804+; Cardiff cultural event press coverage; IIIF newspaper API at dams.llgc.org.uk/iiif/newspapers/; OCR full-text searchable

### SRC-016 — Europeana API (Welsh and Cardiff cultural heritage)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: REST API (JSON-LD) / SPARQL / OAI-PMH / IIIF
- Bilingual Support: Partial (multilingual; no dedicated @cy field; Welsh items via DATA_PROVIDER filter)
- Licence: CC0 (Metadata) / Varies (Media)
- Priority: Medium
- Status: To Ingest
- URL: https://api.europeana.eu/
- Notes: 60M+ digitised heritage items; 61000+ Cardiff-tagged records verified; query ?country=wales or DATA_PROVIDER filter; free API key required; SPARQL at sparql.europeana.eu

### SRC-017 — StatsWales Public API v2 (Cultural Participation Data)
- Pipeline Layer: 4. Resources & Statistics
- Format Endpoint: REST API (JSON / CSV); bilingual via ?lang=cy parameter
- Bilingual Support: Yes (?lang=cy for Welsh labels; OAS 3.1 documented)
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://api.stats.gov.wales/v2/
- Notes: 836 datasets (live 2026-12-03); National Survey for Wales arts/heritage/museum visits by local authority; surface Cardiff cultural participation rates; dataset IDs from /v2/ index endpoint

### SRC-018 — Cardiff Council Open Data Portal
- Pipeline Layer: 4. Resources & Orgs
- Format Endpoint: CSV / XLS (download)
- Bilingual Support: Partial (English primary; some Welsh headings)
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://foi.cardiff.gov.uk/ENG/Pages/OpenData.aspx
- Notes: Libraries Footfall (all Cardiff libraries by month); Land and Building Assets; Wedding Premises (licensed cultural venues); Cardiff Council Dataset Register; all OGL

### SRC-019 — DataMapWales — Cadw Scheduled Ancient Monuments (SAM)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: GeoJSON / WFS / CSV / GML (DataMapWales GeoServer)
- Bilingual Support: Yes (Name_cy; Cadw bilingual dataset; layer page bilingual)
- Licence: Open Government Licence (OGL)
- Priority: High
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/inspire-wg:Cadw_SAM
- Notes: 4000+ Scheduled Monuments in Wales; live dataset; GeoJSON WFS: datamap.gov.wales/geoserver/ows?service=WFS&typename=inspire-wg:Cadw_SAM&outputFormat=json; filter by UnitaryAuthority=Cardiff; distinct from Listed Buildings (SRC-001) and Historic Wales Portal (SRC-013)

### SRC-020 — DataMapWales — Cadw Registered Historic Parks and Gardens (RHPG)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: GeoJSON / WFS / GeoPackage / Shapefile (DataMapWales GeoServer)
- Bilingual Support: Yes (Bilingual; layer page bilingual; OGL Cadw data)
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/geonode:GWC21_Royal_Historic_Parks_and_Gardens
- Notes: Almost 400 Registered Historic Parks and Gardens in Wales; statutory from 2021 (Historic Environment (Wales) Act 2016); WFS typename=geonode:GWC21_Royal_Historic_Parks_and_Gardens; filter by localautho/unitary for Cardiff; includes Bute Park and Roath Park

### SRC-021 — National Lottery Heritage Fund — Open Grants Data
- Pipeline Layer: 4. Resources & Orgs
- Format Endpoint: CSV (direct download) / 360Giving JSON (GrantNav)
- Bilingual Support: Partial (English primary; Welsh organisation names where applicable)
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://www.heritagefund.org.uk/about/insight/open-data
- Notes: National Lottery Heritage Fund grants since 1994; CSV updated quarterly; filter by local authority=Cardiff; distinct from ACW/360Giving (SRC-009); includes Cardiff Market Restoration Project and other major Cardiff heritage grants

### SRC-022 — VIAF REST API (Welsh cultural authority records)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: REST API (JSON / XML / RDF) + SRU
- Bilingual Support: Partial (multilingual; Welsh authority records via NLW source code)
- Licence: CC0 (Metadata) / OCLC API Terms
- Priority: Medium
- Status: To Ingest
- URL: https://viaf.org/
- Notes: Virtual International Authority File; NLW is VIAF participant (source code NLW); AutoSuggest: viaf.org/viaf/AutoSuggest?query=; full record JSON: viaf.org/viaf/{id}/viaf.json; use for person/org name reconciliation across Cadw/NLW/Wikidata IDs; API docs at developer.api.oclc.org/viaf-api

### SRC-023 — DataMapWales — WIMD 2019 (Welsh Index of Multiple Deprivation)
- Pipeline Layer: 4. Resources & Statistics
- Format Endpoint: GeoJSON / WFS / CSV / GML (DataMapWales GeoServer)
- Bilingual Support: Partial (English in GIS layer; Welsh labels via StatsWales API SRC-017)
- Licence: Open Government Licence (OGL)
- Priority: Low
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/inspire-wg:wimd2019_overall
- Notes: WIMD 2019 overall deprivation scores for 1909 LSOAs in Wales; WFS GeoJSON and CSV from DataMapWales; filter by unitary=Cardiff; Access to Services domain relevant to cultural participation gaps; individual domain layers at /layergroups/inspire-wg:WelshIndexOfMultipleDeprivationWIMD2019; also queryable via StatsWales API (SRC-017)

### SRC-024 — Standard Welsh Place-names Dataset (Welsh Language Commissioner)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: GeoJSON / WFS / Excel (DataMapWales GeoServer)
- Bilingual Support: Yes (Standard Welsh and English forms; Welsh-first field names)
- Licence: Open Government Licence (OGL)
- Priority: High
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/geonode:wg_placenames
- Notes: Commissioner's standardised Welsh place-names with English forms and type; 61 Cardiff features verified 2026-12-03 via WFS CQL_FILTER=awdurdod_lleol_saesneg='Cardiff' (e.g. Rhath Y / Roath; Rhiwbeina / Rhiwbina; Radur / Radyr); authority for District and Name_CY Welsh spellings; Commissioner API on request

### SRC-025 — List of Historic Place Names of Wales (RCAHMW)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: GeoJSON / WFS / CSV (DataMapWales GeoServer; site CSV export up to 4000 records)
- Bilingual Support: Yes (Bilingual website; bilingual field names)
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/geonode:rcahmw_historicplacenames_wales_recordednames
- Notes: Statutory List under Historic Environment (Wales) Act 2023 s193; names from historic maps and sources with source and date; 6498 records in Cardiff BNG bbox 310000-325000 E / 170000-185000 N verified 2026-12-03 (bbox includes fringe areas; filter by parish); e.g. Grange Tannery and Penarth Road from OS 2nd Edition maps

### SRC-026 — Census 2021 TS032 Welsh Language Skills (ONS / Nomis)
- Pipeline Layer: 4. Resources & Statistics
- Format Endpoint: REST API (CSV / JSON / SDMX) — Nomis dataset NM_2050_1
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://www.nomisweb.co.uk/datasets/c2021ts032
- Notes: Usual residents in Wales by Welsh language skills (10 categories) down to LSOA; Cardiff W06000015 query verified 2026-12-03 (35578 can speak read and write Welsh); evidence base for Language_Provision and Welsh-medium audience mapping by ward; complements StatsWales SRC-017

### SRC-027 — Charity Commission Register of Charities — Data Extract and API
- Pipeline Layer: 4. Resources & Orgs
- Format Endpoint: JSON / TSV (daily zip extract) + REST API
- Bilingual Support: Partial (English primary; Welsh organisation names where applicable)
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://register-of-charities.charitycommission.gov.uk/en/register/full-register-download
- Notes: Daily extract of all registered charities in England and Wales (tables incl. charity, charity_classification, charity_area_of_operation, charity_other_names); filter area of operation Cardiff + arts/culture/heritage classification to surface Cardiff cultural charities; registration numbers used to verify ORG-023..026; Welsh names via other_names (e.g. Canolfan Materion Rhyngwladol Cymru)

### SRC-028 — Amgueddfa Cymru Images (Open Access Picture Library)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: Web / Image download (iBase DAM; no public API verified)
- Bilingual Support: Yes (Bilingual)
- Licence: CC0 / CC BY-SA (Medium-resolution images)
- Priority: Low
- Status: Planned
- URL: https://images.museumwales.ac.uk/
- Notes: Curated open-access images from the national collections (National Museum Cardiff SITE-001; St Fagans SITE-002); free medium-resolution downloads under CC0 or CC BY-SA; Welsh site delweddau.amgueddfacymru.ac.uk; full catalogue at museum.wales/collections/online (RES-001)

### SRC-029 — Wikimedia Commons API (Cardiff cultural imagery)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: REST API (MediaWiki Action API JSON) / Structured Data on Commons (SPARQL)
- Bilingual Support: Partial (multilingual; Welsh captions and category names where contributed)
- Licence: CC0 (Metadata) / Varies (Media)
- Priority: Medium
- Status: To Ingest
- URL: https://commons.wikimedia.org/wiki/Category:Cardiff
- Notes: Freely licensed photographs and media of Cardiff sites and events; Category:Cardiff holds 491 files and 21 subcategories (categoryinfo query 2026-12-03); incategory:Cardiff_Castle search returns 367 files; link via Wikidata P373 Commons category (SRC-004); per-file licence must be read from file metadata

### SRC-030 — Internet Archive Wayback Machine CDX API (venue and festival web history)
- Pipeline Layer: 3. Dynamic Events
- Format Endpoint: REST API (CDX JSON / plain text)
- Bilingual Support: Varies by Venue
- Licence: Public Web Metadata
- Priority: Medium
- Status: To Ingest
- URL: https://web.archive.org/cdx/search/cdx
- Notes: Capture index for archived web pages; verification aid for lapsed or squatted festival domains and past-edition dates; e.g. url=stdavidsday.org.uk returned captures 2014-03-10 / 2016-01-10 / 2023-11-30 (query 2026-12-03) for the now-squatted St David's Day Parade domain (EVT-029); API docs archive.org/developers/wayback-cdx-server.html

### SRC-031 — OS Open Greenspace (Ordnance Survey)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: GeoPackage / Shapefile / GML / Vector Tiles (OS Data Hub download)
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Low
- Status: To Ingest
- URL: https://osdatahub.os.uk/downloads/open/OpenGreenspace
- Notes: Publicly accessible greenspaces incl. public parks, playing fields, play areas and allotments; Great Britain coverage with custom-area download; version October 2026; clip to Cardiff for open-air venues (e.g. Bute Park SITE-030, Roath Park SITE-049, Sophia Gardens EVT-036); complements Cadw RHPG (SRC-020)

### SRC-032 — Companies House — Free Company Data Product and Advanced Search
- Pipeline Layer: 4. Resources & Orgs
- Format Endpoint: CSV (monthly bulk zip) / Web search CSV export / REST API (free key)
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://download.companieshouse.gov.uk/en_output.html
- Notes: Monthly snapshot of all live UK companies with SIC codes and registered office; Advanced Search registeredOfficeAddress=Cardiff + SIC 90030 (artistic creation) + active returned 371 results (2026-12-03); surface creative companies, CICs and venue operators; complements Charity Commission extract (SRC-027); company numbers used for ORG-034 / ORG-036

### SRC-033 — MusicBrainz API (Cardiff artists, venues and events)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: REST API (JSON / XML); base https://musicbrainz.org/ws/2/
- Bilingual Support: Partial (English primary; Welsh artist and place name aliases where contributed by community)
- Licence: CC0 / CC BY-NC-SA (supplemental user annotations)
- Priority: Medium
- Status: To Ingest
- URL: https://musicbrainz.org/ws/2/
- Notes: 66 Cardiff places (/place/?query=area:Cardiff) and 478 Cardiff-area artists (/artist/?query=area:Cardiff) confirmed HTTP 200 (accessed 2026-12-03); no key required; User-Agent header required; CC0 bulk dumps also at metabrainz.org/db/download

### SRC-034 — OpenPlaques Cardiff (Heritage Commemorative Plaques GeoJSON/JSON)
- Pipeline Layer: 2. Linked Open Data & Grassroots
- Format Endpoint: GeoJSON / JSON / CSV; base https://openplaques.org/places/gb/areas/cardiff/
- Bilingual Support: Partial (some Cardiff plaques carry bilingual Welsh and English inscriptions; language field present in JSON)
- Licence: CC0
- Priority: Low
- Status: To Ingest
- URL: https://openplaques.org/places/gb/areas/cardiff/plaques.json
- Notes: 54 Cardiff plaque records confirmed at /plaques.json (HTTP 200 accessed 2026-12-03); GeoJSON variant at /plaques.geojson?area_slug=cardiff&country_slug=gb returns 20 georeferenced features; some entries have Welsh & English bilingual inscriptions (language alpha2 'we'); data covers cultural and civic heritage plaques across Cardiff

### SRC-035 — Senedd Record of Proceedings XML Export (Cofnod y Trafodion)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: XML (bilingual per-session download); index at cofnod.senedd.cymru/XMLExport
- Bilingual Support: Yes (Bilingual; bilingual Welsh and English transcripts downloadable per session via XMLExport)
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://cofnod.senedd.cymru/XMLExport
- Notes: XML export index confirmed live with Nov 2026 session dates (accessed 2026-12-03); per-session download via /XMLExport/Download?meetingID=XXXXX&xmlDownloadType=BilingualTranscript; includes Pwyllgor Diwylliant, Cyfathrebu, y Gymraeg a Chwaraeon (Committee on Culture, Communication, Welsh Language and Sport) proceedings directly relevant to Cardiff cultural governance; OGL v3.0 licence confirmed via OpenSenedd.com data inventory

### SRC-036 — UKRI Gateway to Research (Cardiff arts and humanities research grants)
- Pipeline Layer: 4. Resources & Orgs
- Format Endpoint: REST API (JSON v7); base https://gtr.ukri.org/gtr/api/; Accept: application/vnd.rcuk.gtr.json-v7
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://gtr.ukri.org/gtr/api/
- Notes: 9,421 total organisations matched for query 'Cardiff' at /gtr/api/organisations (HTTP 200 accessed 2026-12-03); includes Cardiff University, Cardiff Metropolitan University, RWCMD and Welsh cultural institutions; AHRC arts/humanities and ESRC grants filterable by organisation and subject; datasets on /projects, /organisations, /persons, /outcomes; OGL licence on UKRI published data

### SRC-037 — ISNI OCLC SRU (International Standard Name Identifier for Welsh cultural creators)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: SRU API (MARC21plus XML / JSON-LD); base https://isni.oclc.org/sru/DB=1.2
- Bilingual Support: Partial (multilingual; Welsh cultural creators registered via NLW and BL contributions to ISNI corpus)
- Licence: CC0 (Metadata) / OCLC API Terms
- Priority: Low
- Status: To Ingest
- URL: https://isni.oclc.org/sru/DB=1.2
- Notes: HTTP 200 confirmed; Shirley Bassey (Cardiff-born; ISNI 0000000121319636) retrieved via bath.name query (accessed 2026-12-03); complements VIAF SRC-022 with 16-digit ISNI unique identifiers for persons and organisations; Welsh cultural practitioners (musicians, artists, authors) in corpus via NLW/BL contributions; resolution via https://isni.org/isni/{ISNI}

### SRC-038 — The National Archives Discovery API (UK archive catalogue incl. Glamorgan Archives and NLW)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: REST API (JSON / XML)
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://discovery.nationalarchives.gov.uk/API/search/records
- Notes: Programmatic search of Discovery (37m+ TNA descriptions plus 2,500+ other repositories incl. Glamorgan Archives GB 0214 and NLW); sps.searchQuery=New Theatre Cardiff returned count 24 (2026-12-03); guideline max 3,000 calls/day at 1 request/sec; TNA asks developers to register IP by email and not to cache content; cross-checks RES- archive rows and canfod/epexio references

### SRC-039 — Welsh Journals Online (NLW)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: Web search (OCR full text) / PDF and JPG download
- Bilingual Support: Yes (Bilingual interface; Welsh and English metadata)
- Licence: Public / Institutional
- Priority: Medium
- Status: To Ingest
- URL: https://journals.library.wales/
- Notes: Free access to 450+ Welsh journals 1735-2006 (c.1.2m pages) digitised by NLW; Cardiff-relevant titles incl. Cardiff Naturalists' Society Reports and Transactions and Archaeologia Cambrensis; reuse terms vary by publication (some Crown copyright items not reusable); companion to Welsh Newspapers Online SRC-015

### SRC-040 — DataMapWales — NRW LANDMAP Cultural Landscape Services
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: GeoJSON / WFS / CSV / GML (DataMapWales GeoServer)
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Low
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/inspire-nrw:NRW_LANDMAP_Cultural_Landscape_Services
- Notes: All-Wales LANDMAP aspect layer on cultural services of landscape (cultural heritage; inspiration; spiritual; identity and sense of place; aesthetic appreciation; tranquillity); WFS filter region ILIKE Cardiff returned 129 aspect areas (uid CRDFFCLS001...; survey 05/03/2019); published 17 March 2026 by Natural Resources Wales

### SRC-041 — DataMapWales — NRW LANDMAP Historic Landscape
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: GeoJSON / WFS / CSV / GML (DataMapWales GeoServer)
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/inspire-nrw:NRW_LANDMAP_Historic_Landscape
- Notes: All-Wales historic landscape classification polygons (aspect areas) with description evaluation and recommendations; WFS filter region ILIKE Cardiff returned 63 aspect areas (e.g. CRDFFHL001 St Fagans and River Ely Corridor; CRDFFHL003 River Taff Corridor); complements Cadw RHPG SRC-020 and Historic Wales SRC-013

### SRC-042 — Dictionary of Welsh Biography (Y Bywgraffiadur Cymreig)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: HTML (static site) / Wikidata P1648 crosswalk
- Bilingual Support: Yes (Bilingual)
- Licence: Public / Institutional
- Priority: Low
- Status: To Ingest
- URL: https://biography.wales/
- Notes: 5,000+ concise biographies of people significant to Welsh life (NLW and University of Wales Centre for Advanced Welsh and Celtic Studies); site now static for cyber-security reasons with new articles published via CAWCS; Wikidata SPARQL P1648 DWB ID + P19 born in Cardiff returned 39 people (2026-12-03); Welsh site bywgraffiadur.cymru; articles rights-statement In Copyright

### SRC-043 — National Lottery All-Grants REST API (Cardiff cultural funding)
- Pipeline Layer: 4. Resources & Orgs
- Format Endpoint: REST API (JSON); base https://nationallottery.dcms.gov.uk/api/v1/grants/; filter by local_authority=Cardiff and good_cause_area=Arts
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: High
- Status: To Ingest
- URL: https://nationallottery.dcms.gov.uk/api/v1/grants/
- Notes: 233 Cardiff Arts grants totalling £9,394,556 confirmed (/grants/?local_authority=Cardiff&good_cause_area=Arts HTTP 200 accessed 2026-12-03); first grant: 360G-ACW-TC888 Little Concerts 2026/27 season; complements SRC-009 (ACW 360Giving CSV) and SRC-021 (NLHF CSV) with richer REST API and all-distributor coverage; ward-level geography and constituency fields available

### SRC-044 — OpenAlex Academic Works API (Cardiff cultural and historical research)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: REST API (JSON); base https://api.openalex.org/works; filter institutions.ror:https://ror.org/03kk7td41 and topics.id
- Bilingual Support: Mostly English
- Licence: CC0
- Priority: Medium
- Status: To Ingest
- URL: https://api.openalex.org/works
- Notes: 527 Cardiff Univ. historical/cultural works confirmed (/works?filter=authorships.institutions.ror:https://ror.org/03kk7td41,topics.id:T14355 HTTP 200 accessed 2026-12-03); topic T14355 = ‘Historical Studies of British Isles’; CC0 licence; no API key required; use ?mailto= for polite pool

### SRC-045 — Crossref REST API (Welsh cultural and heritage publications)
- Pipeline Layer: 2. Linked Open Data
- Format Endpoint: REST API (JSON); base https://api.crossref.org/works; filter by query and filter params
- Bilingual Support: Partial (English primary; Welsh journal titles and abstracts where present)
- Licence: CC0
- Priority: Low
- Status: Planned
- URL: https://api.crossref.org/works
- Notes: 595,445 results for Cardiff Wales cultural museum post-2015 (HTTP 200 accessed 2026-12-03); confirmed Cardiff-specific: ‘Amgueddfa Cymru – National Museum Wales and the journey’ (Connecting Museums journal); DOI resolution and citation mapping for Welsh cultural scholarship; no API key required; use ?mailto= for polite pool

### SRC-046 — DataMapWales — Conservation Area Boundaries (Welsh Government)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: WFS (GeoJSON); endpoint https://datamap.gov.wales/geoserver/ows; layer geonode:conservation_areas_wales; Cardiff filter: bbox EPSG:27700 or attribute query
- Bilingual Support: Yes (Bilingual; layer page bilingual; OGL Welsh Government data)
- Licence: Open Government Licence (OGL)
- Priority: High
- Status: To Ingest
- URL: https://datamap.gov.wales/layers/geonode:conservation_areas_wales
- Notes: Boundaries of all Conservation Areas in Wales per s.70(5) Planning (Listed Buildings and Conservation Areas) Act 1990; publication date 30 Sep 2026; Cardiff has 100+ conservation areas; GeoJSON direct download and WFS available; complements SRC-002 (Cardiff LDP local list) with national Wales-wide dataset; layer 7122

### SRC-047 — ONS Open Geography Portal — Local Authority Boundaries (Cardiff LAD)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: REST (ArcGIS FeatureServer / GeoJSON); portal https://geoportal.statistics.gov.uk; Cardiff LAD code W06000015; FeatureServer: services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/Local_Authority_Districts_May_2026_Boundaries_UK_BGC/FeatureServer
- Bilingual Support: Mostly English
- Licence: Open Government Licence (OGL)
- Priority: Medium
- Status: To Ingest
- URL: https://geoportal.statistics.gov.uk/
- Notes: ONS Open Geography Portal 2.0 (live 22 Oct 2026); definitive Cardiff LAD boundary (W06000015) for spatial filtering of cultural sites; also includes Ward boundaries (wards within Cardiff) and Senedd constituency layers; GeoJSON and Shapefile available; updated quarterly

### SRC-048 — OpenCouncil Wales API (Cardiff Council meetings, decisions and planning)
- Pipeline Layer: 4. Resources & Archives
- Format Endpoint: REST (JSON); no key; base https://opencouncil.wales/api/v1/; Cardiff: /councils/cardiff/meetings, /decisions?council=cardiff, /planning?authority=cardiff
- Bilingual Support: Mostly English
- Licence: OGL (Verify Commercial/Reuse Terms)
- Priority: Low
- Status: Planned
- URL: https://opencouncil.wales/api/v1/
- Notes: Free JSON API for all 22 Welsh councils; Cardiff: meetings, decisions, committee records, councillors, planning applications; licence from /api/v1/councils: council records OGL v3.0; OpenCouncil summaries free to reuse with attribution; planning applications (UK PlanIt collector) All Rights Reserved — verify before reuse; useful for Cardiff arts funding decisions and listed building/conservation area planning applications

### SRC-049 — DataMapWales — Senedd Constituency Boundaries 2026 (DBCC)
- Pipeline Layer: 1. Statutory Heritage (GIS)
- Format Endpoint: WFS (GeoJSON); endpoint https://datamap.gov.wales/geoserver/ows; layer geonode:senedd_final_2026; Cardiff constituencies: Cardiff East, Cardiff West, Cardiff North, Cardiff South (sub-areas)
- Bilingual Support: Yes (Bilingual; layer page bilingual; OGL DBCC data)
- Licence: Open Government Licence (OGL)
- Priority: Low
- Status: Planned
- URL: https://datamap.gov.wales/layers/geonode:senedd_final_2026
- Notes: Senedd constituency boundaries from 2026 Senedd election under Senedd (Members and Elections) Act 2024; 16 constituencies (each 2 UK Parliamentary constituencies combined); 6 members per constituency; © Democracy and Boundary Commission Cymru 2025; GeoJSON and Shapefile available; layer 7527; useful for linking Cardiff cultural sites to Senedd governance geography

## Provenance

Rows marked as continuation entries were added in batches; each batch's per-entry source URLs and access dates are recorded in `data/SOURCES.md`. 14 SOURCES.md sections cite SRC- IDs:

- Continuation batch 06 — sources
- Continuation batch 07 — sources (sites, second round)
- Continuation batch 12 — sources
- Continuation batch 17 — sources (data sources, third round)
- Continuation batch 21 — sources (data sources, fourth round)
- Continuation batch 28 — sources
- Continuation batch 33 — sources (data sources, sixth round)
- Continuation batch 38 — sources
- Continuation batch 48 — sources
- Continuation batch 75 — sources (archives/resources, sixteenth round)
- Continuation batch 99 — sources (archives/resources, twenty-first round)
- Continuation batch 120 — sources (archives/resources, twenty-sixth round)
- Continuation batch 128 — sources (archives/resources, twenty-eighth round)
- Continuation batch 132 — sources (archives/resources, twenty-ninth round)

Schema contract: `docs/FORMAT.md`. PDF of record: `Cardiff Cultural Ontology & Dataset Tracker (4).pdf` on the repository's `Pdf` branch.
